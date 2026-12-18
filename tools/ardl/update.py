"""Incremental update cycle with a change report.

Steps (each is checkpointed in data/state/update_state.json, so an interrupted run
resumes at the first unfinished step of the same run id):
  1 discover   re-run discovery sources older than DISCOVER_MAX_AGE_D days
  2 meta       refresh GitHub metadata (curated/deep: 24 h, others: 7 d)
  3 diff       new / gone / archived / renamed / new-release detection vs previous snapshot
  4 triage     re-score and re-tier
  5 fetch      `git fetch --depth 1` existing clones + clone newly curated projects
  6 index      incremental symbol rescan (only changed HEADs) + DB rebuild
  7 reanalyze  queue feature files whose analysis commit != clone HEAD (no auto-rewrite)
  8 report     reports/update-<run>.md
Previous analyses are never overwritten: each feature file keeps the commit it was
written against, and permalinks in search results point at that commit.
"""
from __future__ import annotations

from datetime import datetime, timezone

from .common import (FEATURES_DIR, REPORTS, STATE_DIR, dir_size, load_json, now_iso, save_json,
                     SOURCES, DISK_BUDGET_BYTES)

STATE = STATE_DIR / "update_state.json"
SNAP = STATE_DIR / "meta_snapshot.json"
QUEUE = STATE_DIR / "reanalysis_queue.json"
DISCOVER_MAX_AGE_D = 7
STEPS = ["discover", "meta", "diff", "triage", "fetch", "index", "reanalyze", "report"]


def _age_days(ts: str) -> float:
    t = datetime.strptime(ts, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    return (datetime.now(timezone.utc) - t).total_seconds() / 86400


def step_discover(ctx):
    from . import discover
    st = load_json(STATE_DIR / "discover_state.json", {"done": {}}) or {"done": {}}
    stale = [k for k, v in st.get("done", {}).items() if _age_days(v["at"]) > DISCOVER_MAX_AGE_D]
    srcs = sorted({k.split(":")[0] if not k.startswith("search:") else "searches" for k in stale}
                  & {"seeds", "awesome", "xposed_org", "fdroid", "searches", "lsposed_repo"})
    if srcs:
        if "fdroid" in srcs:  # force a fresh index download
            (STATE_DIR / "fdroid-index-v1.json").unlink(missing_ok=True)
        discover.run(srcs, force=True)
    ctx["discover_rerun"] = srcs


def step_meta(ctx):
    from . import meta
    prev = load_json(meta.META, {}) or {}
    save_json(SNAP, prev)  # snapshot for diffing
    curated = [r["slug"] for f in (STATE_DIR.parent / "projects").glob("*.json") for r in [load_json(f, {})]]
    meta.enrich(curated, max_age_h=24)
    meta.enrich(None, max_age_h=24 * 7)


def step_diff(ctx):
    old = load_json(SNAP, {}) or {}
    new = load_json(STATE_DIR / "meta.json", {}) or {}
    tracked = {load_json(f, {}).get("slug", "").lower() for f in (STATE_DIR.parent / "projects").glob("*.json")}
    d = {"new": [], "gone": [], "archived": [], "renamed": [], "release": [], "pushed": []}
    for k, n in new.items():
        o = old.get(k)
        if o is None:
            d["new"].append(k)
            continue
        if n.get("missing") and not o.get("missing"):
            d["gone"].append(k)
        if n.get("archived") and not o.get("archived"):
            d["archived"].append(k)
        if n.get("canonical") and o.get("canonical") and n["canonical"] != o["canonical"]:
            d["renamed"].append(f"{o['canonical']} -> {n['canonical']}")
        if n.get("latest_release") and n.get("latest_release") != o.get("latest_release") and k in tracked:
            d["release"].append(f"{k}: {o.get('latest_release')} -> {n['latest_release']}")
        if n.get("head") and o.get("head") and n["head"] != o["head"] and k in tracked:
            d["pushed"].append(k)
    ctx["diff"] = {k: v[:500] for k, v in d.items()}


def step_triage(ctx):
    from . import triage
    rows = triage.run()
    ctx["tiers"] = {}
    for r in rows:
        ctx["tiers"][r.get("tier")] = ctx["tiers"].get(r.get("tier"), 0) + 1


def step_fetch(ctx):
    from . import fetch
    if dir_size(SOURCES) > DISK_BUDGET_BYTES * 0.97:
        ctx["fetch"] = "skipped: disk budget nearly exhausted"
        return
    res = fetch.run(tier="curated", update=True)
    ctx["fetch"] = {s: [r["slug"] for r in res if r.get("status") == s]
                    for s in ("cloned", "updated", "fetch-failed", "clone-failed", "gone")}


def step_index(ctx):
    from . import indexer
    indexer.run(full_scan=True)


def step_reanalyze(ctx):
    from .fetch import clone_dir, head_of
    from .validate import validate_feature
    queue = load_json(QUEUE, {}) or {}
    for f in FEATURES_DIR.glob("*.json"):
        doc = load_json(f, {})
        p = doc.get("project")
        if not p or not clone_dir(p).exists():
            continue
        cur = head_of(clone_dir(p))
        if doc.get("commit") and cur and doc["commit"] != cur:
            broken = [x.get("id") for x in doc.get("features", [])
                      if not validate_feature({**x, "project": p})[0]]
            queue[p] = {"file": f.name, "analyzed_commit": doc["commit"], "current_commit": cur,
                        "broken_features": broken, "queued_at": now_iso()}
        elif p in queue and doc.get("commit") == cur:
            queue.pop(p)
    save_json(QUEUE, queue)
    ctx["reanalysis_queue"] = {k: len(v["broken_features"]) for k, v in queue.items()}


def step_report(ctx):
    REPORTS.mkdir(exist_ok=True)
    run_id = ctx["run_id"]
    d = ctx.get("diff", {})
    lines = [f"# ARDL update report {run_id}", "",
             f"- discovery re-run: {', '.join(ctx.get('discover_rerun') or []) or 'none (all fresh)'}",
             f"- tiers: {ctx.get('tiers')}",
             f"- sources/ size: {dir_size(SOURCES) / 1e9:.2f} GB (budget {DISK_BUDGET_BYTES / 1e9:.0f} GB)", ""]
    for k in ("new", "gone", "archived", "renamed", "release", "pushed"):
        v = d.get(k, [])
        lines.append(f"## {k} ({len(v)})")
        lines += [f"- {x}" for x in v[:80]] + ([f"- … {len(v) - 80} more"] if len(v) > 80 else []) + [""]
    lines.append("## fetch")
    f = ctx.get("fetch")
    if isinstance(f, dict):
        for k, v in f.items():
            lines.append(f"- {k}: {len(v)} {', '.join(v[:30])}")
    else:
        lines.append(f"- {f}")
    lines += ["", "## re-analysis queue (analysis commit != clone HEAD)"]
    q = ctx.get("reanalysis_queue") or {}
    lines += [f"- {k}: {n} feature(s) no longer validate" for k, n in q.items()] or ["- empty"]
    lines += ["", "Run the `/android-update` skill to dispatch re-analysis for queued projects."]
    out = REPORTS / f"update-{run_id}.md"
    out.write_text("\n".join(lines) + "\n")
    ctx["report"] = str(out)
    print(f"[update] report: {out}")


def run(discover: bool = True, fetch: bool = True):
    state = load_json(STATE, {}) or {}
    ctx = state.get("current")
    if not ctx or ctx.get("finished"):
        ctx = {"run_id": datetime.now(timezone.utc).strftime("%Y%m%d-%H%M"), "done": [], "started": now_iso()}
    funcs = {s: globals()[f"step_{s}"] for s in STEPS}
    for s in STEPS:
        if s in ctx["done"]:
            continue
        if (s == "discover" and not discover) or (s == "fetch" and not fetch):
            ctx["done"].append(s)
            continue
        print(f"[update] step {s}", flush=True)
        funcs[s](ctx)
        ctx["done"].append(s)
        state["current"] = ctx
        save_json(STATE, state)
    ctx["finished"] = now_iso()
    state.setdefault("history", []).append({"run_id": ctx["run_id"], "finished": ctx["finished"],
                                            "report": ctx.get("report")})
    state["current"] = ctx
    save_json(STATE, state)

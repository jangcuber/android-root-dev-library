"""Generates SOURCES.md and docs/STATS.md from the database (re-run after updates)."""
from __future__ import annotations

import json
import sqlite3

from .common import DB_PATH, ROOT, STATE_DIR, dir_size, load_json, now_iso, SOURCES


def run():
    db = sqlite3.connect(DB_PATH)
    db.row_factory = sqlite3.Row
    q = lambda s, *a: db.execute(s, a).fetchall()
    fcount = {r["project"]: r["n"] for r in q("SELECT project, count(*) n FROM features GROUP BY project")}
    out = [f"# SOURCES — project registry", "",
           f"_Generated {now_iso()} by `python3 -I tools/ardl.py docs` from data/kb.sqlite. Do not edit by hand._", "",
           "Tiers: **deep** = feature-level analysis in `data/features/`; **curated** = cloned + symbol-indexed;",
           "**candidate** = metadata only (searchable with `--type project`); **reference** = archived / unclear",
           "licence / non-GitHub (kept for reference only); **gone** = deleted or private.", ""]
    tiers = dict(q("SELECT tier, count(*) FROM projects GROUP BY tier"))
    out.append("| tier | count |\n|---|---|")
    out += [f"| {k} | {v} |" for k, v in sorted(tiers.items(), key=lambda kv: -kv[1])]
    out += ["", "## Deep-analysed projects", "",
            "| project | features | analysed commit | licence | lang | ★ | maintenance | notes |", "|---|---|---|---|---|---|---|---|"]
    for f in sorted((ROOT / "data" / "features").glob("*.json")):
        d = load_json(f, {})
        p = d.get("project")
        row = db.execute("SELECT * FROM projects WHERE lower(slug)=lower(?)", (p,)).fetchone()
        ps = d.get("project_summary") or {}
        note = (ps.get("security_risk") or "")[:90].replace("|", "/").replace("\n", " ")
        out.append(f"| [{p}](https://github.com/{p}) | {fcount.get(p, 0)} | `{(d.get('commit') or '')[:10]}` | "
                   f"{row['license'] if row else 'Apache-2.0'} | {row['language'] if row else ''} | "
                   f"{row['stars'] if row else ''} | {row['maintenance'] if row else ''} | {note} |")
    out += ["", "## Curated projects (cloned, symbol-indexed, not yet feature-analysed)", "",
            "| project | ★ | lang | licence | maintenance | categories | description |", "|---|---|---|---|---|---|---|"]
    analysed = {r for r in fcount}
    for r in q("SELECT * FROM projects WHERE tier='curated' ORDER BY score DESC"):
        if r["slug"] in analysed:
            continue
        desc = (r["description"] or "").replace("|", "/").replace("\n", " ")[:90]
        out.append(f"| [{r['slug']}]({r['url']}) | {r['stars']} | {r['language'] or ''} | {r['license'] or '?'} | "
                   f"{r['maintenance']} | {(r['categories'] or '')[:60]} | {desc} |")
    out += ["", "## Reference-only (archived/abandoned with unclear licence, or non-GitHub source)", ""]
    refs = q("SELECT slug, url, description FROM projects WHERE tier='reference' ORDER BY slug")
    out += [f"- {r['slug']} — {(r['description'] or '')[:100]}" for r in refs[:400]]
    if len(refs) > 400:
        out.append(f"- … {len(refs) - 400} more (see data/state/triage.json)")
    gone = q("SELECT slug FROM projects WHERE tier='gone'")
    out += ["", f"## Gone ({len(gone)})", ""] + [f"- {r['slug']}" for r in gone]
    (ROOT / "SOURCES.md").write_text("\n".join(out) + "\n")

    disc = load_json(STATE_DIR / "discover_state.json", {}) or {}
    via = {}
    for r in q("SELECT via FROM projects"):
        for v in (r["via"] or "").split(","):
            key = v.split(":")[0] if v else "?"
            via[key] = via.get(key, 0) + 1
    stats = ["# KB statistics", "", f"_Generated {now_iso()}_", "",
             f"- projects in DB: {sum(tiers.values())} ({', '.join(f'{k}={v}' for k, v in tiers.items())})",
             f"- feature records: {q('SELECT count(*) FROM features')[0][0]} "
             f"(validated {q('SELECT sum(validated) FROM features')[0][0]}) across {len(fcount)} projects",
             f"- symbols indexed: {q('SELECT count(*) FROM symbols')[0][0]} in {q('SELECT count(*) FROM files')[0][0]} files",
             f"- sources/ on disk: {dir_size(SOURCES) / 1e9:.2f} GB",
             f"- discovery runs: {len(disc.get('done', {}))}", "", "## Projects by discovery channel", ""]
    stats += [f"- {k}: {v}" for k, v in sorted(via.items(), key=lambda kv: -kv[1])]
    stats += ["", "## Features by category", ""]
    stats += [f"- {r[0]}: {r[1]}" for r in q("SELECT category, count(*) FROM features GROUP BY 1 ORDER BY 2 DESC")]
    stats += ["", "## Features by approach", ""]
    stats += [f"- {r[0]}: {r[1]}" for r in q("SELECT approach, count(*) FROM features GROUP BY 1 ORDER BY 2 DESC")]
    stats += ["", "## Features by root requirement", ""]
    stats += [f"- {r[0]}: {r[1]}" for r in q("SELECT root_requirement, count(*) FROM features GROUP BY 1 ORDER BY 2 DESC")]
    ev = load_json(ROOT / "eval" / "results.json", {}) or {}
    if ev:
        stats += ["", "## Latest retrieval eval", "", "```", json.dumps(ev.get("summary"), indent=1), "```"]
    (ROOT / "docs" / "STATS.md").write_text("\n".join(stats) + "\n")
    print("[docs] wrote SOURCES.md and docs/STATS.md")

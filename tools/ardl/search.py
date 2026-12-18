"""Hybrid search: SQLite FTS5 (BM25) over English/expanded terms + Korean substring
scoring + structured filters. No embeddings, no network.

Every feature hit is printed with its source project, the commit the analysis was
made against, local file paths and a GitHub permalink to the exact lines.
"""
from __future__ import annotations

import json
import re
import shutil
import sqlite3
import subprocess

from .common import DB_PATH, ROOT, SOURCES
from .taxonomy import EN_SYN, KO_EN, norm_vendor

API_OF_RELEASE = {"5": 21, "5.1": 22, "6": 23, "7": 24, "7.1": 25, "8": 26, "8.1": 27, "9": 28, "10": 29,
                  "11": 30, "12": 31, "12l": 32, "13": 33, "14": 34, "15": 35, "16": 36, "17": 37}
ROOT_LEVELS = ["none", "adb", "shizuku", "root", "xposed"]
ROOT_ALIASES = {"public-api": "none", "accessibility": "none", "magisk": "root", "kernelsu": "root",
                "ksu": "root", "apatch": "root", "root-shell": "root", "lsposed": "xposed", "zygisk": "root",
                "module": "root", "magisk-module": "root", "kernelsu-module": "root", "su": "root",
                "kernel": "root", "custom-rom": "rom", "rom": "rom", "framework-patch": "rom"}
KO_PARTICLES = re.compile(r"(으로|에서|에게|까지|부터|처럼|하고|이랑|랑|을|를|이|가|은|는|에|의|도|만|로|와|과)$")
KO_STOP = {"기능", "만들", "만들어", "만들어줘", "싶어", "싶다", "구현", "하는", "하기", "되는", "방법", "앱에서",
           "원해", "있게", "해줘", "어떻게", "같은", "하고", "할", "수", "있는", "좀", "주는", "때", "시", "후"}
EN_STOP = {"a", "an", "the", "to", "of", "and", "or", "for", "in", "on", "with", "how", "i", "want", "make",
           "app", "feature", "android", "implement", "using", "use", "via", "my", "when", "from", "is", "be"}


def api_level(v) -> int | None:
    if v is None:
        return None
    s = str(v).lower().replace("android", "").strip()
    if s in API_OF_RELEASE:
        return API_OF_RELEASE[s]
    try:
        n = int(float(s))
    except ValueError:
        return None
    return n if n >= 21 else API_OF_RELEASE.get(str(n))


def norm_root(r: str | None) -> str:
    if not r:
        return "none"
    r = r.lower()
    r = ROOT_ALIASES.get(r, r)
    return r if r in ROOT_LEVELS or r == "rom" else "root"


def expand(query: str) -> dict:
    """Return {'en': [terms], 'ko': [korean tokens], 'groups': [[alternatives]...]}."""
    q = query.strip()
    NEG_ROOT = r"(루트|루팅|root|su)\s*(없이|없는|안\s*쓰|미사용|필요\s*없)|(without|no|non)[\s-]*root|rootless|논루트|비루트"
    no_root = bool(re.search(NEG_ROOT, q, re.I))
    if no_root:
        q = re.sub(NEG_ROOT, " ", q, flags=re.I)
    ko_tokens, en_tokens, groups = [], [], []
    for raw in re.findall(r"[가-힣]+|[A-Za-z0-9_.+#-]+", q):
        if re.match(r"[가-힣]", raw):
            t = raw
            for _ in range(2):
                t = KO_PARTICLES.sub("", t) or t
            if t in KO_STOP or len(t) < 1 or KO_PARTICLES.fullmatch(raw):
                continue
            ko_tokens.append(t)
            hits = []
            # longest-first substring mapping so "상태표시줄" wins over "상태"
            rest = t
            for k in sorted(KO_EN, key=len, reverse=True):
                if k in rest:
                    hits += KO_EN[k]
                    rest = rest.replace(k, " ")
            if hits:
                groups.append(hits)
        else:
            w = raw.lower().strip(".-")
            if not w or w in EN_STOP:
                continue
            if w in KO_EN:  # e.g. "aod", "dns"
                groups.append([w] + KO_EN[w])
                continue
            en_tokens.append(w)
            alts = [w]
            for syn in EN_SYN:
                if w in syn:
                    alts += [s for s in syn if s != w]
            groups.append(alts)
    # merge Korean compound phrases written with spaces ("상태 표시줄", "빠른 설정")
    joined = "".join(ko_tokens)
    for k in sorted(KO_EN, key=len, reverse=True):
        if len(k) >= 3 and k in joined and not any(k in t for t in ko_tokens):
            groups.append(KO_EN[k])
    en = []
    for g in groups:
        for t in g:
            if t not in en:
                en.append(t)
    return {"en": en, "ko": ko_tokens, "groups": groups, "no_root": no_root}


def _fts_query(terms: list[str]) -> str:
    parts = []
    for t in terms:
        t = re.sub(r'["*^:()]', " ", t).strip()
        if not t:
            continue
        toks = [x for x in re.split(r"[\s_.\-/]+", t) if x]
        if len(toks) > 1:
            parts.append('"' + " ".join(toks) + '"')
        else:
            parts.append(f'"{toks[0]}"*' if len(toks[0]) >= 4 else f'"{toks[0]}"')
    return " OR ".join(parts)


def connect():
    if not DB_PATH.exists():
        raise SystemExit("kb.sqlite missing: run `python3 -I tools/ardl.py index` first")
    db = sqlite3.connect(DB_PATH)
    db.row_factory = sqlite3.Row
    return db


def _passes(feat: dict, android=None, vendor=None, root=None, license=None, lic_class=None) -> bool:
    if android:
        lvl = api_level(android)
        lo, hi = feat.get("android_min"), feat.get("android_max")
        if lvl and ((lo and lvl < lo) or (hi and lvl > hi)):
            return False
    if vendor:
        want = norm_vendor(vendor)
        vs = feat.get("vendors") or []
        vs = vs.split(",") if isinstance(vs, str) else vs
        vs = [v.strip().lower() for v in vs if v.strip()]
        generic = {"all", "any", "generic", "aosp", "aosp-based"}
        if vs and not any(v in generic or norm_vendor(v) == want for v in vs):
            return False
    if root:
        allowed = norm_root(root)
        need = norm_root(feat.get("root_requirement"))
        if allowed in ROOT_LEVELS and need in ROOT_LEVELS:
            if ROOT_LEVELS.index(need) > ROOT_LEVELS.index(allowed):
                return False
        elif need == "rom" and allowed != "rom":
            return False
    if license:
        wanted = {x.strip() for x in license.lower().split(",")}
        if "permissive" in wanted:
            wanted.add("public-domain")
        if (lic_class or "unknown") not in wanted:
            return False
    return True


def search_features(q: str, limit=10, **flt) -> list[dict]:
    db = connect()
    ex = expand(q)
    scores: dict[str, float] = {}
    if ex["en"]:
        fq = _fts_query(ex["en"])
        try:
            rows = db.execute(
                "SELECT id, bm25(features_fts, 2.0, 10.0, 10.0, 6.0, 6.0, 2.0, 1.0, 3.0, 3.0, 1.0, 2.0) AS s "
                "FROM features_fts WHERE features_fts MATCH ? ORDER BY s LIMIT 400", (fq,)).fetchall()
            for r in rows:
                scores[r["id"]] = -r["s"]
        except sqlite3.OperationalError:
            pass
    feats = {r["id"]: dict(r) for r in db.execute("SELECT * FROM features")}
    covs: dict[str, float] = {}
    # Korean substring scoring + concept-group coverage
    for fid, row in feats.items():
        f = json.loads(row["json"])
        ko_text = " ".join([f.get("name_ko") or "", " ".join(f.get("synonyms") or []),
                            " ".join(f.get("keywords") or [])])
        ko_desc = f.get("description") or ""
        ks = sum(3 if t in ko_text else (1 if t in ko_desc else 0) for t in ex["ko"])
        hay = " ".join([f.get("name_en") or "", " ".join(f.get("synonyms") or []),
                        " ".join(f.get("keywords") or []), f.get("description") or "",
                        " ".join(f.get("android_apis") or []),
                        " ".join(s for c in f.get("code") or [] for s in (c.get("symbols") or []))]).lower()
        cov = sum(1 for g in ex["groups"] if any(a.lower() in hay for a in g))
        if ks or fid in scores or cov:
            covs[fid] = (cov / len(ex["groups"])) if ex["groups"] else 0.0
            base = scores.get(fid, 0.0)
            scores[fid] = base + 2.0 * ks + 3.0 * cov + (0.5 if row["validated"] else -2)
            if ex.get("no_root"):  # "루트 없이" / "without root": prefer none/adb/shizuku
                need = norm_root(row["root_requirement"])
                scores[fid] += 4.0 if need in ("none", "adb", "shizuku") else -6.0
    want_vendor = norm_vendor(flt.get("vendor")) if flt.get("vendor") else None
    if want_vendor:  # records written for the requested vendor outrank generic ones
        for fid in list(scores):
            row = feats.get(fid)
            vs = (row["vendors"] or "").split(",") if row else []
            if any(norm_vendor(v) == want_vendor for v in vs if v.strip()):
                scores[fid] += 3.0
    out = []
    for fid, s in sorted(scores.items(), key=lambda kv: -kv[1]):
        row = feats.get(fid)
        if not row:
            continue
        f = json.loads(row["json"])
        if not _passes(f, lic_class=row["license_class"], **flt):
            continue
        f["_score"] = round(s, 2)
        f["_validated"] = bool(row["validated"])
        f["_license_class"] = row["license_class"]
        f["_coverage"] = round(covs.get(fid, 0.0), 2)
        out.append(f)
        if len(out) >= limit:
            break
    return out


def search_projects(q: str, limit=10, license=None, root=None, **_):
    db = connect()
    ex = expand(q)
    if not ex["en"]:
        return []
    fq = _fts_query(ex["en"])
    rows = db.execute(
        "SELECT p.*, bm25(projects_fts, 4.0, 2.0, 3.0, 2.0, 2.0) AS s FROM projects_fts "
        "JOIN projects p ON p.rowid = projects_fts.rowid "
        "WHERE projects_fts MATCH ? ORDER BY s LIMIT 300", (fq,)).fetchall()
    # projects whose analysed features match the query get a strong boost
    feat_boost: dict[str, float] = {}
    for i, f in enumerate(search_features(q, limit=15)):
        feat_boost[f["project"]] = max(feat_boost.get(f["project"], 0), 8.0 - i * 0.4)
    seen = {r["slug"] for r in rows}
    extra = [dict(r) | {"s": 0.0} for p in feat_boost if p not in seen
             for r in db.execute("SELECT * FROM projects WHERE slug=?", (p,))]
    out = []
    for r in [dict(r) for r in rows] + extra:
        if license and license not in (r.get("license_class") or ""):
            continue
        if r.get("duplicate_of"):
            continue
        tier_boost = {"deep": 5, "curated": 3, "candidate": 0, "reference": -1}.get(r.get("tier"), 0)
        r["_score"] = round(-r["s"] + tier_boost + (r.get("score") or 0) * 0.3 + feat_boost.get(r["slug"], 0), 2)
        out.append(r)
    out.sort(key=lambda r: -r["_score"])
    return out[:limit]


def search_symbols(q: str, limit=20, project=None, **_):
    db = connect()
    ex = expand(q)
    terms = ex["en"] or q.split()
    fq = _fts_query(terms)
    sql = ("SELECT x.name, x.container, x.path, x.project, x.line, x.kind, "
           "bm25(symbols_fts, 5.0, 2.0, 1.0) AS sc "
           "FROM symbols_fts JOIN symbols x ON x.rowid = symbols_fts.rowid WHERE symbols_fts MATCH ? ")
    args = [fq]
    if project:
        sql += "AND x.project = ? "
        args.append(project)
    sql += "ORDER BY sc LIMIT ?"
    args.append(limit)
    return [dict(r) for r in db.execute(sql, args)]


def search_code(q: str, limit=30, project=None, **_):
    """Live ripgrep over cloned sources (reuses rg instead of a custom code index)."""
    rg = shutil.which("rg")
    if not rg:
        return []
    ex = expand(q)
    ident = [t for t in ex["en"] if re.fullmatch(r"[A-Za-z_][\w.]*", t)] or q.split()
    pattern = "|".join(re.escape(t) for t in ident[:12])
    target = SOURCES / project.replace("/", "__") if project else SOURCES
    p = subprocess.run([rg, "-n", "-i", "--no-heading", "--max-count", "3", "--max-columns", "200",
                        "-g", "*.{java,kt,aidl,cpp,c,h,rs,sh}", "-g", "!**/build/**", "-e", pattern, str(target)],
                       capture_output=True, text=True, timeout=60)
    hits = []
    for line in p.stdout.splitlines():
        try:
            path, ln, text = line.split(":", 2)
        except ValueError:
            continue
        rel = path.split(str(SOURCES) + "/", 1)[-1]
        proj, _, fpath = rel.partition("/")
        score = sum(1 for t in ident if t.lower() in text.lower())
        hits.append({"project": proj.replace("__", "/", 1), "path": fpath, "line": int(ln),
                     "text": text.strip()[:160], "score": score})
    hits.sort(key=lambda h: -h["score"])
    return hits[:limit]


def permalink(project: str, commit: str | None, path: str, lines: str | None) -> str:
    if project.startswith("aosp/"):
        base = f"https://cs.android.com/android/platform/superproject/main/+/main:frameworks/base/{path}"
        return base + (f";l={lines.split('-')[0]}" if lines else "")
    ref = commit or "HEAD"
    url = f"https://github.com/{project}/blob/{ref}/{path}"
    if lines:
        a, _, b = str(lines).partition("-")
        url += f"#L{a}" + (f"-L{b}" if b else "")
    return url


def related(fid: str, limit=5) -> list[str]:
    db = connect()
    row = db.execute("SELECT json, category FROM features WHERE id=?", (fid,)).fetchone()
    if not row:
        return []
    f = json.loads(row["json"])
    out = list(f.get("related") or [])
    apis = set(f.get("android_apis") or [])
    cands = []
    for r in db.execute("SELECT id, json FROM features WHERE category=? AND id<>?", (row["category"], fid)):
        g = json.loads(r["json"])
        overlap = len(apis & set(g.get("android_apis") or []))
        cands.append((overlap, r["id"]))
    cands.sort(reverse=True)
    for _, i in cands:
        if i not in out:
            out.append(i)
    return out[:limit]


def fmt_feature(f: dict, i: int) -> str:
    lines = [f"{i}. [{f['id']}] {f.get('name_ko')} / {f.get('name_en')}  (score {f.get('_score')})",
             f"   project: {f.get('project')} @ {(f.get('commit') or '')[:10]}  license-class: {f.get('_license_class')}"
             f"  {'✓validated' if f.get('_validated') else '✗UNVALIDATED'}",
             f"   approach: {f.get('approach')} | root: {f.get('root_requirement')} | android API "
             f"{f.get('android_min') or '?'}–{f.get('android_max') or 'latest'} | reuse: {f.get('reuse')}"]
    if f.get("vendors"):
        lines.append(f"   vendors: {', '.join(f['vendors'])}")
    lines.append(f"   {(f.get('description') or '')[:220]}")
    for c in (f.get("code") or [])[:4]:
        loc = c["path"] + (f":{c['lines']}" if c.get("lines") else "")
        syms = ", ".join(c.get("symbols") or [])
        lines.append(f"   → {loc}  [{c.get('role', '')}] {syms}")
        lines.append(f"     {permalink(f['project'], f.get('commit'), c['path'], c.get('lines'))}")
    return "\n".join(lines)


def cli(a):
    flt = {"android": a.android, "vendor": a.vendor, "root": a.root, "license": a.license}
    q = " ".join(a.query)
    res = {}
    if a.type in ("all", "feature"):
        res["features"] = search_features(q, a.limit, **flt)
    if a.type in ("all", "project"):
        res["projects"] = search_projects(q, a.limit if a.type == "project" else 5, license=a.license)
    if a.type == "symbol":
        res["symbols"] = search_symbols(q, a.limit * 2, project=a.project)
    if a.type == "code":
        res["code"] = search_code(q, a.limit * 3, project=a.project)
    if a.json:
        print(json.dumps(res, ensure_ascii=False, indent=1, default=str))
        return
    ex = expand(q)
    print(f"query terms: {', '.join(ex['en'][:20])}" + (f" | ko: {' '.join(ex['ko'])}" if ex["ko"] else ""))
    if "features" in res:
        print(f"\n== Features ({len(res['features'])}) ==")
        feats = res["features"]
        if ex.get("no_root"):
            print("(negation detected: 'without root' → preferring none/adb/shizuku approaches)")
        best_cov = max((f.get("_coverage", 0) for f in feats[:3]), default=0)
        if not feats or (len(ex["groups"]) >= 2 and best_cov < 0.6):
            print("⚠ WEAK MATCH: no record covers most of the query's concepts — the KB may not implement "
                  "this. Check --type project / --type code, or /android-analyze a candidate repo.")
        for i, f in enumerate(feats, 1):
            print(fmt_feature(f, i))
    if "projects" in res:
        print(f"\n== Projects ({len(res['projects'])}) ==")
        for i, p in enumerate(res["projects"], 1):
            print(f"{i}. {p['slug']} [{p.get('tier')}] ★{p.get('stars')} {p.get('language')} "
                  f"{p.get('license')} ({p.get('maintenance')}) — {(p.get('description') or '')[:110]}")
    if "symbols" in res:
        print(f"\n== Symbols ({len(res['symbols'])}) ==")
        for s in res["symbols"]:
            print(f"{s['project']}: {s['path']}:{s['line']}  {s['kind']} {s['container'] + '.' if s['container'] else ''}{s['name']}")
    if "code" in res:
        print(f"\n== Code ({len(res['code'])}) ==")
        for h in res["code"]:
            print(f"{h['project']}: {h['path']}:{h['line']}  {h['text']}")


def show(id_: str, code: bool = False):
    db = connect()
    row = db.execute("SELECT * FROM features WHERE id=?", (id_,)).fetchone()
    if row:
        f = json.loads(row["json"])
        print(json.dumps(f, ensure_ascii=False, indent=2))
        print("\nrelated:", ", ".join(related(id_)))
        if code:
            root = SOURCES / f["project"].replace("/", "__")
            for c in f.get("code") or []:
                p = root / c["path"]
                if not p.exists():
                    print(f"\n--- {c['path']} (missing locally)")
                    continue
                text = p.read_text(errors="replace").splitlines()
                a, b = 1, min(len(text), 60)
                if c.get("lines"):
                    x, _, y = str(c["lines"]).partition("-")
                    a, b = int(x), int(y or x)
                    a, b = max(1, a - 3), min(len(text), b + 3, a + 120)
                print(f"\n--- {f['project']}/{c['path']}:{a}-{b}  ({c.get('role', '')})")
                for i in range(a, b + 1):
                    print(f"{i:5d}  {text[i - 1]}")
        return
    row = db.execute("SELECT * FROM projects WHERE lower(slug)=lower(?)", (id_,)).fetchone()
    if row:
        r = json.loads(row["record_json"]) if row["record_json"] else dict(row)
        r["cloned_commit"] = row["cloned_commit"]
        print(json.dumps(r, ensure_ascii=False, indent=2))
        feats = [x["id"] for x in db.execute("SELECT id FROM features WHERE lower(project)=lower(?)", (id_,))]
        print(f"\nfeatures ({len(feats)}): {', '.join(feats)}")
        return
    print("not found")


def stats():
    db = connect()
    q = lambda s: db.execute(s).fetchall()
    print("projects by tier:", dict(q("SELECT tier, count(*) FROM projects GROUP BY tier")))
    print("features:", q("SELECT count(*), sum(validated) FROM features")[0][:])
    print("features by category:", dict(q("SELECT category, count(*) FROM features GROUP BY category ORDER BY 2 DESC")))
    print("features by approach:", dict(q("SELECT approach, count(*) FROM features GROUP BY approach ORDER BY 2 DESC")))
    print("projects with features:", q("SELECT count(DISTINCT project) FROM features")[0][0])
    print("symbols:", q("SELECT count(*) FROM symbols")[0][0], " files:", q("SELECT count(*) FROM files")[0][0])
    print("license classes (curated+deep):",
          dict(q("SELECT license_class, count(*) FROM projects WHERE tier IN ('curated','deep') GROUP BY 1")))

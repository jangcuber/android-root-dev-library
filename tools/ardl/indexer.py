"""Builds data/kb.sqlite from the JSON records and the cloned sources.

* projects / features come from data/projects/*.json, data/features/*.json and
  data/state/triage.json (candidates).
* symbols: a dependency-free regex extractor for Java, Kotlin, AIDL, C/C++, Rust,
  shell, Smali-free. Incremental: a project is rescanned only when its clone HEAD
  differs from the commit recorded at the last scan (data/state/index.json).
"""
from __future__ import annotations

import json
import os
import re
import sqlite3

from .common import (DB_PATH, FEATURES_DIR, PROJECTS_DIR, SOURCES, STATE_DIR, load_json, now_iso,
                     save_json)
from .fetch import clone_dir, head_of

INDEX_STATE = STATE_DIR / "index.json"
SYMBOL_CACHE = STATE_DIR / "symbols"

LANG_BY_EXT = {".java": "java", ".kt": "kotlin", ".kts": "kotlin", ".aidl": "aidl", ".c": "c", ".h": "c",
               ".cc": "cpp", ".cpp": "cpp", ".hpp": "cpp", ".cxx": "cpp", ".rs": "rust", ".sh": "shell",
               ".xml": "xml", ".go": "go", ".ts": "ts", ".js": "js", ".py": "python", ".smali": "smali"}
SKIP_DIRS = {".git", "build", "node_modules", ".gradle", "out", "prebuilt", "prebuilts", "third_party_bin",
             "docs-site", "dist", ".idea", "fastlane", "metadata", "screenshots", "translations"}
MAX_FILE = 600_000

RX = {
    "java": [
        ("class", re.compile(r"^\s*(?:public|private|protected|abstract|final|static|sealed|\s)*\s*(class|interface|enum|@interface|record)\s+([A-Za-z_]\w*)")),
        ("method", re.compile(r"^\s*(?:@\w+(?:\([^)]*\))?\s+)*(?:public|private|protected|static|final|synchronized|native|abstract|default|\s)+[\w<>\[\],.? ]+\s+([a-z_]\w*)\s*\([^;]*$")),
    ],
    "kotlin": [
        ("class", re.compile(r"^\s*(?:(?:public|private|internal|protected|open|abstract|sealed|data|enum|annotation|inner|value|inline|expect|actual)\s+)*(class|interface|object)\s+([A-Za-z_]\w*)")),
        ("method", re.compile(r"^\s*(?:(?:public|private|internal|protected|open|override|abstract|suspend|inline|operator|infix|tailrec|external|actual|expect)\s+)*fun\s+(?:<[^>]*>\s*)?(?:[\w.<>?]+\.)?([A-Za-z_]\w*)\s*\(")),
    ],
    "aidl": [
        ("class", re.compile(r"^\s*(?:oneway\s+)?(interface|parcelable)\s+([A-Za-z_]\w*)")),
        ("method", re.compile(r"^\s*(?:oneway\s+)?[\w<>\[\]]+\s+([a-zA-Z_]\w*)\s*\(")),
    ],
    "c": [("method", re.compile(r"^(?:static\s+|inline\s+|extern\s+)*[\w*\s]+?\b([A-Za-z_]\w*)\s*\([^;]*\)\s*\{?\s*$"))],
    "cpp": [
        ("class", re.compile(r"^\s*(class|struct)\s+([A-Za-z_]\w*)\s*(?::|\{|$)")),
        ("method", re.compile(r"^(?:static\s+|inline\s+|virtual\s+|extern\s+)*[\w:*&<>\s]+?\b([A-Za-z_][\w:~]*)\s*\([^;]*\)\s*(?:const)?\s*(?:override)?\s*\{?\s*$")),
    ],
    "rust": [
        ("class", re.compile(r"^\s*(?:pub(?:\([^)]*\))?\s+)?(struct|enum|trait|impl)\s+([A-Za-z_]\w*)")),
        ("method", re.compile(r"^\s*(?:pub(?:\([^)]*\))?\s+)?(?:async\s+)?(?:unsafe\s+)?fn\s+([A-Za-z_]\w*)")),
    ],
    "go": [("method", re.compile(r"^func\s+(?:\([^)]*\)\s*)?([A-Za-z_]\w*)\s*\("))],
    "shell": [("method", re.compile(r"^\s*(?:function\s+)?([A-Za-z_][\w-]*)\s*\(\)\s*\{?"))],
}
STRING_RX = re.compile(r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])\'')
C_KEYWORDS = {"if", "for", "while", "switch", "return", "sizeof", "else", "do", "case", "catch", "new", "delete"}

SCHEMA = """
PRAGMA journal_mode=WAL;
CREATE TABLE IF NOT EXISTS projects (
  slug TEXT PRIMARY KEY, url TEXT, tier TEXT, description TEXT, language TEXT, license TEXT,
  license_class TEXT, stars INT, forks INT, archived INT, is_fork INT, parent TEXT, duplicate_of TEXT,
  pushed_at TEXT, latest_release TEXT, latest_release_at TEXT, maintenance TEXT, categories TEXT,
  topics TEXT, score REAL, reuse_value INT, root_requirement TEXT, android_versions TEXT, devices_roms TEXT,
  analyzed_commit TEXT, cloned_commit TEXT, analysis_status TEXT, record_json TEXT, via TEXT);
CREATE VIRTUAL TABLE IF NOT EXISTS projects_fts USING fts5(slug, description, topics, categories, notes,
  tokenize='unicode61 remove_diacritics 2');
CREATE TABLE IF NOT EXISTS features (
  id TEXT PRIMARY KEY, project TEXT, commit_sha TEXT, category TEXT, name_ko TEXT, name_en TEXT,
  approach TEXT, root_requirement TEXT, android_min INT, android_max INT, vendors TEXT, license_class TEXT,
  reuse TEXT, confidence TEXT, validated INT, json TEXT);
CREATE VIRTUAL TABLE IF NOT EXISTS features_fts USING fts5(id, name_en, name_ko, synonyms, keywords, description,
  mechanism, apis, symbols, paths, category, tokenize='unicode61 remove_diacritics 2');
CREATE TABLE IF NOT EXISTS symbols (project TEXT, path TEXT, line INT, kind TEXT, name TEXT, container TEXT,
  lang TEXT, signature TEXT);
CREATE INDEX IF NOT EXISTS symbols_name ON symbols(name);
CREATE INDEX IF NOT EXISTS symbols_project ON symbols(project);
CREATE VIRTUAL TABLE IF NOT EXISTS symbols_fts USING fts5(name, container, path, project UNINDEXED,
  tokenize="unicode61 tokenchars '_'");
CREATE TABLE IF NOT EXISTS files (project TEXT, path TEXT, lang TEXT, lines INT);
CREATE TABLE IF NOT EXISTS meta (k TEXT PRIMARY KEY, v TEXT);
"""


def split_camel(name: str) -> str:
    parts = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", name).replace("_", " ")
    return f"{name} {parts}".lower() if parts.lower() != name.lower() else name.lower()


def scan_project(slug: str) -> dict:
    root = clone_dir(slug)
    syms, files = [], []
    for dp, dn, fn in os.walk(root):
        dn[:] = [d for d in dn if d not in SKIP_DIRS and not d.startswith(".")]
        for f in fn:
            ext = os.path.splitext(f)[1].lower()
            lang = LANG_BY_EXT.get(ext)
            if not lang:
                continue
            full = os.path.join(dp, f)
            try:
                if os.path.islink(full) or os.path.getsize(full) > MAX_FILE:
                    continue
                with open(full, encoding="utf-8", errors="replace") as fh:
                    lines = fh.read().splitlines()
            except OSError:
                continue
            rel = os.path.relpath(full, root)
            files.append((rel, lang, len(lines)))
            rules = RX.get(lang)
            if not rules:
                continue
            file_cls = os.path.splitext(f)[0]
            stack: list[list] = []  # [class name, brace depth at declaration, line, body entered]
            depth = 0
            for i, line in enumerate(lines, 1):
                code = STRING_RX.sub('""', line.split("//", 1)[0])
                # leave classes whose body has closed (or that never opened one, e.g. Kotlin data classes)
                while stack and ((stack[-1][3] and depth <= stack[-1][1]) or
                                 (not stack[-1][3] and i > stack[-1][2] + 3)):
                    stack.pop()
                if len(line) <= 400:
                    for kind, rx in rules:
                        m = rx.match(line)
                        if not m:
                            continue
                        name = m.group(m.lastindex)
                        if kind == "method" and name in C_KEYWORDS:
                            break
                        container = stack[-1][0] if stack else file_cls
                        syms.append((rel, i, kind, name, container if kind == "method" else "", lang,
                                     line.strip()[:200]))
                        if kind == "class":
                            while stack and stack[-1][1] >= depth:  # sibling class: previous one ended
                                stack.pop()
                            stack.append([name, depth, i, False])
                        break
                depth += code.count("{") - code.count("}")
                if stack and depth > stack[-1][1]:
                    stack[-1][3] = True
    return {"symbols": syms, "files": files}


def _project_rows():
    triage = (load_json(STATE_DIR / "triage.json", {}) or {}).get("rows", [])
    recs = {}
    for r in triage:
        recs[r["slug"].lower()] = dict(r)
    for f in PROJECTS_DIR.glob("*.json"):
        r = load_json(f, {})
        base = recs.get(r["slug"].lower(), {})
        base.update({k: v for k, v in r.items() if v is not None})
        recs[r["slug"].lower()] = base
    return list(recs.values())


def load_features():
    out = []
    for f in sorted(FEATURES_DIR.glob("*.json")):
        doc = load_json(f, {})
        for feat in doc.get("features", []):
            feat.setdefault("project", doc.get("project"))
            feat.setdefault("commit", doc.get("commit"))
            feat["_file"] = f.name
            out.append(feat)
    return out


def feature_license(feat: dict, lic_by_slug: dict) -> str:
    """Per-feature licence class: the analyst's licence note (it may cover a sub-directory with a
    different licence) wins; else the project's GitHub licence."""
    from .taxonomy import note_license_class
    proj = lic_by_slug.get((feat.get("project") or "").lower())
    proj = None if proj in (None, "unknown", "other") else proj
    return note_license_class(feat.get("license_note") or feat.get("license"), proj)


def run(full_scan: bool = True):
    from .validate import validate_feature  # local import to avoid cycle
    from .taxonomy import license_class
    if DB_PATH.exists():
        os.remove(DB_PATH)
    for ext in ("-wal", "-shm"):
        p = DB_PATH.with_name(DB_PATH.name + ext)
        if p.exists():
            os.remove(p)
    db = sqlite3.connect(DB_PATH)
    db.executescript(SCHEMA)
    fetch_state = load_json(STATE_DIR / "fetch.json", {}) or {}
    projects = _project_rows()
    lic_by_slug = {}
    for r in projects:
        slug = r["slug"]
        lic_by_slug[slug.lower()] = r.get("license_class")
        cloned = (fetch_state.get(slug) or {}).get("commit")
        db.execute("INSERT OR REPLACE INTO projects VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", (
            slug, r.get("url"), r.get("tier"), r.get("description"), r.get("language"), r.get("license"),
            r.get("license_class"), r.get("stars"), r.get("forks"), int(bool(r.get("archived"))),
            int(bool(r.get("is_fork"))), r.get("parent"), r.get("duplicate_of"), r.get("pushed_at"),
            r.get("latest_release"), r.get("latest_release_at"), r.get("maintenance"),
            ",".join(r.get("categories") or []), ",".join(r.get("topics") or []), r.get("score"),
            r.get("reuse_value"), r.get("root_requirement"), json.dumps(r.get("android_versions"), ensure_ascii=False),
            json.dumps(r.get("devices_roms"), ensure_ascii=False), r.get("analyzed_commit"), cloned,
            r.get("analysis_status"), json.dumps(r, ensure_ascii=False), ",".join(r.get("via") or [])))
        db.execute("INSERT INTO projects_fts VALUES (?,?,?,?,?)", (
            split_camel(slug.replace("/", " ").replace("-", " ")), r.get("description") or "",
            " ".join(r.get("topics") or []), " ".join(r.get("categories") or []),
            " ".join(filter(None, [r.get("features_summary") if isinstance(r.get("features_summary"), str)
                                   else json.dumps(r.get("features_summary") or "", ensure_ascii=False),
                                   r.get("notes") or ""]))))
    # also index sparse upstreams as pseudo-projects
    from .fetch import SPARSE
    for slug, (url, branch, _) in SPARSE.items():
        if slug.lower() in lic_by_slug:
            continue
        lic = "Apache-2.0"
        db.execute("INSERT OR REPLACE INTO projects (slug,url,tier,description,license,license_class,categories,"
                   "cloned_commit,maintenance) VALUES (?,?,?,?,?,?,?,?,?)",
                   (slug, url, "deep", f"Sparse checkout of {url} ({branch}) — reference platform source", lic,
                    "permissive", "vendor-pixel-aosp,custom-rom", (fetch_state.get(slug) or {}).get("commit"), "active"))
        db.execute("INSERT INTO projects_fts VALUES (?,?,?,?,?)", (slug.replace("/", " ").replace("_", " "),
                   f"{url} platform source reference", "aosp lineageos", "vendor-pixel-aosp custom-rom", ""))
        lic_by_slug[slug.lower()] = "permissive"

    # features
    nfeat, nbad = 0, 0
    for feat in load_features():
        ok, _problems = validate_feature(feat)
        nbad += 0 if ok else 1
        code = feat.get("code") or []
        syms = " ".join(split_camel(s.split(".")[-1].split("#")[-1]) + " " + s
                        for c in code for s in (c.get("symbols") or []))
        paths = " ".join(c.get("path", "") for c in code)
        vendors = feat.get("vendors") or []
        db.execute("INSERT OR REPLACE INTO features VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", (
            feat["id"], feat.get("project"), feat.get("commit"), feat.get("category"), feat.get("name_ko"),
            feat.get("name_en"), feat.get("approach"), feat.get("root_requirement"), feat.get("android_min"),
            feat.get("android_max"), ",".join(vendors) if isinstance(vendors, list) else str(vendors),
            feature_license(feat, lic_by_slug), feat.get("reuse"),
            feat.get("confidence"), int(ok), json.dumps({k: v for k, v in feat.items() if k != "_file"},
                                                        ensure_ascii=False)))
        db.execute("INSERT INTO features_fts VALUES (?,?,?,?,?,?,?,?,?,?,?)", (
            feat["id"], feat.get("name_en") or "", feat.get("name_ko") or "",
            " ".join(feat.get("synonyms") or []), " ".join(feat.get("keywords") or []),
            feat.get("description") or "", feat.get("mechanism") or "",
            " ".join(feat.get("android_apis") or []), syms, paths, feat.get("category") or ""))
        nfeat += 1

    # symbols (incremental cache per project+commit)
    idx_state = load_json(INDEX_STATE, {}) or {}
    SYMBOL_CACHE.mkdir(parents=True, exist_ok=True)
    nsym, scanned = 0, 0
    for d in sorted(SOURCES.iterdir()) if SOURCES.exists() else []:
        if not d.is_dir():
            continue
        slug = d.name.replace("__", "/", 1)
        commit = head_of(d)
        cache = SYMBOL_CACHE / f"{d.name}.json"
        if full_scan and (idx_state.get(slug, {}).get("commit") != commit or not cache.exists()):
            data = scan_project(slug)
            save_json(cache, data)
            idx_state[slug] = {"commit": commit, "at": now_iso(), "symbols": len(data["symbols"]),
                               "files": len(data["files"])}
            scanned += 1
        data = load_json(cache, {"symbols": [], "files": []})
        db.executemany("INSERT INTO symbols VALUES (?,?,?,?,?,?,?,?)",
                       [(slug, *s) for s in data["symbols"]])
        db.executemany("INSERT INTO symbols_fts VALUES (?,?,?,?)",
                       [(split_camel(s[3]), s[4], s[0].replace("/", " "), slug) for s in data["symbols"]])
        db.executemany("INSERT INTO files VALUES (?,?,?,?)", [(slug, *f) for f in data["files"]])
        nsym += len(data["symbols"])
    # drop caches/state of clones that no longer exist
    live = {d.name for d in SOURCES.iterdir()} if SOURCES.exists() else set()
    for c in SYMBOL_CACHE.glob("*.json"):
        if c.stem not in live:
            c.unlink()
            idx_state.pop(c.stem.replace("__", "/", 1), None)
    save_json(INDEX_STATE, idx_state)
    db.execute("INSERT OR REPLACE INTO meta VALUES ('built_at', ?)", (now_iso(),))
    db.commit()
    db.execute("INSERT INTO features_fts(features_fts) VALUES('optimize')")
    db.commit()
    db.close()
    print(f"[index] projects={len(projects)} features={nfeat} (invalid {nbad}) symbols={nsym} "
          f"rescanned={scanned} -> {DB_PATH}")

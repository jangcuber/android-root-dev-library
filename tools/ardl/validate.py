"""Feature-record validation: every code location must exist in the clone and every
listed symbol must literally appear in its file. This is what keeps search results
tied to real code rather than to plausible-sounding paths."""
from __future__ import annotations

import re

from .common import FEATURES_DIR, load_json
from .fetch import clone_dir, head_of

REQUIRED = ["id", "name_ko", "name_en", "category", "description", "mechanism", "approach",
            "code", "root_requirement", "reuse"]
APPROACHES = {"public-api", "accessibility", "device-admin", "notification-listener", "adb", "shizuku",
              "root-shell", "root-sysfs", "xposed", "zygisk", "magisk-module", "kernelsu-module",
              "kernel", "overlay-rro", "framework-patch", "native", "build-system", "other"}
_line_cache: dict = {}


def _read(path):
    if path not in _line_cache:
        try:
            with open(path, encoding="utf-8", errors="replace") as f:
                _line_cache[path] = f.read()
        except OSError:
            _line_cache[path] = None
    return _line_cache[path]


def validate_feature(feat: dict) -> tuple[bool, list[str]]:
    probs = []
    for k in REQUIRED:
        if not feat.get(k):
            probs.append(f"missing {k}")
    if feat.get("approach") and feat["approach"] not in APPROACHES:
        probs.append(f"unknown approach {feat['approach']}")
    project = feat.get("project")
    if not project:
        return False, probs + ["no project"]
    root = clone_dir(project)
    if not root.exists():
        return False, probs + [f"clone missing for {project}"]
    for c in feat.get("code") or []:
        p = c.get("path", "")
        if ".." in p.split("/") or p.startswith("/"):
            probs.append(f"bad path {p}")
            continue
        text = _read(root / p)
        if text is None:
            probs.append(f"path not found {p}")
            continue
        for s in c.get("symbols") or []:
            leaf = re.split(r"[.#:]+", s.replace("()", ""))[-1]
            if leaf and leaf not in text:
                probs.append(f"symbol {s} not in {p}")
        ln = c.get("lines")
        if ln:
            m = re.match(r"^(\d+)(?:-(\d+))?$", str(ln))
            nlines = text.count("\n") + 1
            if not m or int(m.group(1)) > nlines:
                probs.append(f"lines {ln} out of range ({nlines}) in {p}")
    return (not probs), probs


def run() -> int:
    total, bad = 0, 0
    for f in sorted(FEATURES_DIR.glob("*.json")):
        doc = load_json(f, {})
        project = doc.get("project")
        recorded = doc.get("commit")
        current = head_of(clone_dir(project)) if project and clone_dir(project).exists() else None
        if recorded and current and recorded != current:
            print(f"[validate] {f.name}: analysis commit {recorded[:10]} != clone {current[:10]} (re-analysis due)")
        ids = set()
        for feat in doc.get("features", []):
            feat.setdefault("project", project)
            total += 1
            ok, probs = validate_feature(feat)
            if feat.get("id") in ids:
                ok, probs = False, probs + ["duplicate id"]
            ids.add(feat.get("id"))
            if not ok:
                bad += 1
                print(f"[validate] {f.name} {feat.get('id')}: {'; '.join(probs)}")
    print(f"[validate] {total - bad}/{total} feature records valid")
    return 0 if bad == 0 else 1

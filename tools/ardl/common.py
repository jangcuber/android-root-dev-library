"""Shared paths and helpers for the Android Root Dev Library (ARDL) tooling.

Security notes:
- Everything under sources/ is untrusted third-party data. Nothing here executes
  code from it; we only read text files.
- GitHub access goes through the `gh` CLI so no token is handled by this code.
"""
from __future__ import annotations

import json
import os
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data"
PROJECTS_DIR = DATA / "projects"
FEATURES_DIR = DATA / "features"
STATE_DIR = DATA / "state"
SOURCES = ROOT / "sources"
REPORTS = ROOT / "reports"
DB_PATH = DATA / "kb.sqlite"
CANDIDATES = DATA / "candidates.json"

DISK_BUDGET_BYTES = 10 * 10 ** 9  # 10 GB initial budget (see ROADMAP.md)


def now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def load_json(path: Path, default=None):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return default


def save_json(path: Path, obj) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2, sort_keys=False)
        f.write("\n")
    os.replace(tmp, path)


def slug_to_file(slug: str) -> str:
    return slug.replace("/", "__") + ".json"


def gh_api(path: str, *, method: str = "GET", fields: dict | None = None,
           paginate: bool = False, retries: int = 3, accept: str | None = None):
    """Call `gh api` and return parsed JSON (or None on 404)."""
    cmd = ["gh", "api", "-X", method, path]
    if paginate:
        cmd.append("--paginate")
    if accept:
        cmd += ["-H", f"Accept: {accept}"]
    for k, v in (fields or {}).items():
        cmd += ["-f", f"{k}={v}"]
    for attempt in range(retries):
        p = subprocess.run(cmd, capture_output=True, text=True)
        if p.returncode == 0:
            out = p.stdout.strip()
            if not out:
                return None
            if paginate and out.startswith("[") and "]\n[" in out:
                out = "[" + out.replace("]\n[", ",")[1:]
            try:
                return json.loads(out)
            except json.JSONDecodeError:
                # --paginate on arrays may concatenate: "[...][...]"
                return json.loads("[" + out.replace("][", ",")[1:-1] + "]") if out.startswith("[") else None
        err = p.stderr + p.stdout
        if "Not Found" in err or "HTTP 404" in err or "HTTP 451" in err:
            return None
        if "rate limit" in err.lower() or "HTTP 403" in err or "HTTP 429" in err:
            time.sleep(20 * (attempt + 1))
            continue
        time.sleep(2 * (attempt + 1))
    raise RuntimeError(f"gh api failed: {' '.join(cmd)}\n{err[:500]}")


def gh_graphql(query: str) -> dict:
    p = subprocess.run(["gh", "api", "graphql", "-f", f"query={query}"],
                       capture_output=True, text=True)
    if p.returncode != 0 and not p.stdout:
        raise RuntimeError(p.stderr[:500])
    return json.loads(p.stdout)


def dir_size(path: Path) -> int:
    total = 0
    for dp, dn, fn in os.walk(path):
        for f in fn:
            try:
                total += os.lstat(os.path.join(dp, f)).st_size
            except OSError:
                pass
    return total


def norm_slug(url_or_slug: str) -> str | None:
    """Normalize a GitHub URL or owner/repo to lowercase-free canonical 'owner/repo'."""
    s = url_or_slug.strip()
    for pre in ("https://", "http://", "git@"):
        if s.startswith(pre):
            s = s[len(pre):]
    s = s.replace("github.com:", "github.com/")
    if s.startswith("www."):
        s = s[4:]
    if s.startswith("github.com/"):
        s = s[len("github.com/"):]
    elif "/" in s and "." in s.split("/")[0]:
        return None  # other host
    parts = [p for p in s.split("/") if p]
    if len(parts) < 2:
        return None
    owner, repo = parts[0], parts[1]
    repo = repo.split("#")[0].split("?")[0]
    if repo.endswith(".git"):
        repo = repo[:-4]
    bad_owners = {"topics", "orgs", "sponsors", "marketplace", "features", "apps",
                  "settings", "login", "about", "collections", "search", "site", "user-attachments"}
    if owner.lower() in bad_owners or not repo:
        return None
    return f"{owner}/{repo}"

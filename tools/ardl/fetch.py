"""Shallow, budget-aware source acquisition.

* Only clones; never runs build/install scripts from the clone. Submodules are not
  fetched, git-lfs smudge is disabled, local-file protocol is refused.
* Every clone's HEAD commit is recorded in data/state/fetch.json and copied into
  the project record as `analyzed_commit` only by the analysis step (so an
  updated clone never silently changes what an analysis was based on).
* Large upstreams (AOSP, LineageOS) use partial + sparse clones of listed paths.
"""
from __future__ import annotations

import os
import shutil
import subprocess
from concurrent.futures import ThreadPoolExecutor, as_completed

from .common import (DISK_BUDGET_BYTES, PROJECTS_DIR, SOURCES, STATE_DIR, dir_size, load_json,
                     now_iso, save_json, slug_to_file)

FETCH_STATE = STATE_DIR / "fetch.json"
MAX_REPO_KB = 400_000  # repos larger than this (GitHub diskUsage) are sparse-fetched or skipped

GIT_ENV = dict(os.environ, GIT_LFS_SKIP_SMUDGE="1", GIT_TERMINAL_PROMPT="0")
GIT_SAFE = ["-c", "protocol.file.allow=never", "-c", "core.symlinks=false",
            "-c", "submodule.recurse=false", "-c", "advice.detachedHead=false"]

# Sparse upstreams: name -> (url, branch, [paths])
SPARSE = {
    "aosp/frameworks_base": ("https://android.googlesource.com/platform/frameworks/base", "main", [
        "core/java/android/service/quicksettings", "core/java/android/view/KeyEvent.java",
        "core/java/android/view/WindowManager.java", "core/java/android/provider/Settings.java",
        "core/java/android/app/NotificationManager.java", "core/java/android/accessibilityservice",
        "core/java/android/hardware/input", "core/java/android/os/PowerManager.java",
        "core/java/android/app/StatusBarManager.java", "core/java/android/view/Display.java",
        "services/core/java/com/android/server/policy", "services/core/java/com/android/server/input",
        "services/core/java/com/android/server/display/mode",
        "services/core/java/com/android/server/statusbar", "services/core/java/com/android/server/wm/ActivityTaskManagerService.java",
        "services/core/java/com/android/server/am/ActivityManagerService.java",
        "services/core/java/com/android/server/pm/PackageManagerService.java",
        "services/core/java/com/android/server/notification/NotificationManagerService.java",
        "services/core/java/com/android/server/power/PowerManagerService.java",
        "packages/SystemUI/src/com/android/systemui/qs/tiles",
        "packages/SystemUI/src/com/android/systemui/qs/tileimpl",
        "packages/SystemUI/src/com/android/systemui/statusbar/policy",
        "packages/SystemUI/src/com/android/systemui/statusbar/phone",
        "packages/SystemUI/src/com/android/systemui/navigationbar",
        "packages/SystemUI/src/com/android/systemui/volume",
        "packages/SystemUI/src/com/android/systemui/keyguard",
        "packages/SystemUI/src/com/android/systemui/doze",
        "packages/SystemUI/src/com/android/systemui/clipboardoverlay",
        "packages/SystemUI/src/com/android/systemui/flashlight",
        "packages/SystemUI/src/com/android/systemui/screenshot",
        "packages/SystemUI/res/values/config.xml",
        "packages/SettingsProvider/src/com/android/providers/settings",
    ]),
    "LineageOS/android_packages_apps_LineageParts": (
        "https://github.com/LineageOS/android_packages_apps_LineageParts", "lineage-22.2", ["src", "res/xml", "AndroidManifest.xml"]),
    "LineageOS/android_lineage-sdk": (
        "https://github.com/LineageOS/android_lineage-sdk", "lineage-22.2",
        ["sdk/src/java/lineageos/providers", "sdk/src/java/lineageos/hardware", "lineage/lib/main/java",
         "sdk/src/java/org/lineageos/internal"]),
    "LineageOS/android_frameworks_base": (
        "https://github.com/LineageOS/android_frameworks_base", "lineage-22.2",
        ["services/core/java/com/android/server/policy/PhoneWindowManager.java",
         "packages/SystemUI/src/com/android/systemui/qs/tiles",
         "packages/SystemUI/src/com/android/systemui/statusbar/policy"]),
    "crdroidandroid/android_packages_apps_crDroidSettings": (
        "https://github.com/crdroidandroid/android_packages_apps_crDroidSettings", "15.0", ["src", "res/xml"]),
}


def _git(args, cwd=None, timeout=900):
    return subprocess.run(["git", *GIT_SAFE, *args], cwd=cwd, env=GIT_ENV, capture_output=True,
                          text=True, timeout=timeout)


def clone_dir(slug: str):
    return SOURCES / slug.replace("/", "__")


def head_of(path) -> str | None:
    p = _git(["rev-parse", "HEAD"], cwd=path)
    return p.stdout.strip() if p.returncode == 0 else None


def clone_one(slug: str, update: bool = False) -> dict:
    dest = clone_dir(slug)
    if slug in SPARSE:
        return sparse_one(slug, update)
    if dest.exists():
        if not update:
            return {"slug": slug, "status": "present", "commit": head_of(dest), "path": str(dest)}
        old = head_of(dest)
        f = _git(["fetch", "--depth", "1", "--no-tags", "origin"], cwd=dest)
        if f.returncode != 0:
            return {"slug": slug, "status": "fetch-failed", "commit": old, "error": f.stderr[-300:]}
        _git(["reset", "--hard", "FETCH_HEAD"], cwd=dest)
        _git(["clean", "-fdq"], cwd=dest)
        new = head_of(dest)
        return {"slug": slug, "status": "updated" if new != old else "unchanged",
                "commit": new, "previous": old, "path": str(dest)}
    url = f"https://github.com/{slug}.git"
    p = _git(["clone", "--depth", "1", "--no-tags", "--single-branch", url, str(dest)], timeout=1800)
    if p.returncode != 0:
        shutil.rmtree(dest, ignore_errors=True)
        gone = "not found" in p.stderr.lower() or "repository" in p.stderr.lower() and "not" in p.stderr.lower()
        return {"slug": slug, "status": "gone" if gone else "clone-failed", "error": p.stderr[-300:]}
    shutil.rmtree(dest / ".git" / "hooks", ignore_errors=True)
    return {"slug": slug, "status": "cloned", "commit": head_of(dest), "path": str(dest)}


def sparse_one(slug: str, update: bool) -> dict:
    url, branch, paths = SPARSE[slug]
    dest = clone_dir(slug)
    if dest.exists() and not update:
        return {"slug": slug, "status": "present", "commit": head_of(dest), "path": str(dest), "sparse": True}
    if not dest.exists():
        p = _git(["clone", "--depth", "1", "--filter=blob:none", "--no-checkout", "--single-branch",
                  "--branch", branch, url, str(dest)], timeout=3600)
        if p.returncode != 0:
            shutil.rmtree(dest, ignore_errors=True)
            return {"slug": slug, "status": "clone-failed", "error": p.stderr[-300:]}
        shutil.rmtree(dest / ".git" / "hooks", ignore_errors=True)
        _git(["sparse-checkout", "init", "--no-cone"], cwd=dest)
        (dest / ".git" / "info" / "sparse-checkout").write_text(
            "\n".join("/" + p + ("" if "." in p.rsplit("/", 1)[-1] else "/") for p in paths) + "\n")
        c = _git(["checkout", branch], cwd=dest, timeout=3600)
        if c.returncode != 0:
            return {"slug": slug, "status": "checkout-failed", "error": c.stderr[-300:]}
        return {"slug": slug, "status": "cloned", "commit": head_of(dest), "path": str(dest), "sparse": True}
    old = head_of(dest)
    _git(["fetch", "--depth", "1", "--filter=blob:none", "origin", branch], cwd=dest, timeout=3600)
    _git(["reset", "--hard", "FETCH_HEAD"], cwd=dest, timeout=3600)
    new = head_of(dest)
    return {"slug": slug, "status": "updated" if new != old else "unchanged", "commit": new,
            "previous": old, "path": str(dest), "sparse": True}


def targets(tier: str, only: list[str]):
    if only:
        return only
    out = []
    for f in sorted(PROJECTS_DIR.glob("*.json")):
        r = load_json(f, {})
        t = r.get("tier")
        if tier == "all" or t == tier or (tier == "curated" and t in ("curated", "deep")):
            if (r.get("disk_kb") or 0) > MAX_REPO_KB:
                continue
            # renamed repos: keep using the existing clone directory (old name)
            slug = next((a for a in (r.get("aliases") or []) if clone_dir(a).exists()), r["slug"])
            out.append(slug)
    return out


def run(tier: str = "deep", only: list[str] | None = None, update: bool = False, workers: int = 6):
    SOURCES.mkdir(exist_ok=True)
    state = load_json(FETCH_STATE, {}) or {}
    slugs = targets(tier, only or [])
    if tier in ("deep", "all") and not only:
        slugs += list(SPARSE)
    used = dir_size(SOURCES)
    print(f"[fetch] {len(slugs)} targets; sources/ uses {used / 1e9:.2f} GB of {DISK_BUDGET_BYTES / 1e9:.0f} GB")
    results = []
    with ThreadPoolExecutor(workers) as ex:
        futs = {ex.submit(clone_one, s, update): s for s in slugs}
        for fu in as_completed(futs):
            s = futs[fu]
            try:
                r = fu.result()
            except Exception as e:
                r = {"slug": s, "status": "error", "error": str(e)[:300]}
            r["at"] = now_iso()
            prev = state.get(s, {})
            if r.get("status") in ("cloned", "updated", "unchanged", "present"):
                r["size"] = dir_size(clone_dir(s))
            state[s] = {**prev, **r}
            results.append(r)
            print(f"[fetch] {r['status']:>13} {s} {r.get('commit', '')[:10] if r.get('commit') else ''}", flush=True)
            save_json(FETCH_STATE, state)
            if dir_size(SOURCES) > DISK_BUDGET_BYTES:
                print("[fetch] DISK BUDGET EXCEEDED — stopping; report to user (see ROADMAP.md)")
                ex.shutdown(cancel_futures=True)
                break
    print(f"[fetch] sources/ now {dir_size(SOURCES) / 1e9:.2f} GB")
    return results

"""Candidate discovery: collects GitHub repositories from several public sources.

Resumable: every source run is recorded in data/state/discover_state.json, and
candidates are merged (never overwritten) into data/candidates.json.
"""
from __future__ import annotations

import base64
import json
import re
import time
import urllib.request
from pathlib import Path

from .common import (CANDIDATES, STATE_DIR, gh_api, load_json, norm_slug, now_iso,
                     save_json)

SEEDS = [
    "awesome-android-root/awesome-android-root", "topjohnwu/Magisk", "tiann/KernelSU",
    "bmax121/APatch", "LSPosed/LSPosed", "JingMatrix/Vector", "libxposed/api",
    "libxposed/example", "RikkaApps/Shizuku", "Mahmud0808/Iconify", "siavash79/PixelXpert",
    "keymapperorg/KeyMapper", "MuntashirAkon/AppManager", "SoClear/OneUIX", "termux/termux-app",
]

# Topic/keyword searches. (query, max_results)
SEARCHES = [
    ("topic:magisk-module", 200), ("topic:xposed-module", 200), ("topic:lsposed-module", 200),
    ("topic:lsposed", 100), ("topic:xposed", 150), ("topic:kernelsu", 100),
    ("topic:kernelsu-module", 100), ("topic:apatch", 50), ("topic:shizuku", 150),
    ("topic:magisk", 150), ("topic:android-root", 100), ("topic:root android", 100),
    ("topic:libxposed", 50), ("topic:systemui", 60), ("topic:quick-settings", 60),
    ("topic:quick-settings-tile", 40), ("topic:custom-rom", 60), ("topic:lineageos", 60),
    ("topic:zygisk", 60), ("topic:lsposed-modules", 50), ("topic:xposed-modules", 50),
    ("topic:hidden-api android", 30), ("topic:accessibility-service android", 40),
    ("topic:android-automation", 40), ("topic:key-mapper", 20), ("topic:button-remapping", 20),
    ("topic:aod android", 20), ("topic:refresh-rate android", 20),
    ("topic:freeform android", 20), ("topic:floating-window android", 40),
    ("topic:android-launcher", 60), ("topic:android-firewall", 30), ("topic:iptables android", 20),
    ("topic:battery-charging android", 20), ("topic:kernel-manager", 30),
    ("topic:android-backup root", 20), ("topic:oneui", 30), ("topic:hyperos", 40),
    ("topic:miui xposed", 40), ("topic:oxygenos", 20), ("topic:coloros", 20),
    ("topic:adb android shell", 30), ("topic:sui shizuku", 10), ("topic:binder android", 20),
    ("xposed statusbar in:name,description", 40), ("xposed navigation bar in:description", 30),
    ("volume key xposed in:description", 30), ("lsposed systemui in:description", 50),
    ("shizuku in:description language:kotlin", 80), ("magisk module in:description", 100),
    ("zygisk module in:description", 60), ("kernelsu module in:description", 40),
    ("root android app in:description language:kotlin", 60),
    ("lsposed hyperos in:description", 40), ("lsposed oneui in:description", 30),
    ("libsu in:readme", 40), ("hiddenapibypass in:readme", 30),
    ("refresh rate root android in:description", 30), ("charging limit root in:description", 30),
    ("app ops root in:description", 20), ("freezer root android in:description", 30),
    ("lsposed module systemui", 40), ("xposed module android 14", 40),
    ("android framework patch xposed", 30), ("aod always on display android xposed", 20),
    ("recents xposed in:description", 20), ("launcher3 lsposed in:description", 20),
    ("notification xposed in:description", 40), ("lockscreen xposed in:description", 30),
    ("gesture navigation xposed in:description", 20), ("clipboard xposed in:description", 20),
    ("screenshot xposed in:description", 20), ("battery xposed in:description", 20),
    ("audio xposed in:description", 20), ("network firewall root android", 30),
    ("hosts adblock magisk", 30), ("magisk module systemless", 40),
    ("pixel props magisk", 20), ("ksu webui", 20), ("module webui kernelsu", 20),
]

AWESOME = "awesome-android-root/awesome-android-root"
LSPOSED_MODULES_JSON = "https://modules.lsposed.org/modules.json"
FDROID_INDEX = "https://f-droid.org/repo/index-v1.json"
FDROID_KEYWORDS = re.compile(r"\b(root|rooted|magisk|xposed|lsposed|shizuku|su binary|superuser|"
                             r"kernelsu|busybox|iptables|systemless)\b", re.I)

GH_LINK = re.compile(r"https?://(?:www\.)?github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)")


class Discovery:
    def __init__(self):
        self.cands: dict = load_json(CANDIDATES, {}) or {}
        self.state_path = STATE_DIR / "discover_state.json"
        self.state: dict = load_json(self.state_path, {"done": {}}) or {"done": {}}

    def add(self, slug: str | None, via: str, **hint):
        if not slug:
            return
        key = slug.lower()
        c = self.cands.get(key)
        if c is None:
            c = {"slug": slug, "via": [], "hint": {}, "first_seen": now_iso()}
            self.cands[key] = c
        if via not in c["via"]:
            c["via"].append(via)
        for k, v in hint.items():
            if v and k not in c["hint"]:
                c["hint"][k] = v

    def mark(self, key: str, n: int):
        # merge with what is on disk so concurrent/earlier runs are never lost
        disk_state = load_json(self.state_path, {"done": {}}) or {"done": {}}
        disk_state["done"].update(self.state["done"])
        disk_state["done"][key] = {"at": now_iso(), "found": n}
        self.state = disk_state
        save_json(self.state_path, self.state)
        disk = load_json(CANDIDATES, {}) or {}
        for k, c in disk.items():
            mine = self.cands.get(k)
            if mine is None:
                self.cands[k] = c
            else:
                for v in c.get("via", []):
                    if v not in mine["via"]:
                        mine["via"].append(v)
                for hk, hv in c.get("hint", {}).items():
                    mine["hint"].setdefault(hk, hv)
        save_json(CANDIDATES, self.cands)

    def done(self, key: str, force: bool) -> bool:
        return (not force) and key in self.state["done"]

    # ---- sources -------------------------------------------------------
    def seeds(self, force=False):
        from .triage import DEEP
        for s in SEEDS:
            self.add(s, "seed")
        for s in DEEP:
            self.add(s, "deep-pick")
        self.mark("seeds", len(SEEDS))

    def awesome(self, force=False):
        if self.done("awesome", force):
            return
        tree = gh_api(f"repos/{AWESOME}/git/trees/HEAD?recursive=1") or {}
        md = [t["path"] for t in tree.get("tree", []) if t["path"].endswith(".md")][:120]
        n = 0
        for path in md:
            blob = gh_api(f"repos/{AWESOME}/contents/{path}")
            if not blob or "content" not in blob:
                continue
            text = base64.b64decode(blob["content"]).decode("utf-8", "replace")
            for line in text.splitlines():
                for m in GH_LINK.finditer(line):
                    slug = norm_slug(f"github.com/{m.group(1)}/{m.group(2)}")
                    if slug and slug.lower() != AWESOME.lower():
                        desc = re.sub(r"\[[^\]]*\]\([^)]*\)", "", line).strip(" -*|")[:200]
                        self.add(slug, f"awesome:{path}", awesome_line=desc)
                        n += 1
        self.mark("awesome", n)

    def searches(self, force=False):
        for q, limit in SEARCHES:
            key = f"search:{q}"
            if self.done(key, force):
                continue
            n, page = 0, 1
            while n < limit and page <= 3:
                res = gh_api(f"search/repositories?q={urllib.request.quote(q)}"
                             f"&sort=stars&order=desc&per_page=100&page={page}")
                time.sleep(2.2)  # search API: 30 req/min
                items = (res or {}).get("items", [])
                for it in items:
                    self.add(it["full_name"], key, description=it.get("description"))
                    n += 1
                if len(items) < 100:
                    break
                page += 1
            self.mark(key, n)

    def lsposed_repo(self, force=False):
        if self.done("lsposed_repo", force):
            return
        req = urllib.request.Request(LSPOSED_MODULES_JSON, headers={"User-Agent": "Mozilla/5.0 (ardl-kb)"})
        with urllib.request.urlopen(req, timeout=60) as r:
            data = json.loads(r.read(50 * 1024 * 1024))
        n = 0
        for m in data:
            src = m.get("sourceUrl") or m.get("homepageUrl") or ""
            slug = norm_slug(src) if "github.com" in src else None
            self.add(slug, "lsposed-modules-repo", description=m.get("description") or m.get("summary"),
                     xposed_package=m.get("name"), xposed_scope=m.get("scope"))
            # the mirror repo in Xposed-Modules-Repo is kept as a separate reference
            n += 1 if slug else 0
        self.mark("lsposed_repo", n)

    def xposed_org(self, force=False):
        """Xposed-Modules-Repo org (backing store of modules.lsposed.org): each repo is a
        module mirror; its SOURCE_URL file points at the real source repository."""
        if self.done("xposed_org", force):
            return
        from .common import gh_graphql
        cursor, n, pages = None, 0, 0
        while pages < 40:
            after = f', after: "{cursor}"' if cursor else ""
            q = ('query { organization(login: "Xposed-Modules-Repo") { repositories(first: 100%s) {'
                 ' pageInfo { hasNextPage endCursor } nodes { name description '
                 ' src: object(expression: "HEAD:SOURCE_URL") { ... on Blob { text } } } } } }' % after)
            res = gh_graphql(q)
            repos = res["data"]["organization"]["repositories"]
            for node in repos["nodes"]:
                src = ((node.get("src") or {}).get("text") or "").strip()
                slug = norm_slug(src) if "github.com" in src else None
                self.add(slug, "xposed-modules-repo", description=node.get("description"),
                         xposed_package=node["name"])
                n += 1 if slug else 0
            pages += 1
            if not repos["pageInfo"]["hasNextPage"]:
                break
            cursor = repos["pageInfo"]["endCursor"]
        self.mark("xposed_org", n)

    def fdroid(self, force=False):
        if self.done("fdroid", force):
            return
        dest = STATE_DIR / "fdroid-index-v1.json"
        if not dest.exists():
            urllib.request.urlretrieve(FDROID_INDEX, dest)
        data = load_json(dest, {})
        n = 0
        for app in data.get("apps", []):
            loc = (app.get("localized") or {}).get("en-US", {})
            text = " ".join(str(x) for x in [app.get("summary"), app.get("description"),
                                              loc.get("summary"), loc.get("description"),
                                              " ".join(app.get("antiFeatures", []) or [])] if x)
            if not FDROID_KEYWORDS.search(text):
                continue
            src = app.get("sourceCode") or ""
            slug = norm_slug(src) if "github.com" in src else None
            if slug:
                self.add(slug, "fdroid", fdroid_id=app.get("packageName"),
                         description=(loc.get("summary") or app.get("summary")))
                n += 1
            else:
                # non-GitHub source (GitLab/Codeberg): keep as a reference-only record
                key = f"ext:{src}" if src else None
                if key:
                    self.cands.setdefault(key.lower(), {"slug": key, "via": ["fdroid"], "external": True,
                                                        "hint": {"fdroid_id": app.get("packageName"),
                                                                 "description": loc.get("summary") or app.get("summary")},
                                                        "first_seen": now_iso()})
        self.mark("fdroid", n)

    def related(self, slugs: list[str], force=False):
        """Follow README links of already-curated projects (dependency/related tracking)."""
        for slug in slugs:
            key = f"related:{slug}"
            if self.done(key, force):
                continue
            blob = gh_api(f"repos/{slug}/readme")
            n = 0
            if blob and "content" in blob:
                text = base64.b64decode(blob["content"]).decode("utf-8", "replace")
                for m in GH_LINK.finditer(text):
                    s2 = norm_slug(f"github.com/{m.group(1)}/{m.group(2)}")
                    if s2 and s2.lower() != slug.lower():
                        self.add(s2, f"readme-of:{slug}")
                        n += 1
            self.mark(key, n)


def run(sources: list[str], force=False, related_from: list[str] | None = None):
    d = Discovery()
    for s in sources:
        print(f"[discover] {s} ...", flush=True)
        try:
            if s == "related":
                d.related(related_from or [], force)
            else:
                getattr(d, s)(force)
        except Exception as e:  # keep going; record the failure
            print(f"[discover] {s} failed: {e}")
            d.state.setdefault("errors", {})[s] = f"{now_iso()} {e}"[:300]
            save_json(d.state_path, d.state)
        print(f"[discover] total candidates: {len(d.cands)}", flush=True)
    return d.cands

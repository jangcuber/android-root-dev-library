"""Scoring, de-duplication and tiering of candidates.

Tiers:
  candidate  valid, relevant repo; metadata only (in DB, searchable)
  curated    high value; gets a data/projects/<slug>.json record, shallow clone, symbol index
  deep       core project; feature-level analysis in data/features/
  reference  archived / license-unclear / closed-source / external host: kept for reference only
Auto fields are refreshed on every run; fields listed in MANUAL_FIELDS are never
overwritten once a human/agent has filled them in.
"""
from __future__ import annotations

import math
import re
from datetime import datetime, timezone

from .common import CANDIDATES, PROJECTS_DIR, SOURCES, STATE_DIR, load_json, now_iso, save_json, slug_to_file
from .taxonomy import categorize, license_class

META = STATE_DIR / "meta.json"
TRIAGE = STATE_DIR / "triage.json"

# Hand-picked core projects for deep (feature-level) analysis. Grouped by domain.
DEEP = [
    # root solutions + libs
    "topjohnwu/Magisk", "tiann/KernelSU", "bmax121/APatch", "KernelSU-Next/KernelSU-Next",
    "topjohnwu/libsu", "topjohnwu/zygisk-module-sample", "Zackptg5/MMT-Extended",
    # xposed
    "LSPosed/LSPosed", "JingMatrix/Vector", "libxposed/api", "libxposed/example", "libxposed/service",
    "LSPosed/LSPlant", "LSPosed/AndroidHiddenApiBypass", "HighCapable/YukiHookAPI",
    "KyuubiRan/EzXHelper", "LuckyPray/DexKit", "rovo89/XposedBridge",
    # shizuku / binder
    "RikkaApps/Shizuku", "RikkaApps/Shizuku-API", "RikkaApps/Sui", "RikkaApps/HiddenApiRefinePlugin",
    # systemui / vendor mods
    "Mahmud0808/Iconify", "siavash79/PixelXpert", "SoClear/OneUIX", "ReChronoRain/HyperCeiler",
    "GravityBox/GravityBox", "Firefds/FirefdsKit", "Mahmud0808/ColorBlendr",
    # input / gestures
    "keymapperorg/KeyMapper", "KieronQuinn/TapTap",
    # apps / mgmt
    "MuntashirAkon/AppManager", "aistra0528/Hail", "NeoApplications/Neo-Backup", "samolego/Canta",
    "Aefyr/SAI", "zacharee/InstallWithOptions",
    # tiles / systemui via shizuku
    "casperverswijvelt/Better-Internet-Tiles", "zacharee/SystemUITuner2", "KieronQuinn/DarQ",
    "zacharee/LockscreenWidgets",
    # windows / launcher
    "farmerbb/Taskbar", "LawnchairLauncher/lawnchair", "skittles9823/QuickSwitch",
    # audio, battery, perf
    "ThePBone/RootlessJamesDSP", "VR-25/acc", "sriharshaarangi/BatteryChargeLimit",
    "SmartPack/SmartPack-Kernel-Manager", "yc9559/uperf",
    # network / files / terminal
    "ukanth/afwall", "AdAway/AdAway", "emanuele-f/PCAPdroid", "zhanghai/MaterialFiles", "termux/termux-app",
    # automation / privacy / per-app
    "xjunz/AutoTask", "M66B/XPrivacyLua", "rovo89/XposedAppSettings", "LSPosed/DisableFlagSecure",
    # module managers / webui
    "DerGoogler/MMRL",
]

MANUAL_FIELDS = {
    "features_summary", "android_versions", "devices_roms", "root_requirement", "permissions",
    "dependencies", "buildability", "code_quality", "security_risk", "reuse_value", "alternatives",
    "notes", "analyzed_commit", "analysis_status", "key_paths",
}

ANDROID_SIGNAL = re.compile(
    r"\b(android|magisk|xposed|lsposed|shizuku|kernelsu|apatch|zygisk|systemui|miui|hyperos|oneui|"
    r"oxygenos|coloros|lineage|aosp|apk|adb|root|riru|termux|launcher|rom)\b", re.I)


def _years_since(ts: str | None) -> float:
    if not ts:
        return 99
    t = datetime.strptime(ts, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    return (datetime.now(timezone.utc) - t).days / 365.25


def maintenance(m: dict) -> str:
    if m.get("archived"):
        return "archived"
    y = _years_since(m.get("pushed_at"))
    return "active" if y < 0.5 else "maintained" if y < 1.5 else "stale" if y < 3 else "abandoned"


STRONG = re.compile(r"\b(magisk|xposed|lsposed|shizuku|kernelsu|ksu|apatch|zygisk|root(ed)?|systemui|sysfs|"
                    r"iptables|adb|hook|custom rom|lineage(os)?|aosp|status ?bar|quick ?settings|navigation bar|"
                    r"launcher|accessibility|overlay|kernel|governor|binder|aidl|hidden ?api|one ?ui|hyperos|miui|"
                    r"oxygenos|coloros|systemless|freeform|recents|tile)\b", re.I)
APP_SPECIFIC = re.compile(r"\b(qq|wechat|tim|tiktok|douyin|whatsapp|twitter|instagram|youtube|revanced|morphe|"
                          r"telegram|bilibili|nga|weibo|alipay|taobao|spotify|netflix|snapchat|discord|reddit|"
                          r"cloudmusic|kuwo|kugou|xhs|zhihu|coolapk|piko|duolingo|chrome|edge browser)\b|"
                          r"微信|抖音|哔哩|淘宝|支付宝|网易云", re.I)
EVASION = re.compile(r"(play ?integrity|integrity|hide (root|app)|root ?hid|tricky ?store|susfs|keybox|safetynet|"
                     r"zygisk-detach|anti-?detect|detection|hma|hide my applist|bypass (root|detection)|spoof)", re.I)


def relevance(text: str) -> float:
    r = 3.0 if STRONG.search(text) else -3.0
    if APP_SPECIFIC.search(text):
        r -= 4.0
    if EVASION.search(text):
        r -= 6.0
    return r


def score(c: dict, m: dict, text: str = "") -> float:
    s = relevance(text) if text else 0.0
    s += min(math.log10((m.get("stars") or 0) + 1) * 2.0, 9)
    s += {"active": 2.5, "maintained": 1.5, "stale": 0.3, "abandoned": -0.5, "archived": -1}[maintenance(m)]
    lc = license_class(m.get("license"))
    s += {"permissive": 1.5, "weak-copyleft": 1.0, "copyleft": 0.8}.get(lc, -0.8)
    if (m.get("language") or "") in ("Kotlin", "Java", "C++", "C", "Rust"):
        s += 1.0
    elif (m.get("language") or "") in ("Shell",):
        s += 0.5
    via = c.get("via", [])
    if any(v.startswith("awesome") for v in via):
        s += 1.5
    if "xposed-modules-repo" in via:
        s += 1.0
    if "fdroid" in via:
        s += 0.8
    if "seed" in via:
        s += 5
    s += 0.2 * min(len(via), 6)
    if m.get("is_fork"):
        s -= 3
    return round(s, 2)


def run():
    cands = load_json(CANDIDATES, {}) or {}
    meta = load_json(META, {}) or {}
    deep_lc = {d.lower() for d in DEEP}
    rows = []
    seen_canonical: dict[str, str] = {}
    for key, c in cands.items():
        if c.get("external"):
            rows.append({"slug": c["slug"], "tier": "reference", "reason": "non-GitHub source", "score": 0,
                         "via": c["via"], "hint": c.get("hint", {})})
            continue
        m = meta.get(key)
        if not m:
            continue
        if m.get("missing"):
            rows.append({"slug": c["slug"], "tier": "gone", "reason": "deleted/private/renamed", "score": 0,
                         "via": c["via"]})
            continue
        canon = m["canonical"]
        if canon.lower() in seen_canonical:  # rename duplicates: merge into the first row
            first = seen_canonical[canon.lower()]
            first["aliases"] = sorted(set(first.get("aliases", []) + [c["slug"]]))
            first["via"] = sorted(set(first["via"]) | set(c["via"]))
            continue
        text = " ".join(filter(None, [canon, m.get("description"), " ".join(m.get("topics") or []),
                                      c.get("hint", {}).get("description") or "",
                                      c.get("hint", {}).get("awesome_line") or ""]))
        relevant = bool(ANDROID_SIGNAL.search(text)) or any(
            v.startswith(("awesome", "xposed", "fdroid", "seed", "deep-pick")) for v in c["via"])
        if not relevant:
            continue
        sc = score(c, m, text)
        row = {
            "relevance": relevance(text),
            "slug": canon, "url": m["url"], "description": m.get("description") or c["hint"].get("description"),
            "language": m.get("language"), "license": m.get("license"),
            "license_class": license_class(m.get("license")), "stars": m.get("stars"), "forks": m.get("forks"),
            "archived": m.get("archived"), "is_fork": m.get("is_fork"), "parent": m.get("parent"),
            "pushed_at": m.get("pushed_at"), "latest_release": m.get("latest_release"),
            "latest_release_at": m.get("latest_release_at"), "topics": m.get("topics"),
            "maintenance": maintenance(m), "categories": categorize(text), "score": sc,
            "via": c["via"], "head": m.get("head"), "default_branch": m.get("default_branch"),
            "disk_kb": m.get("disk_kb"), "xposed_package": c["hint"].get("xposed_package"),
            "fdroid_id": c["hint"].get("fdroid_id"),
            "aliases": [c["slug"]] if c["slug"] != canon else [],
        }
        rows.append(row)
        seen_canonical[canon.lower()] = row
    # duplicates: forks whose parent is also a candidate
    present = {r["slug"].lower() for r in rows}
    for r in rows:
        if r.get("is_fork") and r.get("parent") and r["parent"].lower() in present:
            r["duplicate_of"] = r["parent"]
    ranked = sorted([r for r in rows if r.get("tier") not in ("reference", "gone")],
                    key=lambda r: -r["score"])
    curated_n = 0
    for r in ranked:
        if r["slug"].lower() in deep_lc or any(a.lower() in deep_lc for a in r.get("aliases", [])):
            r["tier"] = "deep"
        elif r.get("duplicate_of"):
            r["tier"] = "candidate"
        elif r["license_class"] in ("unknown", "restricted", "other") and r["score"] < 9:
            r["tier"] = "reference" if r["maintenance"] in ("abandoned", "archived") else "candidate"
        elif r.get("relevance", 0) > 0 and (SOURCES / r["slug"].replace("/", "__")).exists():
            r["tier"] = "curated"  # sticky: already cloned and relevant
        elif curated_n < 160 and r["score"] >= 8.5:
            r["tier"] = "curated"
            curated_n += 1
        else:
            r["tier"] = "candidate"
    save_json(TRIAGE, {"generated_at": now_iso(), "rows": rows})
    # project records for curated + deep
    n_written = 0
    for r in rows:
        if r.get("tier") not in ("curated", "deep"):
            continue
        path = PROJECTS_DIR / slug_to_file(r["slug"])
        rec = load_json(path, {}) or {}
        auto = {k: r.get(k) for k in ("slug", "url", "description", "language", "license", "license_class",
                                       "stars", "forks", "archived", "is_fork", "parent", "pushed_at",
                                       "latest_release", "latest_release_at", "topics", "maintenance",
                                       "categories", "score", "tier", "via", "xposed_package", "fdroid_id",
                                       "default_branch")}
        auto["remote_head"] = r.get("head")
        auto["aliases"] = r.get("aliases")
        for k, v in auto.items():
            if k == "categories" and rec.get("categories_manual"):
                continue
            rec[k] = v
        for k in MANUAL_FIELDS:
            rec.setdefault(k, None)
        rec.setdefault("analysis_status", "none")
        rec["refreshed_at"] = now_iso()
        save_json(path, rec)
        n_written += 1
    # demote stale project records (e.g. curated in an earlier run) that have no analysis
    current = {r["slug"].lower() for r in rows if r.get("tier") in ("curated", "deep")}
    tier_of = {r["slug"].lower(): r.get("tier") for r in rows}
    demoted = []
    for f in PROJECTS_DIR.glob("*.json"):
        rec = load_json(f, {}) or {}
        sl = (rec.get("slug") or "").lower()
        if sl and sl not in current and rec.get("analysis_status") in (None, "none"):
            demoted.append(rec["slug"])
            f.unlink()
    if demoted:
        save_json(STATE_DIR / "demoted.json", {"at": now_iso(), "slugs": demoted,
                                               "tiers": {d: tier_of.get(d.lower()) for d in demoted}})
        print(f"[triage] demoted {len(demoted)} stale project records (see data/state/demoted.json)")
    missing_deep = deep_lc - {x for r in rows if r.get("tier") == "deep"
                              for x in [r["slug"].lower()] + [a.lower() for a in r.get("aliases", [])]}
    tiers = {}
    for r in rows:
        tiers[r.get("tier")] = tiers.get(r.get("tier"), 0) + 1
    print(f"[triage] rows={len(rows)} tiers={tiers} project records={n_written}")
    if missing_deep:
        print(f"[triage] DEEP entries not resolved (need discovery/meta): {sorted(missing_deep)}")
    return rows


def dedupe_report():
    t = load_json(TRIAGE, {}) or {}
    rows = t.get("rows", [])
    dups = [r for r in rows if r.get("duplicate_of")]
    forks = [r for r in rows if r.get("is_fork") and not r.get("duplicate_of")]
    print(f"forks of tracked projects: {len(dups)}")
    for r in dups[:50]:
        print(f"  {r['slug']} -> {r['duplicate_of']}")
    print(f"forks with untracked parent: {len(forks)}")
    for r in forks[:50]:
        print(f"  {r['slug']} (parent {r.get('parent')})")

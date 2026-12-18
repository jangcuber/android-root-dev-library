# Feature record schema (`data/features/<owner>__<repo>.json`)

One file per analysed project. The file records the exact commit the analysis was
made against; `ardl validate` checks every path/symbol against the clone in
`sources/<owner>__<repo>/`, and flags the file for re-analysis when the clone moves
to a newer commit.

```json
{
  "project": "keymapperorg/KeyMapper",
  "commit": "<40-hex HEAD of sources/keymapperorg__KeyMapper at analysis time>",
  "analyzed_at": "2026-12-18T00:00:00Z",
  "analyst": "agent:input-domain",
  "project_summary": {
    "features_summary": "한 줄 요약 / one-line summary",
    "android_versions": {"min_api": 23, "target_api": 35, "notes": "..."},
    "devices_roms": "any / Samsung-specific / ...",
    "root_requirement": "none|adb|shizuku|root|xposed|rom",
    "permissions": ["android.permission.BIND_ACCESSIBILITY_SERVICE"],
    "dependencies": ["libsu", "Shizuku-API"],
    "buildability": "gradle, needs JDK17; not built here (unverified)",
    "code_quality": 4,
    "security_risk": "short note",
    "reuse_value": 5,
    "alternatives": ["owner/repo"],
    "key_paths": {"accessibility service": "app/src/main/java/.../MyAccessibilityService.kt"}
  },
  "features": [
    {
      "id": "keymapper:volume-key-longpress",
      "name_ko": "볼륨 버튼 길게 누르기 감지",
      "name_en": "Volume key long-press detection",
      "synonyms": ["볼륨키 롱프레스", "volume button hold", "long press volume"],
      "keywords": ["KeyEvent", "onKeyEvent", "KEYCODE_VOLUME_UP", "long press"],
      "category": "input-keys",
      "vendors": ["all"],
      "description": "무엇을 하는지 (Korean or English, 1–4 sentences)",
      "mechanism": "How it actually works, naming the hook point / API / sysfs node",
      "approach": "accessibility",
      "alt_approaches": [
        {"approach": "xposed", "how": "hook PhoneWindowManager.interceptKeyBeforeQueueing", "tradeoff": "works screen-off, needs LSPosed"}
      ],
      "code": [
        {"path": "app/src/main/java/.../KeyEventDetector.kt", "lines": "40-120",
         "symbols": ["KeyEventDetector.onKeyEvent"], "role": "event detection"}
      ],
      "call_flow": "MyAccessibilityService.onKeyEvent -> KeyMapController.onKeyEvent -> PerformActionsUseCase.perform",
      "android_apis": ["AccessibilityService.onKeyEvent", "AccessibilityServiceInfo.FLAG_REQUEST_FILTER_KEY_EVENTS"],
      "permissions": ["BIND_ACCESSIBILITY_SERVICE"],
      "root_requirement": "none",
      "android_min": 23,
      "android_max": null,
      "android_notes": "Screen-off key events are not delivered to accessibility services.",
      "vendor_notes": "Samsung reserves long-press side key for Bixby/power menu.",
      "reuse": "adapt",
      "reuse_notes": "GPL-3.0 — read for design, re-implement for non-GPL apps",
      "license_note": "GPL-3.0-only",
      "example": "Minimal sketch in the analyst's own words (no large verbatim copy)",
      "test_method": "adb shell input keyevent --longpress 24; check logcat tag",
      "failure_modes": "Other a11y services consuming keys; OEM key interception",
      "recovery": "Disable service: adb shell settings put secure enabled_accessibility_services ''",
      "related": ["keymapper:action-execution"],
      "confidence": "high"
    }
  ]
}
```

## Field rules

| field | rule |
|---|---|
| `id` | `<project-short>:<kebab-feature>`; unique across the KB |
| `category` | one id from `tools/ardl/taxonomy.py` `CATEGORIES` |
| `approach` | one of: public-api, accessibility, device-admin, notification-listener, adb, shizuku, root-shell, root-sysfs, xposed, zygisk, magisk-module, kernelsu-module, kernel, overlay-rro, framework-patch, native, build-system, other |
| `root_requirement` | none, adb, shizuku, root, xposed, rom |
| `android_min/max` | **API levels** (e.g. 34), `null` = unknown / no bound |
| `code[].path` | path relative to the repo root; must exist in the clone |
| `code[].symbols` | `Class.method` or `function`; the last component must literally occur in the file |
| `code[].lines` | `"start-end"` from the clone at `commit` |
| `reuse` | `copy` (permissive licence, drop-in), `adapt` (copyleft or needs rework), `reference-only` (unclear licence / closed / too coupled) |
| `confidence` | high (read the code path end to end), medium (read the key file), low (inferred) |
| `example` | short sketch written by the analyst; never paste more than ~15 lines of copyleft code |

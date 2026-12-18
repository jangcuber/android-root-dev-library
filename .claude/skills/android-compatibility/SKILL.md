---
name: android-compatibility
description: Check whether an Android feature/implementation works on a given Android version, OEM ROM (One UI, HyperOS, OxygenOS, Pixel/AOSP, LineageOS) and root setup (none, Shizuku, Magisk, KernelSU, APatch, LSPosed), using ARDL records and source evidence. Use when the user mentions their device/ROM/Android version or asks "will this work on …".
---

# /android-compatibility

1. Identify target: Android version → API (14=34, 15=35, 16=36, 17=37), vendor/ROM + version,
   root manager, Xposed framework (Vector/LSPosed fork, API 100/101/102), Shizuku availability.
   If the user can run it: `adb shell getprop ro.build.version.sdk ro.product.brand ro.build.version.oneui ro.mi.os.version.name ro.build.version.oplusrom ro.lineage.version` (they run it; you never execute on their device without approval).
2. `python3 -I tools/ardl.py search "<feature>" --android <api> --vendor <v> --root <max-privilege>`
   then `show <id>` for `android_min/max`, `android_notes`, `vendor_notes`, `failure_modes`.
3. Confirm with code evidence: `--type code --project <repo>` for `SDK_INT`, vendor class names
   (e.g. `com.android.systemui.statusbar...` vs `com.miui.*` / `com.samsung.*`), version branches.
4. Cross-check COMPATIBILITY.md (known platform behaviour changes) and `components/ardl-logic/.../ApiLevels.kt`.
5. Answer per target: works / works with changes (say which) / not possible + alternative, each
   with evidence (file:line) and confidence. Separate "verified in code" from "inferred".

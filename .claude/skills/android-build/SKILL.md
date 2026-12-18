---
name: android-build
description: Build a new Android app, Magisk/KernelSU/APatch module or Xposed module for a rooted phone by reusing ARDL templates, components and existing open-source implementations found in the KB. Use when the user asks to make/develop/implement an Android tool, tweak or module.
---

# /android-build

1. **Search first** — run the `/android-search` procedure for the requested feature. Pick the
   least-privileged approach that satisfies the request; state why higher privilege is needed if chosen.
2. **Pick a template** (`python3 -I tools/new_project.py --list`):
   app-plain, app-compose, app-root, app-shizuku, app-automation, app-customizer,
   xposed-legacy, xposed-modern, magisk-module, kernelsu-module, apatch-module.
   Generate: `python3 -I tools/new_project.py <template> <out_dir> --package com.x.y --name "Name"`
   (ask the user where the project should live; never inside `sources/`).
3. **Reuse components** (`components/`, Apache-2.0, already in generated Android projects):
   `ardl-logic` (KeyPressDetector, SwipeClassifier, Sh quoting, SettingsPlan/restore, ProfileResolver,
   EnvironmentParser, CrashLoopGuard, RingLog, ApiLevels) and `ardl-android` (RootShell/libsu,
   ShizukuShell/UserService, PrivilegeSelector, SettingsManager with journal+restoreAll,
   SystemEvents flows, KeyGestureAccessibilityService, ActionExecutor, OverlayController,
   ToggleTileService, SafeMode, ForegroundAppDetector, Logs, Compat).
4. **Port logic from the KB hit** respecting `reuse`: `copy` only for permissive licences (keep
   the notice, add to the project's THIRD_PARTY_NOTICES); `adapt` = re-implement from the
   mechanism, do not paste copyleft code into non-copyleft projects; `reference-only` = read only.
5. **Safety by default**: every system change reversible (SettingsManager journal / uninstall.sh),
   bootloop guard kept in modules, hooks wrapped in try/catch with version checks, no root
   prompt at app launch, validate package names/sysfs paths before shell interpolation (`Sh`).
6. **Verify**: `JAVA_HOME=/opt/homebrew/opt/openjdk@17 ./gradlew assembleDebug test` for apps;
   `python3 -I tools/build_module.py <dir> <zip>` for modules. Report status precisely as one of:
   built+unit-tested / emulator-verified / device-verified / unverified.
7. **Emulator check** (only with the user's approval): AVD `ardl_api36` (API 36, Magisk 31.1) exists on this
   machine. `tools/emu/smoke_apps.sh emulator-5554` smoke-tests template APKs; grant root in Magisk ▸ Superuser ▸ "+";
   test key handling with real evdev events (`su -c sendevent`), not `input keyevent` (see COMPATIBILITY.md).
8. **Never** install on a phone, flash, reboot, change device settings or push files without the
   user's explicit approval in chat. Give them the adb/manager steps and recovery steps instead.

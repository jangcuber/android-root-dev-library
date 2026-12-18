---
name: android-review
description: Review an Android app, Magisk/KernelSU/APatch module or Xposed module built for rooted devices — stability, bootloop/soft-brick risk, privilege use, shell-injection, version/vendor compatibility, licence compliance, and recoverability. Use when the user asks to review/check/audit such a project.
---

# /android-review

Check, citing file:line for every finding:
1. **Privilege**: least privilege used? root requested only on user action? Shizuku/root
   availability handled (binder death, permission denied, no su)?
2. **Shell safety**: every interpolated value quoted (`Sh.q`) or validated (package names,
   sysfs paths); no `sh -c` with user text; commands not run on the main thread.
3. **Reversibility**: settings changes journaled/restorable; module `uninstall.sh` undoes outside
   changes; Xposed hooks guarded by settings and try/catch; safe-mode/crash-loop guard present.
4. **Boot safety (modules)**: post-fs-data fast and non-blocking; no waiting for boot there;
   bootloop guard; `sh -n` passes; module.prop strict format; LF endings
   (`python3 -I tools/build_module.py <dir> /tmp/x.zip`).
5. **Compatibility**: SDK_INT branches for APIs that changed (see COMPATIBILITY.md / ApiLevels),
   vendor class/method existence for hooks (`/android-compatibility`), FGS types (34+), receiver
   export flags (33+), restricted settings for a11y (33+), overlay touch rules (31+).
6. **Hooks**: correct process/scope (system_server = "android"/"system"), hookAllMethods vs exact
   signature, no heavy work in hot paths (interceptKeyBeforeQueueing), no blocking binder calls.
7. **Licence**: code copied from KB sources matches `reuse` + licence; notices present.
8. **Tests**: unit tests for pure logic; build passes (`./gradlew assembleDebug test`).
Report findings by severity (bootloop/data-loss > security > functional > style) and state what
was built/tested vs. not verified.

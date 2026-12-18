# COMPATIBILITY — platform, vendor and root-stack facts

Per-feature compatibility lives in each feature record (`android_min/max`, `android_notes`,
`vendor_notes`; query with `ardl search … --android N --vendor V --root R`). This file collects
cross-cutting facts, each with its evidence. "src:" = verified in cloned source; "doc:" = project docs.

## Android platform changes that break root/system tools
| API | change | impact |
|---|---|---|
| 26 | implicit broadcasts blocked for manifest receivers | use runtime receivers (`SystemEvents`) |
| 28 | hidden-API restrictions | HiddenApiBypass / Refine plugin / Shizuku binder (KB `hiddenapibypass:*`, `refine:*`) |
| 29 | `policy_control` immersive removed | SystemUITuner2 records (src) |
| 30 | package visibility; overscan removed (Taskbar navbar hiding stopped working) | `<queries>`/QUERY_ALL_PACKAGES; Taskbar `hide-navbar-overscan` (src) |
| 31 | untrusted-touch blocking for overlays; PendingIntent mutability | `OverlayController` notes; `Compat.piFlags` |
| 33 | receiver export flags; POST_NOTIFICATIONS; **restricted settings** for sideloaded a11y/notification-listener apps | `Compat.registerReceiver`; user must "Allow restricted settings" |
| 34 | FGS type mandatory; low-targetSdk install block (`--bypass-low-target-sdk-block`); TileService PendingIntent | `Compat.startForeground`; installer features in AppManager/InstallWithOptions |
| 35 | edge-to-edge enforced | templates call `enableEdgeToEdge()` |
| 36/37 | key chords increasingly in `KeyGestureController` instead of PhoneWindowManager; `sysui_nav_bar` no longer read on main | aosp records (src, AOSP main sparse) |

## Root stacks
- **Magisk**: magic mount; bootloop protection → Safe Mode after 2 failed boots (doc: docs/faq.md); `action.sh` button; zygisk built in.
- **KernelSU**: `system/` mounting only via a **metamodule** (meta-overlayfs) (doc: website/docs/guide/module.md);
  extra stages `post-mount.sh`, `boot-completed.sh`; WebUI `ksu.exec(cmd, opts, cb)` (src: WebViewInterface.kt);
  safe mode = press volume-down 3+ times after first boot screen (doc: rescue-from-bootloop.md); `ksud module disable <id>` (src: cli.rs).
- **APatch**: Magisk-compatible APM layout, `APATCH=true`, `apd module disable <id>` (src: apd/src/cli.rs); KPM = kernel patch modules.
- **Xposed**: LSPosed v2.x is closed-source (prebuilt only; this repo = docs branch); open continuation = **JingMatrix/Vector**.
  Vector refuses modules built for libxposed API 100; API-102 modules cannot call legacy `de.robv` API (src, Vector).
  libxposed 102 AARs require **compileSdk 37**.
- **Shizuku**: `newProcess` deprecated → use UserService (AIDL); Sui = Zygisk-based Shizuku for rooted devices.

## Vendor notes (from analysed projects)
- **Pixel/AOSP**: PixelXpert canary supports Android 16 QPR1+ only (minSdk 36); older Android needs older tags (not cloned). Detects versions by class existence, not SDK_INT (src).
- **Samsung One UI**: OneUIX branches on `ro.build.version.oneui` (One UI 9 uses different hook points); FirefdsKit targets One UI 6 / Android 14 only (src).
- **Xiaomi HyperOS**: HyperCeiler scopes many Xiaomi packages (systemui, home, securitycenter, powerkeeper, camera); version branches per HyperOS (src).
- **LineageOS 22.2 / crDroid 15**: ROM features via LineageSettings keys; crDroid frameworks code not cloned (records medium confidence).
- **GravityBox branch `r`**: refuses to load unless SDK_INT == 30 (Android 11 only); abandoned since 2021 (src).
- **XposedAppSettings**: API 15–19 only — use records' modern alternatives (`cmd locale set-app-locales`, appops) (src).
- **TapTap CHRE "columbus"**: Pixel-only path; TFLite path generic.

## Security observations (do not copy these patterns)
- Iconify's installer `customize.sh` grants root to itself and SystemUI by editing `magisk.db` and registers LSPosed scope via sqlite without asking.
- HyperCeiler `GlobalActionBootstrap` registers an exported receiver in system_server without permission check.
- SystemUITuner2 `SettingsReceiver` exported without permission guard.
- crDroid keybox import stores private keys in plain text in a Secure setting.
- XposedAppSettings permission-update receiver protected by a "dangerous" custom permission any app can request.
- Better-Internet-Tiles sends analytics to the developer's server.
- Neo-Backup `CommandReceiver` exported without permission (any app can trigger/cancel backups); backup encryption uses only 2020 PBKDF2 iterations.
- Hail API activity is intentionally open to any app.
- APatch `apd` passes the SuperKey on a command line and to every module's Lua stage (Lua with full io/os).

## Found during emulator verification (API 36, Magisk 31.1, 2026-12-18)
- `adb shell input keyevent …` (injected events) is **not delivered to AccessibilityService.onKeyEvent**; real evdev events are (root `sendevent` on the `qwerty2` device, or a hardware key). Headless emulators (`-no-window`) have no keyboard device with volume keys.
- Magisk 31.1: no su prompt; grant in Magisk ▸ Superuser ▸ "+" (Grant Superuser list). Until then `su` fails with `Permission denied` and logcat shows `Magisk: su: request rejected (<uid>)`.
- Module boot scripts run with umask 0 → directories created by `mkdir -p` are 0777; set `umask 077` in module scripts.
- libsu silently falls back to a non-root shell when su is missing/denied; check `Shell.getShell().isRoot` before running root commands.
- UsageStats foreground detection reports the topmost resumed activity's package (e.g. `com.google.android.permissioncontroller` over YouTube's first-launch dialog), not the task root.
- `WRITE_SETTINGS` must be declared in the manifest for the "Modify system settings" grant / `appops set … WRITE_SETTINGS allow` to have any effect.

- Vector 2.2 has a scriptable CLI: `su -c /data/adb/modules/zygisk_vector/cli {status|modules ls|modules enable <pkg>|scope set <pkg> system/0|log cat [-v]}`; the system_server scope is named `system`.
- Vector <= 2.2 (any Android version — daemon logic): a hook in **system_server** gets a boot snapshot of remote preferences; live edits from the module app never arrive (cold-boot `getModulesForSystemServer()` subscribes on a service object the cache later replaces). App-process scopes update live. Upstream JingMatrix/Vector#1083, fix PR #1109 (open). Until fixed: treat system_server settings as "applies after reboot" (a system_server-only restart also picks them up, but is not a user-facing option).
- Module apps with `staticScope=true` in META-INF/xposed/module.prop cannot have their scope widened (`cli scope set` refuses).
- Shizuku 13.6 adb start without the app UI: `adb shell "$(pm path moe.shizuku.privileged.api | sed 's/package://; s#base.apk#lib/arm64/libshizuku.so#')"`.

## Root-stack details found in source (agent:root-domain, agent:shizuku)
- **Magisk v31.1**: no reactive su prompt any more — apps without a grant are denied until granted in the Superuser tab; app hiding removed; no boot-completed stage (use `resetprop -w sys.boot_completed 0` in service.sh).
- **KernelSU exports `MAGISK_VER_CODE=25200`** → scripts must test `KSU` / `APATCH` *before* Magisk variables (the ARDL module templates do).
- KernelSU post-fs-data timeout is 35 s in code (`BOOT_STAGE_TIMEOUT`) vs 10 s in docs; `mark_replace` comes from the metamodule.
- Safe mode: Magisk = hold volume-down ~3 s (+ boot counter); KernelSU = press volume-down 3×; volume-up 3× → fastbootd.
- KernelSU-Next: module zip risk blocklist (`ksud module risk enable|disable|status`).
- APatch docs list `SUPERKEY` env but current apd does not set it.
- **Shizuku-API 13**: `newProcess` is private → use UserService (Hail calls the AIDL directly; SAI uses the old API-11 call).
- Shizuku can start itself at boot without root only on API 33+ (wireless ADB).
- **Android 14 installs**: targetSdk < 23 rejected unless `--bypass-low-target-sdk-block` (flag 0x01000000) — InstallWithOptions sets it; Neo-Backup probes for it.
- Restoring app data needs the live SELinux context copied with `chcon`; `restorecon` gives media paths the wrong context (Neo-Backup).

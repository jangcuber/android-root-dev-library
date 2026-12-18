# TEST REPORT — 2026-12-18

Status vocabulary (CLAUDE.md): **built+unit-tested** · **emulator-verified** · **device-verified** · **unverified**.
**Emulator-verified** items are listed in §5 (Android 16 / API 36 Google APIs arm64 emulator, rooted with Magisk 31.1, 2026-12-18, approved by the user).
Nothing is **device-verified**: nothing was installed on any phone.

## 1. Python tooling — built+unit-tested
- `python3 -I -m unittest discover -s tests` → **16 tests, OK**. They cover Korean expansion, the FTS escaping, filters, slug parsing, licence classes, the module checker, and regression tests for the review defects (licence filter, vendor aliases, root negation, new Korean terms).
- `ardl validate` → **485/485 feature records valid**. Each record was checked for: path exists in the clone, no `..`, the cited symbol is literally in the file, the line range is inside the file, and the analysis commit equals the clone HEAD.
- `ardl update --no-discover --no-fetch` was run end-to-end → reports/update-20261218-0157.md. Not yet exercised: the discover and fetch steps inside `update` (each was run on its own earlier), and a run where a re-analysis queue is non-empty.

## 2. Kotlin components — built+unit-tested
- `components/`: `./gradlew test :ardl-android:assembleRelease` → BUILD SUCCESSFUL. `ardl-logic` has **19 JUnit tests, 0 failures**. `ardl-android` compiles to an AAR; its Android classes have no unit tests (RootShell, ShizukuShell, SettingsManager, a11y service, overlay, tile) → **unverified at runtime**.

## 3. Templates
| template | status |
|---|---|
| app-plain, app-compose, app-root, app-shizuku, app-automation, app-customizer, xposed-legacy | **built** (`./gradlew clean assembleDebug test` OK with no workaround flags; 8 debug APKs); runtime: see §5 |
| xposed-modern | **built** against compileSdk 37 (platform 37.0 installed after the user accepted its licence, 2026-12-18), AAR-metadata check enabled; debug + release APKs; APK contains META-INF/xposed/{java_init.list,module.prop,scope.list}; runtime unverified |
| magisk-module, kernelsu-module, apatch-module | **packaged + statically checked** by `tools/build_module.py` (module.prop format, id regex, LF endings, `sh -n` on every script, installer stub) → zips in build/modules/. Not installed anywhere → unverified on device |
| generator `tools/new_project.py` | app-customizer generated as a standalone project with a new package → `assembleDebug test` BUILD SUCCESSFUL; kernelsu-module generated + zipped OK |

## 4. Search quality
### 4a. Own query set (69 queries, written by the builder — optimistic)
hit@1 **0.899** · hit@5 **1.000** · MRR **0.943**

### 4b. Independent blind review (reports/independent_review.md)
An independent agent wrote 40 queries (20 KO / 20 EN) **before** seeing any KB data, then judged results by reading the cited code.
- Before fixes (36 queries that should be covered): hit@1 0.81 · hit@5 0.92 · MRR 0.86. Excluding 2 true KB gaps (34): hit@1 0.85 · hit@5 0.97 · MRR 0.91.
- Code citations: 574/598 (96%) mechanically exact. Line range and symbol checks failed for 6 ranges past end of file, 1 record with no line numbers, and 17 records where the symbol is declared outside the range. 32/32 best hits read by hand implement what the record says.
- After fixes (eval/queries_blind.json, 34 judged, strict = reviewer's single best id): hit@1 **0.824** · hit@5 **1.000** · MRR **0.904**. hit@1 went down slightly: vendor-specific or alternative records now sometimes rank first.
- Known gaps (still not covered): hiding the QS brightness slider (BK02); private DNS without a VPN (BE07). Probes for uncovered topics (LDAC, GPU undervolt) now print a **WEAK MATCH** warning.

### 4c. Fixes made after the review
1. Licence filter: an exact class match is now required, and unknown never passes. Licence class is now per feature, taken from the analyst's licence note → "unknown" records went from 89 to 13, and those 13 are genuinely ambiguous (AutoTask, QuickSwitch, uperf binary).
2. About 30 Korean terms added (상단바, 숨기기, 없애기, 슬라이더, 핸들, 멈추게, 제한, 차단, 떠있는, 창, 메서드, 반환값, 숨겨진, 녹음 …), and standalone particles are dropped.
3. Negation ("루트 없이", "without root", "rootless") no longer expands to `root`. none/adb/shizuku records are preferred instead.
4. `--vendor` accepts ROM names (oneui, hyperos, miui, coloros, oxygenos, …), and records written for that vendor get a small boost.
5. Weak-match warning added; project search now boosts projects whose analysed features match the query.
6. Symbol search: an SQL alias bug was fixed, and the extractor now resolves nested classes (`PhoneWindowManager.interceptKeyBeforeQueueing`).

Still open from the review: the 24 citation range or symbol mismatches (D9), Android ranges that are too narrow for the legacy XposedBridge records (D10), and the symbol/code `--limit` multiplier (D11). See TODO.md.

## 5. Emulator verification — 2026-12-18
Setup: AVD `ardl_api36` (Pixel 7 profile, `system-images;android-36;google_apis;arm64-v8a`, emulator 37.3.10).
Third-party test software (user-approved, official releases, kept only on the emulator): Vector v2.2 (3080) Release zip
(GitHub digest `sha256:9ee83235…f79cc` verified), Shizuku v13.6.0 (no published digest; APK signature verified, signer `CN=Rikka`,
cert sha256 `268b5590…30db30`).
Root: rootAVD (gitlab.com/newbit/rootAVD @613caa4, host script reviewed before running) with the **official Magisk v31.1 APK**
(GitHub release, sha256 `89cefac0…e6ac6e7` verified). The bundled Magisk.zip (26.4, unverifiable) was not used.
The SDK image's ramdisk was patched; the original is kept as `ramdisk.img.backup` next to it.
Scripts: `tools/emu/smoke_apps.sh <emulator-serial>` (install + launch + crash check; refuses non-emulator serials), `tools/emu/ui.sh` (tap by text / dump).

| item | result | status |
|---|---|---|
| app-plain, app-compose, app-customizer, app-automation, app-root, app-shizuku | install + launch, stays resumed, 0 crashes | **emulator-verified** (launch) |
| app-root without root | `Run id as root` returned the app uid → **bug fixed**: `RootShell.run` now refuses (code 126) when libsu falls back to non-root | **emulator-verified** |
| app-root with Magisk | `root=MAGISK`, `id` → uid 0 `u:r:magisk:s0`; animation scales 0.5 applied, then restored exactly (incl. deleting a key that did not exist) | **emulator-verified** |
| app-customizer VolumeKeyService | short press → re-injected volume +1; long press (≥450 ms) → torch toggled, volume unchanged (real evdev events via root `sendevent`) | **emulator-verified** |
| app-customizer ClockSecondsTile | `cmd statusbar click-tile` toggles `clock_seconds` 1/0; status bar showed `1:23:53` | **emulator-verified** |
| app-automation ProfileService | FGS (specialUse) starts; YouTube → brightness 200, home → 102 restored; Stop → journal restore. **Bug fixed**: manifest lacked `WRITE_SETTINGS` (system/* writes impossible); failed transitions are now retried | **emulator-verified** |
| app-shizuku without Shizuku | "Shizuku not running", no crash | **emulator-verified** |
| app-shizuku with Shizuku 13.6.0 (adb mode, started via `libshizuku.so`) | binder received (uid 2000) → permission dialog → granted; UserService process `:shell` runs `id` (uid 2000) and `pm list packages -d`; killing the server → "Shizuku died", exit -1, no crash | **emulator-verified** |
| magisk-module | installed with `magisk --install-module`: post-fs-data + service ran, `system.prop` applied, `/system/etc/README.ardl` magic-mounted, action.sh output OK; bootloop guard: 3rd incomplete boot → `disable`, next boot fully skipped; `remove` → deleted. **Bug fixed**: boot umask made `logs/` 0777 → now 0700/0600 | **emulator-verified** (Magisk) |
| kernelsu-module, apatch-module | install + boot scripts run correctly **under Magisk** | emulator-verified on Magisk only; KernelSU/APatch runtime **unverified** |
| xposed-legacy (API 82) on Vector 2.2 | enabled via `cli modules enable` + scope `system/0`; `Entry` loaded into system_server; `interceptKeyBeforeQueueing` hook logged VOLUME_UP/DOWN down+up | **emulator-verified** |
| xposed-modern (libxposed 102) on Vector 2.2 | loaded in system ("framework Vector API 102"); hook logged keys; module app binds the XposedService (Vector 2.2 (3080), scope [system]); remote pref `log_keys=false` honoured **after reboot**. Live pref changes were **not** delivered to system_server — **root-caused** (see below). **Bugs fixed**: template had no entry point (added settings activity); `onServiceBind` overwrote the user's setting on every bind | **emulator-verified** (live prefs: failed) |

Findings recorded in COMPATIBILITY.md: `adb shell input keyevent` never reaches an AccessibilityService key filter (use evdev); Magisk 31.1 grants are made in Superuser ▸ "+" (no prompt; `su: request rejected (2000)` otherwise); YouTube's first-launch permission dialog makes UsageStats report `permissioncontroller` as foreground.

### 5.x Root cause: Vector remote prefs not live in system_server (2026-12-18, emulator-verified)
- Symptom: module app edits `getRemotePreferences("settings")`; value is written to `/data/adb/lspd/config/modules_config.db`,
  but the hook in system_server keeps the boot value until reboot.
- Experiment 1 (scope `system` + `com.android.settings`, temporary `OnSharedPreferenceChangeListener` in every process):
  two live toggles → Settings process logged both changes, system_server logged none.
- Experiment 2 (restart **only** system_server; vectord pid 634 stays alive with its cache built; module app re-opened
  so it rebinds): both system_server and Settings logged both changes live.
- Cause (Vector v2.2 `ConfigCache.kt` L520 vs L291; master L525 vs L296): at cold boot `getModulesForSystemServer()` runs
  before the module cache exists and gives system_server a fresh `InjectedModuleService` that is "intentionally" not stored;
  the later cache rebuild creates another instance, and `ModuleAppService.updateRemotePreferences` notifies only that one.
  Boot log evidence: `VectorConfigCache: PackageParser failed … using fallback ApplicationInfo` (only emitted on that path).
- Upstream: already reported as JingMatrix/Vector#1083 (open), fix PR #1109 (open, unmerged; reuses the boot instance via a
  `preloadedServices` map). Not filed/commented by us. Patched Vector not built or tested (CLAUDE.md: never build `sources/`).
- Side finding: after a system_server-only restart the module app's XposedService was not re-bound until the app was restarted.
- Template: diagnostic code removed; xposed-modern documents the limitation in ModuleMain KDoc and on its settings screen;
  `staticScope=true` in module.prop locks the scope (`cli scope set` refuses other packages) — by design.

# Independent review of `ardl search` (blind query evaluation)

Date: 2026-12-18. Reviewer: independent agent. Scope: `python3 -I tools/ardl.py search/show` over the local KB
(485 feature records from 63 projects, 228 repos cloned under `sources/`).

## 1. Method

1. I wrote 40 queries (20 Korean, 20 English) **before** opening any KB data (`data/features/*.json`,
   `eval/queries.json` and `eval/results.json` were never opened). The queries are listed in section 2.
   They are also saved in the reviewer's scratch directory (copied into `eval/queries_blind.json`).
   9 queries use filters. 4 are probes I expected the KB **not** to cover (K19, K20, E19, E20).
2. I ran each query with `python3 -I tools/ardl.py search "<q>" --type feature --limit 5 [filters] --json`.
3. Judging:
   - **Relevance.** I recorded the rank of the first result that implements the requested behaviour, or its directly
     reusable core. *Strict* = actually does it. *Partial* = adjacent (noted).
   - **Citation check (mechanical).** For **all 174 distinct records in all top-5 lists (598 code citations)**, a script
     checked four things. Is the repo HEAD equal to the record's commit? Does the file exist? Is the line range inside
     the file? Does each cited symbol's last component appear inside the cited range?
   - **Citation check (semantic).** For the best hits of covered queries (32 records) I read the cited ranges with `sed -n`
     to confirm the code does what the record says. I also read 2 non-best records (FirefdsKit, GravityBox) and 3 of the
     mechanically flagged ranges.
   - **Compat check.** I compared android_min/max with the project's `minSdk` and branch (KernelSU 31, APatch 26,
     Magisk 24, libxposed 26, Termux 21, DisableFlagSecure 31/target 37, GravityBox "r" branch, FirefdsKit minSdk 34,
     LineageOS/crDroid branches `lineage-22.2`/`15.0` = API 35).
   - **Filter check.** I read `_passes()` in `tools/ardl/search.py` and ran targeted filter probes.
4. Spot checks: 3 `--type project`, 3 `--type symbol`, 2 `--type code` queries. Their cited lines were verified with `sed`.
5. Nothing under `sources/` was executed or built.

## 2. Queries (written blind)

| id | lang | query | filters | expected covered |
|---|---|---|---|---|
| K01 | ko | 볼륨 버튼 길게 눌러서 음악 다음곡 넘기기 | - | yes |
| K02 | ko | 알림창 밝기 슬라이더 없애기 | - | yes |
| K03 | ko | 충전 80%에서 멈추게 | - | yes |
| K04 | ko | 상태바 시계에 초 단위 표시 | - | yes |
| K05 | ko | 네비게이션 바 숨기고 제스처 핸들 없애기 | - | yes |
| K06 | ko | 잠금화면 시계 크기 바꾸기 | - | yes |
| K07 | ko | 앱별 인터넷 차단 방화벽 | --root root | yes |
| K08 | ko | 시스템 앱 비활성화 삭제 루트 없이 | --root adb | yes |
| K09 | ko | 화면 주사율 120Hz 고정 | - | yes |
| K10 | ko | CPU 거버너 변경하고 클럭 제한 | - | yes |
| K11 | ko | 앱 데이터 포함 백업 복원 | - | yes |
| K12 | ko | 다른 앱 위에 떠있는 플로팅 창 만들기 | - | yes |
| K13 | ko | 매지스크 모듈 부팅 스크립트 작성법 | - | yes |
| K14 | ko | 엑스포즈드로 메서드 후킹해서 반환값 바꾸기 | - | yes |
| K15 | ko | 시즈쿠로 숨겨진 API 호출 | --root shizuku | yes |
| K16 | ko | 삼성 원UI 상단바 아이콘 숨기기 | --vendor samsung | yes |
| K17 | ko | 최근 앱 화면에서 메모리 정보 표시 | - | yes |
| K18 | ko | 광고 차단 hosts 파일 수정 | - | yes |
| K19 | ko | 블루투스 코덱 LDAC 강제 설정 | - | no (probe) |
| K20 | ko | 통화 자동 녹음 기능 활성화 | --vendor xiaomi | no (probe) |
| E01 | en | remap power button double press to flashlight | - | yes |
| E02 | en | add custom quick settings tile | - | yes |
| E03 | en | hide notification icons in status bar | - | yes |
| E04 | en | always on display customization | - | yes |
| E05 | en | block heads-up notifications for specific apps | - | yes |
| E06 | en | limit charging current and battery charge control via sysfs | --root root | yes |
| E07 | en | private DNS / DNS over HTTPS without VPN | - | yes |
| E08 | en | install split APK silently with root | - | yes |
| E09 | en | root file manager browse /data | - | yes |
| E10 | en | terminal emulator with su shell | - | yes |
| E11 | en | launcher grid size and icon pack support | - | yes |
| E12 | en | KernelSU module webui | - | yes |
| E13 | en | libxposed modern API hook with XposedModule onPackageLoaded | - | yes |
| E14 | en | systemless overlay to change framework resources (RRO) | - | yes |
| E15 | en | Pixel back tap gesture to launch app | --vendor pixel | yes |
| E16 | en | disable screenshot secure flag FLAG_SECURE | --android 14 | yes |
| E17 | en | HyperOS unlock max refresh rate per app | --vendor xiaomi | yes |
| E18 | en | APatch kernel patch module KPM | - | yes |
| E19 | en | spoof GPS location system-wide for maps | --license permissive | no (probe) |
| E20 | en | undervolt GPU via kernel voltage tables | - | no (probe) |

## 3. Results table

Best rank = first strictly relevant result in the top 5 ("none" = nothing relevant). Code = the cited code of that
hit implements what the record claims (checked by reading the source). Compat = the android/vendor/root values are
plausible for that code.

| id | query | filters | best rank | best hit | code correct | compat plausible | notes |
|---|---|---|---|---|---|---|---|
| K01 | 볼륨 버튼 길게 눌러서 음악 다음곡 넘기기 | - | 1 | lineagesdk:volbtn-music-skip | yes | yes (rom, 35–35 = lineage-22.2) | top 4 all relevant (Lineage, GravityBox, FirefdsKit, PixelXpert) |
| K02 | 알림창 밝기 슬라이더 없애기 | - | none | – | – | – | **KB gap**: no "hide QS brightness slider" record. `슬라이더` and `없애기` are unmapped. Top hit is an a11y shade-detection record |
| K03 | 충전 80%에서 멈추게 | - | 1 | acc:pause-resume-daemon | yes (`_ge_pause_cap`, `ctrl_charging` loop) | yes, but android range is null | `멈추게` unmapped. Korean name match carried it |
| K04 | 상태바 시계에 초 단위 표시 | - | 1 | aosp-fwb:statusbar-clock-seconds | yes (`CLOCK_SECONDS="clock_seconds"`) | yes (adb, 24+) | 5/5 relevant across AOSP/HyperOS/Pixel/One UI |
| K05 | 네비게이션 바 숨기고 제스처 핸들 없애기 | - | 3 (partial) | taskbar:hide-navbar-overscan | yes | yes (24–29; setOverscan was removed in API 30) | Nothing hides the gesture pill. `숨기고`, `핸들`, `없애기` unmapped. Ranks 1–2 are back-gesture edge records |
| K06 | 잠금화면 시계 크기 바꾸기 | - | 1 (partial) | iconify:lockscreen-clock | yes | yes (xposed, 36+) | custom clock, not a "size" knob. `크기` unmapped |
| K07 | 앱별 인터넷 차단 방화벽 | --root root | 1 | afwall:uid-chain-rules | yes | yes | filter correct (only none/adb/root returned) |
| K08 | 시스템 앱 비활성화 삭제 루트 없이 | --root adb | 1 | appmanager:uninstall-per-user-keep-data | yes | yes (adb). **license-class shows `unknown`, but it is GPL-3.0-or-later** | `루트 없이` expands to `root, su` (negation lost). Only the filter saved it |
| K09 | 화면 주사율 120Hz 고정 | - | 1 | aosp-fwb:refresh-rate-display-mode-director | yes | yes | rank 2 = HyperCeiler unlock (also correct). `고정` unmapped |
| K10 | CPU 거버너 변경하고 클럭 제한 | - | 1 | smartpack:cpu-freq-governor | yes (sysfs constants + `applyCpu`) | yes | rank 5 = status bar clock (`클럭`→`clock` noise) |
| K11 | 앱 데이터 포함 백업 복원 | - | 1 | appmanager:backup-restore-apk-data | yes | yes | |
| K12 | 다른 앱 위에 떠있는 플로팅 창 만들기 | - | 1 | taskbar:overlay-taskbar-window | yes (`addView`, `PRIVATE_FLAG_NO_MOVE_ANIMATION`) | yes | `위에`/`떠있`/`창` unmapped (no `overlay`/`window`). `플로팅` carried it |
| K13 | 매지스크 모듈 부팅 스크립트 작성법 | - | 1 | magisk:boot-scripts | yes (`bootstages.rs` post_fs_data/late_start) | yes (Magisk minSdk 24) | |
| K14 | 엑스포즈드로 메서드 후킹해서 반환값 바꾸기 | - | 1 | xposedbridge:method-hook-xc-methodhook | yes | partly: 15–27 is correct for rovo89 Xposed, but this API is what LSPosed/Vector serve on 8.1–16. `--android 14` drops this record | `메서드`, `반환값` unmapped. **license-class `unknown`, but it is Apache-2.0 (NOTICE)** |
| K15 | 시즈쿠로 숨겨진 API 호출 | --root shizuku | 1 | shizukuapi:binder-wrapper-system-service | yes | yes | `숨겨진` (hidden) unmapped |
| K16 | 삼성 원UI 상단바 아이콘 숨기기 | --vendor samsung | 1 (partial) | suit2:samsung-touchwiz-icon-slots | yes | yes (23–28, TouchWiz era) | No modern One UI icon-hiding record. **`상단바` is not mapped to status bar**; `숨기기` unmapped |
| K17 | 최근 앱 화면에서 메모리 정보 표시 | - | 1 | hyperceiler:recents-real-memory | yes (RealMemory hooks + `home_recent_show_real_memory` pref) | yes | rank 2 One UI equivalent |
| K18 | 광고 차단 hosts 파일 수정 | - | 1 | adaway:root-hosts-write | yes | yes | 5/5 AdAway |
| K19 | 블루투스 코덱 LDAC 강제 설정 | - | n/a (probe) | – | – | – | Not covered. Top score 29.2 (Lineage system profiles) is **as high as correct top hits** of other queries (K14 29.2, K15 25.7) |
| K20 | 통화 자동 녹음 기능 활성화 | --vendor xiaomi | n/a (probe) | – | – | – | Correctly no Xiaomi result (low scores, 19.1). `녹음` unmapped. BCR / ShizuCallRecorder are cloned but have 0 feature records |
| E01 | remap power button double press to flashlight | - | 1 | pixelxpert:screen-off-key-actions | yes (`resolveAction` maps double-press → `PHYSICAL_ACTION_TORCH`) | yes (36+) | Lineage and GravityBox torch records at ranks 3–4 |
| E02 | add custom quick settings tile | - | 1 | aosp-fwb:tileservice-lifecycle | yes | yes (none, 24+) | |
| E03 | hide notification icons in status bar | - | 1 | aosp-fwb:statusbar-disable-flags | yes (`DISABLE_NOTIFICATION_ICONS`) | yes (root/privileged) | |
| E04 | always on display customization | - | 2 (partial) | crdroid:aod-schedule | yes | yes (rom 35) | rank 1 = generic settings-key reference. Weak overall |
| E05 | block heads-up notifications for specific apps | - | none (partial @1) | suit2:headsup-safe-volume-legacy-toggles | yes | yes | Global heads-up off and heads-up timeout only. A per-app option (`appsettings:notification-overrides`) exists but is not in the top 5 for the English query |
| E06 | limit charging current and battery charge control via sysfs | --root root | 1 | acc:charging-current-limit | yes (`ls_curr_ctrl_files`) | yes; android range null | |
| E07 | private DNS / DNS over HTTPS without VPN | - | none | – | – | – | **Feature gap.** `ELowry/DNSToggle` and `eyalm2000/adns` are cloned and rank #1–2 under `--type project`, but have 0 feature records. Returned VPN firewall records instead |
| E08 | install split APK silently with root | - | 2 | neobackup:apk-restore-pm-session | yes | yes | rank 1 is the rootless, user-confirmed session install (not silent) |
| E09 | root file manager browse /data | - | 1 | materialfiles:root-remote-file-service | yes | yes | |
| E10 | terminal emulator with su shell | - | 1 | termux:pty-subprocess-jni | yes | yes (Termux minSdk 21) | libsu shell builder at rank 4. **license-class `unknown`, but it is GPL-3.0** |
| E11 | launcher grid size and icon pack support | - | 1 | lawnchair:icon-pack-appfilter | yes | yes | Only the icon-pack half. "grid" pulled QS-grid records. **license-class `unknown`, but Lawnchair is Apache-2.0** |
| E12 | KernelSU module webui | - | 1 | kernelsu:webui-js-api | yes (`@JavascriptInterface exec/spawn`) | yes (KSU manager minSdk 31) | |
| E13 | libxposed modern API hook with XposedModule onPackageLoaded | - | 1 | pixelxpert:root-proxy-and-xposed-launcher / lxapi:module-entry-lifecycle (#2) | yes | yes (libxposed minSdk 26) | |
| E14 | systemless overlay to change framework resources (RRO) | - | 2 | qswitch:recents-provider-rro | yes (aapt2 link + module placement) | yes | iconify runtime overlay compile at rank 3 |
| E15 | Pixel back tap gesture to launch app | --vendor pixel | 1 | taptap:tflite-backtap-detection | yes | yes | |
| E16 | disable screenshot secure flag FLAG_SECURE | --android 14 | 1 | aosp-fwb:screenshot-pipeline (ref) / disableflagsecure (#2) | yes | yes (31–36; minSdk 31, target 37, so max 36 is slightly narrow) | android filter correct |
| E17 | HyperOS unlock max refresh rate per app | --vendor xiaomi | 1 | hyperceiler:custom-refresh-rate-unlock | yes (DexKit-located PowerKeeper/MiSettings hooks) | yes | |
| E18 | APatch kernel patch module KPM | - | 1 | apatch:kpm-load | yes (`sc_kpm_load` supercall + JNI) | yes (APatch minSdk 26) | |
| E19 | spoof GPS location system-wide for maps | --license permissive | n/a (probe) | – | – | – | `xlua:fake-location` exists but is GPL, so it is correctly excluded. **Ranks 1–2 (RootlessJamesDSP, Better-Internet-Tiles) are GPL-3.0 and leaked through the permissive filter** |
| E20 | undervolt GPU via kernel voltage tables | - | n/a (probe) | – | – | – | Not covered. Weak scores (≤21.8). Rank 2 (SmartPack GPU freq) is a reasonable adjacent hit |

## 4. Metrics

Over the 36 queries I expected the KB to cover. Strict relevance; a partial counts as a hit only where marked with a rank.

| set | n | hit@1 | hit@5 | MRR |
|---|---|---|---|---|
| all expected-covered | 36 | 29/36 = **0.81** | 33/36 = **0.92** | **0.86** |
| excluding true KB gaps (K02, E07) | 34 | 29/34 = 0.85 | 33/34 = 0.97 | 0.91 |
| Korean only | 18 | 16/18 = 0.89 | 17/18 = 0.94 | 0.91 |
| English only | 18 | 13/18 = 0.72 | 16/18 = 0.89 | 0.81 |

- Several rank-1 hits are only partial: K05 (rank 3), K06, K16, E04, E11. With a stricter "fully answers the request"
  rule, hit@1 would be about 0.69 (25/36).
- Korean scored higher than English. This is not because the KO→EN map is complete (it has many gaps; see D5). The
  Korean substring match against `name_ko`/`synonyms` compensates. English multi-concept queries (E04, E05, E07, E11)
  were the weak spot.

**Probes (4).** The tool never says "no match": it always returns 5 results.
- K20 and E20 top scores are low (19.1, 21.8). E19 is low (12.6) but leaked GPL results.
- K19's top score of 29.2 is indistinguishable from correct hits elsewhere.
- So scores cannot be used as a confidence threshold.

**Code-citation precision.**
- Mechanical, 598 citations from 174 records:
  - commit = HEAD for 100%
  - file exists 100%
  - range inside file and all symbols inside range: 574/598 = **96.0%**
  - 6 ranges run past EOF (by 2–16 lines)
  - 1 citation has no `lines` (oneuix:custom-power-menu)
  - 17 have a symbol defined outside the cited range. All but one were enclosing class/method names, which is harmless.
    AdAway `ShellUtils.java:63-73` starts mid-method.
- Semantic, 32 best hits read: **32/32** cite code that implements what the record says. I found no wrong-file or
  wrong-feature citation.

**Compatibility.** For the 32 best hits read, compat was plausible or exactly right in 32/32; 2 have caveats (K14 xposedbridge
15–27; E16 max 36 vs target 37). Five android ranges were checked against `minSdk` and all matched. 18/485 records
have a null `android_min`, including all of `acc`.

**Spot checks.**
- `--type project`:
  - "call recorder": ShizuCallRecorder and BCR at #1–2. Good.
  - "private DNS toggle": DNSToggle and adns at #1–2. Good.
  - "충전 제한 모듈": **VR-25/acc (deep, 2.5k★, the #1 feature hit for 충전) ranked #11**, behind 0–4★ candidates. Ranking failure.
- `--type symbol`:
  - `interceptKeyBeforeQueueing`: AOSP PWM:5173 and Lineage PWM:5773 verified exact.
  - `setApplicationEnabledSetting`: NPatch ShizukuApi.kt:502 verified.
  - `onPackageLoaded`: FxxkLocation ModuleMain.java:82 verified. But the canonical `libxposed/api XposedModuleInterface.onPackageLoaded` is #13 of 238.
  - Line numbers are exact; ranking ignores canonical/API projects.
- `--type code`:
  - `icon_blacklist`: SetThings.java:122 verified. The first 16 hits all come from one project (no diversification) and the AOSP definition is absent.
  - `scaling_max_freq`: uperf libpowercfg.sh:47 verified.
  - `--limit 6` returned 18 rows: code/symbol silently multiply the limit (×3/×2; `tools/ardl/search.py:325-327`).

## 5. Concrete defects

**D1. The license filter leaks copyleft code (correctness bug).**
- Cause: `tools/ardl/search.py:140`, `if license and lic_class and license not in lic_class`. Features whose project
  has no row in `projects` (lic_class=None) pass every license filter.
- Scope: 25 records from Better-Internet-Tiles (GPL-3.0), RootlessJamesDSP (GPL-3.0), MMRL (GPL-3.0) and YukiHookAPI.
- Observed in E19: GPL-3.0 results at ranks 1–2 under `--license permissive`.

**D2. Project license class is wrong for 89/485 records (18%).**
- 64 records are `unknown` and 25 have no project row. 82 of them carry a concrete licence in their own `license_note`:
  - AppManager GPL-3.0-or-later
  - GravityBox Apache-2.0
  - FirefdsKit Apache-2.0 (headers only)
  - Lawnchair Apache-2.0
  - XposedBridge Apache-2.0
  - Termux GPL-3.0
  - zygisk-module-sample 0BSD
- Effect: under `--license permissive`, Apache-licensed GravityBox, Lawnchair and XposedBridge records are wrongly dropped.

**D3. Substring license match.** `--license copyleft` also returns `weak-copyleft` (search.py:140 and :212). Observed: 1 LGPL/MPL record in a copyleft-filtered list.

**D4. The vendor filter has no ROM aliases.**
- `--vendor oneui`, `hyperos`, `miui` or `coloros` silently returns only generic (`all`) records and drops every
  samsung/xiaomi-specific one. Verified with "status bar" + `--vendor hyperos/oneui`: 0 xiaomi/samsung records.
- The vocabulary is also inconsistent: `lineage` vs `lineageos`, `oplus` vs `oneplus`, `google` vs `pixel`.

**D5. Korean mapping gaps.** These words are not expanded to English, from `expand()` output on my queries:
- `상단바` (status bar). Very common Korean usage.
- `숨기기`/`숨기고` (hide), `없애기` (remove)
- `슬라이더` (slider), `핸들` (gesture handle/pill)
- `멈추게` (stop/pause), `크기` (size), `고정` (fix/lock), `제한` (limit), `강제` (force)
- `인터넷` (internet/network), `차단` on its own (block; only `광고 차단` maps)
- `위에`/`떠있` (draw-over/overlay), `창` (window)
- `메서드` (method), `반환값` (return value)
- `숨겨진` (hidden, as in hidden API)
- `녹음` (record), `프라이빗` (private), `데이터` (data), `시스템` (system), `변경` (change)

Negation is lost: `루트 없이` (without root) expands to `root, su`, the opposite intent.

**D6. Feature coverage is far narrower than what is cloned.**
- Only 63 of 228 cloned repos have any feature record.
- Examples with 0 records: `ELowry/DNSToggle` and `eyalm2000/adns` (Private DNS; E07 miss), `chenxiaolong/BCR` and
  `kitsumed/ShizuCallRecorder` (call recording), `DHD2280/Oxygen-Customizer` and `suqi8/OShin` (OnePlus/ColorOS),
  `HowieHChen/XiaomiHelper`.
- Topic gaps: QS brightness-slider hiding (K02), gesture-pill hiding (K05), modern One UI icon hiding (K16), per-app
  heads-up blocking (E05).

**D7. Project ranking.** For `--type project "충전 제한 모듈"`, VR-25/acc is #11 behind 0★ candidates. The feature
boost (`8.0 - i*0.4`) does not overcome bm25 on candidate descriptions.

**D8. No calibrated "no result" signal.**
- The tool always returns `--limit` rows, and scores are not comparable across queries: the out-of-scope K19 scored
  29.2, the same as the correct K14 top hit.
- Users cannot tell "nothing in KB" from "good match" without reading.

**D9. Citation hygiene (minor).**
- Ranges past EOF:
  - afwall `OnBootReceiver.java 1-80` (file is 64 lines)
  - shizuku `AuthorizationManager.kt 17-95` (88)
  - taptap `ClickQuickSettingAction.kt 11-40` (35)
  - lawnchair `IconEntry.kt 1-20` (17)
  - iconify `module_post_fs_data_susfs.sh 1-25` (23)
  - lsw `accessibility.xml 1-12` (10)
- Missing `lines`: oneuix:custom-power-menu.
- AdAway `ShellUtils.java:63-73` cites `isWritable` but starts mid-method.

**D10. Over-narrow or null android ranges.**
- 50 records have min==max, e.g. all LineageOS/crDroid at 35–35, GravityBox 30–30, FirefdsKit 34–34. These are correct
  for the cloned branch, but `--android 16` hides all ROM-reference records. The KB also tracks lineage-22.2, not lineage-23.
- `xposedbridge:*` is 15–27, so `--android 14` hides the canonical legacy-API docs (vector:legacy-api-compat partly
  compensates).
- 18 records have a null `android_min` and pass every android filter.

**D11. Symbol/code ranking and limit.** `--limit` is silently ×2 (symbol) / ×3 (code). There is no per-project
diversification (icon_blacklist: 16/18 from SystemUITuner2), and no preference for canonical API definitions
(libxposed `onPackageLoaded` #13).

## 6. Recommendations (prioritised)

1. **Fix the license filter (D1, D3).** Treat `lic_class is None` as `unknown`: exclude it under any explicit
   `--license`. Use an exact match (`==`) instead of substring. Add a regression test with a GPL project that has no
   project row.
2. **Repair license classes (D2).** When the project's SPDX is NOASSERTION or missing, derive the class from the
   feature's `license_note` (first SPDX token), or from a local LICENSE/COPYING/NOTICE file. Insert missing project
   rows for the 4 projects without one.
3. **Extend the Korean map (D5)** with the words listed above. Add negation handling: `없이` and `루트 없이` should
   map to a `--root none/adb` hint or drop `root`. Add an eval set of Korean paraphrases that use `상단바`, `숨기기`
   and `없애기`.
4. **Add vendor aliases (D4).** oneui/touchwiz→samsung, hyperos/miui→xiaomi, coloros/oxygenos/oplus→oneplus,
   lineage→lineageos, google→pixel. Normalise the stored vendor values too.
5. **Close coverage gaps (D6).** Prioritise feature extraction for cloned-but-unanalysed curated repos that match
   common requests: DNSToggle/adns (Private DNS), BCR (call recording), Oxygen-Customizer/OShin (OnePlus),
   XiaomiHelper. Add records for QS brightness-slider hide, gesture-pill hide and per-app heads-up blocking.
6. **Add a relevance floor and "weak match" banner (D8).** For example, flag results when the top score is below a
   per-query-normalised threshold, or when concept-group coverage is less than half of the query groups.
7. **Project ranking (D7).** Give feature-backed (`deep`) projects a larger boost than the candidate bm25 range, or
   rank deep/curated before candidates when a feature hit exists.
8. **Citation hygiene (D9).** Make `validate.py` fail when an end line is past EOF or `lines` is missing, and warn when
   no cited symbol occurs in the range.
9. **Android ranges (D10).** Store the tested API separately from the supported API. Use an open-ended max (null) for
   API families that are still live (legacy Xposed API via LSPosed). Fill `android_min` for acc and similar
   shell-only modules.
10. **Symbol/code UX (D11).** Honour `--limit` literally, diversify by project, and boost `libxposed/*`, `aosp/*` and
    `RikkaApps/Shizuku-API` for exact symbol matches.

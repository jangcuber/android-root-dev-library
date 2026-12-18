# SOURCES — project registry

_Generated 2026-12-18T02:17:16Z by `python3 -I tools/ardl.py docs` from data/kb.sqlite. Do not edit by hand._

Tiers: **deep** = feature-level analysis in `data/features/`; **curated** = cloned + symbol-indexed;
**candidate** = metadata only (searchable with `--type project`); **reference** = archived / unclear
licence / non-GitHub (kept for reference only); **gone** = deleted or private.

| tier | count |
|---|---|
| candidate | 4020 |
| reference | 387 |
| curated | 320 |
| deep | 64 |
| gone | 20 |

## Deep-analysed projects

| project | features | analysed commit | licence | lang | ★ | maintenance | notes |
|---|---|---|---|---|---|---|---|
| [AdAway/AdAway](https://github.com/AdAway/AdAway) | 7 | `928cda7192` | GPL-3.0 | C | 9757 | active | Root mode writes /system/etc/hosts and remounts partitions; exported SEND_COMMAND receiver |
| [Aefyr/SAI](https://github.com/Aefyr/SAI) | 3 | `55505d231b` | GPL-3.0 | Java | 4067 | stale | Shell command strings built from APK metadata; uses makeLiteral quoting. Installs arbitrar |
| [DerGoogler/MMRL](https://github.com/DerGoogler/MMRL) | 4 | `6c2b778867` | Apache-2.0 |  |  |  | Installs arbitrary zips from third-party repos as root; WebUI exec/spawn gated behind a pe |
| [Firefds/FirefdsKit](https://github.com/Firefds/FirefdsKit) | 12 | `8a4310fa45` | None | Java | 200 | stale | 서명 검증 해제, 권한 주입(REBOOT 등), FLAG_SECURE 해제, MODE_WORLD_READABLE prefs(xposedsharedprefs). 매 |
| [GravityBox/GravityBox](https://github.com/GravityBox/GravityBox) | 13 | `23033506c8` | None | Java | 949 | abandoned | Hooks system_server PhoneWindowManager/PowerManagerService and SystemUI broadly; quick-unl |
| [HighCapable/YukiHookAPI](https://github.com/HighCapable/YukiHookAPI) | 7 | `f391de6ffa` | Apache-2.0 |  |  |  | 데이터 채널은 exported broadcast — 민감 데이터 전달 주의 |
| [JingMatrix/Vector](https://github.com/JingMatrix/Vector) | 16 | `7afa2b83a3` | GPL-3.0 | Kotlin | 13622 | active | root 데몬이 모든 앱 프로세스에 코드 주입·system_server 후킹; SELinux 정책 조작, dex2oat 바인드 마운트. 신뢰할 수 있는 모듈만 사 |
| [KernelSU-Next/KernelSU-Next](https://github.com/KernelSU-Next/KernelSU-Next) | 3 | `27f6c02a92` | GPL-3.0 | C | 5226 | active | Same as KernelSU plus: risk list fetched from GitHub raw URL at install time (network depe |
| [KieronQuinn/DarQ](https://github.com/KieronQuinn/DarQ) | 6 | `e058b42305` | Apache-2.0 | Kotlin | 1672 | archived | Privileged process only sets one debug property, UiModeManager night mode and runs `ps`/`k |
| [KieronQuinn/TapTap](https://github.com/KieronQuinn/TapTap) | 7 | `e4dce333fa` | GPL-3.0 | Kotlin | 4087 | stale | Shizuku shell 서비스가 device_config 를 일시 변경; logcat 읽기; root 서비스가 다른 앱(Snapchat) prefs 수정 |
| [KyuubiRan/EzXHelper](https://github.com/KyuubiRan/EzXHelper) | 4 | `37d329a1e7` | MIT | Kotlin | 605 | maintained | 낮음 |
| [LSPosed/AndroidHiddenApiBypass](https://github.com/LSPosed/AndroidHiddenApiBypass) | 2 | `bb0757cb80` | Apache-2.0 | Java | 2634 | active | 앱 자체 hidden API 접근; Play 정책 위반 가능 |
| [LSPosed/DisableFlagSecure](https://github.com/LSPosed/DisableFlagSecure) | 3 | `7cf0f1fd82` | GPL-3.0 | Java | 1453 | active | Intentionally defeats app-level screenshot protection (banking/DRM/password fields) for ev |
| [LSPosed/LSPlant](https://github.com/LSPosed/LSPlant) | 3 | `afa900775f` | LGPL-3.0 | C++ | 1442 | active | 프로세스 내 ART 조작; Google Play 정책·안티치트와 충돌 가능 |
| [LSPosed/LSPosed](https://github.com/LSPosed/LSPosed) | 0 | `4813fc2ce9` | None | None | 26052 | active | README: 설치 시 1회 텔레메트리(SDK/ABI) 전송, /data/adb/lspd/skip_telemetry로 opt-out. lspctl CLI는 UID |
| [LawnchairLauncher/lawnchair](https://github.com/LawnchairLauncher/lawnchair) | 7 | `e470c4159e` | NOASSERTION | Java | 14204 | active | Feed provider bridge trusts packages by hard-coded signature hashes; reflection into Statu |
| [LineageOS/android_frameworks_base](https://github.com/LineageOS/android_frameworks_base) | 6 | `a8e714b2b8` | Apache-2.0 | None | None | active | 시스템 권한 코드(system_server/SystemUI) — 앱으로 옮길 땐 권한 축소 필요. 외부 입력 없음 |
| [LineageOS/android_lineage-sdk](https://github.com/LineageOS/android_lineage-sdk) | 9 | `4efb7b5242` | Apache-2.0 | None | None | active | 시스템 권한 코드(system_server/SystemUI) — 앱으로 옮길 땐 권한 축소 필요. 외부 입력 없음 |
| [LineageOS/android_packages_apps_LineageParts](https://github.com/LineageOS/android_packages_apps_LineageParts) | 3 | `b1d1912b00` | Apache-2.0 | None | None | active | 시스템 권한 코드(system_server/SystemUI) — 앱으로 옮길 땐 권한 축소 필요. 외부 입력 없음 |
| [LuckyPray/DexKit](https://github.com/LuckyPray/DexKit) | 6 | `57701b7fb0` | Apache-2.0 | Kotlin | 1116 | active | 낮음(분석 전용); 네이티브 메모리 사용 |
| [M66B/XPrivacyLua](https://github.com/M66B/XPrivacyLua) | 6 | `85a1e498d5` | GPL-3.0 | Java | 559 | archived | 모든 앱 프로세스와 system uid SettingsProvider 에 코드 주입; 사용자 정의 Lua 가 임의 코드 실행 가능(luajava). 프로 기능 지 |
| [Mahmud0808/ColorBlendr](https://github.com/Mahmud0808/ColorBlendr) | 5 | `7bdc7dc603` | GPL-3.0 | Kotlin | 2710 | active | 중간: 루트 서비스가 임의 명령 runCommand 노출(AIDL은 앱 내부 바인딩), app_process+setuid(1000)로 system uid 코드 실 |
| [Mahmud0808/Iconify](https://github.com/Mahmud0808/Iconify) | 12 | `9a201683a6` | GPL-3.0 | Kotlin | 3323 | active | 중~높음: ModuleBase/customize.sh가 sqlite3로 magisk.db에 앱·SystemUI 루트 허용 삽입, LSPosed modules_co |
| [MuntashirAkon/AppManager](https://github.com/MuntashirAkon/AppManager) | 14 | `dc4154f4c0` | NOASSERTION | Java | 9973 | active | High-privilege operations (data restore with chown/restorecon, IFW xml in /data/system, ve |
| [NeoApplications/Neo-Backup](https://github.com/NeoApplications/Neo-Backup) | 7 | `09dabfc761` | AGPL-3.0 | Kotlin | 3981 | active | Restores arbitrary data into /data/user with chown/chcon as root. CommandReceiver is expor |
| [ReChronoRain/HyperCeiler](https://github.com/ReChronoRain/HyperCeiler) | 20 | `a4c8ccd1de` | AGPL-3.0 | Java | 5989 | active | system_server에 권한 없는 exported 브로드캐스트 수신기(잠금/강제종료/인텐트 실행) 등록; 루트로 sysfs 777 chmod; FLAG_SEC |
| [RikkaApps/HiddenApiRefinePlugin](https://github.com/RikkaApps/HiddenApiRefinePlugin) | 1 | `fc5ed09e2f` | MIT | Java | 357 | abandoned | none (build-time bytecode rename) |
| [RikkaApps/Shizuku-API](https://github.com/RikkaApps/Shizuku-API) | 6 | `5ab1d6f844` | MIT | Java | 2952 | active | Library itself is benign; apps using it gain shell/root binder access once user approves.  |
| [RikkaApps/Shizuku](https://github.com/RikkaApps/Shizuku) | 6 | `b844bc491f` | Apache-2.0 | Kotlin | 36990 | maintained | Grants shell/root-level binder access to any app the user approves; server runs until rebo |
| [RikkaApps/Sui](https://github.com/RikkaApps/Sui) | 3 | `2f5fd2a04b` | GPL-3.0 | Java | 4485 | stale | Injects code into system_server, SystemUI and Settings; root daemon serves binder to apps  |
| [SmartPack/SmartPack-Kernel-Manager](https://github.com/SmartPack/SmartPack-Kernel-Manager) | 10 | `c886fc8eae` | GPL-3.0 | Java | 777 | archived | Builds shell strings by concatenation (echo '<value>' > path) — values containing quotes b |
| [SoClear/OneUIX](https://github.com/SoClear/OneUIX) | 12 | `e7405b70bb` | AGPL-3.0 | Kotlin | 319 | active | system_server 훅(strong auth 72h 비활성화, ASKS 설치 제한 해제, FLAG_SECURE 해제)은 보안 약화; RebootActivit |
| [ThePBone/RootlessJamesDSP](https://github.com/ThePBone/RootlessJamesDSP) | 6 | `adf8180cbb` | Apache-2.0 |  |  |  | Holds DUMP permission (reads system service dumps incl. other apps' audio sessions). Shizu |
| [VR-25/acc](https://github.com/VR-25/acc) | 9 | `908a5a4b71` | GPL-3.0 | Shell | 2500 | stale | Runs as root, writes arbitrary sysfs nodes and evaluates config strings (runCmdOnPause/loo |
| [Zackptg5/MMT-Extended](https://github.com/Zackptg5/MMT-Extended) | 3 | `4331310fb1` | GPL-2.0 | Shell | 540 | stale | cp_ch writes files outside the module dir (persist across module removal unless uninstall. |
| [aistra0528/Hail](https://github.com/aistra0528/Hail) | 10 | `f53e7bb255` | GPL-3.0 | Kotlin | 7796 | active | Exported API activity lets any app freeze/unfreeze/lock via intents or hail:// URIs (by de |
| [aosp/frameworks_base](https://github.com/aosp/frameworks_base) | 20 | `1cdfff555f` | Apache-2.0 | None | None | active | Reference source only; nothing executed. Hooks into system_server/SystemUI run with system |
| [bmax121/APatch](https://github.com/bmax121/APatch) | 5 | `bcc7c7a595` | GPL-3.0 | Kotlin | 8372 | active | Anyone with the SuperKey owns the kernel (KPM load, su). apd passes the SuperKey on the `t |
| [casperverswijvelt/Better-Internet-Tiles](https://github.com/casperverswijvelt/Better-Internet-Tiles) | 8 | `831a1c8337` | GPL-3.0 | Kotlin | 266 | stale | Executes fixed shell strings only (no user input) as root/shell uid. Sends anonymous analy |
| [crdroidandroid/android_packages_apps_crDroidSettings](https://github.com/crdroidandroid/android_packages_apps_crDroidSettings) | 8 | `838ec81fc2` | Apache-2.0 | None | None | active | Keybox 개인키를 Settings.Secure에 평문 저장; 그 외 설정 UI는 저위험 |
| [emanuele-f/PCAPdroid](https://github.com/emanuele-f/PCAPdroid) | 7 | `8f8f2480e2` | GPL-3.0 | Java | 5460 | active | Sees all traffic; root mode runs pcapd and iptables via su (args validated against injecti |
| [farmerbb/Taskbar](https://github.com/farmerbb/Taskbar) | 8 | `e2a00b9a3f` | Apache-2.0 | Java | 1333 | stale | Temporarily rewrites Settings.Secure enabled_accessibility_services when it holds WRITE_SE |
| [keymapperorg/KeyMapper](https://github.com/keymapperorg/KeyMapper) | 22 | `996a945a7e` | GPL-3.0 | Kotlin | 2945 | active | 특권 프로세스가 shell 권한으로 임의 명령·입력 주입·evdev grab 수행. 바인더는 ContentProvider 로 자기 패키지에만 전달하지만 앱 탈취  |
| [libxposed/api](https://github.com/libxposed/api) | 7 | `79b75b4925` | Apache-2.0 | Java | 773 | active | 인터페이스만 정의; 위험은 구현 프레임워크에 있음 |
| [libxposed/example](https://github.com/libxposed/example) | 3 | `b94ee7e5f5` | Apache-2.0 | Kotlin | 150 | maintained | 낮음(예제) |
| [libxposed/service](https://github.com/libxposed/service) | 5 | `0cfe0a4cd0` | Apache-2.0 | Java | 155 | active | exported ContentProvider(call SendBinder) — 임의 앱이 가짜 binder를 보낼 수 있으므로 서비스 응답을 맹신하지 말 것(프레 |
| [rovo89/XposedAppSettings](https://github.com/rovo89/XposedAppSettings) | 8 | `09ab9ee3b4` | Apache-2.0 | Java | 286 | archived | world-readable prefs, 보호레벨 dangerous 커스텀 권한으로 system_server 리시버 보호(다른 앱이 권한 요청 가능), 잠금화면 우 |
| [rovo89/XposedBridge](https://github.com/rovo89/XposedBridge) | 7 | `a535c02ed9` | None | JavaScript | 4066 | archived | 프레임워크 자체가 모든 앱에 코드 주입; 미유지로 보안 패치 없음 |
| [samolego/Canta](https://github.com/samolego/Canta) | 5 | `bbebcda963` | LGPL-3.0 | Kotlin | 8604 | active | Uninstalling critical system packages for user 0 can bootloop/soft-brick; reinstall-existi |
| [siavash79/PixelXpert](https://github.com/siavash79/PixelXpert) | 22 | `354cb462fc` | GPL-3.0 | Java | 2448 | archived | 높음: system_server에 PMS 서명/다운그레이드 우회 훅, FLAG_SECURE 화면 캡처 허용, Magisk service.sh가 magisk.db에 |
| [skittles9823/QuickSwitch](https://github.com/skittles9823/QuickSwitch) | 3 | `82bebd8796` | None | Shell | 1075 | stale | Repository ships prebuilt binaries and an APK with no source in-tree and no LICENSE file.  |
| [sriharshaarangi/BatteryChargeLimit](https://github.com/sriharshaarangi/BatteryChargeLimit) | 4 | `ff7360c604` | GPL-3.0 | Kotlin | 425 | abandoned | Exported receiver com.slash.batterychargelimit.CHANGE_LIMIT lets any app change the limit  |
| [termux/termux-app](https://github.com/termux/termux-app) | 6 | `e2b18af452` | NOASSERTION | Java | 67263 | active | RUN_COMMAND lets permitted apps run arbitrary code in Termux context (guarded by dangerous |
| [tiann/KernelSU](https://github.com/tiann/KernelSU) | 16 | `6f02d30148` | GPL-3.0 | Kotlin | 22165 | active | Kernel-level root; su granted by allowlist in kernel; modules run as root at boot and can  |
| [topjohnwu/Magisk](https://github.com/topjohnwu/Magisk) | 13 | `abfc69364d` | GPL-3.0 | Kotlin | 64880 | active | Core root solution; everything under /data/adb runs as root in u:r:magisk:s0. Module scrip |
| [topjohnwu/libsu](https://github.com/topjohnwu/libsu) | 4 | `4910d8dcc1` | Apache-2.0 | Java | 2138 | maintained | Library itself is safe; callers must escape arguments (ShellUtils.escapedString) to avoid  |
| [topjohnwu/zygisk-module-sample](https://github.com/topjohnwu/zygisk-module-sample) | 2 | `8ce26128f8` | None | C++ | 1075 | archived | Template only; code runs inside zygote and every app process. |
| [ukanth/afwall](https://github.com/ukanth/afwall) | 8 | `5ae026b4f2` | GPL-3.0 | Java | 3572 | active | Wrong rules can cut all connectivity (OUTPUT DROP policy during apply / boot leak script). |
| [xjunz/AutoTask](https://github.com/xjunz/AutoTask) | 9 | `50efc671a8` | Apache-2.0 | Kotlin | 1173 | stale | shell 권한 프로세스에서 사용자 정의 셸 명령/입력 주입 실행; premium 체크 실패 시 exitProcess |
| [yc9559/uperf](https://github.com/yc9559/uperf) | 6 | `49c7f877d6` | Apache-2.0 | Shell | 3405 | abandoned | Stops vendor power HAL / perf services, chmod 0000 on Xiaomi /dev/migt, kills mi_thermald  |
| [zacharee/InstallWithOptions](https://github.com/zacharee/InstallWithOptions) | 4 | `bd26a0fb26` | MIT | Kotlin | 3546 | active | DisableVerification / AllowDowngrade / AllowTest bypass platform safety checks; downgrade  |
| [zacharee/LockscreenWidgets](https://github.com/zacharee/LockscreenWidgets) | 7 | `f2969f2f61` | MIT | Kotlin | 606 | active | Accessibility service with canRetrieveWindowContent reads all window contents (needed to d |
| [zacharee/SystemUITuner2](https://github.com/zacharee/SystemUITuner2) | 12 | `f46191856b` | MIT | Java | 22 | abandoned | SettingsReceiver is exported with no permission and writes arbitrary Settings.Global/Secur |
| [zhanghai/MaterialFiles](https://github.com/zhanghai/MaterialFiles) | 5 | `93c333960a` | GPL-3.0 | Kotlin | 9800 | active | Root mode can modify/delete any file; remote process loads app code as root. |

## Curated projects (cloned, symbol-indexed, not yet feature-analysed)

| project | ★ | lang | licence | maintenance | categories | description |
|---|---|---|---|---|---|---|
| [awesome-android-root/awesome-android-root](https://github.com/awesome-android-root/awesome-android-root) | 6903 | TypeScript | MIT | active | root-solution,xposed-framework,vendor-samsung | Discover best root apps, Magisk, KernelSu & LSPosed(xposed) modules & rooting guides |
| [XayahSuSuSu/Android-DataBackup](https://github.com/XayahSuSuSu/Android-DataBackup) | 7713 | Kotlin | GPL-3.0 | active | app-management | DataBackup for Android 7.0+ |
| [Mangi-11/Eta](https://github.com/Mangi-11/Eta) | 3719 | Kotlin | GPL-3.0 | active | xposed-framework,terminal-shell,vendor-xiaomi,vendor-oplus | System-level Android AI Agent with direct OS access. / Android 系统级 AI Agent——越过沙盒，让模型访问底层A |
| [DP-Hridayan/aShellYou](https://github.com/DP-Hridayan/aShellYou) | 2803 | Kotlin | GPL-3.0 | active | root-solution,shizuku-binder,terminal-shell,theming | A material you designed app for your ADB needs |
| [Universal-Debloater-Alliance/universal-android-debloater-next-generation](https://github.com/Universal-Debloater-Alliance/universal-android-debloater-next-generation) | 10808 | Rust | GPL-3.0 | active | battery-charging,app-management,files,terminal-shell,privacy | Cross-platform GUI written in Rust using ADB to debloat non-rooted Android devices. Improv |
| [M66B/NetGuard](https://github.com/M66B/NetGuard) | 4091 | Java | GPL-3.0 | active | automation | A simple way to block access to the internet per app |
| [Hamza417/Inure](https://github.com/Hamza417/Inure) | 2040 | Kotlin | GPL-3.0 | active | shizuku-binder,systemui,app-management,terminal-shell,themin | An elegant and beautiful premium Android app manager with Root and Shizuku support, a buil |
| [Mygod/VPNHotspot](https://github.com/Mygod/VPNHotspot) | 6906 | Kotlin | Apache-2.0 | active | network | Share your VPN connection over hotspot or repeater! (root required) |
| [xfqwdsj/IAmNotADeveloper](https://github.com/xfqwdsj/IAmNotADeveloper) | 661 | Kotlin | MIT | active | xposed-framework | A Xposed module for hiding Android developer-related switches status. |
| [rushiranpise/Shizuku-Next](https://github.com/rushiranpise/Shizuku-Next) | 3865 | Kotlin | Apache-2.0 | active | shizuku-binder,terminal-shell | A feature-rich Shizuku fork with improved setup, reliability, UI, and additional start met |
| [PerformanC/ReZygisk](https://github.com/PerformanC/ReZygisk) | 4245 | C | AGPL-3.0 | active | root-solution,module-dev | Transparent implementation of Zygisk. |
| [sdex/ActivityManager](https://github.com/sdex/ActivityManager) | 1464 | Kotlin | Apache-2.0 | active | launcher-recents,app-management | Launch any application activity |
| [wxxsfxyzm/InstallerX-Revived](https://github.com/wxxsfxyzm/InstallerX-Revived) | 8064 | Kotlin | GPL-3.0 | active | shizuku-binder,app-management | More Expressive InstallerX ! |
| [pass-with-high-score/universal-installer](https://github.com/pass-with-high-score/universal-installer) | 1996 | Kotlin | GPL-3.0 | active | shizuku-binder,app-management | A modern Android app for installing and managing APK packages with split APK support, sile |
| [salvogiangri/KnoxPatch](https://github.com/salvogiangri/KnoxPatch) | 1565 | Kotlin | GPL-3.0 | active | root-solution,xposed-framework,vendor-samsung | LSPosed module to get Samsung apps/features working again in your rooted Galaxy device. |
| [pass-with-high-score/blockads-android](https://github.com/pass-with-high-score/blockads-android) | 3072 | Kotlin | GPL-3.0 | active | network,automation,privacy-security | Block ads system-wide on Android using local VPN-based DNS filtering. No root needed. No d |
| [thejaustin/ShizukuPlus](https://github.com/thejaustin/ShizukuPlus) | 2163 | Kotlin | Apache-2.0 | active | shizuku-binder,terminal-shell,vendor-samsung,theming | Shizuku+ brings Root/ADB/Dhizuku unification, a Plus API suite, OneUI/Android 16+ support, |
| [Tornaco/Thanox](https://github.com/Tornaco/Thanox) | 3412 | Java | Apache-2.0 | active | root-solution,privacy-security | I am thanos! 😈 👌 |
| [sameerasw/essentials](https://github.com/sameerasw/essentials) | 4275 | Kotlin | MIT | active | shizuku-binder,display,audio-media,privacy-security,vendor-s | Essential tools and mods for Android nerds |
| [d4rken-org/sdmaid-se](https://github.com/d4rken-org/sdmaid-se) | 8688 | Kotlin | GPL-3.0 | active | files,terminal-shell | SD Maid 2/SE is Android's most thorough cleaning tool. |
| [firerpa/lamda](https://github.com/firerpa/lamda) | 8832 | Python | MIT | active | root-solution,network,automation,terminal-shell | Android Full-Stack Device Control Platform: WebRTC/H.264 remote desktop, UI/OCR/image-matc |
| [twoone-3/AdGuardHomeForRoot](https://github.com/twoone-3/AdGuardHomeForRoot) | 1658 | C++ | MIT | active | root-solution,network,vendor-samsung | A module to easily execute AdGuardHome on Android |
| [AhmetCanArslan/ShizuWall](https://github.com/AhmetCanArslan/ShizuWall) | 2675 | Kotlin | GPL-3.0 | active | shizuku-binder,network,terminal-shell | Lightweight, no vpn firewall solution for Android 11+ |
| [XiaoTong6666/FuseHide](https://github.com/XiaoTong6666/FuseHide) | 572 | C++ | Apache-2.0 | active | root-solution,xposed-framework,files | An Xposed module for Android 12+ that hides standard storage paths within MediaProvider ba |
| [hxreborn/punch-hole-download-progress](https://github.com/hxreborn/punch-hole-download-progress) | 294 | Kotlin | GPL-3.0 | active | xposed-framework,camera-sensors | Xposed module that shows download progress as a ring around the camera cutout. |
| [HmnDev-Tech/shevery](https://github.com/HmnDev-Tech/shevery) | 1977 | Kotlin | Apache-2.0 | active | shizuku-binder,terminal-shell | Shevery - Modernized Android manager with Jetpack Compose, Material 3, and compatibility e |
| [Khh-vu/wifi-password-manager](https://github.com/Khh-vu/wifi-password-manager) | 362 | Kotlin | MIT | active | shizuku-binder,app-management,network | Simple app using Shizuku or root access to manage WiFi passwords |
| [Dr-TSNG/ZygiskNext](https://github.com/Dr-TSNG/ZygiskNext) | 11535 | C | ? | active | root-solution,module-dev | Standalone implementation of Zygisk |
| [cr1437/Shizako](https://github.com/cr1437/Shizako) | 314 | Kotlin | Apache-2.0 | active | shizuku-binder,app-management,automation,terminal-shell | 猫耳看板娘的系统权限助手：不 Root 也能用特权 API，兼容 Shizuku-API 生态（官方 SDK 应用零改动直连）/ A catgirl-mascot privileg |
| [suqi8/OShin](https://github.com/suqi8/OShin) | 1391 | Kotlin | AGPL-3.0 | active | systemui,statusbar-qs,display,launcher-recents,notification- | 一个专为ColorOS系统设计的辅助模块 |
| [JingMatrix/NeoZygisk](https://github.com/JingMatrix/NeoZygisk) | 2742 | C++ | GPL-3.0 | active | root-solution,automation,privacy-security | Zygote injection with ptrace |
| [neoblackxt/AnyWebView](https://github.com/neoblackxt/AnyWebView) | 354 | Java | MIT | active |  | Any WebView is OK! |
| [ravindu644/Droidspaces-OSS](https://github.com/ravindu644/Droidspaces-OSS) | 3734 | Kotlin | GPL-3.0 | active | root-solution,performance | A lightweight, LXC-like container runtime for Android and Linux. Run full Linux distributi |
| [1812z/HyperIsland](https://github.com/1812z/HyperIsland) | 727 | Kotlin | GPL-3.0 | active | xposed-framework,vendor-xiaomi | HyperOS  Dynamic  Island Enhancer |
| [Eynnzerr/TelemetryCleaner](https://github.com/Eynnzerr/TelemetryCleaner) | 10265 | Kotlin | MIT | active | shizuku-binder | 基于 Shizuku 免 Root 清除国产安卓 SystemHelper、RegService 等系统预装隐私数据收集模块 |
| [BuSung-dev/Root-My-Galaxy](https://github.com/BuSung-dev/Root-My-Galaxy) | 1755 | Kotlin | Apache-2.0 | active | root-solution,app-management,vendor-samsung | KSU installer for supported Samsung Galaxy firmware with CVE-2026-43499 |
| [MonwF/customiuizer](https://github.com/MonwF/customiuizer) | 1545 | Java | GPL-3.0 | active | xposed-framework,systemui,statusbar-qs,launcher-recents,vend | Pengeek(米客) |
| [Kin69/Athena](https://github.com/Kin69/Athena) | 763 | Kotlin | GPL-3.0 | active | shizuku-binder,network,privacy-security,theming | Athena is a Material You (Material 3) firewall and ad blocker that works seamlessly on bot |
| [andreknieriem/open-headunit](https://github.com/andreknieriem/open-headunit) | 3814 | Kotlin | AGPL-3.0 | active | network | Headunit App for displaying Android Auto and Apple CarPlay |
| [LSPosed/CorePatch](https://github.com/LSPosed/CorePatch) | 3718 | Kotlin | ? | active | xposed-framework,app-management | Disable signature verification For Android |
| [hxreborn/cleanshare](https://github.com/hxreborn/cleanshare) | 143 | Kotlin | GPL-3.0 | active | xposed-framework,privacy-security | Xposed module that removes Direct Share's suggested contact/conversation shortcuts from An |
| [bindhosts/bindhosts](https://github.com/bindhosts/bindhosts) | 1606 | JavaScript | WTFPL | active | root-solution,input-keys,network,module-dev | Systemless hosts for APatch / KernelSU / Magisk |
| [BugeStudioTeam/Buge-App-Manager](https://github.com/BugeStudioTeam/Buge-App-Manager) | 402 | Kotlin | GPL-3.0 | active | shizuku-binder,app-management,terminal-shell,privacy-securit | Buge App Manager is a powerful Android tool for app and permission management, requiring S |
| [fankes/ColorOSNotifyIcon](https://github.com/fankes/ColorOSNotifyIcon) | 318 | Kotlin | AGPL-3.0 | active | xposed-framework,launcher-recents,notification-lock,vendor-o | Optimize notification icons for ColorOS and adapt to stock notification icon specification |
| [tomakino/lyricon](https://github.com/tomakino/lyricon) | 891 | Kotlin | Apache-2.0 | active | systemui,statusbar-qs | 为 Android 系统扩展状态栏歌词显示功能的增强工具 |
| [niki914/zafiro](https://github.com/niki914/zafiro) | 429 | Kotlin | MIT | active | xposed-framework,shizuku-binder,automation,terminal-shell | BYOK AI Agent on Android - Phone/Browser-Use · JIT Xposed Patching · Shell · SSH · Python  |
| [hxreborn/remember-my-sort](https://github.com/hxreborn/remember-my-sort) | 121 | Kotlin | GPL-3.0 | active | xposed-framework,files,terminal-shell | An Xposed module that forces the native Android file picker to remember your sorting prefe |
| [chenxiaolong/BCR](https://github.com/chenxiaolong/BCR) | 3002 | Kotlin | GPL-3.0 | active |  | A Basic Call Recorder for rooted Android devices |
| [hxreborn/biometric-bypass](https://github.com/hxreborn/biometric-bypass) | 166 | Kotlin | MIT | active | xposed-framework,systemui | A simple Xposed module based on LSPosed's Modern Xposed API, that fast-forwards face unloc |
| [DHD2280/Oxygen-Customizer](https://github.com/DHD2280/Oxygen-Customizer) | 460 | Java | GPL-3.0 | active | vendor-samsung,vendor-oplus | Customize Oxygen OS |
| [binarynoise/XposedModulets](https://github.com/binarynoise/XposedModulets) | 226 | Kotlin | EUPL-1.2 | active | display | A collection of small Xposed Modules. |
| [XiaoTong6666/Sui](https://github.com/XiaoTong6666/Sui) | 883 | Java | GPL-3.0 | active | root-solution,shizuku-binder | Modern super user interface implementation on Android. |
| [SanmerApps/PI](https://github.com/SanmerApps/PI) | 709 | Kotlin | MIT | active | shizuku-binder,app-management | PackageInstaller |
| [Fanju6/NetProxy-Magisk](https://github.com/Fanju6/NetProxy-Magisk) | 1559 | Kotlin | GPL-3.0 | active | root-solution,network | Based on the sing-box core, this Android proxy module supports one-click start/stop of tra |
| [dorumrr/privacyFlip](https://github.com/dorumrr/privacyFlip) | 349 | Kotlin | MIT | active | privacy-security,camera-sensors | Stop leaking data and being tracked when your phone is locked. Automatic lock/unlock priva |
| [zalexdev/strykerapp](https://github.com/zalexdev/strykerapp) | 2430 | Java | GPL-3.0 | active | network | Magic tool for pentest from your android device! |
| [Foxlape/GhostMode](https://github.com/Foxlape/GhostMode) | 336 | Kotlin | Apache-2.0 | active | root-solution,shizuku-binder | Turn your Android device 'unavailable' for incoming calls while keeping LTE/5G mobile data |
| [MMRLApp/WebUI-X-Portable](https://github.com/MMRLApp/WebUI-X-Portable) | 744 | Kotlin | GPL-3.0 | active | root-solution,network,terminal-shell,module-dev | WebUI X from MMRL but portable! |
| [taamarin/box_for_magisk](https://github.com/taamarin/box_for_magisk) | 2549 | Shell | GPL-3.0 | active | root-solution,network,terminal-shell | Transparent Proxy for Android(root)  |
| [daisukiKaffuChino/RebootNya](https://github.com/daisukiKaffuChino/RebootNya) | 314 | Kotlin | Apache-2.0 | active | shizuku-binder,terminal-shell | RebootNya is a simple yet advanced reboot utility that supports both Root and Shizuku! |
| [Xposed-Modules-Repo/com.github.dan.nostoragerestrict](https://github.com/Xposed-Modules-Repo/com.github.dan.nostoragerestrict) | 546 | Java | GPL-3.0 | active | files | NoStorageRestrict |
| [ELowry/DNSToggle](https://github.com/ELowry/DNSToggle) | 191 | Kotlin | MIT | active | shizuku-binder,systemui,statusbar-qs,network,automation | A small Android app to easily toggle Private DNS through Quick Settings |
| [CHIZI-0618/box4magisk](https://github.com/CHIZI-0618/box4magisk) | 1925 | Shell | GPL-3.0 | active | root-solution,network | Use sing-box, clash, v2ray, xray tunnel proxy on Android devices. |
| [Andrea-lyz/ColorOS-Live-Lyrics-Bridge](https://github.com/Andrea-lyz/ColorOS-Live-Lyrics-Bridge) | 238 | Java | Apache-2.0 | active | display,vendor-oplus | 把受支持音乐播放器的时间轴歌词桥接到 ColorOS/OPlus 锁屏岛-锁屏歌词管线 |
| [kooritea/fcmfix](https://github.com/kooritea/fcmfix) | 1687 | Java | MIT | active |  | [xposed]让fcm唤醒已完全停止的应用 |
| [bmax121/KernelPatch](https://github.com/bmax121/KernelPatch) | 1640 | C | GPL-2.0 | active | root-solution | Patching and hooking the Linux kernel with only a stripped Linux kernel image. |
| [HowieHChen/XiaomiHelper](https://github.com/HowieHChen/XiaomiHelper) | 391 | Kotlin | GPL-3.0 | active | vendor-xiaomi,custom-rom | No description or website provided. |
| [Rem01Gaming/encore](https://github.com/Rem01Gaming/encore) | 550 | C++ | Apache-2.0 | active | root-solution,performance | Special performance module for your device |
| [tophtab/lsp-store](https://github.com/tophtab/lsp-store) | 137 | Kotlin | Apache-2.0 | active | xposed-framework | LSPosed 模块的更新与浏览工具 · An updater and browser for LSPosed modules |
| [1hakr/AnExplorer](https://github.com/1hakr/AnExplorer) | 2079 | Java | Apache-2.0 | maintained | files,vendor-pixel-aosp | 📁 Another Android Explorer ( File Manager ) is an All-in-One Open source file manager. AnE |
| [FxxkLocation/Github-direct](https://github.com/FxxkLocation/Github-direct) | 81 | Kotlin | Apache-2.0 | active | root-solution,xposed-framework,network,automation | Android Root/LSPosed networking module with fail-open DNS/TLS routing, IPv4/IPv6 support,  |
| [ColdP/HyperChanger](https://github.com/ColdP/HyperChanger) | 574 | Kotlin | AGPL-3.0 | active | xposed-framework,systemui,display,notification-lock,performa | HyperChanger: The original LSPosed module for Xiaomi HyperOS 4 customization. Tweak Contro |
| [kerneldroid/Nightzuku](https://github.com/kerneldroid/Nightzuku) | 404 | Kotlin | Apache-2.0 | active | shizuku-binder,terminal-shell | Shizuku fork with Material 3 Expressive and Android SDK 37 updates |
| [wesmar/wsa-next](https://github.com/wesmar/wsa-next) | 2203 | C++ | MIT | active | root-solution,input-keys,app-management,files,vendor-pixel-a | WSA-Next: Android 15 for WSA on Windows 11, Windows 10 and ARM64, built from AOSP with Goo |
| [RohitKushvaha01/TaskManager](https://github.com/RohitKushvaha01/TaskManager) | 753 | C++ | Apache-2.0 | active | shizuku-binder,performance | A Task Manager for android |
| [kitsumed/ShizuCallRecorder](https://github.com/kitsumed/ShizuCallRecorder) | 2374 | Kotlin | GPL-3.0 | active | shizuku-binder,terminal-shell,privacy-security | ShizuCallRecorder empowers ADB through Shizuku to record phone calls on non-rooted device! |
| [etchdroid/etchdroid](https://github.com/etchdroid/etchdroid) | 3695 | Kotlin | GPL-3.0 | active | files | An application to write OS images to USB drives and more, on Android, no root required. |
| [sunilpaulmathew/De-Bloater](https://github.com/sunilpaulmathew/De-Bloater) | 820 | Java | GPL-3.0 | maintained | root-solution,app-management | An application using the power of Magisk to debloat unwanted system apps! |
| [RoutineMiku/apkstart](https://github.com/RoutineMiku/apkstart) | 12878 | JavaScript | MIT | active | window-multitask,app-management | Windows 上的安卓应用运行器：双击 APK 即装，应用以独立窗口与桌面图标运行，自持 QEMU 运行时 |
| [hxreborn/discover-ads-filter](https://github.com/hxreborn/discover-ads-filter) | 63 | Kotlin | GPL-3.0 | active | xposed-framework,display,launcher-recents,network,vendor-pix | Xposed module that removes ads, sponsored cards and clickbait from Google Discover. |
| [juren233/HyperLyrics-Enhanced](https://github.com/juren233/HyperLyrics-Enhanced) | 158 | Kotlin | GPL-3.0 | active | xposed-framework,display,notification-lock,aod-widget,audio- | 为小米 HyperOS 设备打造的超级岛/息屏歌词显示 Lsposed 模块，也提供安卓通用的 Apple Music 体验优化。/ An LSPosed module that  |
| [tomakino/LyricProvider](https://github.com/tomakino/LyricProvider) | 446 | Kotlin | Apache-2.0 | active |  | 收集各平台歌词，转换为统一协议 |
| [DSH-APP/DSHA](https://github.com/DSH-APP/DSHA) | 4001 | Java | MIT | active | shizuku-binder,launcher-recents,terminal-shell,module-dev | 免 ROOT 免 Termux，在手机上跑 DeepSeek Harness。完整 Ubuntu 环境 + proroot 零 ptrace 开销 · AI 输出实时上屏 · AD |
| [ybblab/Jiumi](https://github.com/ybblab/Jiumi) | 3167 | Kotlin | Apache-2.0 | active | shizuku-binder,app-management,network,privacy-security | 揪咪 Jiumi：开源安卓应用行为监测与管理 App，查看权限访问和网络活动。Android app activity & privacy monitor. No root req |
| [hxreborn/playstore-adblock](https://github.com/hxreborn/playstore-adblock) | 156 | Kotlin | GPL-3.0 | active | xposed-framework,network,vendor-pixel-aosp | LSPosed/Xposed module that removes ads, sponsored apps, and promoted recommendations from  |
| [rddmwmddr/android-ad-cleaner](https://github.com/rddmwmddr/android-ad-cleaner) | 9791 | Python | MIT | active | app-management,terminal-shell,vendor-xiaomi,vendor-oplus | 关掉国产安卓手机系统里的广告、热搜、资讯推荐和营销推送。不 root，可还原，支持 AI 智能体一键执行。 |
| [limczhh/HyperLyric](https://github.com/limczhh/HyperLyric) | 382 | Kotlin | GPL-3.0 | active | systemui,statusbar-qs,audio-media,vendor-xiaomi | 为小米设备带来系统级歌词的 Xposed 模块 |
| [axel358/smartdock](https://github.com/axel358/smartdock) | 1509 | Kotlin | GPL-3.0 | maintained | window-multitask,launcher-recents | A user-friendly desktop mode launcher that offers a modern and customizable user interface |
| [MiForge/MiUnlockTool](https://github.com/MiForge/MiUnlockTool) | 1693 | Python | Apache-2.0 | active | terminal-shell,vendor-xiaomi | MiUnlockTool developed to retrieve encryptData(token) for Xiaomi devices for unlocking boo |
| [badabing2005/PixelFlasher](https://github.com/badabing2005/PixelFlasher) | 2380 | Python | GPL-3.0 | active | root-solution,terminal-shell,vendor-pixel-aosp,custom-rom | Pixel™ phone flashing GUI utility with features. |
| [2b-zipper/Knot](https://github.com/2b-zipper/Knot) | 184 | Java | GPL-3.0 | active | xposed-framework,notification-lock,privacy-security | Knot - Xposed module for LINE |
| [ys1231/MoveCertificate](https://github.com/ys1231/MoveCertificate) | 2057 | TypeScript | Apache-2.0 | active | root-solution | 支持Android7-17移动证书，兼容magiskv20.4+/kernelsu/APatch, Support Android7-17, compatible with mag |
| [qpst4/XGesture](https://github.com/qpst4/XGesture) | 450 | Kotlin | AGPL-3.0 | active | xposed-framework,shizuku-binder,navbar-gesture,window-multit | The ultimate open-source Android gesture & one-hand navigation suite. An all-in-one OHO+ ( |
| [T31n/Geto](https://github.com/T31n/Geto) | 1429 | Kotlin | GPL-3.0 | active | shizuku-binder | Apply device settings to your apps. |
| [LyraVoid/FolkPatch](https://github.com/LyraVoid/FolkPatch) | 1381 | Kotlin | GPL-3.0 | active | root-solution | Root access to the kernel can be achieved simply by patching the Boot partition for reflas |
| [xLexip/Adaptive-Theme](https://github.com/xLexip/Adaptive-Theme) | 343 | Kotlin | GPL-3.0 | active | shizuku-binder,systemui,display,notification-lock,aod-widget | 💡 Auto dark mode based on ambient light sensor for Android. |
| [MustardChef/WSABuilds](https://github.com/MustardChef/WSABuilds) | 19385 | Python | AGPL-3.0 | active | root-solution,vendor-pixel-aosp | Run Windows Subsystem For Android on your Windows 10 and Windows 11 PC using prebuilt bina |
| [Tools-cx-app/meta-magic_mount-rs](https://github.com/Tools-cx-app/meta-magic_mount-rs) | 678 | Rust | GPL-3.0 | active | root-solution,module-dev,theming | An implementation of a metamodule using Magic Mount, Based on MKSU, Template is from meta- |
| [univers629/XMillet](https://github.com/univers629/XMillet) | 131 | Kotlin | GPL-3.0 | active | xposed-framework,app-management,automation,vendor-xiaomi | 小米墓碑机制Millet的增强模块 |
| [Chimioo/InxLocker](https://github.com/Chimioo/InxLocker) | 1239 | Kotlin | GPL-3.0 | active | app-management | Xposed-based Installer Locker for Android |
| [silverpoetry/HyperEars](https://github.com/silverpoetry/HyperEars) | 154 | Kotlin | GPL-3.0 | active | xposed-framework,battery-charging,vendor-samsung,vendor-xiao | Third-party Bluetooth headset integration for Xiaomi HyperOS and MiLink |
| [d4rken-org/porter](https://github.com/d4rken-org/porter) | 437 | Kotlin | Apache-2.0 | active | shizuku-binder,terminal-shell | ADB access for your apps. A minimal, maintained Shizuku fork. |
| [parallelcc/MiCTS](https://github.com/parallelcc/MiCTS) | 1746 | Kotlin | GPL-3.0 | active | automation,vendor-pixel-aosp | Trigger Circle to Search on any Android 9–16 device |
| [trinadhthatakula/Thor](https://github.com/trinadhthatakula/Thor) | 706 | Kotlin | GPL-3.0 | active | shizuku-binder,app-management | Thor - Android App Manager and App Installer utility |
| [bk138/droidVNC-NG](https://github.com/bk138/droidVNC-NG) | 2485 | Java | GPL-2.0 | active |  | Android VNC remote desktop server for local networks |
| [polodarb/GMS-Flags-Reborn](https://github.com/polodarb/GMS-Flags-Reborn) | 193 | Kotlin | Apache-2.0 | active | xposed-framework,vendor-pixel-aosp | Android root/Xposed app for browsing and overriding Google's hidden Phenotype flags. Succe |
| [Arora-Sir/DarQ-Reborn](https://github.com/Arora-Sir/DarQ-Reborn) | 154 | Kotlin | Apache-2.0 | active | xposed-framework,shizuku-binder,systemui,display,automation, | Selectable per-app Force Dark theme enabler for Android 10+ using Shizuku or Root. Feature |
| [leohearts/AlternativeUnlockXposed](https://github.com/leohearts/AlternativeUnlockXposed) | 218 | Kotlin | AGPL-3.0 | active | notification-lock,privacy-security | Unlock your Android phone with an alternative PIN, and run any root command when you enter |
| [RookieEnough/Orion-Store](https://github.com/RookieEnough/Orion-Store) | 4869 | Kotlin | GPL-3.0 | active | root-solution,shizuku-binder | The ultimate home for Open Source and Cleaned apps. OrionStore offers instant access to ha |
| [maxsteeel/nomount](https://github.com/maxsteeel/nomount) | 852 | C | GPL-3.0 | active | files,automation,privacy-security,module-dev | NoMount is a VFS (Virtual File System) path redirection framework for Android kernels. |
| [hxreborn/amznkiller](https://github.com/hxreborn/amznkiller) | 103 | Kotlin | GPL-3.0 | active | xposed-framework,network | Xposed module that hides sponsored content and ads in the Amazon Shopping app. |
| [aunchagaonkar/NetworkSwitch](https://github.com/aunchagaonkar/NetworkSwitch) | 519 | Kotlin | GPL-3.0 | active | shizuku-binder,network | One-tap network switching for Android |
| [reveny/Android-Native-Root-Detector](https://github.com/reveny/Android-Native-Root-Detector) | 1451 | Kotlin | MIT | maintained | terminal-shell | A tool to detect root on android |
| [fankes/MIUINativeNotifyIcon](https://github.com/fankes/MIUINativeNotifyIcon) | 576 | Kotlin | AGPL-3.0 | active | xposed-framework,launcher-recents,notification-lock,vendor-x | Fix the stock notification bar icon function abandoned by the HyperOS/MIUI development tea |
| [Zennmn/AM-plus-plus](https://github.com/Zennmn/AM-plus-plus) | 504 | Kotlin | GPL-3.0 | active | xposed-framework,audio-media | Apple Music 增强模块 |
| [hddq/restoid](https://github.com/hddq/restoid) | 253 | Kotlin | GPL-3.0 | active | root-solution,app-management,files | All-in-one encrypted, deduplicated Android data backup powered by restic |
| [timschneeb/ShizuStore](https://github.com/timschneeb/ShizuStore) | 884 | Kotlin | GPL-3.0 | active | shizuku-binder | Curated app store for Shizuku apps. Based on my awesome-shizuku list and installs APKs str |
| [lllucccian/Deekseep](https://github.com/lllucccian/Deekseep) | 483 | Java | GPL-3.0 | active | xposed-framework,terminal-shell,vendor-pixel-aosp | Deekseep LSPosed: multi-API Xposed module for DeepSeek Android; Mainland 2.2.2/2.3.0 and G |
| [DUpdateSystem/UpgradeAll](https://github.com/DUpdateSystem/UpgradeAll) | 1368 | Kotlin | GPL-3.0 | active | root-solution | Check updates for Android apps, Magisk modules and more! |
| [timschneeb/awesome-shizuku](https://github.com/timschneeb/awesome-shizuku) | 11294 | Python | NOASSERTION | active | shizuku-binder,terminal-shell | Curated list of awesome Android apps making use of Shizuku |
| [Smooth-E/wireless-adb-switch](https://github.com/Smooth-E/wireless-adb-switch) | 696 | Kotlin | GPL-3.0 | active | systemui,statusbar-qs,aod-widget,terminal-shell | An app that allows you to switch Android's Wireless Debugging feature on and off quickly.  |
| [YasserNull/shappky](https://github.com/YasserNull/shappky) | 680 | Kotlin | GPL-3.0 | active | shizuku-binder,performance | A simple app to boost performance by stopping background apps, relying on Root/Shizuku per |
| [Mahmud0808/PixelLauncherEnhanced](https://github.com/Mahmud0808/PixelLauncherEnhanced) | 665 | Kotlin | GPL-3.0 | active | display,launcher-recents,vendor-pixel-aosp | An Xposed module to unleash the full potential of your launcher! |
| [KitsunePie/AppErrorTracker](https://github.com/KitsunePie/AppErrorTracker) | 750 | Kotlin | AGPL-3.0 | active | xposed-framework,privacy-security | Track app errors in the system. |
| [ZG089/Re-Malwack](https://github.com/ZG089/Re-Malwack) | 523 | C | GPL-3.0 | active | root-solution,network,privacy-security | A fully-fledged adblock root/no-root suite. Contains all your needs ✨ |
| [fynks/awesome-temporary-root](https://github.com/fynks/awesome-temporary-root) | 360 | TypeScript | MIT | active | root-solution | Temporary root on a locked Android bootloader - curated loaders, devices, and modules for  |
| [hxreborn/gboard-material-expressive-black](https://github.com/hxreborn/gboard-material-expressive-black) | 42 | Kotlin | MIT | active | xposed-framework,systemui,theming | Enables pitch black Gboard background on Android 16 dynamic theme |
| [ByteJuno/fcmfix-coloros](https://github.com/ByteJuno/fcmfix-coloros) | 171 | Java | MIT | active | xposed-framework,vendor-oplus,vendor-pixel-aosp,custom-rom | LSPosed module fixing blocked Google FCM push notifications on China-ROM ColorOS 16 / 17 / |
| [legendsayantan/ShizuTools](https://github.com/legendsayantan/ShizuTools) | 2736 | Kotlin | GPL-3.0 | active | shizuku-binder,audio-media,app-management,terminal-shell | Contains many tools to control android system via shizuku. |
| [WSTxda/Google-Shortcuts-Launcher](https://github.com/WSTxda/Google-Shortcuts-Launcher) | 744 | Kotlin | GPL-3.0 | active | launcher-recents,audio-media,vendor-pixel-aosp | Easily access essential Google apps features directly from your launcher app drawer. |
| [evdenis/adb_root](https://github.com/evdenis/adb_root) | 509 | Shell | GPL-2.0 | active | root-solution,terminal-shell | Magisk Module that allows you to run "adb root". Android 10 only. Probably will work with  |
| [tanujnotes/Olauncher](https://github.com/tanujnotes/Olauncher) | 4070 | Kotlin | GPL-3.0 | active | display,launcher-recents,theming | Minimal AF Launcher for Android. Reduce your screen time. Daily wallpapers. |
| [KiminonawaResa/HyperLight](https://github.com/KiminonawaResa/HyperLight) | 1105 | Java | ? | active | systemui,launcher-recents,notification-lock,vendor-xiaomi | Light up your HyperOS |
| [ghorbelhamdi/buddy-android](https://github.com/ghorbelhamdi/buddy-android) | 547 | Java | Apache-2.0 | active | display,window-multitask,automation,terminal-shell | Android AI assistant in a floating bubble: Claude Code, Codex, OpenCode, Gemini (Antigravi |
| [symbuzzer/livebootmodule](https://github.com/symbuzzer/livebootmodule) | 475 | Shell | GPL-3.0 | active | root-solution | A Magisk, KernelSU and APatch module that enables unix-style (verbose) boot animation for  |
| [the-marox/HyperDesktopUnlock](https://github.com/the-marox/HyperDesktopUnlock) | 37 | Java | MIT | active | xposed-framework,systemui,statusbar-qs,display,terminal-shel | LSPosed module that unlocks Android 17's desktop mode on an external monitor for Xiaomi Hy |
| [iTXTech/Daedalus](https://github.com/iTXTech/Daedalus) | 1464 | Java | GPL-3.0 | active | network | No root required Android DNS modifier and Hosts/DNSMasq resolver. |
| [The412Banner/Bannerlator](https://github.com/The412Banner/Bannerlator) | 645 | Kotlin | GPL-3.0 | active | performance | Bannerlator — run Windows PC games and apps on Android (Wine + Box64/86). A personal, comm |
| [tejado/android-usb-gadget](https://github.com/tejado/android-usb-gadget) | 1146 | Kotlin | GPL-3.0 | active |  | Convert your Android phone to any USB device you like! USB Gadget Tool allows you to creat |
| [EXALAB/AnLinux-Adfree](https://github.com/EXALAB/AnLinux-Adfree) | 636 | Java | Apache-2.0 | active | terminal-shell | AnLinux, Ad free version. |
| [ciddwd/overlay-translator](https://github.com/ciddwd/overlay-translator) | 1580 | Kotlin | Apache-2.0 | active | shizuku-binder,display,theming | 无需 ROOT 的开源 Android 屏幕实时翻译工具，适合游戏、视觉小说和漫画。支持端侧与云端 OCR、离线 LLM、多种翻译服务和文字朗读（TTS），译文可直接显示在画面上。 |
| [JiGuroLGC/BetterVia](https://github.com/JiGuroLGC/BetterVia) | 1574 | JavaScript | ? | active | xposed-framework,privacy-security | 让Via变得更好 / Make Via Better |
| [RBN-Apps/Quick-Tile-Settings](https://github.com/RBN-Apps/Quick-Tile-Settings) | 492 | Kotlin | GPL-3.0 | active | systemui,statusbar-qs,network | An Android app that supplies Quick Settings tiles for toggling system preferences. It curr |
| [Rouyashiki/YukiZygisk](https://github.com/Rouyashiki/YukiZygisk) | 216 | C++ | Apache-2.0 | active | root-solution,terminal-shell,module-dev | A new kernel-level Zygisk implementation designed to explore better, cleaner, and more fle |
| [jackwener/DSH-Android](https://github.com/jackwener/DSH-Android) | 1218 | Kotlin | Apache-2.0 | active | shizuku-binder,app-management,terminal-shell | 免 ROOT 免 Termux，一个 APK 在安卓手机上跑 DeepSeek Harness。引擎内嵌 App 进程 · 读屏操作 App · 改系统设置 · 定时/条件自动化  |
| [mikropsoft/StevenBlock](https://github.com/mikropsoft/StevenBlock) | 334 | Shell | GPL-2.0 | active | root-solution,network | 🚫 Advanced Ad-Blocking Module for Android / Compatible with Magisk, KernelSU, and APatch 🔒 |
| [Arian04/android-hid-client](https://github.com/Arian04/android-hid-client) | 470 | Kotlin | GPL-3.0 | active |  | Android app that allows you to use your phone as a keyboard and mouse WITHOUT any software |
| [hxreborn/biometric-app-lock](https://github.com/hxreborn/biometric-app-lock) | 74 | Kotlin | GPL-3.0 | active | xposed-framework | An Xposed module to lock apps behind biometric authentication |
| [sampple-korea/dynamicisland](https://github.com/sampple-korea/dynamicisland) | 104 | Java | MIT | active | xposed-framework,systemui,audio-media,vendor-samsung | A Dynamic Island for Samsung One UI (LSPosed module) |
| [cxOrz/anywhere](https://github.com/cxOrz/anywhere) | 230 | Java | GPL-3.0 | active | root-solution,xposed-framework,camera-sensors | 安卓虚拟定位，基础位置模拟无须 root；可在 LSPosed 中启用模块，以获得全部特性 |
| [HSSkyBoy/NyaZygisk](https://github.com/HSSkyBoy/NyaZygisk) | 577 | C++ | GPL-3.0 | active | root-solution,vendor-xiaomi,module-dev | Zygote injection with ptrace |
| [buffcow/Hyper5GSwitch](https://github.com/buffcow/Hyper5GSwitch) | 39 | Kotlin | Apache-2.0 | active | network,vendor-xiaomi | 在移动网络面板中添加 5G 开关，仅适用于支持5G网络并搭载 HyperOS 的设备 |
| [hang666/JustTrustMePro](https://github.com/hang666/JustTrustMePro) | 195 | Kotlin | MIT | active |  | An xposed module that disables SSL certificate checking for the purposes of auditing an ap |
| [wlmosv-png/wpaforge](https://github.com/wlmosv-png/wpaforge) | 244 | Java | Apache-2.0 | active | network | WPA/WPA2 密码审计与破解：现场派生候选、逐条真实关联验证；含 WPS、局域网侦察、漏洞利用台、离线校验。需 Root。 / WPA/WPA2 audit & crackin |
| [ukriu/HyperUnlocked](https://github.com/ukriu/HyperUnlocked) | 301 | Shell | GPL-3.0 | active | root-solution,display,vendor-xiaomi,camera-sensors | A Magisk/KernelSU/APatch module to unlock high-end features on all Xiaomi devices. |
| [hxreborn/PixelInjector](https://github.com/hxreborn/PixelInjector) | 53 | Kotlin | GPL-3.0 | active | root-solution,xposed-framework,systemui,statusbar-qs,launche | Opinionated Xposed module of some tweaks, specially for Pixel phones so I can avoid having |
| [nining377/dolby_beta](https://github.com/nining377/dolby_beta) | 4274 | Java | MIT | stale |  | 杜比大喇叭的β版迎来了重大的革新，合并了UnblockMusic Pro的所有功能且更加强大，同时UnblockMusicPro_Xposed项目将会停止维护，让我们欢送这位老朋友 |
| [7723mod/NPatch](https://github.com/7723mod/NPatch) | 3028 | Kotlin | GPL-3.0 | active |  | NPatch是一个复刻自LSPatch，以LSPosed为基础的免root的Xposed框架 |
| [Keinta15/Magisk-iOS-Emoji](https://github.com/Keinta15/Magisk-iOS-Emoji) | 422 | Shell | MIT | active | root-solution,theming | Systemlessly replaces emoji font with iOS Emoji  |
| [hao1196561270/MiFitnessAdAway](https://github.com/hao1196561270/MiFitnessAdAway) | 46 | Java | Apache-2.0 | active | xposed-framework,vendor-xiaomi | 小米运动健康 / Mi Fitness（com.mi.health · com.xiaomi.wearable）去广告 LSPosed 模块：按页面清除推广卡与弹窗，内置 16 开 |
| [bileizhen/XBlocker](https://github.com/bileizhen/XBlocker) | 57 | Kotlin | MIT | active | xposed-framework | LSPosed module filtering spam replies in the Android X client (Miuix + Compose UI) |
| [adil192/no_more_background](https://github.com/adil192/no_more_background) | 411 | Dart | GPL-3.0 | active | shizuku-binder,app-management,terminal-shell,privacy-securit | A fire-and-forget program to stop Android apps from running in the background. |
| [j-hc/ih8SecureLock](https://github.com/j-hc/ih8SecureLock) | 232 | C++ | Apache-2.0 | active | root-solution | Prevent apps from blocking and listening to your screenshots with Zygisk |
| [kaduvert/AClipBoardManager](https://github.com/kaduvert/AClipBoardManager) | 17 | Kotlin | CC0-1.0 | active | root-solution,xposed-framework,privacy-security | Android ClipBoard Manager using LSPosed / Magisk. generated by AI |
| [MiCode/Xiaomi_Kernel_OpenSource](https://github.com/MiCode/Xiaomi_Kernel_OpenSource) | 10020 |  | ? | active | vendor-xiaomi | Xiaomi Mobile Phone Kernel OpenSource |
| [roro2239/Stellar](https://github.com/roro2239/Stellar) | 2241 | Kotlin | MPL-2.0 | active | shizuku-binder | Another Shizuku impl |
| [man15h/tellyscope](https://github.com/man15h/tellyscope) | 2815 | Kotlin | GPL-3.0 | active | performance,app-management,files,terminal-shell,privacy-secu | The ultimate Google TV, Android TV and Fire TV companion app. Debloat, cast, sideload apps |
| [GAME-OVER-op/ZDT-D](https://github.com/GAME-OVER-op/ZDT-D) | 312 | Kotlin | GPL-3.0 | active | root-solution,display,network,automation | ZDT-D, Bypassing Internet blocks. |
| [lujinxin/NeXtep](https://github.com/lujinxin/NeXtep) | 218 | Kotlin | Apache-2.0 | active | vendor-oplus | NeXtep is a modern Android multitasking workspace that brings a main app and multiple side |
| [palincat/gama](https://github.com/palincat/gama) | 491 | Kotlin | MIT | active | shizuku-binder,performance | Graphics API Manager for Android (GAMA) |
| [agents-io/PokeClaw](https://github.com/agents-io/PokeClaw) | 1201 | Kotlin | Apache-2.0 | active | automation | PokeClaw (PocketClaw) — first on-device AI that controls your Android phone. Gemma 4, no c |
| [soranerai/vpnhide_next](https://github.com/soranerai/vpnhide_next) | 133 | Kotlin | MIT | active | xposed-framework,network,privacy-security | VPNHide Next (VPNHide with many improvements) |
| [pwnlogs/cert-fixer](https://github.com/pwnlogs/cert-fixer) | 299 | Shell | MIT | active | root-solution | Cert-Fixer is a Magisk module that copies all the user certificates to system certificate  |
| [Hepolise/VolumeKeyTrackControlModule](https://github.com/Hepolise/VolumeKeyTrackControlModule) | 90 | Kotlin | GPL-3.0 | active | audio-media | An Xposed module that allows to skip and play/pause track with volume keys |
| [lzghzr/APatch_kpm](https://github.com/lzghzr/APatch_kpm) | 457 | C | GPL-2.0 | active | root-solution | some APatch modules |
| [LIghtJUNction/MagicNet](https://github.com/LIghtJUNction/MagicNet) | 253 | Python | MIT | active | root-solution,network,automation | Rooted Android networking and traffic routing with sing-box, per-app rules, DNS and Tailsc |
| [Liliya2727/AZenith](https://github.com/Liliya2727/AZenith) | 159 | Kotlin | Apache-2.0 | active | root-solution,performance,vendor-samsung,theming | A Dynamic Performance Module to tweak gaming experience while keeping user preferences |
| [0penPublic/onHit](https://github.com/0penPublic/onHit) | 88 | Kotlin | GPL-2.0 | active | xposed-framework,automation,camera-sensors | Trigger Android NFC events without a physical tag by Xposed. |
| [Drsexo/Frosty](https://github.com/Drsexo/Frosty) | 317 | Shell | GPL-3.0 | active | root-solution,battery-charging,vendor-pixel-aosp | Advanced Magisk/KSU/APatch module to enhance battery saving and stop Google services drain |
| [OnyxZygisk/OnyxZygisk](https://github.com/OnyxZygisk/OnyxZygisk) | 177 | C++ | AGPL-3.0 | active | root-solution,module-dev | Zygote injection via ptrace - Zygisk API for APatch/KernelSU/Magisk, with FN (Functional N |
| [techjarves/Mobile-Harness](https://github.com/techjarves/Mobile-Harness) | 1115 | Kotlin | MIT | active | files | Claude Code on Android:  AI-powered mobile coding IDE for Android — chat with a coding age |
| [oenderg/OnePlusPlusLauncher](https://github.com/oenderg/OnePlusPlusLauncher) | 54 | Kotlin | AGPL-3.0 | active | xposed-framework,launcher-recents,vendor-oplus | OnePlusPlusLauncher /⚡ An XPosed module for the System Launcher on OnePlus' OxygenOS, prov |
| [VeryBaaad/ZNNext](https://github.com/VeryBaaad/ZNNext) | 137 | Rust | GPL-3.0 | active | root-solution | A from-scratch, standalone implementation of the Zygisk Next API |
| [Dr-TSNG/altdb](https://github.com/Dr-TSNG/altdb) | 119 | Rust | Apache-2.0 | active | root-solution,network,terminal-shell,module-dev | A KernelSU module that provides alternative adb server over local network |
| [Asterisk4Magisk/AsteriskNG](https://github.com/Asterisk4Magisk/AsteriskNG) | 338 | Kotlin | GPL-3.0 | active | network | Android Xray GUI client. |
| [Asterisk4Magisk/AsteriskMETA](https://github.com/Asterisk4Magisk/AsteriskMETA) | 318 | Kotlin | GPL-3.0 | active | network | Android Mihomo/Meow GUI client. |
| [hxreborn/three-finger-swipe](https://github.com/hxreborn/three-finger-swipe) | 49 | Kotlin | GPL-3.0 | active | xposed-framework,navbar-gesture,privacy-security | Configurable three-finger swipe gestures for screenshots and system actions |
| [tytydraco/LADB](https://github.com/tytydraco/LADB) | 2508 | Kotlin | NOASSERTION | active | terminal-shell | A local ADB shell for Android! |
| [Dhangofa/NetToggle](https://github.com/Dhangofa/NetToggle) | 98 | Java | GPL-3.0 | active | shizuku-binder,systemui,statusbar-qs,app-management,network, | NetToggle brings advanced cellular network controls to Android Quick Settings. Switch betw |
| [PerformanC/Treat-Wheel-Zygisk](https://github.com/PerformanC/Treat-Wheel-Zygisk) | 391 | C | AGPL-3.0 | active | root-solution | The wheel to reinvent the new light. |
| [anirudhgupta109/PixelXpert-Next](https://github.com/anirudhgupta109/PixelXpert-Next) | 155 | Kotlin | GPL-3.0 | active | root-solution,xposed-framework,systemui,vendor-pixel-aosp,cu | mixed Xposed+Magisk module for customization of Google's Pixel ROM (Android 17+) |
| [Enki013/hyperosunfcker](https://github.com/Enki013/hyperosunfcker) | 153 | Kotlin | LGPL-3.0 | active | shizuku-binder,display,battery-charging,performance,app-mana | HyperOS Optimizer Android app (Shizuku-based HyperOS tuning and debloat) |
| [WindySha/Xpatch](https://github.com/WindySha/Xpatch) | 3072 | Java | Apache-2.0 | maintained | app-management | This is a tool to repackage apk file, then the apk can load any xposed modules installed i |
| [KonaBess-Next/KonaBess-Next](https://github.com/KonaBess-Next/KonaBess-Next) | 299 | Kotlin | GPL-3.0 | active | battery-charging,performance | The next generation of KonaBess. Custom GPU overclocking and undervolting tool with granul |
| [symbuzzer/systemless-hosts-KernelSU-module](https://github.com/symbuzzer/systemless-hosts-KernelSU-module) | 656 | Shell | GPL-3.0 | maintained | root-solution,network | Required module to use applications such as AdAway on KernelSU and APatch |
| [NVISOsecurity/AlwaysTrustUserCerts](https://github.com/NVISOsecurity/AlwaysTrustUserCerts) | 2634 | Shell | ? | active | root-solution | A Magisk/KernelSU module that automatically adds user certificates to the system root CA s |
| [Solomonstery/HyperBackground](https://github.com/Solomonstery/HyperBackground) | 81 | Kotlin | MIT | active | xposed-framework,display,vendor-xiaomi | 适用于Hyperos4的设置背景Hook实现 |
| [Resilien-Mobile/RootlessStore](https://github.com/Resilien-Mobile/RootlessStore) | 361 | Kotlin | AGPL-3.0 | active | shizuku-binder,terminal-shell | An open-source, rootless plugin management and runtime platform for the Android ecosystem |
| [uamo11/OpenManager](https://github.com/uamo11/OpenManager) | 110 | Kotlin | GPL-3.0 | active | root-solution,shizuku-binder,app-management,files,terminal-s | Dual-panel Android file manager & reverse engineering suite (MT Manager alternative). DEX/ |
| [mirukurusan/WifiCountryCode](https://github.com/mirukurusan/WifiCountryCode) | 38 | Kotlin | Apache-2.0 | active | network | An Xposed module to modify the Wi-Fi country code on Android devices. |
| [Rouyashiki/YukiSU](https://github.com/Rouyashiki/YukiSU) | 219 | C++ | GPL-3.0 | active | root-solution | Kernel-based Android Root Solution |
| [Asterisk4Magisk/AsteriskBOX](https://github.com/Asterisk4Magisk/AsteriskBOX) | 272 | Kotlin | GPL-3.0 | active | network | Android sing-box GUI client. |
| [Pixel-Props/BetterKnownInstalled](https://github.com/Pixel-Props/BetterKnownInstalled) | 610 | Shell | GPL-3.0 | active | root-solution,vendor-pixel-aosp | Patches packages to fix DroidGuard UNKNOWN_INSTALLED issues. (Magisk/KernelSU/APatch) |
| [LSPosed/MagiskOnWSALocal](https://github.com/LSPosed/MagiskOnWSALocal) | 10614 | Shell | AGPL-3.0 | maintained | root-solution,xposed-framework,vendor-pixel-aosp | Integrate Magisk root and Google Apps into WSA (Windows Subsystem for Android) |
| [eyalm2000/adns](https://github.com/eyalm2000/adns) | 813 | Kotlin | MIT | active | shizuku-binder,network | Android's Private DNS Supercharged |
| [zahidaz/jezail](https://github.com/zahidaz/jezail) | 284 | Kotlin | MIT | maintained | display,app-management,terminal-shell | Android pentesting toolkit with REST API, web terminal, screen mirroring, Frida, and full  |
| [RevealedSoulEven/XposedPhotosFIX](https://github.com/RevealedSoulEven/XposedPhotosFIX) | 78 | Java | GPL-3.0 | active | vendor-pixel-aosp,camera-sensors | Forces the Google Photos app to show different folders which are merged under "Camera" fol |
| [Magisk-Modules-Alt-Repo/audio-misc-settings](https://github.com/Magisk-Modules-Alt-Repo/audio-misc-settings) | 355 | Shell | AGPL-3.0 | active | root-solution,audio-media | A Magisk module for setting miscellaneous audio configuration values (media audio volume s |
| [mlm-games/BatStats](https://github.com/mlm-games/BatStats) | 249 | Kotlin | GPL-3.0 | active | shizuku-binder,battery-charging | Battery monitor with stats via Shizuku/root |
| [fynks/awesome-kernelsu](https://github.com/fynks/awesome-kernelsu) | 141 |  | MIT | active | root-solution | A curated list of KernelSU & its forks, tools, modules, and documentation |
| [tananaev/rootless-logcat](https://github.com/tananaev/rootless-logcat) | 251 | Kotlin | Apache-2.0 | active | terminal-shell | Android Logcat app without Root |
| [woaiys3/deepseek-harness-android-app](https://github.com/woaiys3/deepseek-harness-android-app) | 776 | Java | MIT | active | shizuku-binder,app-management | DeepSeek Harness 手机版：可直接安装的 Android APK，AI 免 Root 操作手机（Shizuku/root 可选），文件编辑只需所有文件访问权限，前台保 |
| [Houvven/I-Am-Pad](https://github.com/Houvven/I-Am-Pad) | 430 | Kotlin | GPL-3.0 | active |  | Enable Pad login on mobile phone. |
| [Lewewe/HyperMusicCover-Enhanced](https://github.com/Lewewe/HyperMusicCover-Enhanced) | 59 | Java | AGPL-3.0 | active | xposed-framework,display,notification-lock,audio-media,vendo | An LSPosed module for HyperOS 4 only, with enhanced lock screen media, foldable and tablet |
| [schwabe/ics-openvpn](https://github.com/schwabe/ics-openvpn) | 4061 | C | ? | active |  | OpenVPN for Android |
| [Dhangofa/BatteryRemapper](https://github.com/Dhangofa/BatteryRemapper) | 24 | Java | MIT | active | xposed-framework,systemui,statusbar-qs,battery-charging | Customize Status Bar Battery Percentage, with BatteryRemapper |
| [fahadalijaved/OneOS](https://github.com/fahadalijaved/OneOS) | 1004 | Shell | Apache-2.0 | active | root-solution,vendor-samsung | Another Android, next to One UI: switch a rooted Samsung Galaxy into another Android syste |
| [FreezeYou/FreezeYou](https://github.com/FreezeYou/FreezeYou) | 277 | Kotlin | Apache-2.0 | active | app-management | 支持 ROOT、免 ROOT 与系统应用模式 |
| [a092devs/NexFusion](https://github.com/a092devs/NexFusion) | 68 | Kotlin | GPL-3.0 | active | xposed-framework | Advanced root and LSPosed patch manager for Android featuring fluid Material design. |
| [RichardLuo0/global-icon-pack-android](https://github.com/RichardLuo0/global-icon-pack-android) | 436 | Kotlin | NOASSERTION | active | systemui,launcher-recents,theming | An Xposed module for applying icon packs globally |
| [chisewaguri/systemapp_nuker](https://github.com/chisewaguri/systemapp_nuker) | 276 | TypeScript | GPL-3.0 | active | root-solution,app-management,module-dev | Systemlessly debloat Android system apps with a WebUI for KernelSU, APatch, and Magisk. |
| [aikavvak12una/ForbidAd4TieBa](https://github.com/aikavvak12una/ForbidAd4TieBa) | 309 | Kotlin | GPL-3.0 | active | xposed-framework | 贴吧净化 Xposed 模块，用于自定义信息流推荐内容并提供一些扩展功能 |
| [reiryuki/Hi-Res-Audio-Enabler-Magisk-Module](https://github.com/reiryuki/Hi-Res-Audio-Enabler-Magisk-Module) | 216 | Shell | MIT | active | root-solution,audio-media |  |
| [yixing233/HyperDuo](https://github.com/yixing233/HyperDuo) | 106 | Java | GPL-3.0 | active | xposed-framework,systemui,statusbar-qs,battery-charging,app- | HyperDuo · 仿 iPhone Duo 三合一状态栏图标 |
| [marcoazeem/duo-open](https://github.com/marcoazeem/duo-open) | 95 | Kotlin | MIT | active | vendor-oplus,theming | iPhone-Duo frosted-glass fold effect for Android foldables, driven by the real hinge angle |
| [RC1844/MIUI_IME_Unlock](https://github.com/RC1844/MIUI_IME_Unlock) | 169 | Kotlin | MIT | active | vendor-xiaomi | 解锁 MIUI 全面屏优化限制 |
| [h3nnes/nsg-tweaks](https://github.com/h3nnes/nsg-tweaks) | 29 | Java | MIT | active | xposed-framework,network,vendor-samsung,vendor-pixel-aosp | Enhancing Network Signal Guru field testing Android app with an LSPosed module |
| [mirfatif/PermissionManagerX](https://github.com/mirfatif/PermissionManagerX) | 833 | HTML | AGPL-3.0 | active | app-management,terminal-shell,privacy-security | eXtended Permission Manager for Android - view, set, watch Manifest Permissions and AppOps |
| [fcmfcm1999/EdgeX](https://github.com/fcmfcm1999/EdgeX) | 294 | Kotlin | GPL-3.0 | active | xposed-framework,navbar-gesture,app-management,terminal-shel | Android 15+ LSPosed/Xposed edge gesture module for system-wide shortcuts, hardware key rem |
| [Krosxx/Android-Auto-Api](https://github.com/Krosxx/Android-Auto-Api) | 655 | Kotlin | Apache-2.0 | active | automation | 安卓无障碍服务Api, 为了简化无障碍服务使用，并使用 Kotlin 以提供简洁的Api。 |
| [bigsinger/AndroidIdChanger](https://github.com/bigsinger/AndroidIdChanger) | 644 | Java | Apache-2.0 | active |  | Xposed Module for Changing Android Device Info |
| [biplobsd/running_services_monitor](https://github.com/biplobsd/running_services_monitor) | 504 | Dart | MIT | active | shizuku-binder,privacy-security | Monitor running services on your Android device. With a clean and intuitive interface, you |
| [Aditya1404Sal/wasmdroid](https://github.com/Aditya1404Sal/wasmdroid) | 2026 | JavaScript | MIT | active | app-management,custom-rom | 📱 Android 15, 16 and 17 (LineageOS 22.2, 23.2 and 24) running entirely in a browser tab, o |
| [longze777/UID-](https://github.com/longze777/UID-) | 110 | C++ | Apache-2.0 | active | root-solution | 通过seccomp过滤达到隐藏通过检查到内核分配uid但是查询对应的却不存在这一检测点进行修复 |
| [oxygen-updater/os-updater](https://github.com/oxygen-updater/os-updater) | 787 | Kotlin | ? | active | vendor-oplus | Third-party Android app that lets you skip rollout queues & update your OPPO/OnePlus/realm |
| [supershadoe/delta](https://github.com/supershadoe/delta) | 604 | Kotlin | BSD-3-Clause | active | shizuku-binder,network,vendor-pixel-aosp | Advanced hotspot settings for Pixel-like devices |
| [qianyumeng0228/ShizukuX](https://github.com/qianyumeng0228/ShizukuX) | 296 | Kotlin | Apache-2.0 | active | shizuku-binder,terminal-shell | ShizukuX 是 Shizuku 的增强分支：让普通应用借助 ADB / Root 特权进程直接调用系统级 API，并内置 Dhizuku、Extra API、Root 兼容桥 |
| [markusfisch/PieLauncher](https://github.com/markusfisch/PieLauncher) | 585 | Java | MIT | active | display,launcher-recents | Android home screen launcher that uses a dynamic pie menu instead of tables of icons. |
| [kilolonion/agent-vscreen](https://github.com/kilolonion/agent-vscreen) | 291 | Kotlin | MIT | active | shizuku-binder,display,automation | A background virtual screen on your Android phone for any AI agent, on the phone, a comput |
| [rohanarun/phoneclaw](https://github.com/rohanarun/phoneclaw) | 581 | Kotlin | MIT | active | app-management,automation | A version of openClaw/Clawdbot that automates android phones entirely without root, includ |
| [Eikeitsu/CertBridge](https://github.com/Eikeitsu/CertBridge) | 90 | Shell | MIT | active | root-solution,module-dev | 将 Reqable / ProxyPin / 自定义 CA 安装到 Android 系统信任库的 Magisk 模块，支持 KernelSU WebUI。Android 14+ 自 |
| [android-hacker/VirtualXposed](https://github.com/android-hacker/VirtualXposed) | 16120 | Java | GPL-3.0 | stale |  | A simple app to use Xposed without root, unlock the bootloader or modify system image, etc |
| [lihenggui/ADBlocker](https://github.com/lihenggui/ADBlocker) | 55 | Rust | GPL-3.0 | active | xposed-framework,network,privacy-security | Blocks ads and trackers in the apps you choose with browser ad-blocking lists (EasyList, u |
| [GPLaider/Ventoid](https://github.com/GPLaider/Ventoid) | 500 | Kotlin | GPL-3.0 | active |  | Android OTG Ventoy-style USB writer - GPL-3.0-only, ad-free, available on F-Droid |
| [casualsnek/waydroid_script](https://github.com/casualsnek/waydroid_script) | 3947 | Python | GPL-3.0 | active | root-solution | Python Script to  add OpenGapps, Magisk, libhoudini translation library and libndk transla |
| [CVEProject/cvelistV5](https://github.com/CVEProject/cvelistV5) | 3421 |  | ? | active |  | CVE cache of the official CVE List in CVE JSON 5 format |
| [zyl6932/HyperMusicCover](https://github.com/zyl6932/HyperMusicCover) | 385 | Java | AGPL-3.0 | active | vendor-xiaomi | HyperOS 4 音乐锁屏  |
| [TheWhiteDog9487/FreeUnlock](https://github.com/TheWhiteDog9487/FreeUnlock) | 23 | Kotlin | WTFPL | active | display | 禁用Android每72小时必须使用密码解锁屏幕的限制 |
| [iodn/tap-ducky](https://github.com/iodn/tap-ducky) | 214 | Dart | GPL-3.0 | active |  | Turns any rooted Android phone into the legendary USB Rubber Ducky. Android USB and Blueto |
| [ViRb3/magisk-frida](https://github.com/ViRb3/magisk-frida) | 1498 | Shell | ? | active | root-solution | 🔐 Run frida-server on boot with Magisk, always up-to-date |
| [flipphoneguy/DirtySepolicy_Bypass](https://github.com/flipphoneguy/DirtySepolicy_Bypass) | 92 | C++ | Apache-2.0 | active |  | bypass new DirtySepolicy on rooted Android devices to keep apps working |
| [qwqawa64/ZUX-ZTool](https://github.com/qwqawa64/ZUX-ZTool) | 92 | Kotlin | Apache-2.0 | active | systemui,statusbar-qs,display,notification-lock,vendor-samsu | 这是一个名为"ZTool"的Android Xposed模块项目，主要为ZUXOS系统提供优化和自定义功能。 |
| [NexAlloy/NexAlloy](https://github.com/NexAlloy/NexAlloy) | 3264 | Kotlin | GPL-3.0 | active | xposed-framework,audio-media | ChsBuffer's LSPosed module, powered by Morphe, ReVanced, and beyond. (formerly ReVanced Xp |
| [HyunSeob/droidpod](https://github.com/HyunSeob/droidpod) | 513 | Java | MIT | active | app-management,automation | Give your AI agent a real phone. Turn a spare Android into a remote MCP server — one APK,  |
| [josskixg/renjana](https://github.com/josskixg/renjana) | 503 | Kotlin | Apache-2.0 | active | files,privacy-security,vendor-pixel-aosp | Android virtual container app — run multiple isolated instances of any app, each with its  |
| [anasvhora284/input-leaf](https://github.com/anasvhora284/input-leaf) | 87 | Kotlin | Apache-2.0 | active |  | Android client for Input Leap - share keyboard & mouse from your pc to your phone  |
| [dedeadend/KillMyApps](https://github.com/dedeadend/KillMyApps) | 155 | Java | GPL-3.0 | active | shizuku-binder,systemui,statusbar-qs,battery-charging,perfor | Android app killer using Root & Shizuku to save battery, boost performance and enhance pri |
| [saadnahid7/VirtualNet](https://github.com/saadnahid7/VirtualNet) | 27 | Kotlin | MIT | active | xposed-framework,network,automation,privacy-security | Open-source Xposed module: choose per app whether it sees Wi-Fi, mobile data, or both. And |
| [Mercury000/SonyPods](https://github.com/Mercury000/SonyPods) | 48 | Kotlin | GPL-3.0 | active | vendor-xiaomi | SonyPods |
| [Mrmiaomrzh/BetterHeybox](https://github.com/Mrmiaomrzh/BetterHeybox) | 120 | Kotlin | NOASSERTION | active | xposed-framework,vendor-samsung | Add more features to Heybox |
| [AFan4724/GyroHook](https://github.com/AFan4724/GyroHook) | 67 | Kotlin | MIT | active | xposed-framework,camera-sensors | Android Gyroscope Hook｜基于 Xposed 框架和内核模块实现的陀螺仪 Hook 方案，支持应用层事件拦截与系统传感器数据修改。 |
| [omersusin/StorageFixer](https://github.com/omersusin/StorageFixer) | 67 | Java | MIT | active | audio-media,app-management,vendor-pixel-aosp |  |
| [D4vidDf/HyperBridge](https://github.com/D4vidDf/HyperBridge) | 476 | Kotlin | Apache-2.0 | active | terminal-shell,vendor-xiaomi | Bring the native Dynamic Island experience to HyperOS. Bridges android notifications into  |
| [Huai-Tian/DoNotComplain](https://github.com/Huai-Tian/DoNotComplain) | 167 | Kotlin | GPL-3.0 | active | xposed-framework,notification-lock,privacy-security,vendor-o | Silence apps that lack notification permission. |
| [lengsukq/OpalDesk](https://github.com/lengsukq/OpalDesk) | 471 | C | MIT | active | shizuku-binder,display,terminal-shell | Root-free Android multi-display desktop workstation (LocalDeX, native macOS streaming & Ty |
| [Mrakorez/py2droid](https://github.com/Mrakorez/py2droid) | 81 | Python | MIT | active | root-solution,automation | Magisk/KernelSU/APatch module to install Python 3 on Android. |
| [scarif-labs/horus](https://github.com/scarif-labs/horus) | 181 | Kotlin | MIT | active | terminal-shell | Run Claude Code, Codex, and OpenCode on Android in a real Alpine Linux workspace. No root  |
| [cvzi/ScreenshotTile](https://github.com/cvzi/ScreenshotTile) | 406 | Kotlin | GPL-3.0 | active | systemui,statusbar-qs,input-keys,privacy-security | 📲 Screenshot Tile for Android without Root |
| [Sanuu7/AndroidHarness](https://github.com/Sanuu7/AndroidHarness) | 360 | Kotlin | MIT | active | terminal-shell | Android Harness AI Coding Agent Native app for mobile, No Root No PC |
| [noob-hackers/hacklock](https://github.com/noob-hackers/hacklock) | 2570 | Shell | MIT | maintained | terminal-shell | Hack Android Pattern From Termux With This Tool |
| [Nshpiter/HuaweiPods](https://github.com/Nshpiter/HuaweiPods) | 44 | Kotlin | GPL-3.0 | active | audio-media,vendor-xiaomi | Huawei FreeBuds integration for Xiaomi HyperOS |
| [yzyhk904/hifi-maximizer-mod](https://github.com/yzyhk904/hifi-maximizer-mod) | 202 | Shell | AGPL-3.0 | active | root-solution,audio-media | A Magisk module for maximizing the digital audio fidelity by reducing jitters on audio out |
| [carlelieser/shizzi](https://github.com/carlelieser/shizzi) | 450 | Kotlin | MIT | active | shizuku-binder,network | Rootless wifi-tethering bypass for Android with Shizuku. |
| [ravindu644/VirtualAP](https://github.com/ravindu644/VirtualAP) | 176 | C | GPL-3.0 | active | app-management,network | Turn your rooted Android phone into a real router - hostapd-powered hotspot with VPN tunne |
| [TinyHai/BanUninstall](https://github.com/TinyHai/BanUninstall) | 62 | Kotlin | Apache-2.0 | active | xposed-framework | A Xposed Module that prevents apps be uninstalled or apps' data be cleared. |
| [ravindu644/USB-Arsenal](https://github.com/ravindu644/USB-Arsenal) | 110 | Kotlin | GPL-3.0 | active | root-solution,files,network,custom-rom | Turn a rooted Android phone into a USB drive, CD-ROM, network adapter and keyboard at once |
| [KieronQuinn/PublicComputeServices](https://github.com/KieronQuinn/PublicComputeServices) | 175 | Kotlin | GPL-3.0 | active | vendor-pixel-aosp | An Xposed module for downloading AI models from alternative sources |
| [leekleak/traffic-light](https://github.com/leekleak/traffic-light) | 983 | Kotlin | GPL-3.0 | active | shizuku-binder,network,privacy-security | Track your network and data usage with privacy |
| [KernelSU-Next/KPatch-Next-Module](https://github.com/KernelSU-Next/KPatch-Next-Module) | 551 | JavaScript | GPL-3.0 | maintained | root-solution,module-dev | Standalone implementation of KPM support for Magisk/KernelSU |
| [usamaiqb/network-scanner](https://github.com/usamaiqb/network-scanner) | 308 | Kotlin | GPL-3.0 | active | shizuku-binder,network,privacy-security | Fast, privacy-focused network scanner to discover devices on your local network |
| [script-or-script/FlutterTap](https://github.com/script-or-script/FlutterTap) | 135 | C++ | MIT | active | root-solution,network,module-dev | Zygisk module that intercepts Flutter app traffic — redirects to a proxy and bypasses Bori |
| [Howard20181/HyperPasskey](https://github.com/Howard20181/HyperPasskey) | 305 | Java | GPL-3.0 | active | vendor-xiaomi | Fix HyperOS passkey |
| [YunZiA/HyperStar](https://github.com/YunZiA/HyperStar) | 134 | Kotlin | GPL-3.0 | maintained | vendor-xiaomi | 一个平平无奇的xp模块 |
| [lordnordic-debug/StradaOS](https://github.com/lordnordic-debug/StradaOS) | 757 | Java | GPL-3.0 | active | display,launcher-recents,automation | A new lease on life for your vehicle’s Android screen. |
| [Ylarod/enable-miui-adb](https://github.com/Ylarod/enable-miui-adb) | 132 | Shell | MIT | active | root-solution,terminal-shell,vendor-xiaomi | Enable "adb install" for miui without login and sim |
| [ybblab/DD-Remote](https://github.com/ybblab/DD-Remote) | 423 | Kotlin | Apache-2.0 | active | display,network | DD远程（DD-Remote）：随时随地在电脑、平板或另一部手机上使用 Android 应用。独立虚拟屏幕运行，锁屏不亮屏，免 Root、不占 VPN、无需注册登录、无需自建服务器 |
| [John0n1/SMbootFX](https://github.com/John0n1/SMbootFX) | 104 | Shell | MIT | active | root-solution,vendor-samsung | Custom boot and shutdown animations for Samsung Galaxy devices via distinct Magisk modules |
| [Numbersf/MakeFontsGreatAgain](https://github.com/Numbersf/MakeFontsGreatAgain) | 364 | Shell | ? | active | root-solution,vendor-pixel-aosp,theming | System-wide Font Overrider with Unique GMS Masking & Multi-Range Unicode Filter. |
| [supermarsx/magisk-samsung-dex-standalone-mode](https://github.com/supermarsx/magisk-samsung-dex-standalone-mode) | 80 | Shell | MIT | active | root-solution,vendor-samsung | A Magisk module to systemlessly enable Samsung DeX standalone mode |
| [dima-xd/armbat](https://github.com/dima-xd/armbat) | 160 | C++ | Apache-2.0 | active |  | Run 32-bit ARM Android apps and games on a 64-bit-only device: no root, no 32-bit ABI. A32 |
| [DhananjayBhosale/hilight-studio](https://github.com/DhananjayBhosale/hilight-studio) | 404 | Kotlin | MIT | active | shizuku-binder,terminal-shell,vendor-pixel-aosp | Experimental Pixel 11 HiLight LED controller for Android 17. |
| [WSK-build/DSHBox](https://github.com/WSK-build/DSHBox) | 890 | Kotlin | GPL-3.0 | active | shizuku-binder,terminal-shell | DSHBox — 移动端 DeepSeek Harness。自带终端、文件管理器、浏览器、手机操控等工具，打造一站式随身 AI 工作台，免 Root 和 Termux。 |
| [VD171/VD-Backup](https://github.com/VD171/VD-Backup) | 137 | Shell | AGPL-3.0 | active | root-solution,audio-media,app-management,module-dev | Full app and data backup and restore as root: KernelSU/APatch/Magisk WebUI. Open successor |
| [AdguardTeam/adguardcert](https://github.com/AdguardTeam/adguardcert) | 435 | Shell | MIT | active | root-solution | Magisk module that allows using AdGuard's HTTPS filtering for all apps |
| [kerneldroid/Dsu-Extended](https://github.com/kerneldroid/Dsu-Extended) | 67 | Kotlin | Apache-2.0 | active | shizuku-binder,files | Modern DSUS Fork with Material 3 Expressive and new features. |
| [vivibibi30/hyperpguard](https://github.com/vivibibi30/hyperpguard) | 170 | Java | GPL-3.0 | active | xposed-framework,privacy-security | 在采集入口、本地存储、对外接口、网络出口四层，按应用给行为加开关（LSPosed） |
| [h-mdm/hmdm-android](https://github.com/h-mdm/hmdm-android) | 383 | Java | Apache-2.0 | active | launcher-recents | Mobile Device Management (MDM) System for Android (mobile agent - launcher). Used for sile |
| [sky22333/skyadb](https://github.com/sky22333/skyadb) | 854 | Kotlin | GPL-3.0 | active | shizuku-binder,terminal-shell | Android 上的 adb 助手，可以很方便的管理安卓手机、平板、电视和盒子。支持AI控制。 |
| [nktnet1/webview-kiosk](https://github.com/nktnet1/webview-kiosk) | 334 | Kotlin | AGPL-3.0 | active | display,launcher-recents | Turn your Android device into a locked-down web page in fullscreen mode. |
| [ac-pm/Inspeckage](https://github.com/ac-pm/Inspeckage) | 2988 | Java | Apache-2.0 | abandoned | app-management | Android Package Inspector - dynamic analysis with api hooks, start unexported activities a |
| [sidex15/deviceidchanger](https://github.com/sidex15/deviceidchanger) | 295 | HTML | AGPL-3.0 | active | root-solution,module-dev | A simple WebUI Module to change SSAID/DeviceID on Rooted Android Devices with Apatch, KSU  |
| [HyperNavBar/HyperNavBar](https://github.com/HyperNavBar/HyperNavBar) | 145 | Kotlin | AGPL-3.0 | active | xposed-framework,navbar-gesture,automation,vendor-xiaomi |  |
| [hxreborn/gh-fast-pass](https://github.com/hxreborn/gh-fast-pass) | 22 | Kotlin | GPL-3.0 | active | xposed-framework,display,vendor-samsung | Xposed module for GitHub Mobile that closes the verification screen once the request is ap |
| [wxxsfxyzm/IslandRecorder](https://github.com/wxxsfxyzm/IslandRecorder) | 143 | Kotlin | GPL-3.0 | active | shizuku-binder,display,files,vendor-xiaomi | Miuix style HyperOS Super Island Screen Recorder |
| [JingMatrix/LSPatch](https://github.com/JingMatrix/LSPatch) | 4573 | Kotlin | GPL-3.0 | active | root-solution,xposed-framework,app-management | A rootless Xposed framework that embeds Vector into an app by patching its APK — no root,  |
| [Taocrypt/MicMask](https://github.com/Taocrypt/MicMask) | 811 | Kotlin | GPL-3.0 | active | shizuku-binder | 安卓端真正的原生实时 AI 变声：无需 Root、无需虚拟机，本地 RVC 推理，低延迟（约 300ms），开源免费 / Real-time on-device AI voice  |
| [Androidacy/MagiskModuleManager](https://github.com/Androidacy/MagiskModuleManager) | 1252 | Kotlin | LGPL-3.0 | maintained | root-solution,module-dev | Previously known as Fox's Magisk Module Manager (FoxMMM), this app helps users find, insta |
| [timschneeb/OnyxTweaks](https://github.com/timschneeb/OnyxTweaks) | 69 | Kotlin | GPL-3.0 | maintained | xposed-framework,systemui,display,launcher-recents,vendor-sa | Xposed module for Onyx Boox e-Ink devices with Android 12. Tested with Onyx Boox Go Color  |
| [jarhot1992/Remote-ADB](https://github.com/jarhot1992/Remote-ADB) | 1086 |  | Apache-2.0 | active | network,terminal-shell | This is a powerful mobile adb shell & Toolbox. |
| [BeatsAD/quiet-tv](https://github.com/BeatsAD/quiet-tv) | 339 | Java | MIT | active | launcher-recents,terminal-shell,vendor-pixel-aosp | 面向国内电视机的适配与应用升级改造：轻量 Android 电视桌面、应用配置、可恢复精简与机型验证。基于 Gathin23/cleanyourtv。 |
| [Mahmud0808/XMorphClock](https://github.com/Mahmud0808/XMorphClock) | 83 | Kotlin | GPL-3.0 | active | systemui,statusbar-qs,display,notification-lock,aod-widget | Animated, morphing lockscreen clocks you can build yourself. Root + Xposed module for Andr |
| [LyraVoid/Aster](https://github.com/LyraVoid/Aster) | 132 | Kotlin | GPL-3.0 | active | root-solution | A Miuix single-UI Root manager for Android, built on KernelPatch and continuing the APatch |
| [getActivity/DeviceCompat](https://github.com/getActivity/DeviceCompat) | 531 | Java | Apache-2.0 | maintained | vendor-samsung,vendor-xiaomi,vendor-oplus | 解决 Android 适配的最后一公里 |
| [Magisk-Modules-Alt-Repo/audio-jitter-silencer](https://github.com/Magisk-Modules-Alt-Repo/audio-jitter-silencer) | 147 | Shell | AGPL-3.0 | active | root-solution,battery-charging,audio-media | For avoiding foggy sound like (jitter) distortion on all digital audio outputs, this Magis |
| [AkuaTech/ksupatcher](https://github.com/AkuaTech/ksupatcher) | 58 | Kotlin | MIT | active | root-solution | An app to patch boot images with KernelSU / KernelSU-Next. |
| [yureitzk/NoPhotoPickerAPI](https://github.com/yureitzk/NoPhotoPickerAPI) | 65 | Kotlin | GPL-3.0 | maintained | xposed-framework | Bypasses the Android Photo Picker API and lets apps use the classic document/file picker |
| [kirklin/skyward](https://github.com/kirklin/skyward) | 743 | Rust | AGPL-3.0 | active | app-management,terminal-shell,vendor-samsung,vendor-xiaomi | An Android recovery written in Rust from scratch: decryption, installs and OTA updates, ba |
| [auag0/DisableAudioFocus](https://github.com/auag0/DisableAudioFocus) | 146 | Kotlin | MIT | maintained | audio-media | Xposed module for Android to Disable audio focus |
| [Losketch/UnicodeFontSet-magisk-module](https://github.com/Losketch/UnicodeFontSet-magisk-module) | 81 | Shell | Apache-2.0 | active | root-solution,files,theming | A full Unicode font set Magisk module / 一个完整 Unicode 字体合集的 Magisk 模块 |
| [AraafRoyall/Cleaner-Royall](https://github.com/AraafRoyall/Cleaner-Royall) | 260 | HTML | NOASSERTION | active | root-solution,xposed-framework,files,automation | 🚀 𝗔 𝗠𝗼𝘀𝘁 𝗔𝗱𝘃𝗮𝗻𝗰𝗲 𝗖𝗹𝗲𝗮𝗻𝗲𝗿 𝗙𝗼𝗿 𝗔𝗻𝗱𝗿𝗼𝗶𝗱 [Root] |

## Reference-only (archived/abandoned with unclear licence, or non-GitHub source)

- 13767004362/ManageSystemUIDemo — 管理System UI，显示与隐藏Navigation bar和Status bar。
- 1998lixin/Hardwarecode — 基于xposed 修改硬件信息
- 410154425/MiuiVariableThermal_magisk — MIUI动态温控magisk模块，利用MIUI云温控，使充电场景、游戏场景在温控层面用不同档位的快充和性能无限制，普通场景自动恢复系统默认温控，可配置MIUI旁路供电、锁定屏幕刷新率。
- 410154425/QuantitativeStopCharging_magisk — QSC定量停充magisk模块，用于指定电量、指定温度自动停止供电、恢复供电，指定电量模拟旁路充电、慢充充电，指定温度自定义电流，指定APP自定义电流，低电量推送消息到微信，可选是否兼容其它快充模块。
- 4PERTURE/miui-10-magisk — Repo for my systemless MIUI 10 sounds module
- A-YATTA/Android-Shell-commands — Some Android shell commands 
- ALEX5402/NewBlackbox-old — this project will continue in https://github.com/ALEX5402/NewBlackbox here
- AdarshAddee/root — Root - Access root previliges in termux without rooting android device
- Agoines/RelaxHelper — 解除 Relax 的限制
- Alcatraz323/audiohq_module — Provide binary and apk for controlling each applications volume using Magisk
- AlexanderFarrow/Simple-Launcher — A simple launcher for Android devices.
- AmanxUpadhyay/ColorOs_Debloater — This remove majority of useless applications from ColorOs without breaking anything on your phone.
- AndreasSE93/android-recents-override — Xposed module to prevent apps from being removed from Recents (Overview) after 6 hours.
- Android-Device-Development/LineageOS-Releases — LineageOS releases for Xiaomi Poco F3 (alioth)
- Andycar/MachineX_ROM — lightweight ROM for S4 LTE based on latest official Samsung binaries, with the focus on speed and sm
- AvinashReddy3108/rclone-mount-magisk — A fork of @piyushgarg's 'rclone-mount', with fixes, updated binaries, x86 support, and more..
- BYZYB/android_device_xiaomi_libra — Device configuration for Mi-4c (libra) and Mi-4s (aqua)
- BabyMelvin/Aidroid — Android 姿势整理和音视频方向
- Blankeer/WechatBotXposed — 微信回复机器人，Xposed模块
- BlueWhaleYT/OneUI-Sample — This is an open source project showcase using OneUI design library on android.
- BondarenkoArtur/DisableTurningOff — A simple Xposed module to disable phone turning off on low battery charge
- BryanGIG/KMrite — writing into android application lib.so with offset & hex bytes
- C3C0/Statusbar-Download-Progress — Xposed module for showing download progress bar in status bar
- C3C0/XECB — Xposed module - Lockscreen emergency call button disabler
- CHIZI-0618/AdGuardHomeForMagisk — Build AdGuard Home DNS server by Magisk.
- CPU-Code/notes — 个人学习笔记 , 涵盖C , C++, Linux驱动, Linux内核, 嵌入式, 数据结构, 算法, QT, Android安卓, 音视频, 物联网 , 正在逐步更新 , 使用的typora编辑 
- CarloDotLog/flutter_check_jailbreak — Demo Flutter project to check rooted/jailbroken devices
- CarnetApp/CarnetFdroid — Powerful note taking app with sync and online editor
- Celec7/Sarasa-Gothic-Magisk-Module — 更纱黑体 Magisk 字体替换模块
- Chainfire/injectvm-binderjack — Android VM injection and BinderJacking sample code, and some ramblings about root
- CritLoren/facebook-emoji-systemless — This module uses Magisk to systemlessly replace Android emojis with the 4.0 Facebook emojis.
- D-os/OpenBinder — OpenBinder is a system-level component architecture, designed to provide a richer high-level abstrac
- DVDAndroid/Xposed-LockScreenMods — Xposed module for Lollipop which mod the lockscreen
- DVDAndroid/Xposed-ScreenshotAutoDemoMode — Xposed module that allows you to create beautiful and clean screenshots turning on Demo Mode feature
- DarrenVictoriano/daaf — Android TV automation framework via ADB command shell and python
- Dawish/AndroidLearn — Android Custom Views
- DevelopedInside/android_device_wileyfox_marmite — Device tree repo for Wileyfox Swift 2/Plus/X
- Dr-TSNG/Fuck-Dmzj — 动漫之家增强模块
- Dr-TSNG/TwiFucker — Yet Another Adkiller for Twitter
- DrDab/AndroidScreenshotBypass — Xposed module that bypasses Android application screenshot restrictions
- EAS-Project/op3-oreo-kernel — 
- Edwardwmd/OperatingDBClient — Android进程间通信AIDL 学习Demo
- EggUncle/DumpAndroidServicesInfo — 
- EmmanuelU/XOptGSimPatch — Xposed module to fix SIM cards for Optimus G phones on recent CM12.1+ ROMs.
- Epiphany311/HyperSIM — HyperSIM：澎湃控制中心显示四大运营商流量余量与话费余额
- Eun/StatusBarClockInLockscreen — Xposed module to show clock on statusbar when on lockscreen
- Firefly1337/HideCarrierLabel_v2 — Xposed module to hide carrier label on lockscreen
- Firemoon777/DoubleClock — Lazy xposed module for two time zones in statusbar
- Gaelan-Bolger/XAudioRouter-Android-Xposed — Xposed module to override application default audio streams. Allows for playback on Ring, Notificati
- Gandngkp/pixel-props — A module magisk that make your device spoofing as pixel
- Grohden/Recents-Mod — Xposed Mod for android recent app/app Switcher
- HabaCo/FloatingView — A simple util to generate floating view with default style or simply custom function
- Hal1ucinogen/TransparentNavigationBarCompat — A Xposed module to bring TRANSPARENT NAVIGATION BAR flag to Android 13 and below.
- HamedTaherpour/floating-layout-android — Floating Layout library for Android
- HaperWu/qqmoremd — 基于 LSPosed (Xposed API 102) 的 QQ 美化模块：Material 3 动态配色换肤、沉浸式系统栏、QQ 内悬浮面板
- HiddenPirates/Root-Checker — Powerful open source Android root checker app.
- HimangshuCyber/Math-Quiz — According to all known laws of aviation, there is no way a bee should be able to fly. Its wings are 
- HuRuWo/zygisk_magisk_module — magisk module with zygisk
- JankingWon/ViewPerf — [Xposed模块]检测View测量、布局和绘制性能
- JiGuroLGC/KuaiSnap — 快怼 / KuaiSnap，对快对进行一些优化和破解
- JiGuroLGC/Wonderless — 不奇妙应用 / Wonderless，对奇妙应用全家桶进行一些优化和破解
- JoshuaWebb/BatteryNotificationMod — Disable the 15% and 30% low battery notifications (Xposed module)
- JoshuaWebb/NoHeadsetNotification — Disable the "Headset plugged in" notification (Xposed module)
- JoshuaWebb/QuietXperiaStaminaMode — Disable the permanent notification when Stamina Mode is enabled (Xposed module)
- KasRoudra/kascust — A website providing informations to install custom roms or to install custom reovery or to root devi
- Kazurin-775/Zygisk-Rust-bindings — Safe Rust bindings to Zygisk for writing a Zygisk module in Rust.
- KernelSU-Modules-Repo/meta-overlayfs — OverlayFS MetaModule
- KernelSU-Modules-Repo/modules — All modules
- Kingtous/rule_imprison_android — 本app提供一种思路，利用Android设备管理器Device Owner + 无障碍服务机制，阻止摇一摇广告跳转某购物APP或采用WebView降级策略。适用于所有Android设备，无ROOT的广
- KitsunePie/BCRfullscreen — BCR/PCR强制全屏(BCRfullscreen)
- KitsunePie/QQCleaner — 瘦身模块
- Kr328/Zygisk-BlockXlDownload — A zygisk module to block .xlDownload in /sdcard.
- KunalRaghav/YAL — YAL-Yet Another Launcher
- KyuubiRan/AkinatorHelper — Unlock the game!
- LeanxModulostk/DalvikHyperthreading — This does is helps the multithread line to tell the cpu to easily do more faster proccessing without
- LeanxModulostk/DisplayOverclocking — This module helps in reducing screen display lag, improves frame rate and greatly improves the overa
- LeanxModulostk/MemoryBackgroundFrozen — This module will cause apps that have been in the background for a certain amount of time to be plac
- LeanxModulostk/PerfFixed — This module prevents your device from reducing its performance, which can be useful for games or app
- LeanxModulostk/SilentLogs — Simplemente silencia todos los logs. Alguna vez has "utilizado" los logs? Entonces?
- LeddaZ/lineage-switch — Unofficial LineageOS 17.1 and 18.1 builds for the Nintendo Switch
- Linuxndroid/ADB-Cheat-Sheet — A Complete ADB Commad Cheat Sheet 2023. Your Journey to Mastering adb shell Begins Here
- LiuBodong/XposedStatusbarSpeedShow — A Xposed module that shows net speed on Android status bar. Only tested on lineageos.
- LiuYiGL/MiFreeFormX — 在Miui14及以上系统实现Flyme小窗的操作逻辑
- Llucs/SpeedCool-Magisk-Module — SpeedCool boosts performance, reduces RAM usage, and improves thermal management.
- Magisk-Modules-Alt-Repo/Magisk-Tailscaled — Magisk/KernelSU module for running Tailscale on rooted Android devices.
- Magisk-Modules-Repo/OneController — Magisk module which adds proper key mapping for various game controllers.
- Magisk-Modules-Repo/submission — Submit your Magisk Modules!
- Mamtapriya/Linear-Regression-of-data-driven-battery — Machine-learning approach In this work, author has developed data-driven models that accurately pred
- MarkipTheMudkip/in-class-project-2 — According to all known laws of aviation,     there is no way a bee should be able to fly.     Its wi
- Maxr1998/XMediaNotificationTrackSelector — Xposed module for Android that allows you to select next track from the MediaStyle Notification
- MemDeco-WG/RootModuleMaker — RMM Python+rust 混合 项目。Magisk/Apatch/Kernelsu模块开发，构建，测试，发布全流程 。CLI 程序
- MiPushFramework/MiPushEnhancement — MiPush Xposed Enhancement Module
- Mibo5354/Systemless_HWC — Magisk module to add HWC for i9300 [WARNING: Requires Kernel Patches]
- MohammadAG/Xposed-Disable-Camera-Alerts — Xposed module to disable camera popups related to low battery on Samsung ROMs.
- MohammadAG/Xposed-MaximizeWidgets — Xposed module to expand lockscreen widgets by default
- MohammadAG/Xposed-Message-Delivered-Toast-Notifications — Xposed module to change the Message Delivered notification on Samsung devices from a status bar one 
- MohammadAG/Xposed-StatusBar-Scroll-To-Top — Scroll to top in Android, iOS style!
- MotoZ-2016/android_device_motorola_griffin — Device Tree for Moto Z (Lineage, RR, AOKP)
- MouChiaHung/HIDL — Android P HIDL
- MouChiaHung/RPC — Android client and server using cpp and binder mechanism.
- MustardChef/WSAMagiskDelta — Run Windows Subsystem For Android on your Windows 10 and Windows 11 PC using prebuilt binaries with 
- NasdaqGodzilla/PerfSnippet — Collect Android performance data via adb shell script, output the data in CSV format, and display it
- Nightdavisao/IHDTXposed — A Xposed module that stops the battery saver from activating dark theme
- OneUIProject/template-java — Java template for building apps with the oneui libraries. Contains stuff optimized for Samsung. Kotl
- OneUIProject/template-kotlin — Kotlin template for building apps with the oneui libraries. Contains stuff optimized for Samsung. Ja
- P1N2O/spectrum — A simple, profile based kernel manager. Original @
- PJ-Oscheh/LineageOS-Installer — A simple, graphical solution to installing LineageOS.
- PaulFasola/android_device_huawei_next — LineageOS device tree for the Huawei Mate 8  - [Unmaintained]
- PharmEasyEngg/lampo — Lampo is developed to run appium mobile automation scripts on mobile devices connected to remote mac
- Pi-Developers/XScroller — [WIP] a xposed module which enable the phone to scroll through volume rocker key
- Pinkdoge/magisk-module-template — 基于 https://topjohnwu.github.io/Magisk/guides.html 的 Magisk 20.3+ 模块模板
- PixelExperience/manifest — 
- PotatoProject/packages_apps_Plugins — epic systemui plugins
- RabehX/RiruCore-MOD — This Modified Magisk Module For Riru Core
- RabehX/YT-ReVanced-Module — This Magisk and KernelSU module is for YouTube ReVanced.
- RenouveauOS/android — The repository manifest for Renouveau
- S4ltster/Beemovie — Bee Movie script for educational purposes only, anyways According to all known laws of aviation, the
- SalimMahdAlmas/DroidTint — A xposed module which will tint your statusbar like in lollipop
- Sfedfcv/redesigned-pancake — Skip to content github / docs Code Issues 80 Pull requests 35 Discussions Actions Projects 2 Securit
- ShotSkydiver/CustomCover — An Xposed module - Android lockscreen media player overhaul
- Skattermuffin/hey-game-pepople-i-know-you-r-ment-to-like-make-these-long-but-come-on-its-fun-but-arrow-game-lol — According to all known laws of aviation, there is no way a bee should be able to fly. Its wings are 
- Skattermuffin/this-ones-for-you-my-retalyation.-also-haha-arrow-game-lolol — According to all known laws of aviation, there is no way a bee should be able to fly. Its wings are 
- Sucareto/Android_HID_Keyboard — 用 Android 设备实现的即插即用 HID 键盘 & 鼠标。
- THOMASVGTR/Brightness-Slider-Enabler-Systemlessly — This magisk module can enable brightness Slider on custom roms systemlessly.
- ToraMamma/XClip — clipboard extension for the  xposed module.
- Tungstwenty/SecureSamsungClipboard — Xposed mod - change Samsung Clipboard so its history doesn't keep passwords or similar sensitive inf
- U2EZNeko/Nethunter-Bootanimations-SamsungQMG — QMG versions of Nethunter boot animations.
- Vagr9K/GPSTester — GPS tester for Android ROMs
- ViRb3/TrustMeAlready — 🔓 Disable SSL verification and pinning on Android, system-wide
- WankkoRee/WebViewPP — Enable WebView debugging and add vConsole in it. Support WebView, TBS X5, UC U4, Crosswalk(XWalk), X
- WindySha/xposed_module_loader — This is a library that can load  installed xposed modules and load xposed modules by file path. And 
- WuDi-ZhanShen/ShizukuRunner — 以shizuku身份执行命令的安卓小工具。A 50KB android app to run any commands via Shizuku.
- Wuang26/Kaorios-Toolbox — Kaorios Toolbox
- Xposed-Modules-Repo/Hook.JiuWu.Xp — HookVip
- Xposed-Modules-Repo/com.android1500.gpssetter — GPS Setter
- Xposed-Modules-Repo/com.ma.juicesshbypass — 解锁juicessh高级版
- Xposed-Modules-Repo/io.github.yangyiyu08.taplusext — 传送门增强(TaplusExtension)
- Xposed-Modules-Repo/me.kofua.qmhelper — Q音助手
- Xposed-Modules-Repo/org.strawing.customiuizermod — CustoMIUIzerMod
- XspeedPL/PhysicalButtonMod — Physical Button Music Control - a Xposed Module
- Yigang0622/Xposed-Carrier-Edit — A Xposed module that allows you to edit Carrier label on lockscreen
- YiuChoi/SportEditor — 修改计步软件的运动步数的Xposed模块
- YuKongA/DisableMiFontOverlay — [Zygisk] Disable Xiaomi's Font Overlay / 禁用小米字体覆盖
- YumeSource/SensorDecoy_Source — ColorOS满血核心源码
- Yy-ss7/WaterMark — 水印/waterMark
- a3349384/EasyMessenger — 一款Android平台上基于Binder的IPC进程间通信库
- abforce/xposed_art_n — ART module for a built-in enabled Xposed firmware based on AOSP 7
- agentdr8/xsbm_gpe — Old Xposed Statusbar Mods for GPE devices
- aidfarh/DontHideNavbar — Xposed module to prevent hiding of navigation bar in Immersive mode
- alexdonh/magisk-samsung-csc-features — A super minimal magisk module to modify Samsung's CSC features, systemless-ly.
- androidexpert35/Magisk-aptX-HD-Enabler — A simple Magisk module wich enable my aptX™ HD (Hi-Res Bluetooth) Port for all devices systemless-ly
- androidsrc/FirebaseRemoteConfig — This is sample for Firebase remote config.
- arnodenhond/QSCalc — Lightweight Android calculator accessible directly from Quick Settings, featuring notification-based
- asLody/SandVXposed — Xposed environment without root (OS 5.0 - 10.0)
- auag0/ImNotADeveloper — This is an xposed module that hides developer mode and debug state
- blackbbc/Evil-Hide — An android app that can hide other apps' icon in the launcher without root permission. 一个用于隐藏应用的app（
- blast752/galaxyoptool — Have you ever felt the need to give that more boost to your Galaxy Device? Here is the right way, wi
- blast752/galaxyoptool-watch — Have you ever felt the need to give that more boost to your Galaxy Watch? Here is the right way, wit
- blchinezu/XposedRecentTasksRAM — Xposed module for Android 4.x that adds a bar at the top of recent tasks screen showing the amount o
- canyie/NbInjection — PoC of injecting zygote processes by replacing system native bridge support
- canyie/Riru-MomoHider — A Riru module trying to make Magisk more hidden.
- changhuapeng/FrameworkPatcherGO — A Magisk/KernelSU/APatch module to modify framework.jar directly on the phone, to build a valid syst
- char101/navibtn — Xposed module that adds lock and menu button to navigation bar
- cm-3470/android_device_samsung_kminilte — Device tree for G800F (kminilte)
- coderstory/Mi-Purify — 
- coderstory/mi_water — a lsposed module for miui；淘米水 一款基于lsposed的去除miui系统中各种不友好使用限制的模块
- cokkeijigen/FuckDMZJ — FuckDMZJ | 去他妈的DM之家
- ctbear/xposed-lockscreen-wallpaper — Xposed module to set different lockscreen background style
- cypmeen/Binder — 我眼中的Android IPC
- danderfer/Comp_Sci_Sem_2 — According to all known laws of aviation, there is no way that a bee should be able to fly. Its wings
- daniel-beckham/xposed-battery-percentage-text — Xposed module that shows battery percentage on lock screen, in notification shade header, and in sta
- darklord4822/android_device_lenovo_P1m — Device Tree For Lenovo P1m (3.18.19+, LOS14.1). https://vk.com/smart_rom
- dennisfong86/DIY_Systemless_Debloater — Magisk Module Maker using Powershell
- doubleaykay/HeadsUpHide — Xposed module for controlling Heads Up notifications
- dylanneve1/Pixel-8-Props-Magisk-Module — 
- entr0pia/Fdroid-Priv — F-Droid Priviledged Extension (Magisk)
- eritpchy/Fingerprint-pay-magisk-alipay — 支付宝指纹支付 (Fingerprint pay for Alipay)
- eritpchy/Fingerprint-pay-magisk-qq — QQ指纹支付 (Fingerprint pay for QQ)
- eritpchy/Fingerprint-pay-magisk-taobao — 淘宝指纹支付 (Fingerprint pay for Taobao)
- eritpchy/Fingerprint-pay-magisk-wechat — 微信指纹支付 (Fingerprint pay for WeChat)
- ernest33/NCB1 — [XPOSED][MODULE]Change background of notification panel (for [custom]stock roms)
- esabook/AndroidDisplayChanger — GUI app to send `adb shell wm size` to emulate custom screen resolution on android phone
- ext:https://bitbucket.org/oF2pks/adbungfupermissionsetter/src/xda — 
- ext:https://codeberg.org/Berker/practice_suite — 
- ext:https://codeberg.org/LaDaube/PhotoChiotte — 
- ext:https://codeberg.org/s1m/savertuner — 
- ext:https://codeberg.org/swatian/NexNode — 
- ext:https://codeberg.org/zinga/VPNHotspot — 
- ext:https://galexander.org/git/simplesshd.git — 
- ext:https://git.homodian.net/Sapiens_homo/yggproxy — 
- ext:https://gitlab.com/0xlena/scrcpy-android — 
- ext:https://gitlab.com/AuroraOSS/auroradroid — 
- ext:https://gitlab.com/CalyxOS/bitmask_android — 
- ext:https://gitlab.com/Munzzyy/sweep — 
- ext:https://gitlab.com/Munzzyy/tern — 
- ext:https://gitlab.com/SuperFreezZ/SuperFreezZ — 
- ext:https://gitlab.com/TrebleInfo/TrebleInfo — 
- ext:https://gitlab.com/Zinaro/CacheCleanerWidget — 
- ext:https://gitlab.com/alaskalinuxuser/app_ril_control — 
- ext:https://gitlab.com/atorat/plugoffairplane — 
- ext:https://gitlab.com/derSchabi/Stethox — 
- ext:https://gitlab.com/fdroid/fdroidclient — 
- ext:https://gitlab.com/fdroid/privileged-extension — 
- ext:https://gitlab.com/giwiniswut/android-media-rw-remounter — 
- ext:https://gitlab.com/ivankanis/foldio-android — 
- ext:https://gitlab.com/juanitobananas/drowser/tree/HEAD — 
- ext:https://gitlab.com/mudar-ca/PeaceOfMind — 
- ext:https://gitlab.com/nuntius35/wps — 
- ext:https://gitlab.com/openconnect/ics-openconnect — 
- ext:https://gitlab.com/sunilpaulmathew/ashell — 
- ext:https://gitlab.com/vijai/SqliteDBViewer — 
- ext:https://gitlab.com/vijai/screenrecorder — 
- ext:https://metaheavens.de/forgejo/metaheavens/graypause — 
- ext:https://sourceforge.net/p/ghostcommander/svn/HEAD/tree/ — 
- f4bio/magisk-hosts-adblock-moaab — hosts-adblock-moaab
- f4bio/magisk-hosts-adblock-mvps — hosts-adblock-mvps
- fcenesiz/floating-window-usage — How to implement a Floating Window in Android (Picture-in-Picture Mode)
- ferredoxin/QNotified — 一个旨在使QQ变得更好用的开源Xposed模块
- fg607/LockScreenVoiceRecorder — LockScreenVoiceRecorder is an Xposed module that allows you to record voice by press the volume key 
- fgl27/device_motorola_quark — Device tree to build Android OS, ROM, Kernel and recovery for Quark Motorola Moto MAXX
- fivef/audio_stream_music_default — http://forum.xda-developers.com/xposed/modules/mod-volume-keys-change-music-volume-t3238473
- flyskywhy/install-supersu — Install `SuperSU` APP and related files on Android via adb shell command
- gerard87/HwHealthEmoticonConverter — Xposed module: Replace emojis to text in Huawei Health app notifications
- half-duplex/CleanLockscreen — Xposed Framework module to clean up the Android lockscreen
- hamzahrmalik/CopyToast — Xposed mod to show toast message when text is copied to global clipboard
- hamzahrmalik/HijriClock — Xposed module to show Hijri date in statusbar
- hamzahrmalik/Rainbow-Bars — Xposed Mod to colour status bar and navigation bar
- hansionit/Veridex — 在 Android P 版本中，谷歌加入了非 SDK 接口使用限制,这是用于检测非SDK接口的工具
- harrylepotter/WazeBTRouter — Xposed module to route waze audio notifications through BT mono temporarily
- harv/HideableNavBar — Xposed Module: Swipe from/to bottom to toggle navigation bar
- harv/XLed — Deprecated! Xposed module: Configure LED notifications(color, flashing on/off time, etc).
- hbs18/OOSCustomize — OOS Customize
- hdfg159/MIUISafetyPrompt — xposed module - remove MIUI safety prompt
- hezihaog/miui_touch_assistant — 高仿MIUI悬浮球
- hungys/binder-for-linux — An experimental project to port Android Binder IPC subsystem to Ubuntu Linux.
- iambaji/WordPronouncer — Just an app that pronounces given text. with facebook messenger like floating window
- imlk0/OneWord — A Xposed APP to show Haiku on Android Lockscreen SystemUI
- invano/Xposed-Disable_Samsung_BlockingMode_Notification — Xposed module to disable the BlockingMode notification by Samsung
- invinciblevenom/debloat_samsung_android — Universal debloater for Samsung OneUI 2.5 to 6.1
- itandy/Sony-Clock-Fix — Xposed module to fix upcoming alarm notification issue in Sony Clock app
- jack850628/FloatWindow — Float Window app for Android
- jacopotediosi/GAppsMod — Tweak Google apps (e.g., Phone and Messages) to unlock hidden features (e.g., available only in some
- jacopotediosi/GoogleDialerMod-Magisk — A deprecated module to tweak Google Dialer (Phone by Google) Android application to enable hidden fe
- jeanboydev/Android-ReadTheFuckingSourceCode — 😜 记录日常的开发技巧，开发中遇到的技术重点、难点，各个知识点的总结，优质面试题等等。持续更新...
- jeffshee/nekumori-mod — A collection of fixes for some apps to work properly, especially on OnePlus7.
- jminneman/FixedInstall — An xPosed (LP) module to modify Navigation Bar to have volume controls.  Intended for fixed installa
- johanlike/DJY-Nethunter-Magisk-Modules — 适用于所有Android版本的无线固件和应用程序应用程序Nethunter安装模块（Wireless firmware and App application Nethunter installati
- kclay/cyanlockscreen — Xposed Cyanogmod LockScreen Port
- kcxt/pmos-oneplus6 — DO NOT USE, see link below for updated install guide
- kdrag0n/binderlat — A Go program to measure the latency of Binder IPC transactions on Android.
- kelvincrag/Optimizer — A shell script which helps to improve battery health and performance with forced system optimization
- kermittheboi/android-tools-script — v1.2.2 got released!
- kfrozen/BinderSourceCodeLearning — 
- killall-love/ppxShare — 皮皮虾Share
- klxiaoniu/ZuiYouHook — ZuiYouHook
- kolpazar/yavsakjack — An Xposed module for reverting some recent UI changes and adding new functions to the official Twitt
- kqstone/ImmersedStatusBar — Immersed statusbar for miui v6 under xposed framework support
- kuba2k2/ScreenshotFix — [Xposed] Various fixes for the ASUS StitchImage screenshot service.
- kyze8439690/KillSmartBarXposed — A Xposed module which works on Flyme, provide hide smartbar and transparent notification bar on laun
- kzaemrio/ShizukuActivityManager — execute forceStopPackage and clearApplicationUserData by Shizuku and AndroidHiddenApiBypass
- la-niina/Kor — Kor is a floating windows sample code written in kotlin for standout windows aka floating windows ap
- lamminhthien-ntu/One-UI-4.1-Ultra-Debloat — 
- lamminhthien-ntu/OneUI-3.1-Debloat-for-Battery-Optimize — 
- landonasato/Function — According to all known laws of aviation, there is no way a bee should be able to fly. Its wings are 
- littleWhiteDuck/DocumentHook — 通过Hook，当有APP申请访问【Android/data】目录时，自动调用代码授权，省去**两个步骤**
- liyafe1997/AlwaysThemedIcon — Let third-party launcher always get themed icon in MIUI (Maybe also works for other Android based OS
- lizhangqu/plugin-veridex — android 私有api调用检测
- ljlVink/xiaomi_form_hook — 解除小米小窗数量限制
- lohanidamodar/RNLauncher — A custom Android Launcher made with ReactNative
- lohanidamodar/fl_live_launcher — [Updated for Flutter 3] Let's make a android launcher app using Flutter
- lululoid/LMKD-PSI-Activator — Magisk module to fix RAM management by activating psi mode in LMKD which is more efficient, faster a
- malbolgee/ufam — My final paper for the UFAM Computer Science course
- marsyy/littl_tools — 
- materialos/android-icon-pack — Material Open Source's Android Icon Pack Running on Adian Follestad's Polar Dashboard
- meolunr/FalseBattery — A make false battery xposed module
- miapuffia/RemoveClearAllNotificationsButton — An Xposed module that removes the Clear All button from the notifications panel.
- microg/UnifiedNlp — Alternative network location provider for Android, with plugin interface to easily integrate third-p
- milouk/Sphinx-Bullhead — Sphinx Custom Linux Kernel for Bullhead (Nexus 5X)
- mjlong123123/TestFloaWindow — App show Float window via window manager.
- morening/HelloSystemUI — How to show/hide status bar and navigation bar ?
- multiwirth/aptx-HD-magisk — A magisk module to add aptx(HD) libs to android oreo up to R
- myflavor/NoActive-V2 — NoActive UI版本
- nVoxel/IPCDemo — Simple demonstration of IPC in Android using Binder
- nadeemsultan/HideCarrierLabel — Xposed module for Lollipop that hides the carrier label on the lockscreen
- nadeemsultan/HideNotificationHandle — A small Xposed module that hides the handle when you pull down the notification panel.
- nickmitchko/SamsungBatteryFixer — Xposed module to beat 80% charging limit on root
- nikhilbawane/LiveIcons — LiveIcons - Xposed module that animates the notification icon of the AOSP messaging app.
- niklas389/op5t_q_modpack — Magisk Module for OnePlus OxygenOS 10
- nivisi/LeafyLauncher — 🌱 An Android Launcher built with Flutter. Inspiring. Minimalistic. Simple.
- nkh-lab/aosp-cpp-binder — Test Binder between native server-client.
- nooriro/volte-kr-crosshatch — A magisk module that systemlessly activates VoLTE on South Korean carriers (SKT, KT, and LGU) for Pi
- nthuat/SimpleFloatingWindow — Simple Floating Window
- oddlyspaced/system-overlay-template — Template folder structure for Magisk Modules which can be used to replace a system app systemless-ly
- okhsunrog/vpnhide-zygisk — Rust Zygisk module hiding VPN interfaces from selected apps via libc PLT hooks
- omerakgoz34/magisk-cloudflare-public-dns-ipv4 — Systemless Cloudflare DNS for IPv4 via Magisk Modules
- omerakgoz34/magisk-google-public-dns-ipv4 — Systemless Google DNS for IPv4 via Magisk Modules
- osmanonurkoc/OnePlusAdaptive — OxygenOS icons are fully adaptive!
- owenworley/Xposed-Disable_Galaxy_Gear_Notifications — Xposed module to hide the Galaxy Gear ongoing notification
- oxygen-updater/build-props — Collection of `build.prop` files or `getprop` outputs of OnePlus devices
- packyan/Magisk-Font-Changer — It's a Magisk template(v1500)  with python script to make Magisk Module and change Andriod fonts sys
- pbombnz/Spoof-My-Device — Using the Xposed Framework, will allow your device to appear as a completely different to specific a
- plwt/AmazonScreenshot — Shell script using ADB to take a screenshot from an Amazon Fire TV device.
- ppajda/android_kernel_oneplus_sdm845 — XTD kernel for OnePlus 6(T) build with clang 14
- ppajda/android_kernel_oneplus_sm8250 — XTD kernel for OnePlus 8 series build with latest clang
- prasansrini/aidl-blog — AIDL understading blog.
- programminghoch10/MobileIconChanger — XPosed module to change the mobile data icons
- programminghoch10/ReVancedRepackaged — ReVanced, but patched locally.
- programminghoch10/UpsideWifi — XPosed Module to turn the WiFi icon upside down.
- pyshivam/imeimasker — IMEI Masker
- qdykernel/Build_Oneplus_Realme_Action — Build the BaKaSU kernel for OnePlus/Realme
- quuppalabs/.github — Quuppa Labs Organization readme
- qxtx244/XposedMod-xStatusBar — The xposed mod that custom statusbar
- rajdeep-3305/android-porting-guide — All-in-one Android custom rom, GSI, recovery porting guide
- rarecoil/open-dumpling — Scripts and images for MicroG+LineageOS 16.0 on OnePlus 5T with a locked bootloader.
- raywdude/XposedAppSettingsMod — Xposed Module App Settings with working forced Kitkat immersive mode + Notification Toggle for immer
- razinj/context_launcher_legacy — Android Launcher built using React Native
- romankh/gat-app — Android app for sending several types of SMS like Class 0 (Flash SMS), Type 0 (Silent SMS), Message 
- rovo89/XposedMods — Modifications using the Xposed framework
- rovo89/XposedTools — These tools can be used to compile and package the Xposed framework.
- rovo89/android_art — Android ART with modifications for the Xposed framework.
- ru426/com.ru426.android.xposed.parts.lockscreen — com.ru426.android.xposed.parts.lockscreen
- ru426/com.ru426.android.xposed.parts.recents_task — com.ru426.android.xposed.parts.recents_task
- runo280/ShamsiDate — Shamsi date on lockscreen via Xposed framework
- rzwuhan/android_binder_sample — android binder service sample
- saifsms91/Shell-script-for-debugging-Android-Application-in-Wifi-mode — To test your applications in development over Wi-Fi I have written a small shell script to debug the
- shagu/pixelmod — An AOSP based custom ROM for the Google Pixel 5 (redfin) devices
- shivangswain/joypixels — Magisk module to systemlessly replace emoji font with JoyPixels®
- shvetsovart/itmo-android — Android Laboratory Works made in ITMO
- simonsmh/blobmoji — Noto Emoji with extended Blob support
- singun-lxd/SecureLogin — Request login info from own apps
- sixf0ur/SnapPass — A Xposed module to bypass snapchat screenshot detection
- sleepchild/wireguard — plain simple firewall for android
- smileorigin/adb_wifi — Debugging android program with wifi
- snanmre/custom-navigation-bar — Customizing android navigation bar - System UI
- soksx/meizuiconfix — Xposed Module for Fix Meizu Notification Icon
- spacecaker/AcerLocksreenSwitch — Xposed Module to switch to AOSP Lockscreen Special thanks to MohammadAG
- speedx10/live — ZLMediaKit + MVPGB28181 + REDIS + MediaUI
- sudoskys/Root — ？什么你说Root？我不到啊  | 致力于编写全面详细的Root教程文档 | 刷机 | 安卓
- svoboda18/magiskboot — (dirty) MagiskBoot - Boot Image Modification Tool (Windows)
- tcc0lin/headwolf — Scaffolding for agile development based on Xposed and Sekiro/基于Xposed和Sekiro搭建的敏捷开发的脚手架:gift:献给懒汉们的小
- themalwarenews/Garuda — Android Penetration Testing setup tool. Garuda automates the installation of the required tools to p
- tiann/DirtyPipeRoot — Using DirtyPipe to gain temporary root access for Android devices.
- tinkernels/zygisk-module-mipushfake — Zygisk module for MiPushFramework.
- treygilliland/adb_all — Android Debugging Bridge (ADB) compilation of solutions and methods that can be used for controlling
- tuanvhit/AndroidToolkit4Dev — Toolkit to help developer build tools android
- tychoregter/ios13emoji — A Magisk module which systemlessly replaces the Android system emoji to Apple's iOS 13.2 emoji
- tylerolson/SnapchatDarkMode — Enables the experimental dark mode feature in Snapchat on Android.
- vaginessa/ROM-REPO — ROM REPO for GT-I9505 jfltexx jflte Samsung Galaxy S4 int. Edition
- vilebbit/Zygisk-SolisHook — A Zygisk hooking module
- viniciusthiengo/PockerHijack — Projeto Android (Notificações Bolha) do artigo
- vivian8421/MiPush-Enhance — 小米push增强模块
- w568w/XposedChecker — [Deprecated] Check whether your xposed has been enabled.
- w568w/XposedDetectLib — [Deprecated] A light-weight yet powerful solution library for detecting xposed installation.
- wanam/SimpleBatteryText — Simple Xposed battery text module for Android Nougat 7.0/7.1 based on http://repo.xposed.info/module
- wanam/SmartNetwork — This is an xposed module that automate your device services: GPS, BT, Sync, NFC, WiFi... for better 
- wanam/SwapNavBar — An Xposed module to swap the navigation bar buttons: back and recent
- wareash/Android_Project — 历史工程档案：Android 5.x Framework、Binder、AIDL、JNI/HAL 板级实验
- wasdennnoch/AndroidN-ify — [Discontinued] An Xposed module to use features introduced in Android N on your LP+ Device
- wasdennnoch/LockMod — [Xposed] Adds various tweaks to the Lollipop+ lockscreen
- weathondev/CustomAlertSlider — This app allows you to customize your Notification Slider on the Oneplus 3 (Root & Xposed required!)
- weixiansen574/AlarmShell — 基于系统闹钟的定时执行Shell脚本的LSP模块
- weixiansen574/DnsBlocker — 基于hook的域名屏蔽器
- wonbinnlee/AutoClick — 根据设置的时间间隔自动点击或滑动屏幕，悬浮窗可以悬浮在任何应用之上，并且根据悬浮窗左上角的位置获取屏幕位置。
- wuxianlin/ColorOSMagisk — Magisk Module for ColorOS
- wuyr/HookwormForAndroid — 一个基于Magisk&Riru的Module，可以助你用超低成本开发各种Hook插件，无须Xposed
- xadoban/gpsjoystick — #GPSJoystick This module converts user-installed apps to system apps (systemlessly thru magisk, with
- xiaowine/Fuck_Home — 墨•桌
- xsoloking/example-4-access-internal-hidden-apis — An example to build App references some hidden APIs of framework.jar
- xxv/adb_scripts — Android adb shell scripts for working with packages
- yangpeng7/SyncBinder — Android Sync Binder
- yeqiling/BlockDouBanAD — 屏蔽豆瓣App广告
- yonghen/chimi- — MIUI13/MIUI14 增强扩展模块 (LSPosed/Xposed) MIUI13/MIUI14 MIUI enhancement extension module
- yourbestregard/AzmunaasToolbox — A collection of modules modified by me and for personal use, as well as modules I made myself for pu
- youssefnoser/MagiskHluda — Run a more undetectable frida server on boot using magisk 🔐✅
- yujincheng08/BiliRoaming — 哔哩漫游，解除B站客户端番剧区域限制的Xposed模块，并且提供其他小功能。An Xposed module that unblocks bangumi area limit of BILIBILI 
- z2-dev/android_device_zuk_z2_plus — Android device configuration for ZUK Z2 (z2_plus)
- z2-dev/android_device_zuk_z2_row — Android device configuration for ZUK Z2 Pro (z2_row)
- zacharee/SystemUITunerRedesign — Replacement/extension for the stock Android System UI Tuner.
- zhang0281/UnlockMiui — 解锁MIUI+
- zhanghai/SystemUiHelper — Helper for dealing with Android System UI visibility
- zhanglelife/testAndroid — android 日常代码整理仓库
- zobaer53/FloatingWindowSideBarLauncher — It contains list of installed apps in an always-on sidebar that launches an app if clicked.
- zst123/TSB-Test — Xposed: Test version for Tinted StatusBar (based on Beta 6)
- zst123/Xposed-DisableCriticalBatteryShutdown — Xposed: Disables the Auto-Shutdown when Android detects a critical battery level
- ztc1997/FakeDCBacklight — Enable Extra dim when the brightness is lower than the minimum screen brightness.  在亮度低于最低屏幕亮度时启用极暗。
- zuk-devs/android_device_zuk_z2_plus — Android device configuration for ZUK Z2 (z2_plus)
- zywudev/AndroidKeepAlive — Android 8.0 保活实践

## Gone (20)

- contact/report-abuse
- ejiaogl/FuckCoolapk
- Wine-Network/AOD_For_MIUI
- lliioollcn/PPHelper
- OLIET2357/HCEFUnlocker
- rhunk/SnapEnhance
- EasyAuthorize/TgPlus
- ﻿https:/github.com
- AmanoTeam/Nai
- chrisdperumal/HideMyVPN
- yagiyuu/LineXtra
- ReSo7200/InstaEclipse
- LeNerd46/SpotifyPlus
- particle-box/PurrfectSnap
- sumver/HackVipForcomfdtune
- makeloveandroid/WechatAi
- mmjzmmww/FloatingClouds
- Slacker-LLC/wx-pad
- q307334735/HyDockUnlock
- Hoerire/XiaoHengTiao

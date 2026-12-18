# TODO
- [ ] Before each push: re-scan new files for absolute paths/personal data (CLAUDE.md Safety).

## Needs the user
- [x] Platform-37 licence accepted by the user; xposed-modern builds with compileSdk 37 (2026-12-18).
- [x] Emulator verification on API 36 + Magisk 31.1 (2026-12-18) — see TEST_REPORT.md §5.
- [x] Xposed templates on Vector 2.2 and app-shizuku on Shizuku 13.6 — emulator-verified (2026-12-18).
- [x] Root-caused Vector live remote-pref delivery to system_server (= upstream #1083; fix PR #1109 open). Re-test xposed-modern live toggle once a Vector release contains #1109 (`/android-update` will show the new release).
- [ ] KernelSU / APatch runtime test (needs an emulator kernel with KernelSU LKM or APatch — not done).
- [ ] Approve any on-device test (nothing has been installed on a phone).

## Next (Claude)
- [ ] Review defects still open: D9 (24 citation range/symbol mismatches — make `validate` check every
      cited symbol is inside the range), D10 (legacy XposedBridge android_max too narrow), D11 (symbol/code limit ×2/×3, no per-project spread).
- [ ] KB gaps from blind review: QS brightness slider hide, gesture pill hide, private DNS (DNSToggle/adns cloned), per-app heads-up blocking,
      call recording (BCR, ShizuCallRecorder), Oxygen-Customizer, OShin, XiaomiHelper.
- [ ] Analyse next curated batch (see ROADMAP Phase 2): Dhizuku, Shelter, blocker, rethink-app, Thanox,
      InstallerX-Revived, Oxygen-Customizer, ColorOSNotifyIcon, HyperIsland, NeoZygisk/ReZygisk, sameerasw/essentials, TrackerControl.
- [ ] OxygenOS/ColorOS coverage (few vendor-oplus records).
- [ ] AOSP sparse paths: WindowManagerService/WindowState, InputDispatcher, KeyGestureController tests.
- [ ] Weekly `ardl update`; dispatch re-analysis queue.
- [ ] Grow eval to 150 queries (half written blind by an independent agent).

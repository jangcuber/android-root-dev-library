# INDEX — where things are

- **Rules for Claude**: `CLAUDE.md` · **Skills**: `.claude/skills/android-*/SKILL.md`
- **Search CLI**: `tools/ardl.py` → `tools/ardl/search.py` (hybrid FTS5 + Korean mapping in `tools/ardl/taxonomy.py`)
- **Pipeline**: discover.py → meta.py → triage.py → fetch.py → indexer.py → validate.py; orchestrated by update.py
- **Schemas/briefs**: `docs/FEATURE_SCHEMA.md`, `docs/ANALYST_BRIEF.md`
- **Data**: `data/features/` (analysis), `data/projects/` (curated/deep records), `data/candidates.json`
  (all discovered), `data/state/` (meta, triage, fetch, index, update state, re-analysis queue)
- **Components**: `components/ardl-logic/src/main/kotlin/dev/ardl/logic/`
  - KeyPressDetector · SwipeClassifier · Sh/ShellResult/CommandRunner · SettingsPlan · ProfileResolver
  - EnvironmentParser (root manager, ROM) · CrashLoopGuard · RingLog · ApiLevels
- `components/ardl-android/src/main/kotlin/dev/ardl/android/`
  - shell/ RootShell (libsu) · ShizukuShell + ShellUserService (AIDL) · AppShell · PrivilegeSelector
  - settings/ SettingsManager (journal + restoreAll) · env/ AndroidEnvironment, XposedFlag
  - events/ SystemEvents · input/ KeyGestureAccessibilityService · action/ ActionExecutor
  - overlay/ OverlayController · tile/ ToggleTileService · recovery/ SafeMode
  - profile/ ForegroundAppDetector · log/ Logs · compat/ Compat
- **Templates**: `templates/android/{app-plain,app-compose,app-root,app-shizuku,app-automation,app-customizer,xposed-legacy,xposed-modern}`,
  `templates/modules/{magisk-module,kernelsu-module,apatch-module}`; generator `tools/new_project.py`; module zipper `tools/build_module.py`
- **Emulator test helpers**: `tools/emu/smoke_apps.sh` (install/launch/crash check, emulator serials only), `tools/emu/ui.sh` (tap-by-text, UI text dump)
- **Status docs**: PROGRESS.md · TODO.md · ROADMAP.md · TEST_REPORT.md · SOURCES.md (generated) · COMPATIBILITY.md · THIRD_PARTY_NOTICES.md · docs/STATS.md (generated)

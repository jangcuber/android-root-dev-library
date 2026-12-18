# ROADMAP

## Phase 1 — foundation (done, 2026-12-18)
- Discovery from awesome-android-root, Xposed-Modules-Repo, F-Droid index, ~90 GitHub topic/keyword searches
- Metadata/triage/de-dup, shallow clones within a 10 GB budget, sparse AOSP/LineageOS/crDroid checkouts
- Feature-level analysis of ~60 core projects (8 parallel analyst agents), path/symbol validation
- SQLite FTS5 + Korean synonym search, symbol index (~860k symbols), live ripgrep code search
- Kotlin components with unit tests, 8 Android + 3 module templates (built), 6 Claude skills
- Update pipeline (resumable), eval set + independent review

## Phase 2 — coverage
- Deep-analyse the next ~40 curated projects (priority: Dhizuku, Shelter, blocker, rethink-app,
  Thanox, InstallerX-Revived, Hail, Canta, Neo-Backup, SAI, InstallWithOptions, MMRL, AdAway, PCAPdroid,
  termux, MaterialFiles, sameerasw/essentials, Oxygen-Customizer, ColorOSNotifyIcon, HyperIsland, ReZygisk/NeoZygisk)
- OxygenOS/ColorOS depth (vendor-oplus has few records), AOD/widgets, audio routing, camera
- More AOSP sparse paths (WindowManagerService, KeyGestureController, InputDispatcher)

## Phase 3 — quality
- Grow eval set to 150 queries written by an independent agent; track hit@5/MRR per category
- Optional local semantic re-ranking (e.g. small on-device embedding via sentence-transformers if installed) — only if eval shows lexical gaps
- Emulator verification of templates (AVD with Magisk via rootAVD) — requires user approval to install system images

## Budget policy
`sources/` ≤ 10 GB. Repos > 400 MB are skipped or sparse-checked-out. Exceeding requires user approval.

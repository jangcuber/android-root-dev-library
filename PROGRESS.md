# PROGRESS

## 2026-12-18 — Phase 1 complete (status: built+unit-tested tooling; KB populated)

| target (spec) | result |
|---|---|
| 300+ candidates | **5,013** discovered (4,806 after rename/dup merge) from awesome-android-root, Xposed-Modules-Repo org (780), F-Droid index (292), ~90 GitHub topic/keyword searches, README links |
| 100+ valuable projects | **379** curated+deep project records (+5 sparse AOSP/LineageOS/crDroid trees), cloned & symbol-indexed; 387 reference-only; 20 gone |
| 50+ deep-analysed | **63 projects** with feature-level records (+ AOSP / LineageOS / crDroid sparse trees) |
| 300+ features | **485** feature records, **485 validated** (path exists, symbol in file, lines in range, commit = clone HEAD) |
| search | FTS5 + Korean→English mapping + synonyms + filters; 662k symbols; live ripgrep |
| eval ≥ 50 queries | 69 own queries: hit@1 0.899 · hit@5 1.000 · MRR 0.943; 40 blind queries by an independent agent (34 judged): hit@1 0.824 · hit@5 1.000 · MRR 0.904 after fixes |

Reuse verdicts across features: copy 93 · adapt 309 · reference-only 83.

### Done
- Tooling `tools/ardl/` (discover, meta, triage, fetch, indexer, validate, search, update, evaluate, docs) + `tools/new_project.py`, `tools/build_module.py`; 11 Python unit tests.
- 8 parallel analyst agents (root/modules, Xposed, Shizuku/app-mgmt, SystemUI+AOSP, vendor ROMs, input/automation, tiles/windows/launcher, battery/perf/audio/network).
- Components `ardl-logic` (19 JUnit tests) + `ardl-android` (release AAR builds).
- 8 Android templates (all assemble) + 3 module templates (validated + zipped); generator verified end-to-end.
- 6 Claude skills, CLAUDE.md rules, docs (README, INDEX, ROADMAP, SOURCES (generated), COMPATIBILITY, THIRD_PARTY_NOTICES, TEST_REPORT, docs/STATS.md).
- Update pipeline executed once (`update --no-discover --no-fetch`) → reports/update-20261218-0157.md.
- Symbol extractor now tracks nested classes (correct `Class.method` containers).
- Independent blind review → licence filter/class, Korean terms, negation, vendor aliases, weak-match warning fixed (16 Python tests).
- Disk: pruned 77 off-topic clones (games, browsers, chat mods, root-hiding tools) → sources/ 7.3 GB of 10 GB.

### 2026-12-18 (cont.) — platform 37 + emulator verification (user-approved)
- Platform-37.0 licence accepted by the user → xposed-modern builds at compileSdk 37.
- Rooted API-36 emulator (rootAVD + official Magisk 31.1): 6 apps and the Magisk module template **emulator-verified**; 4 bugs found and fixed (RootShell non-root fallback, automation missing WRITE_SETTINGS + no retry, module logs 0777).
- New scripts `tools/emu/smoke_apps.sh`, `tools/emu/ui.sh`.
- Vector 2.2 + Shizuku 13.6 installed on the emulator (user-approved): both Xposed templates and app-shizuku **emulator-verified**; 2 more template bugs fixed (xposed-modern had no entry point; settings overwritten on each bind). Live remote prefs not reaching system_server root-caused (Vector cold-boot service-instance split; matches upstream #1083 / PR #1109) and documented in template + COMPATIBILITY.

### Decisions
- Root-hiding / integrity-spoofing / app-cheating projects are kept as metadata only (not curated, not analysed).
- LSPosed/LSPosed is closed-source now → JingMatrix/Vector analysed as the open framework.
- libxposed API 102 needs compileSdk 37 → user accepted the platform-37.0 licence (2026-12-18); full build now passes (verifySdk=36 kept as fallback).

## 2026-12-18 — moved + published
- Project moved to a permanent folder (`~/android-root-dev-library`) and published (user-approved, public) to
  https://github.com/jangcuber/android-root-dev-library — 634 files (~7.5 MB). Not published: `sources/`,
  `data/kb.sqlite`, `data/state/` (now gitignored: absolute paths + caches). Personal paths removed from
  `tools/emu/smoke_apps.sh` (now `$SHOT_DIR`), `reports/independent_review.md`, `reports/index_rebuild.log`.
- Fresh-clone check: unit tests OK; `index` alone makes feature search work (records UNVALIDATED until `fetch`);
  `fetch --only GravityBox/GravityBox` + `validate` → 13 records valid.

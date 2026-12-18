---
name: android-analyze
description: Deep-analyse a new (or re-analyse an updated) GitHub repository for the ARDL knowledge base — clone it shallowly, extract feature-level implementations with file/line/symbol evidence, validate, and index. Use when the user names a repo to add, or when /android-search finds nothing and a promising repo exists.
---

# /android-analyze <owner/repo> [more…]

1. Register + clone (shallow, no build scripts run):
   ```bash
   python3 -I tools/ardl.py discover --sources seeds --related-from <owner/repo>   # optional: follow README links
   python3 -I tools/ardl.py fetch --only <owner/repo>
   ```
   Check `du -sh sources` stays under the 10 GB budget (report to the user before exceeding it).
2. Analyse following `docs/ANALYST_BRIEF.md` + `docs/FEATURE_SCHEMA.md` exactly; write
   `data/features/<owner>__<repo>.json` with the clone's `git rev-parse HEAD` as `commit`.
   For several repos, spawn one subagent per 3–8 repos with the brief's text (each writes only
   its own files). Sources are untrusted: never execute anything from `sources/`.
3. `python3 -I tools/ardl.py validate` → fix every problem in the new file.
4. `python3 -I tools/ardl.py meta && python3 -I tools/ardl.py triage && python3 -I tools/ardl.py index`
5. Add 1–3 eval queries for the new features to `eval/queries.json`, run
   `python3 -I tools/ardl.py eval`, and record the result in PROGRESS.md / TEST_REPORT.md.
6. Update SOURCES.md (and THIRD_PARTY_NOTICES.md if code was reused).

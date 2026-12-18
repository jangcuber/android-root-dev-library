---
name: android-update
description: Refresh the ARDL knowledge base — discover new projects, detect new commits/releases, archived or deleted repos, update clones, incrementally reindex, and re-analyse features whose source changed. Use when the user asks to update/refresh the library or periodically.
---

# /android-update

1. `python3 -I tools/ardl.py update` (resumable; re-run after interruption — it continues at the
   unfinished step). Options: `--no-discover`, `--no-fetch`.
2. Read the generated `reports/update-<run>.md`: new/gone/archived/renamed/new-release projects,
   fetch results, and the **re-analysis queue** (`data/state/reanalysis_queue.json`).
3. For queued projects whose features no longer validate, re-run `/android-analyze` on them.
   Keep the old feature file's history: the new file's `commit` replaces the old one only after
   validation passes; note removed/changed features in PROGRESS.md.
4. Mark gone/archived projects in SOURCES.md (their clones stay as references).
5. `python3 -I tools/ardl.py dedupe` → review forks/mirrors list.
6. `python3 -I tools/ardl.py eval` — if hit@5 drops, investigate before finishing.
7. Summarise the report to the user; disk usage vs the 10 GB budget.

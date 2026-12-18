# THIRD-PARTY NOTICES

## Code shipped in this repository
`components/` and `templates/` are **original code written for ARDL** (intended licence: Apache-2.0).
They re-implement techniques documented in the KB; no third-party source files were copied, except:

| file | origin | licence | note |
|---|---|---|---|
| `templates/modules/*/META-INF/com/google/android/update-binary` | equivalent of topjohnwu/Magisk `scripts/module_installer.sh` | GPL-3.0 (Magisk) | ~20-line installer stub that every module ships; managers replace it at install time |
| `templates/android/xposed-modern` structure (META-INF/xposed/*, packaging block) | libxposed/example | Apache-2.0 | structure/config only |
| `templates/android/app-shizuku` provider declaration | RikkaApps/Shizuku-API README | MIT | manifest snippet |

## Runtime dependencies used by components/templates
| artifact | licence |
|---|---|
| com.github.topjohnwu.libsu:core 6.0.0 | Apache-2.0 |
| dev.rikka.shizuku:api / provider 13.1.5 | MIT |
| org.lsposed.hiddenapibypass:hiddenapibypass 6.1 | Apache-2.0 |
| io.github.libxposed:api / service 102.0.0 | Apache-2.0 |
| de.robv.android.xposed:api 82 (compileOnly) | Apache-2.0 |
| AndroidX / Jetpack Compose / kotlinx.coroutines | Apache-2.0 |

## Analysed sources
Everything under `sources/` is third-party code kept locally for analysis only and is **not
redistributed** (gitignored). Each feature record states the source licence and a `reuse` verdict.
Licence caveats found during analysis: AutoTask (LICENSE Apache-2.0 vs "All rights reserved"
headers), DexKit (Apache-2.0 with LGPL-3.0 native core), FirefdsKit and QuickSwitch (no LICENSE file),
HyperCeiler FlagSecure.java (apparently derived from GPL-3.0 DisableFlagSecure without header),
TapTap TFLite models (unclear licence). Treat these as reference-only until clarified.

When you copy code from a KB source into a new project, add a row here (or in that project's own
notices file) with source repo, commit, path and licence.

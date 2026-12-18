# Android Root Dev Library (ARDL)

루팅된 안드로이드 기기용 앱·모듈을 **기존 오픈소스 구현을 재활용해** 빠르게 만들기 위한 로컬 개발 지식베이스.
GitHub 링크 모음이 아니라 **기능 단위 구현 위치(파일·라인·심볼·커밋)**, 호환성, 라이선스, 재사용 컴포넌트,
검증된 템플릿, Claude Skills를 함께 관리한다.

## 처음 clone 한 뒤 (검색 준비)

이 저장소에는 서드파티 소스 clone(`sources/`, 약 7 GB), 검색 인덱스(`data/kb.sqlite`), 로컬 상태(`data/state/`)가
들어 있지 않다. 템플릿·컴포넌트·문서는 바로 쓸 수 있다. 기능 검색은 `index` 만 실행하면 동작하고(clone 전에는 결과에
`✗UNVALIDATED` 표시), 코드 발췌(`show --code`)·심볼/코드 검색·`validate` 는 `fetch` 로 해당 저장소를 받은 뒤 동작한다.
요구 사항: Python 3.12+ (stdlib only), git, ripgrep. `gh` CLI 로그인은 `update`/`meta` 에만 필요하다.

```bash
python3 -I tools/ardl.py index                  # data/kb.sqlite 생성 → 기능 검색 가능
python3 -I tools/ardl.py fetch --tier deep      # 심층 분석 저장소를 sources/ 에 얕게 clone (수 GB; --only owner/repo 로 일부만)
python3 -I tools/ardl.py index                  # clone 한 저장소의 심볼까지 다시 인덱싱
python3 -I tools/ardl.py validate               # 인용 경로·라인 확인
```

`fetch` 는 각 저장소의 **현재 HEAD** 를 받으므로 레코드에 적힌 커밋 이후 코드가 바뀐 곳은 `validate` 가
불일치로 보고한다 (`/android-update` 가 재분석 큐로 처리). 레코드의 GitHub 링크는 커밋 고정이라 항상 원래 코드를 가리킨다.

## 빠른 사용

```bash
# 기능 검색 (한국어/영어, 필터 가능)
python3 -I tools/ardl.py search "볼륨 버튼 길게 누르면 손전등" --type feature
python3 -I tools/ardl.py search "status bar clock seconds" --vendor samsung --android 14
python3 -I tools/ardl.py search "freeze app" --root shizuku --license permissive
python3 -I tools/ardl.py show keymapper:trigger-state-machine --code     # 레코드 + 코드 발췌
python3 -I tools/ardl.py search "interceptKeyBeforeQueueing" --type symbol
python3 -I tools/ardl.py search "charge_control_limit" --type code       # ripgrep over sources/

# 새 프로젝트 생성 / 모듈 zip 빌드
python3 -I tools/new_project.py --list
python3 -I tools/new_project.py app-customizer ~/dev/volkey --package com.me.volkey --name VolKey
python3 -I tools/build_module.py templates/modules/kernelsu-module out/mod.zip

# 유지보수
python3 -I tools/ardl.py update        # 발굴·메타·diff·clone 갱신·증분 인덱싱·재분석 큐·보고서 (재개 가능)
python3 -I tools/ardl.py validate      # 모든 기능 레코드의 경로/심볼/라인이 실제 코드와 일치하는지 검증
python3 -I tools/ardl.py eval          # 검색 품질 평가 (eval/queries.json)
python3 -I tools/ardl.py docs          # SOURCES.md, docs/STATS.md 재생성
```

Claude Code에서는 `/android-search`, `/android-build`, `/android-analyze`, `/android-update`,
`/android-compatibility`, `/android-review` 스킬을 쓴다 (규칙은 `CLAUDE.md`).

## 구성
| 경로 | 내용 |
|---|---|
| `tools/ardl/` | 발굴·메타·트리아지·clone·인덱서·검색·검증·업데이트·평가 (Python stdlib + SQLite FTS5 + ripgrep) |
| `data/features/*.json` | 기능 단위 분석 레코드 (프로젝트별, 분석 커밋 고정) — 스키마 `docs/FEATURE_SCHEMA.md` |
| `data/projects/*.json` | curated/deep 프로젝트 레코드 |
| `data/kb.sqlite` | 생성물 (gitignore) — `ardl index`로 재생성 |
| `sources/` | 얕은 clone (gitignore, 10 GB 예산) |
| `components/` | 재사용 Kotlin 라이브러리 `ardl-logic`(JVM, 단위 테스트) + `ardl-android` |
| `templates/android/` | 8개 Android 템플릿 (한 번의 Gradle 빌드로 검증) |
| `templates/modules/` | Magisk / KernelSU(WebUI) / APatch 모듈 템플릿 |
| `.claude/skills/` | 프로젝트 전용 Claude Skills |
| `eval/` | 검색 평가 질의·결과 |
| `reports/` | 업데이트·fetch 로그와 보고서 |

현황은 `PROGRESS.md`, 통계는 `docs/STATS.md`, 프로젝트 목록은 `SOURCES.md`, 검증 결과는 `TEST_REPORT.md`.

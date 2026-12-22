# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 이 저장소가 하는 일

클로드(Claude Code)를 잘 쓰는 법을 넓게 찾아 모으고, 분야별로 정리해서 추천한다. 대상은 도구(플러그인, 스킬, MCP 도구 등)와 방법(작업 방식, 팀 구성 방식 등) 모두다. 사용자가 무엇이 있는지 몰라도 클로드가 찾아서 알려 주는 것이 목적이다. 모은 것은 어느 프로젝트에서든 쉽게 가져다 쓸 수 있는 형태로 남긴다.

## 일하는 원칙

- **조사해서 추천한다.** 공식 문서, 만든 곳, 쓰는 사람들의 글을 넓게 찾아보고 취합해서 판단한다.
- **처음 듣는 사람 기준으로 설명한다.** 이름만 던지지 않고, 무엇을 하는 것이고 어떻게 동작하며 왜 권하는지를 적는다.
- **옮겨 쓸 수 있게 만든다.** 설정·스킬·훅을 만들 때는 어디에 두는 것인지 밝힌다.
  - 모든 프로젝트 공통: `~/.claude/` 아래 (`CLAUDE.md`, `settings.json`, `skills/`, `agents/`, `commands/`)
  - 프로젝트 하나에만: 그 프로젝트의 `CLAUDE.md`, `.claude/settings.json`, `.claude/skills/` 등
- **근거 없는 팁은 적지 않는다.** 출처 링크와 확인한 날짜를 단다. 한 곳에서만 본 주장이나 만든 사람의 홍보만으로는 추천하지 않는다.
- **가장 최신 Opus로 파일을 바꾼 일은 끝내기 전에 가장 최신 Fable 모델로 검토한다.** 다른 모델로 도는 세션에는 해당하지 않는다.
  - 무엇을: 파일을 바꾼 일만 검토한다(코드, 설명 파일, 문서, 설정). 파일을 바꾸지 않은 답변은 검토하지 않는다.
  - 언제: 사용자에게 끝났다고 알리기 전에 한다. 커밋한다면 커밋 전에 한다.
  - 어떻게: 서브에이전트(따로 띄우는 클로드)를 새로 띄운다. Agent 도구의 `model`을 `fable`로 준다. `subagent_type`을 `fork`(지금 대화를 그대로 이어받는 복사본)로 하면 모델 지정이 무시되고 Opus로 돌므로 쓰지 않는다.
  - 검토하는 쪽에 줄 것: 바뀐 내용과 목적만 준다. 작업한 쪽의 결론은 미리 알려 주지 않는다.
  - 그다음: 지적이 나오면 고치거나, 고치지 않는 이유를 사용자에게 알린다. 고친 것을 다시 검토하지는 않고, 무엇을 고쳤는지만 알린다.
  - 띄울 수 없으면: 검토하지 못했다고 사용자에게 알린다. 다른 모델로 대신하고 검토했다고 하지 않는다.
  - 이 저장소에서 `/research`나 `/toolkit:ask`를 돌릴 때, 거기 있는 "다른 에이전트가 출처를 다시 확인"하는 단계는 그대로 하고, 이 검토는 마지막에 따로 한 번 더 한다.
  - 2026-12-08 기준 가장 최신은 Opus 5.5, Fable 5.2다. 모델이 새로 나오면 새것을 쓴다.
- 글쓰기는 사용자 전역 규칙(`~/.claude/CLAUDE.md`)을 따른다: 쉬운 한국어, 결론 먼저, 짧은 예시.

## 폴더 구조

```
README.md           처음 보는 사람용 소개, 설치·업데이트·시험해 보는 법, 깐 것이 어디까지 적용되는지(설치 범위)
ARCHITECTURE.md     안에서 어떻게 돌아가나: 목록, 명령 셋의 흐름, 스크립트, 남는 파일, 안전장치. 스크립트나 스킬 안내문을 바꾸면 같이 고친다
.claude-plugin/      이 저장소를 마켓플레이스 kitpick으로 등록 (marketplace.json)
docs/               방법 정리. 주제마다 한 파일 (형식은 docs/README.md)
docs/superpowers/    설계 문서(specs/)와 구현 계획(plans/)
plugins/toolkit/catalog/   목록. 도구나 방법 하나마다 설명 파일 하나 (entries/), 분야 14칸 (categories.json)
plugins/toolkit/.claude-plugin/  플러그인 정보 (plugin.json, 판 번호는 적지 않음)
plugins/toolkit/skills/    세팅 명령 /toolkit:setup (setup/SKILL.md), 물어보기 명령 /toolkit:ask (ask/SKILL.md)
plugins/toolkit/scripts/   설명 파일 검사·분야별 표(catalog.py), 설정 합치기(merge_settings.py), 세팅 명령의 추천·화면 그리기·기록·안내 문서 쓰기(setup.py), 세팅 명령의 프로젝트 훑어보기·단서 맞추기(scan.py), 물어보기 명령의 찾기·초안 검사·목록에 넣기(ask.py), 자동 조사의 원본 받기·비교·기준 기록(research.py)
.claude/skills/research/   이 저장소에서만 쓰는 조사 명령 /research (SKILL.md). 플러그인에는 들어가지 않는다
plugins/toolkit/templates/ 가져다 쓸 설정 틀. global/은 ~/.claude/ 용, project/는 다른 프로젝트 용
tests/              스크립트 테스트
reports/            조사 기록. 무엇을 썼고, 무엇을 살펴보고 뺐고, 무엇을 확인하지 못했는지. 자동 조사 보고서(research-<날짜>.md)와 어디까지 봤는지(research-state.json)
```

- 정리 글은 `docs/`에, 그대로 가져다 쓸 설정 틀은 `plugins/toolkit/templates/`에 둔다. 글에서는 설정 틀로 링크만 건다. 플러그인을 설치하면 `plugins/toolkit/` 폴더만 받아 가므로, 세팅 명령이 읽어야 하는 것은 그 안에 둔다.
- 추천할 도구와 방법은 `plugins/toolkit/catalog/entries/`에 설명 파일로 쓴다. 쓰는 법은 [WRITING.md](plugins/toolkit/catalog/WRITING.md)에 있다. 분야별 표(`plugins/toolkit/catalog/README.md`)는 스크립트가 만드니 직접 고치지 않는다.
- 폴더는 실제로 필요해질 때 늘린다. 미리 빈 폴더를 만들어 두지 않는다.

## 현재 상태

2026-12-08 기준.

- 2026-12-22에 저장소와 마켓플레이스 이름을 UsefulClaude(`usefulclaude`)에서 Kitpick(`kitpick`)으로 바꿨다. 플러그인 이름 `toolkit`과 명령은 그대로다. `docs/superpowers/`의 옛 이름은 그때 기록이라 고치지 않는다.
- 정리 글 하나: 권한 설정 [docs/permissions.md](docs/permissions.md), 틀은 `plugins/toolkit/templates/project/permissions-guard.json`(묻기·금지)과 `permissions-allow.json`(허용)
- 목록에 설명 파일 102개: 추천 33, 써 볼 만함 25, 지켜보기 39, 비추천 5. 14개 분야를 모두 한 번씩 조사했다. 한 분야에 설명 파일 12개, 추천 3개까지고, 조사와 물어보기가 같이 쓴다. 새로 찾은 것이 이미 있는 것과 같은 일을 하면 약한 쪽을 뺀다. 분야별 표는 [plugins/toolkit/catalog/README.md](plugins/toolkit/catalog/README.md), 조사 기록과 요약(먼저 볼 추천 다섯 개 포함)은 [reports/2026-12-first-research.md](reports/2026-12-first-research.md).
- 판단은 넷이다: 추천, 써 볼 만함, 지켜보기, 비추천. 기준은 [WRITING.md](plugins/toolkit/catalog/WRITING.md)의 "판단 네 가지"에 있다. 써 볼 만함은 2026-12-08에 더했다([설계](docs/superpowers/specs/2026-12-08-setup-try-grade-design.md)).
- 설명 파일과 정리 글(`docs/`)에 써 봤는지는 적지 않는다. 2026-12-08에 뺐다. 거의 다 "조사만 함"이라 정보가 되지 않았고, 받은 사람에게는 목록 만든 쪽의 경험일 뿐이었다([설계 문서](docs/superpowers/specs/2026-12-04-toolkit-design.md)의 "고친 내용 (2026-12-08)").
- 플러그인 `toolkit`으로 묶었다. 어느 프로젝트에서든 `/toolkit:setup`으로 분야를 골라 추천을 받는다. 설치하는 법은 [README.md](README.md).
  - 화면은 스크립트(`setup.py`)가 그린다: 깔 것에만 번호를 붙이고, 추천·써 볼 만함·지켜보기로 묶어 줄 앞에 `[분야]`를 단다. 지켜보기는 이름만, 한 줄에 하나씩 둔다(2026-12-08, [설계](docs/superpowers/specs/2026-12-08-setup-grade-view-design.md)).
  - 고른 도구마다 설명 파일의 깔면 생기는 일(`grants`) 칸을 설치 명령보다 먼저 보여 주고 뺄 것을 묻는다. 안내 문서에도 적는다(2026-12-22).
  - 고른 것끼리(또는 이미 깔린 것과) 한쪽 설명 파일의 "비슷한 것" 칸에 다른 쪽이 적혀 있으면, 깔기 전에 그 글을 보여 주고, 겹친다는 글이면 뺄지 묻는다. 막지는 않는다.
  - 방법(깔 것 없이 따라 하는 것)은 화면에서 고르지 않는다. 끝날 때 기록 단계(`setup.py record`)가 안내 문서 `<프로젝트>/.claude/toolkit-guide.md`에 고른 도구와 함께 모은다. 설명 파일의 시작하는 법(`start`) 칸이 거기 나오고, 추천·써 볼 만함은 꼭 적는다(2026-12-08, [설계](docs/superpowers/specs/2026-12-08-setup-methods-guide-design.md)).
  - 세팅 명령은 먼저 스크립트(`scan.py`)로 프로젝트의 파일·폴더 이름과 꾸러미 목록 파일만 훑는다. 단서(`signals`)는 두 곳에 적고 쓰임이 다르다(2026-12-08, [설계](docs/superpowers/specs/2026-12-08-setup-project-scan-design.md)).
    - 프로젝트 종류 분야(`categories.json`)의 단서: 분야 추천의 근거. 이미 파일이 있는 프로젝트면 스크립트가 단서로 후보를 내고, 클로드가 요약을 보고 더하거나 빼서 근거와 함께 추천한다.
    - 설명 파일의 단서: 맞은 항목을 목록 맨 위 "이 프로젝트가 쓰는 것"에 모은다. 단서가 있는 설명 파일은 28개다.
  - 세팅한 것은 설정 파일에 적히므로 세션을 닫아도 남는다. 플러그인 설치 범위(`user`, `project`, `local`)마다 어디에 적히고 어디까지 적용되는지는 README의 "깐 것은 어디까지 적용되나"에 적었다(근거는 README 맨 아래 "근거").
- 어느 프로젝트에서든 `/toolkit:ask`로 도구나 방법이 쓸 만한지 묻는다. 목록에 없으면 조사해서 답하고 초안을 남긴다(`~/.claude/plugins/data/<플러그인 id>/drafts/`). 이 저장소에서 실행하면 쌓인 초안을 다른 에이전트가 다시 확인한 뒤 목록에 넣는다(커밋은 사람이 정한다).
- 조사하는 법: [plugins/toolkit/catalog/RESEARCH.md](plugins/toolkit/catalog/RESEARCH.md). 분야마다 에이전트 하나가 조사해 쓰고, 다른 에이전트가 출처를 다시 열어 확인한다.
- 이 저장소에서 `/research`로 자동 조사를 손으로 돌린다. 지난번 뒤로 새로 나오거나 바뀐 것을 넣거나 고치고(한 번에 새것 5개, 고치는 것 5개까지), 보고서를 써서 `research/<날짜>` 브랜치에 커밋한다. 사람이 읽고 main에 합친다. 기준(어디까지 봤는지)은 [reports/research-state.json](reports/research-state.json)이고, 첫 기준은 2026-12-04다. 2026-12-07에 처음 돌려 main에 합쳤다([보고서](reports/research-2026-12-07.md)). 지금 기준은 2026-12-07이다.

앞으로 만들 것(자동 조사를 주 1회 예약 실행으로 바꾸기)은 [설계 문서](docs/superpowers/specs/2026-12-04-toolkit-design.md)에 있다. 구현 계획은 `docs/superpowers/plans/`에 있고, 지금은 1단계(목록의 뼈대와 첫 설명 파일), 2단계(14개 분야 첫 조사), 3단계(플러그인으로 묶고 세팅 명령 만들기), 4단계(물어보기 명령), 5단계 중 손으로 돌리는 조사 명령까지 했다. 그 사이 세팅 명령을 네 번 다듬었다(써 볼 만함 등급과 새 화면, 프로젝트 훑어보기, 방법을 안내 문서로 옮기기, 등급별 화면과 겹침 알림). 몇 번 돌려 보고 보고서가 쓸 만하면 주 1회 예약 실행을 따로 계획한다(그때 클라우드 예약 실행이 `claude/` 브랜치에 푸시하는 것에 맞춰 브랜치 이름과 "푸시하지 않는다"를 고치고, 클라우드에서 GitHub와 웹 검색에 닿는지 확인한다).

## 설명 파일을 고친 뒤 실행할 것

```bash
python3 plugins/toolkit/scripts/catalog.py check        # 빠지거나 틀린 항목 찾기
python3 plugins/toolkit/scripts/catalog.py index        # 분야별 표 다시 만들기
python3 plugins/toolkit/scripts/catalog.py index --check  # 표가 설명 파일과 같은지 확인
```

스크립트를 고쳤으면 테스트도 돌린다: `python3 -m unittest discover -s tests`

플러그인 파일(`marketplace.json`, `plugin.json`, `skills/`)을 고쳤으면 `claude plugin validate .`와 `claude plugin validate plugins/toolkit`도 돌린다. 판 번호(`version`)가 없다는 경고는 일부러 둔 것이다.

## 설정 파일을 다룰 때

- 클로드는 `plugins/toolkit/templates/` 아래 틀 파일만 고친다. 이 저장소에 실제로 적용되는 `.claude/settings.json`의 허용 목록은 사람이 합치기 스크립트(`merge_settings.py`)로 넣는다(클로드가 자기 권한을 스스로 넓히지 않게).
- 설정 틀을 고친 뒤에는 JSON 문법을 검사한다: `for f in plugins/toolkit/templates/project/*.json; do python3 -m json.tool "$f" >/dev/null || echo "$f"; done` (출력이 없으면 통과)

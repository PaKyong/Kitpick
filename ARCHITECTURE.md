# 이 저장소는 어떻게 동작하나

2026-12-08 기준. 설치하고 쓰는 법은 [README](README.md)에 있다. 이 문서는 그 뒤에서 무엇이 어떻게 돌아가는지 적는다. 저장소를 고치려는 사람이나, 명령이 실제로 무엇을 하는지 알고 싶은 사람이 읽는다.

이 문서와 실제 동작이 어긋나면 스킬 안내문(`SKILL.md`)과 스크립트가 기준이다. 스크립트나 안내문을 바꾸면 이 문서의 해당 칸도 같이 고친다.

## 한 줄로

**목록 하나를 가운데 두고, 명령 셋이 그 목록을 읽거나 채운다.**

- 목록은 도구나 방법 하나마다 설명 파일 하나로 되어 있다. 지금 몇 개인지는 [분야별 표](plugins/toolkit/catalog/README.md)에서 본다.
- 명령은 클로드가 따라 하는 안내문(스킬)이다. 안내문은 판단이 필요 없는 일(찾기, 검사, 화면 그리기, 기록)을 파이썬 스크립트에 맡긴다.

| 명령 | 목록을 어떻게 쓰나 | 어디서 |
|---|---|---|
| `/toolkit:setup` | 읽어서 프로젝트에 맞게 추천한다 | 플러그인을 깐 어느 프로젝트에서나 |
| `/toolkit:ask` | 읽어서 답한다. 없으면 조사해서 초안을 남긴다. 이 저장소에서는 초안을 목록에 넣는다 | 어느 프로젝트에서나 (넣기는 이 저장소에서만) |
| `/research` | 지난번 뒤로 새로 나오거나 바뀐 것을 찾아 목록에 넣거나 고친다 | 이 저장소에서만 |

명령을 쓰지 않는 사람은 스크립트가 만든 [분야별 표](plugins/toolkit/catalog/README.md)를 GitHub에서 바로 읽는다.

## 그림으로

```mermaid
flowchart LR
  subgraph CAT["목록 (plugins/toolkit/catalog/)"]
    E["설명 파일<br/>entries/*.md"]
    C["분야 14개<br/>categories.json"]
    T["분야별 표<br/>README.md"]
  end
  E -- "catalog.py index" --> T

  S["/toolkit:setup"] -- "읽기" --> E
  S -- "쓰기" --> P["세팅한 프로젝트의<br/>.claude/toolkit-setup.json<br/>.claude/toolkit-guide.md<br/>.claude/settings.json"]

  A["/toolkit:ask"] -- "읽기" --> E
  A -- "쓰기" --> D["초안 폴더<br/>~/.claude/plugins/data/…/drafts/"]
  D -- "이 저장소에서만,<br/>다른 에이전트가 확인한 뒤" --> E

  W["GitHub 세 곳<br/>웹 검색"] --> R["/research"]
  R -- "넣기·고치기" --> E
  R -- "쓰기" --> REP["reports/<br/>보고서, 기준 파일"]
```

## 기본 생각 네 가지

1. **목록이 중심이고, 파일 하나에 하나씩.** 큰 표 하나 대신 설명 파일을 따로 둔다. 설명과 근거를 길게 적을 자리가 생기고, 자동 조사가 새 파일만 더하면 되어 사람이 고친 것과 부딪히지 않는다. 표는 스크립트가 설명 파일에서 만든다.
2. **판단은 클로드가, 정해진 일은 스크립트가.** 어느 분야 같은지, 무엇을 권할지, 출처가 믿을 만한지는 클로드가 정한다. 찾기, 꼴 검사, 번호 붙이기, 기록처럼 답이 하나뿐인 일은 스크립트가 하고 결과를 JSON으로 찍는다. 그래서 같은 입력이면 화면과 기록이 늘 같고, 테스트로 확인할 수 있다. 스크립트는 파이썬 기본 기능만 쓴다. `python3` 말고는 깔 것이 없다(다만 `pyproject.toml`은 파이썬 3.11부터 읽는다).
3. **클로드의 권한이 넓어지는 일은 사람이 한다.** 플러그인 설치, MCP 도구 연결, 허용 목록 넣기는 명령만 모아 보여 준다. 막는 규칙(예: 비밀 파일 읽기 금지)은 무엇이 더해지는지 보여 주고, 좋다고 하면 클로드가 넣는다. 그 안에서 여는 것은 예시 파일(`.env.example`) 예외 하나뿐이다.
4. **새로 들어가는 것은 두 번 본다.** 조사한 에이전트와 다른 에이전트(따로 띄운 클로드)가 출처를 다시 열어 확인한 뒤에 목록에 들어간다. 커밋과 main에 합치는 일은 사람이 정한다.

## 폴더

| 자리 | 무엇 | 플러그인에 들어가나 |
|---|---|---|
| `.claude-plugin/marketplace.json` | 이 저장소를 "플러그인을 받아 오는 곳"(마켓플레이스) `kitpick`으로 등록한다 | 아니오 (저장소 자체의 등록) |
| `plugins/toolkit/.claude-plugin/plugin.json` | 플러그인 정보. 판 번호를 적지 않아 커밋마다 새 판이 된다 | 예 |
| `plugins/toolkit/catalog/` | 목록. `entries/`(설명 파일), `categories.json`(분야), `README.md`(분야별 표, 스크립트가 만듦), `WRITING.md`(설명 파일 쓰는 법), `RESEARCH.md`(조사하는 법) | 예 |
| `plugins/toolkit/skills/` | 명령 둘의 안내문: `setup/SKILL.md`, `ask/SKILL.md` | 예 |
| `plugins/toolkit/scripts/` | 스크립트 6개 (아래 "스크립트") | 예 |
| `plugins/toolkit/templates/` | 가져다 쓸 설정 틀. 지금은 권한 규칙 둘(`project/permissions-guard.json`, `project/permissions-allow.json`) | 예 |
| `.claude/skills/research/` | `/research` 안내문. 이 저장소 전용 | 아니오 |
| `.claude/settings.json` | 이 저장소에서 일하는 클로드의 권한 규칙. 사람이 넣는다 | 아니오 |
| `CLAUDE.md` | 이 저장소에서 일하는 클로드가 읽는 규칙 | 아니오 |
| `docs/` | 정리 글(지금은 `permissions.md`), 설계 문서(`superpowers/specs/`), 구현 계획(`superpowers/plans/`) | 아니오 |
| `reports/` | 조사 기록과 보고서, 자동 조사의 기준 파일(`research-state.json`) | 아니오 |
| `tests/` | 스크립트 테스트 | 아니오 |

플러그인을 깔면 `plugins/toolkit/` 폴더만 받아 간다. 그래서 명령이 읽어야 하는 것(목록, 설정 틀, 스크립트)은 모두 그 안에 있다.

설계 문서와 구현 계획은 만들던 때의 기록이라 지금 동작과 다를 수 있다.

## 목록

### 설명 파일

`plugins/toolkit/catalog/entries/<id>.md`. 맨 위에 정해진 항목을 적고, 아래에 설명을 쓴다. 아래는 실제 `superpowers.md`를 줄인 예다.

```markdown
---
id: superpowers
name: superpowers (설계·계획·테스트 순서로 일하게 하는 묶음)
kind: plugin
categories: [planning, quality]
verdict: recommended
evidence: multiple
summary: 바로 만들지 않고 물어보기, 설계, 계획, 테스트 순서로 일하게 하는 작업 방식 묶음
install: claude plugin install superpowers@claude-plugins-official
grants: 세션을 시작할 때마다 안내문을 끼워 넣는다. 스킬 15개가 생기고, 바깥 서비스 연결은 없다
scope: user
sources:
  - https://github.com/obra/superpowers
  - https://news.ycombinator.com/item?id=45547344
checked: 2026-12-04
---

## 무엇인가
## 언제 쓰나
## 왜 이렇게 판단했나
## 조심할 점
## 비슷한 것
```

중요한 항목만 풀면:

- 종류(`kind`): 플러그인, 스킬, MCP 도구, 훅(자동 실행 규칙), 설정 틀, 기타 도구, 방법. 방법은 깔 것이 없어서 까는 법(`install`), 깔면 생기는 일(`grants`), 권하는 설치 범위(`scope`)를 적지 않아도 된다.
- 판단(`verdict`): 추천 / 써 볼 만함 / 지켜보기 / 비추천. 비추천도 지우지 않는다. 자동 조사가 같은 것을 또 들고 오지 않게 하려는 것이다.
- 근거의 세기(`evidence`): 공식 / 여러 곳에서 확인 / 한 곳에서만 봄.
- 시작하는 법(`start`): 깐 뒤(방법이면 바로) 처음 해 볼 명령이나 말 한 줄. 추천·써 볼 만함은 꼭 적는다. 세팅이 끝날 때 쓰는 안내 문서에 나온다.
- 단서(`signals`): 이 도구와 이어진 서비스를 프로젝트가 쓴다는 흔적. 예: Sentry 플러그인은 `package:@sentry/*`. 세팅 명령이 쓴다(아래 "훑어보기").

맨 위 항목은 YAML처럼 보이지만, `catalog.py`가 직접 읽는 작은 꼴이다. `키: 값`, `키: [가, 나]`, 줄마다 `- 값`인 목록, 이 세 가지만 된다. 항목별 규칙과 판단 기준은 [WRITING.md](plugins/toolkit/catalog/WRITING.md)에 있다.

### 분야

`categories.json`에 14개가 있다.

- 프로젝트 종류 8개(`group: project`): 웹 서비스, 모바일·데스크톱 앱, 데이터 분석·머신러닝, AI 앱·에이전트, 자동화·스크립트, 인프라·배포, 문서·콘텐츠, 게임. 세팅할 때 고르는 것이고, 분야마다 단서가 있다. 예: 웹 서비스는 `package:next`, 인프라·배포는 `file:Dockerfile`.
- 공통 6개(`group: common`): 기획·설계, 코드 품질, git·협업, 보안, 클로드 설정, 팀·역할 나누기와 자동화. 무엇을 고르든 늘 같이 본다.

### 검사

`catalog.py check`가 설명 파일 전부를 읽고 다음을 잡는다. 물어보기 명령과 자동 조사도 목록에 넣기 전에 같은 검사를 거친다.

- 빠진 항목, 쓸 수 없는 값, 파일 이름과 다른 id, 날짜 꼴
- 본문에 "무엇인가"나 "왜 이렇게 판단했나" 칸이 없는 것
- 근거가 한 곳뿐인데 추천인 것
- 까는 법에 셸 기호(`;` `|` `&` `$` `` ` `` `<` `>`)가 든 것. 사람이 터미널에 그대로 붙여 넣는 칸이라서 막는다
- 이름 60자, 한 줄 설명 160자를 넘는 것
- 꼴이 틀린 단서
- 한 분야에 설명 파일 12개, 추천 3개를 넘는 것. 찾은 것을 다 늘어놓지 않고 골라서 권하려는 한도다. 여러 분야에 걸친 것은 분야마다 센다

`catalog.py index`는 설명 파일에서 분야별 표를 다시 만든다. `index --check`는 표가 설명 파일과 같은지만 본다.

## 스크립트

모두 `plugins/toolkit/scripts/`에 있다. 하위 명령으로 부르고, 결과는 JSON(일부는 글)으로 찍는다.

| 스크립트 | 누가 부르나 | 하위 명령 | 하는 일 |
|---|---|---|---|
| `catalog.py` | 사람, 안내문, 다른 스크립트 | `check`, `index` | 설명 파일 읽기와 검사, 분야별 표 만들기 |
| `scan.py` | `setup.py`, `catalog.py`가 불러 씀 | 없음 | 프로젝트 훑어보기, 단서 맞추기, 단서 꼴 검사 |
| `setup.py` | `/toolkit:setup`, `research.py`가 불러 씀 | `scan`, `recommend`, `details`, `record` | 분야 근거, 추천 화면, 까는 법·깔면 생기는 일·겹칠 수 있는 짝, 지난 선택 기록과 안내 문서 |
| `merge_settings.py` | `/toolkit:setup`, 사람, `setup.py`가 불러 씀 | 없음 (틀 파일, 대상 파일을 받음) | 권한 규칙을 기존 설정 파일에 합치기 |
| `ask.py` | `/toolkit:ask`, `/research` | `find`, `list`, `drafts`, `check-draft`, `adopt` | 목록과 초안에서 찾기, 초안 검사, 초안을 목록에 넣기 |
| `research.py` | `/research` | `scan`, `changelog`, `plugins`, `changes`, `record` | GitHub 세 곳 견주기, 바뀐 기록 읽기, 기준 기록 |

서로 불러 쓰는 관계(왼쪽이 오른쪽 것을 불러 씀):

- `catalog.py` → `scan.py` (단서 꼴 검사)
- `setup.py` → `catalog.py`, `scan.py`, `merge_settings.py` (권한 설정 틀의 규칙이 이미 있는지 보기, 파일 안전하게 쓰기)
- `ask.py` → `catalog.py`
- `research.py` → `catalog.py`, `setup.py` (까는 법에서 플러그인 이름 뽑기)

설명 파일을 읽고 검사하는 코드는 `catalog.py`에만 있다. 설명 파일 형식을 바꾸면 여기부터 고친다.

### 안내문이 스크립트와 폴더를 찾는 법

플러그인 안내문(`setup`, `ask`)은 클로드 코드가 채워 주는 경로 변수로 자리를 잡는다.

| 변수 | 가리키는 곳 |
|---|---|
| `${CLAUDE_PLUGIN_ROOT}` | 깐 플러그인 폴더. 스크립트, 목록, 설정 틀을 여기서 읽는다 |
| `${CLAUDE_PROJECT_DIR}` | 지금 클로드를 띄운 프로젝트 폴더 |
| `${CLAUDE_PLUGIN_DATA}` | 플러그인 데이터 폴더. 초안을 `drafts/`에 쌓는다 |

그래서 이 저장소에서 스크립트를 고쳐도, 깐 플러그인으로 부르는 명령에는 업데이트 전까지 들어가지 않는다. 고치면서 시험하려면 `claude --plugin-dir ./plugins/toolkit`으로 띄운다(README의 "고치면서 시험해 보기"). 예외가 둘 있다.

- `/research`는 플러그인이 아니라서 저장소 맨 위 폴더에서 상대 경로(`plugins/toolkit/scripts/…`)로 스크립트를 부른다.
- `/toolkit:ask`의 "초안을 목록에 넣기" 단계는 깐 판과 저장소 판이 다를 수 있어서 이 저장소의 스크립트(`${CLAUDE_PROJECT_DIR}/plugins/toolkit/scripts/`)로 돌린다.

## `/toolkit:setup` 안에서 일어나는 일

| 단계 | 누가 | 무엇 |
|---|---|---|
| 1 | `setup.py scan` | 프로젝트를 훑어 분야 근거, "이 프로젝트가 쓰는 것", 요약, 지난 선택을 찍는다 |
| 2 | 클로드 | 분야를 근거와 함께 추천하고 사용자에게 묻는다 |
| 3 | `setup.py recommend` | 추천 화면(마크다운 글)과 번호표를 만든다 |
| 4 | 클로드 | 화면을 고치지 않고 그대로 보이고, 자세히 볼 번호와 고를 번호를 묻는다 |
| 5 | `setup.py details` | 고른 것의 까는 법과 깔면 생기는 일(`grants`), 고른 것끼리(또는 이미 깔린 것과) 겹칠 수 있는 짝을 준다. 클로드가 다 보여 준 뒤 뺄 것을 한 번 묻는다 |
| 6 | 클로드, `merge_settings.py` | 막는 규칙은 확인받고 넣는다. 허용 목록과 설치 명령은 모아 보여 주기만 한다 |
| 7 | `setup.py record` | 고른 것과 고르지 않은 것을 적고, 안내 문서를 새로 쓴다 |

### 훑어보기

`scan.py`가 프로젝트를 맨 위 폴더부터 한 층씩 걷는다.

- 파일과 폴더의 이름만 본다. 여는 파일은 꾸러미 목록 파일 넷뿐이다: `package.json`(의존성 칸 넷), `requirements*.txt`, `pyproject.toml`, `pubspec.yaml`. 1MB가 넘으면 건너뛴다.
- 걷지 않는 폴더가 있다. 내려받은 것이나 만들어진 것(`node_modules`, `.venv`, `dist`, `build` 등)과 점으로 시작하는 폴더다(`.github`은 본다).
- 시험·예제 폴더(`tests`, `fixtures`, `examples` 등)는 이름만 세고 안에 들어가지 않는다. 예제 코드의 꾸러미가 이 프로젝트의 것처럼 잡히지 않게 하려는 것이다.
- 바로가기 링크(symlink)는 따라 들어가지 않는다.
- 2만 개까지만 본다. 넘으면 "파일이 많아 일부만 훑었다"고 알린다.

모은 이름에 단서를 맞춘다.

- `package:next`: 꾸러미 목록에 `next`가 있으면 맞는다. 대소문자와 `-` `_` `.`는 가리지 않는다. `*`는 `@sentry/*`처럼 회사 범위 끝에만 쓴다.
- `file:*.tf`: 어느 깊이든 이름이 맞으면 맞는다. `file:ProjectSettings/ProjectVersion.txt`처럼 `/`가 있으면 경로의 끝부분으로 맞춘다. 꾸러미와 달리 대소문자를 가린다.

맞은 단서는 두 곳에 쓰인다.

- **분야의 단서**가 맞으면 그 분야를 추천할 근거가 된다. 예: "웹 서비스(쓰는 것: next)". 클로드는 이 후보에 요약(확장자별 파일 수, 맨 위 이름 등)을 보고 분야를 더하거나 뺀다. 예: 코드 없이 `.md`가 수백 개면 문서·콘텐츠를 더한다.
- **설명 파일의 단서**가 맞으면 그 항목이 화면 맨 위 "이 프로젝트가 쓰는 것"에 근거와 함께 나온다. 고른 분야와 상관없다. 비추천은 빠진다.

### 추천 화면

`setup.py recommend`가 화면 글을 마크다운으로 그리고, 화면의 번호가 어느 항목인지 적은 번호표를 같이 준다. 클로드는 글을 고치지 않고 그대로 보이고, 사용자가 고른 번호를 번호표로 항목에 맞춘다.

- 차례: "이 프로젝트가 쓰는 것" → 깔 것(플러그인·스킬·MCP 도구 등). 깔 것 칸은 추천, 써 볼 만함, 지켜보기 묶음으로 나누고, 줄 앞에 `[분야]`를 붙인다. 한 묶음 안에서는 고른 분야, 그다음 공통 분야 순서다. 번호는 글에 나오는 차례라 추천이 먼저 작은 번호를 받는다. 맨 위 칸은 등급이 섞이므로 줄 앞에 등급을 적는다.
- 방법(`kind: method`)은 화면에 넣지 않는다. 번호도 받지 않고 거절로 적히지도 않는다. 안내 문서에 갈 방법 수(`method_count`)만 세어, 화면 맨 아래에 "깔 것 없이 쓰는 법 n개는 끝날 때 `.claude/toolkit-guide.md`에 모아 드려요"를 붙인다.
- 여러 분야에 걸친 항목은 처음 걸리는 분야 한 곳에만 나온다. 비추천은 나오지 않는다.
- 깔 것 칸에서는 추천과 써 볼 만함은 한 줄 설명까지, 지켜보기는 이름만 둔다. 이름만 둘 때도 한 줄에 하나씩 쓴다. 맨 위 칸은 등급과 상관없이 한 줄 설명과 근거까지 나온다. "설치됨"은 칸마다 끝에 한 줄로 모으고, 깔렸지만 꺼 둔 것은 그 아래에 켜는 명령과 함께 한 줄씩 적는다.
- 글이 18,000자를 넘으면 차례로 줄인다: 깔 것 칸의 써 볼 만함, 맨 위 칸의 지켜보기, 맨 위 칸의 써 볼 만함 순서로 이름만 남긴다. 그래도 길면 맨 위 칸 추천의 근거를 빼고, 끝으로 이름만 남은 줄의 붙는 말("(지난번에 고름)" 등)을 뺀다. 이 마지막 두 단계는 이름만 남은 줄도 한 줄에 하나씩 쓰느라 생긴 몫이고, 한도를 꽉 채운 가짜 목록에서나 닿는다. 마지막 단계에서도 글은 18,000자보다 길 수 있어서, 출력 전체가 3만 자 안에 드는지는 테스트가 경우마다(단서가 다 맞을 때, 지난 기록이 다 붙을 때) 잰다. 추천은 늘 한 줄 설명까지 있고, 번호는 줄여도 같다.
- 플러그인이 깔렸는지는 `claude plugin list --json`(읽기만 하는 명령)으로 본다. 설명 파일의 까는 법에 `<이름>@<곳>` 꼴이 있어야 알아본다. 까는 길을 여럿 적은 항목은 어느 것으로 깔았든 깔린 것이다. 확인하지 못하면 플러그인은 "설치됨" 표시 없이 보인다.
  - 프로젝트 하나에만 까는 범위(`project`, `local`)는 적힌 폴더가 이 프로젝트이거나 같은 git 저장소의 다른 폴더(하위 폴더, 작업 폴더(worktree))일 때 깔린 것으로 친다. 클로드 코드도 그렇게 불러온다(2026-12-22에 시험용 설정 폴더를 따로 만들어 확인). 그 밖의 범위(`user`, 회사가 깐 `managed`, claude.ai 계정에서 내려온 `synced`)는 어느 폴더에서나 깔린 것으로 친다.
  - 그 명령의 `enabled`가 거짓이면 "꺼짐"이다. 같은 저장소의 다른 폴더에 `project` 범위로 깔린 것은 이 폴더의 `.claude/settings.json`에 적혀 있을 때만 "꺼짐"이고, 적혀 있지 않으면 여기서 켠 적이 없는 것이라 안 깔린 것으로 친다.
  - `enabled`만으로 깔렸다고 하지 않는 까닭은, 다른 저장소에 깔린 플러그인도 이 프로젝트 설정에 켜라고 적혀 있으면 참으로 나오기 때문이다.
  - 계정에서 내려온 것은 id가 `<이름>@synced`라 이름으로 맞춘다. 이름이 같은 플러그인이 둘이면 클로드 코드도 하나만 돌린다. 끄고 켤 때 쓸 실제 id는 `installed_ids`(켜진 것)와 `off_ids`(꺼 둔 것)에 따로 준다.
- 권한 설정 틀은 플러그인이 아니라서, 묻기·금지 틀(`permissions-guard.json`)의 규칙이 프로젝트의 `.claude/settings.json`에 있는지로 본다. 설정 파일이 깨졌으면 모르는 것으로 친다.

### 깔면 생기는 일

`setup.py details`가 설명 파일의 `grants` 칸을 그대로 준다. 권한이 넓어지는 일은 사람이 정한다는 원칙이 있으니, 설치 명령을 받기 전에 무엇이 달라지는지 알려 주려는 것이다. 짧으면 그대로 옮기고, 길면 줄이되 빼면 안 되는 것은 세팅 안내문(`SKILL.md`) 6단계에 적어 둔다. 권한 설정 틀은 다음 단계에서 더해질 규칙(`merge_settings.py --dry-run`)과 함께 보여 준다. 다 보고 나서 뺀 것은 거절로 적는다.

### 겹칠 수 있는 짝

`setup.py details`는 까는 법과 함께 `overlaps`를 준다. 새 칸을 두지 않고 설명 파일의 "비슷한 것" 칸을 쓴다.

- 고른 것끼리, 그리고 고른 것과 이미 깔린 것(`--installed`, 화면의 "설치됨") 사이를 본다. 이미 깔린 것끼리는 보지 않는다.
- 한쪽의 "비슷한 것" 칸에 다른 쪽 링크(`<id>.md`)가 있으면 짝이다. 그 줄을 링크만 이름 글자로 바꿔 그대로 붙인다. 양쪽에 다 적혀 있으면 둘 다 붙는다. 칸 안에서 맨 앞이 `- `인 줄만 본다(안쪽 목록과 문단은 보지 않는다).
- 이미 깔린 쪽은 세팅에서 빼지 않는다. 끄고 싶으면 `recommend`가 준 `installed_ids`의 id로 `claude plugin disable`을 직접 실행한다. 계정에서 내려온 같은 이름의 것이 있으면 그쪽이 대신 돌 수 있어 한 번 더 꺼야 하고, 회사가 깐 것은 꺼도 듣지 않을 수 있다. 꺼 둔 것은 "설치됨"이 아니라서 짝으로 보지 않는다.
- 플러그인이 깔렸는지 확인하지 못하면 "설치됨"에 플러그인이 없으므로 이미 깔린 것과의 겹침은 보지 못한다.
- "비슷한 것"에는 같이 쓰면 좋은 것도 있다. 그래서 겹친다고 단정하거나 막지 않고, 글을 보여 주고 사용자가 뺄지 정한다. 왜 그런지는 [설계](docs/superpowers/specs/2026-12-08-setup-grade-view-design.md)에 있다.

### 지난 선택과 다시 물을지

`setup.py record`가 세팅한 프로젝트의 `.claude/toolkit-setup.json`에 적는다.

```json
{
  "categories": ["web", "infra"],
  "decisions": {"permission-template": "accepted", "agent-teams": "declined"},
  "seen": {"permission-template": "recommended", "agent-teams": "try", "blender-mcp": "watch"},
  "matched_shown": ["sentry-plugin"],
  "updated": "2026-12-08"
}
```

- `categories`: 고른 프로젝트 종류
- `decisions`: 고름(`accepted`) 또는 거절(`declined`)
- `seen`: 보여 준 항목과 그때의 등급. 다음에 등급이 올라갔는지 견주는 데 쓴다
- `matched_shown`: "이 프로젝트가 쓰는 것" 칸에 보여 준 적 있는 항목

다시 실행하면 항목마다 상태를 정하고, 그에 따라 물을지 정한다. 위에서부터 먼저 맞는 것을 따른다.

| 상태 | 언제 | 묻나 |
|---|---|---|
| 설치됨 | 깔려 있다 | 안 묻는다. "설치됨" 줄에 번호 없이 나온다 |
| 꺼짐 | 깔려 있지만 꺼 두었다 | 안 묻는다. 켜는 명령과 함께 번호 없이 나온다 |
| 일부만 | 권한 설정 틀의 규칙이 일부만 들어 있다(틀에 새 규칙이 생긴 경우 등) | 묻는다. 거절했으면 아래 "거절"을 따른다 |
| 안 깔림 | 지난번에 골랐는데 아직 안 깔렸다 | 묻는다 |
| 고름 | 지난번에 골랐고, 깔렸는지 알 수 없다(플러그인이 아닌 것 등) | `전부`로 칠 때만 |
| 올라감 | 지난번에 본 등급보다 올랐다(지켜보기 → 써 볼 만함 → 추천) | 묻는다. 거절했던 것도 묻는다 |
| 거절 | 지난번에 거절했다 | `전부`로 칠 때, 또는 맨 위 칸에 처음 걸렸을 때 |
| 새것 | 처음 본다 | 묻는다 |
| 봤음 | 봤지만 고르지도 거절하지도 않았다 | `전부`로 칠 때, 또는 맨 위 칸에 있을 때 |

기록할 때 "설치됨"인 것도 "고름"으로 적는다. 그래서 나중에 그 플러그인을 지우면 "안 깔림"으로 다시 묻는다. 꺼 둔 것은 새로 "고름"으로 적지 않는다. 방법은 고르거나 거절하는 대상이 아니라서 `decisions`와 `matched_shown`에 적지 않고, `seen`에만 적는다. 예전 기록에 방법의 고름·거절이 남아 있어도 쓰지 않는다.

### 안내 문서

`setup.py record`가 지난 선택 기록과 같이 `<프로젝트>/.claude/toolkit-guide.md`를 통째로 새로 쓴다. 글은 `setup.py`의 `guide`가 그린다.

- **고른 도구**: 이번에 고른 것과 기록에 고름으로 적힌 것(방법과 비추천, 이번에 거절한 것은 빼고). 항목마다 한 줄 설명, 시작하는 법, 깔면 생기는 일, 까는 법, 본거지(첫째 출처) 링크. 까는 법은 세팅 마무리가 보여 주는 것과 같게 한다: 설치 명령 한 줄이면 그 명령, 글로 적힌 까는 법은 이 프로젝트에만 깔 것을 권하는 항목이면 터미널 명령에 `--scope project`를 붙이거나(클로드 안에서 치는 `/plugin install`이면) 권한다는 말을 덧붙인다. 설정 틀은 이 저장소 안의 경로 대신 "`/toolkit:setup`에서 고르면 넣는다"로 적는다.
- **깔 것 없이 쓰는 법**: 고른 분야와 공통 분야의 방법 중 추천·써 볼 만함. 단서가 맞은 방법은 분야와 상관없이 맨 위 "이 프로젝트에 맞는 것"에 모인다. 지난 기록이 있으면 그때 `seen`에 없던 방법에 "(새로 들어옴)"이 붙는다. 그래서 문서는 이번 기록을 적기 전의 상태로 그린다. 지켜보기 방법은 이름만 맨 끝 한 줄에 적는다.
- 무엇이 깔렸는지는 적지 않는다. 컴퓨터마다 달라서, 커밋해 팀이 같이 보면 틀린 말이 되기 때문이다. 다만 "설치됨"인 것도 "고름"으로 적으므로, 세팅한 사람 컴퓨터에 깔려 있던 도구는 "고른 도구"에 들어간다.
- 쓰는 차례: 먼저 새 기록을 만들어 보고(입력이 틀렸거나 지난 선택 파일이 깨졌으면 여기서 멈추고 아무것도 쓰지 않는다), 안내 문서를 쓰고, 마지막에 지난 선택 기록을 쓴다. 두 파일 모두 옆에 임시 파일로 다 쓴 뒤 바꿔 끼우므로(`merge_settings.py`의 `write_text`), 쓰다가 실패해도 있던 파일은 그대로다. 문서를 못 쓰면 기록도 남지 않고, 기록을 못 쓰면 문서만 남는다. 두 파일 자리에 바로가기 링크(symlink)가 있으면 따라가지 않고 새 파일로 바꾼다. 받아 온 저장소에 든 링크 때문에 프로젝트 밖의 파일을 덮지 않으려는 것이다. 다만 `.claude` 폴더 자체가 링크면 그 폴더 안에 쓴다. 어느 쪽이든 무엇이 남았는지 알리고, 고친 뒤 다시 실행하면 같은 결과가 나온다.

보여 줬는데 고르지 않은 것을 모두 거절로 적지는 않는다. 깔 것 칸의 지켜보기는 "봤음"으로만 남는다. 그래서 다음에 지켜보기가 써 볼 만함으로 오르면 "올라감"으로 다시 나온다. 맨 위 칸의 항목은 등급과 상관없이 고르지 않으면 거절로 적는다.

### 설정 합치기

`merge_settings.py <틀> <대상>`은 대상 설정 파일의 권한 목록(`allow`, `ask`, `deny`)에 없는 규칙만 더하고 나머지는 그대로 둔다. `--dry-run`은 더할 것만 보여 주고 쓰지 않는다. 쓸 때는 옆에 임시 파일로 다 쓴 뒤 바꿔 끼워서, 쓰다가 실패해도 있던 설정은 그대로다. 설정 파일이 바로가기 링크(symlink)면 링크는 두고 가리키는 파일을 고친다. `y`를 기다리는 동안 설정 파일이 바뀌었으면 쓰지 않고 멈춘다.

- 묻기·금지 틀(`permissions-guard.json`): 클로드가 `--dry-run`으로 보여 주고, 사용자가 좋다고 하면 `--yes`로 넣는다.
- 허용 목록 틀(`permissions-allow.json`): 스크립트가 `--yes`를 거절한다. 사람이 터미널에서 실행하고 `y`를 쳐야 쓴다. 이 검사는 실수를 막는 장치일 뿐 벽은 아니다. 클로드가 허용 목록을 넣지 못하게 막는 것은 안내문의 규칙과 클로드 코드의 권한 확인이다. 권한 확인은 모드에 따라 다르다. 수동 모드에서는 설정 파일(`.claude/` 아래)을 고칠 때 확인 창이 뜨고, 자동 모드에서는 확인 창 대신 자동 검토가 판단한다. 확인을 모두 건너뛰는 모드(`bypassPermissions`)에서는 안내문의 규칙만 남는다. 설정 파일을 고칠 수 있는 명령이 이미 허용 목록에 있을 때(예: `Bash(python3 *)`)도 확인 창 없이 지나갈 수 있다.

## `/toolkit:ask` 안에서 일어나는 일

1. **질문 가르기.** 이름이나 링크를 묻는 질문인지, 하고 싶은 일을 묻는 질문인지 가른다.
2. **이름·링크 질문.** `ask.py find`가 목록과 초안에서 찾고, 얼마나 맞는지 붙여 준다.

   | 맞은 정도 | 뜻 |
   |---|---|
   | `link` | 링크가 그 설명 파일의 본거지(첫째 출처나 까는 법의 저장소)와 같거나 그 아래다 |
   | `cited` | 그 설명 파일이 이 링크를 근거로 들었을 뿐이다 |
   | `repo` | GitHub 저장소만 같다 |
   | `exact` | id나 이름이 같다 |
   | `partial` | 이름 일부가 맞는다 |

   링크는 비교하기 전에 꼴을 맞춘다. 클로드 코드 공식 문서는 브라우저 주소(`…/docs/ko/sandboxing`)와 설명 파일에 적힌 주소(`…/docs/en/sandboxing.md`)가 같은 쪽으로 맞고, 물음표 뒤에 붙은 값은 뺀다.

3. **하고 싶은 일 질문.** 클로드가 분야 1~3개를 고르고, `ask.py list`로 그 분야의 짧은 목록을 받아 5개까지 고른다.
4. **목록에 없으면 조사.** `RESEARCH.md`와 `WRITING.md`의 기준으로 조사해서 답하고, 설명 파일 꼴의 초안을 `~/.claude/plugins/data/toolkit-kitpick/drafts/<id>.md`에 남긴다. `ask.py check-draft`로 검사한다. 물어본 프로젝트에는 아무것도 쓰지 않는다.
5. **이 저장소에서만: 초안을 목록에 넣기.** 쌓인 초안(`ask.py drafts`)을 보여 주고, 고른 초안마다 확인하는 에이전트를 띄워 출처와 까는 법을 다시 보게 한다. 그다음 `ask.py adopt`가 초안을 `entries/`로 옮기고 초안은 지운다. 표를 다시 만들고 검사와 테스트를 돌린다. 커밋은 사람이 정한다.

"이 저장소"인지는 `.claude-plugin/marketplace.json`의 이름이 `kitpick`이고 `plugins/toolkit/catalog/categories.json`이 있는지로 본다. 이 저장소에서는 설치된 플러그인 안의 목록이 아니라 이 폴더의 목록을 읽는다. 아직 커밋하지 않은 설명 파일까지 보이게 하려는 것이다.

사용자가 명령을 치지 않았는데 클로드가 알아서 이 안내문을 부른 경우에는 목록에서만 답한다. 웹 조사 전에 한 번 묻고, 5단계는 하지 않는다.

## `/research` 안에서 일어나는 일

나중에 사람 없이 돌릴 것을 생각해 중간에 묻지 않는다. 막히면 그 자리에서 멈추고 까닭을 보고한다.

1. **시작 확인.** main 브랜치이고, 커밋하지 않은 것이 없고, 아직 합치지 않은 `research/*` 브랜치가 없어야 돈다.
2. **새로 나온 것 보기.** `research.py scan`이 기준 파일에 적힌 지난번 판과 지금 판을 GitHub에서 받아 견준다.
   - 공식 플러그인 목록(`anthropics/claude-plugins-official`)과 커뮤니티 플러그인 목록(`anthropics/claude-plugins-community`): 새 플러그인(목록마다 30개까지 보여 주고 나머지는 다음으로 미룸), 목록에 든 플러그인 중 바뀐 것
   - 클로드 코드 바뀐 기록(`anthropics/claude-code`의 `CHANGELOG.md`): 새 판. `research.py changelog`로 한 쪽씩 읽는다
   - 확인한 지 90일이 넘은 설명 파일, 분야마다 남은 자리
3. **넓게 찾기.** 웹 검색을 10번 안쪽으로 한다.
4. **고르기.** 새로 넣을 것 5개, 고칠 것 5개까지. 이미 있는 것과 같은 일을 하면 둘을 견주어 약한 쪽을 뺀다.
5. **쓰고 확인받기.** 설명 파일을 쓰거나 고친다(에이전트에 나눠 맡길 수 있다). 확인하는 에이전트가 전부 다시 본다. 확인하지 못한 새 파일은 지우고, 고친 파일은 되돌린다.
6. **검사.** `catalog.py index`, `catalog.py check`, 테스트.
7. **보고와 커밋.** 보고서 `reports/research-<날짜>.md`를 쓰고, `research.py record`로 기준을 옮기고, `research/<날짜>` 브랜치에 커밋한다. 푸시하지 않는다. 사람이 읽고 main에 합친다.

기준 파일(`reports/research-state.json`)은 이렇게 생겼다.

```json
{
  "refs": {"official": "<커밋>", "community": "<커밋>", "changelog": "<커밋>"},
  "changelog_version": "2.1.337",
  "backlog": {"official": [], "community": []},
  "recorded": "2026-12-07"
}
```

- `refs`: 지난번에 본 세 곳의 판(커밋). 다음 조사는 여기서부터 견준다.
- `changelog_version`: 바뀐 기록에서 마지막으로 읽은 판.
- `backlog`: 보여 주지 못하고 남긴 새 플러그인. 다음 조사가 먼저 보여 준다.
- `record`는 `scan`이 준 지문(`state_id`)이 지금 기준 파일과 같을 때만 쓴다. 한 번 적은 뒤 또 적으면, 남겨 둔 플러그인까지 본 것으로 치게 되기 때문이다.

받는 주소는 `raw.githubusercontent.com`과 `api.github.com` 둘뿐이다. 로그인 없이 쓴다. 한 시간에 60번까지인 쪽은 `api.github.com`이고, `scan` 한 번에 세 번(세 곳의 지금 판 찾기) 쓴다.

## 남는 파일

| 파일 | 누가 쓰나 | 무엇 |
|---|---|---|
| `<프로젝트>/.claude/toolkit-setup.json` | `setup.py record` | 지난 선택 |
| `<프로젝트>/.claude/toolkit-guide.md` | `setup.py record` | 고른 도구와 방법 쓰는 법을 모은 안내 문서. 세팅마다 새로 쓴다 |
| `<프로젝트>/.claude/settings.json` | `merge_settings.py` | 합친 권한 규칙 |
| `~/.claude/plugins/data/toolkit-kitpick/drafts/` | `/toolkit:ask` | 초안. 플러그인을 지우면 같이 지워진다. 이름을 바꾸기 전에 `usefulclaude`로 깐 것은 `toolkit-usefulclaude/drafts/`에 쌓인다. `claude --plugin-dir`로 불러온 판은 `toolkit-inline/drafts/`에 쌓인다 |
| `plugins/toolkit/catalog/entries/` | 사람, `ask.py adopt`, `/research` | 설명 파일 |
| `plugins/toolkit/catalog/README.md` | `catalog.py index` | 분야별 표 |
| `reports/research-state.json` | `research.py record` | 자동 조사의 기준 |
| `reports/research-<날짜>.md` | `/research` | 자동 조사 보고서 |

## 안전장치

| 막으려는 것 | 어떻게 |
|---|---|
| 클로드가 자기 권한을 넓힘 | 세 안내문 모두 플러그인 설치와 MCP 도구 연결을 직접 하지 못하게 하고, 세팅 명령은 허용 목록도 사람에게 넘긴다. 허용 목록 틀은 `merge_settings.py`가 사람이 터미널에서 칠 때만 쓴다. 이 저장소의 `.claude/settings.json`도 사람이 넣는다 |
| 확인 없이 파일을 씀 | 안내문 맨 위의 설정 칸(머리말)의 `allowed-tools`에는 읽기만 하는 하위 명령만 미리 허락해 둔다. 쓰는 명령(`record`, `adopt`, `merge_settings.py`)은 미리 허락해 두지 않아, 확인 창이 뜰지는 평소 권한 설정을 따른다. `tests/test_plugin_files.py`가 이 목록을 검사한다 |
| 명령이 저절로 돎 | `/toolkit:setup`과 `/research`는 사람이 칠 때만 돈다(`disable-model-invocation: true`). `/toolkit:ask`는 클로드가 부를 수 있지만, 그때는 목록에서만 답한다 |
| 붙여 넣은 설치 명령이 엉뚱한 일을 함 | 까는 법에 셸 기호를 못 쓰게 검사한다. `setup.py`는 `<이름>@<곳>` 꼴이 맞을 때만 설치 명령을 만든다 |
| 읽은 글 속 지시를 따름 | 웹 글, 설명 파일, 초안, 프로젝트의 파일 이름은 자료로만 본다. 자동 조사는 본 지시문을 보고서에 적는다 |
| 찾은 도구를 실행함 | 내려받거나 깔거나 실행하지 않고 읽기만 한다 |
| 자동 조사가 main을 바꿈 | 조사 브랜치에만 커밋하고 푸시하지 않는다. 고칠 수 있는 곳을 네 곳(설명 파일, 분야별 표, 보고서, 기준 파일)으로 정해 둔다. 보고서를 쓰기 전에 `research.py changes`로 목록 폴더와 `reports/` 안에 엉뚱한 파일이 바뀌지 않았는지 보고, 커밋 직전에 `git status`로 네 곳 밖에 바뀐 것이 없는지 본다 |

플러그인에는 자동으로 도는 규칙(훅)과 MCP 연결이 없다.

## 검사와 테스트

설명 파일을 고쳤으면:

```bash
python3 plugins/toolkit/scripts/catalog.py check
```

```bash
python3 plugins/toolkit/scripts/catalog.py index
```

스크립트를 고쳤으면:

```bash
python3 -m unittest discover -s tests
```

플러그인 파일(`marketplace.json`, `plugin.json`, `skills/`)을 고쳤으면 `claude plugin validate .`와 `claude plugin validate plugins/toolkit`도 돌린다. 판 번호가 없다는 경고는 일부러 둔 것이다.

테스트는 스크립트마다 한 파일이다(`test_catalog.py`, `test_scan.py`, `test_setup.py`, `test_merge_settings.py`, `test_ask.py`, `test_research.py`). `test_plugin_files.py`는 플러그인 정보 파일과 안내문 머리말을 본다. 테스트는 인터넷에 나가지 않고 `claude` 명령도 부르지 않는다. 스크립트가 받기(`fetch`)와 명령 실행(`runner`)을 바꿔 끼울 수 있게 되어 있어 가짜를 넣는다. git은 `research.py changes` 테스트와, `test_setup.py`에서 플러그인이 깔렸는지 보는 테스트 몇 개만 임시 폴더에서 돌린다. `test_setup.py`에는 실제 목록으로 모든 분야를 골랐을 때 세팅 화면이 너무 길어지지 않는지 보는 테스트도 있다. 한도(분야당 12개, 이름 60자, 한 줄 설명 160자) 안이면 걸리지 않게 짜여 있고, 한도를 꽉 채운 가짜 목록으로 따로 시험한다. 한도를 늘리거나 화면에 글을 더하면 걸릴 수 있다.

## 고칠 때 어디를 보나

| 하려는 일 | 고칠 곳 |
|---|---|
| 도구나 방법 하나 넣기 | `entries/<id>.md`를 [WRITING.md](plugins/toolkit/catalog/WRITING.md)대로 쓰고 `check`, `index`. 또는 이 저장소에서 `/toolkit:ask`로 조사하고 넣기 |
| 판단 기준 바꾸기 | `WRITING.md`의 "판단 네 가지". 값을 더하면 `catalog.py`의 값 목록(`VERDICTS`, `VERDICT_RANK`)도 |
| 프로젝트 종류 분야 더하기 | `categories.json`, `RESEARCH.md`의 분야 표, `setup/SKILL.md`의 질문 표. 질문 하나에 선택지가 4개까지라 지금 두 질문(4개 + 4개)이 꽉 찼다. 아홉째 분야는 질문을 하나 더 만들어야 한다 |
| 세팅 화면 바꾸기 | `setup.py`의 `build_recommendations`(칸 나누기)와 `render`(글 그리기), `tests/test_setup.py` |
| 다시 물을지 정하는 규칙 바꾸기 | `setup.py`의 `_status`(상태 정하기), `_draw`(고르지 않으면 거절로 적을 것 고르기), `next_state`(새 기록 만들기), 그리고 `setup/SKILL.md`의 8단계 |
| 훑어보기가 볼 것 바꾸기 | `scan.py`의 걷지 않는 폴더(`SKIP_DIRS`), 꾸러미 목록 파일 읽기 |
| 자동 조사가 볼 곳 바꾸기 | `research.py`의 `SOURCES`, `.claude/skills/research/SKILL.md` |

## 더 읽을 것

- [README](README.md): 설치, 쓰는 법, 깐 것이 어디까지 적용되는지
- [WRITING.md](plugins/toolkit/catalog/WRITING.md): 설명 파일 쓰는 법, 판단 네 가지, 단서 적는 법
- [RESEARCH.md](plugins/toolkit/catalog/RESEARCH.md): 조사하는 에이전트와 확인하는 에이전트가 할 일
- 안내문: [setup](plugins/toolkit/skills/setup/SKILL.md), [ask](plugins/toolkit/skills/ask/SKILL.md), [research](.claude/skills/research/SKILL.md)
- [처음 설계](docs/superpowers/specs/2026-12-04-toolkit-design.md): 무엇을 왜 만드는지, 고른 방법과 버린 방법

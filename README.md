# UsefulClaude

클로드 코드(Claude Code)를 잘 쓰는 도구와 방법을 클로드가 찾아 모으고, 분야별로 골라 근거와 함께 추천하는 저장소다. 플러그인(클로드에 기능을 더하는 묶음) `toolkit`으로 깔면 어느 프로젝트에서든 명령 한 줄로 그 프로젝트에 맞는 추천을 받고(`/toolkit:setup`), "이거 쓸 만해?"라고 물을 수 있다(`/toolkit:ask`).

- 설치 없이 읽기만 하려면: [분야별 추천 표](plugins/toolkit/catalog/README.md)
- 바로 써 보려면: [빠르게 시작](#빠르게-시작)

## 왜 만들었나

SNS나 쇼츠에서 "클로드 잘 쓰는 법"이라며 플러그인과 스킬(클로드가 따라 하는 작업 안내문) 이름이 많이 돈다. 그런데 이름만 듣고는 무엇을 하는지, 어떻게 동작하는지, 정말 쓸 만한지 알 수 없다. 무엇이 있는지도 모르는데 하나하나 찾아다니기도 어렵다.

그래서 **클로드가 대신 넓게 찾아보고, 읽고 판단해서, 골라 권하게** 했다. 지키는 기준은 둘이다.

- **이름만 던지지 않는다.** 무엇을 하는지, 어떻게 동작하는지, 왜 권하는지를 처음 듣는 사람 기준으로 적는다.
- **근거 없이 권하지 않는다.** 추천마다 출처 링크와 확인한 날을 단다. 한 곳에서만 본 주장이나 만든 사람의 홍보만으로는 추천하지 않는다.

도구만이 아니라 쓰는 방법도 다룬다. 예를 들어 "검토 담당", "API 담당"처럼 역할별 일꾼을 나눠 두고 역할마다 스킬을 따로 주는 방식도 목록에 있다. 도구에는 플러그인, 스킬, MCP 도구(클로드에 붙여 쓰는 바깥 기능. 데이터베이스, 브라우저, 외부 서비스 연결 등)가 있다.

## 무엇이 들어 있나

중심은 **목록** 하나다. 도구나 방법 하나마다 설명 파일 하나(`plugins/toolkit/catalog/entries/<id>.md`)를 쓴다. 2026-12-22 기준 101개이고, 추천 33, 써 볼 만함 25, 지켜보기 38, 비추천 5다.

| 판단 | 뜻 |
|---|---|
| 추천 | 조사해 보니 권할 만하다 |
| 써 볼 만함 | 만든 곳이 확실하고 깔아도 탈이 적은데, 써 본 사람의 글이 적거나 없다 |
| 지켜보기 | 쓸 만해 보이지만 걸리는 것이 있다(평이 엇갈림, 위험이나 비용, 이미 있는 것과 겹침, 실험 단계 등) |
| 비추천 | 권하지 않는다. 왜 그런지 적는다(예: 기본 명령이 같은 일을 이미 한다) |

설명 파일마다 이런 것이 들어 있다.

- 무엇인가, 언제 쓰나, 왜 이렇게 판단했나, 조심할 점
- 까는 법과, 깔면 클로드가 새로 하게 되는 일
- 근거가 얼마나 든든한지: 공식 / 여러 곳에서 확인 / 한 곳에서만 봄
- 출처 링크와 마지막으로 확인한 날

분야는 14개다.

- 프로젝트 종류 8개: 웹 서비스, 모바일·데스크톱 앱, 데이터 분석·머신러닝, AI 앱·에이전트, 자동화·스크립트, 인프라·배포, 문서·콘텐츠, 게임
- 어느 프로젝트에나 해당하는 공통 6개: 기획·설계, 코드 품질, git·협업, 보안, 클로드 설정, 팀·역할 나누기와 자동화

한 분야에 설명 파일은 12개, 추천은 3개까지만 둔다. 찾은 것을 다 늘어놓지 않고 골라서 권하려는 것이다. 같은 일을 하는 것이 둘이면 약한 쪽을 뺀다.

분야별 표는 이렇게 생겼다(데이터 분석·머신러닝의 일부).

| 판단 | 이름 | 종류 | 한 줄 설명 | 근거 |
|---|---|---|---|---|
| 추천 | [데이터베이스는 읽기 전용 계정으로 잇기 (MCP 연결)](plugins/toolkit/catalog/entries/db-readonly-connection.md) | 방법 | 클로드가 데이터베이스에 직접 질의(SQL)를 던져 분석하게 하되, 고치거나 지울 수 없는 읽기 전용 계정으로만 연결하는 방법 | 공식 |
| 써 볼 만함 | [data (Anthropic의 데이터 분석 플러그인)](plugins/toolkit/catalog/entries/anthropic-data-plugin.md) | 플러그인 | 데이터 살펴보기, SQL 쓰기, 그림 그리기, 대시보드 만들기, 내보내기 전 검증을 정해진 절차대로 하게 하는 Anthropic의 스킬 묶음. 주로 Cowork(Anthropic의 데스크톱 앱)용으로 만들었고 클로드 코드에서도 쓸 수 있다 | 공식 |
| 지켜보기 | [duckdb-skills (데이터 파일을 DuckDB로 바로 살펴보기)](plugins/toolkit/catalog/entries/duckdb-skills.md) | 플러그인 | CSV, Parquet, 엑셀 같은 데이터 파일을 클로드가 파이썬 코드를 짜는 대신 DuckDB라는 분석용 데이터베이스 프로그램으로 바로 열어 SQL로 살펴보게 하는 스킬 묶음 | 여러 곳 |

목록을 쓰는 방법은 네 가지다.

| 방법 | 하는 일 | 어디서 |
|---|---|---|
| [분야별 표](plugins/toolkit/catalog/README.md) | 사람이 읽고 고른다 | 설치 없이 GitHub에서 |
| `/toolkit:setup` | 프로젝트에 맞는 도구를 추천받아 골라 넣고, 방법 쓰는 법은 안내 문서로 받는다 | 플러그인을 깐 뒤 어느 프로젝트에서나 |
| `/toolkit:ask` | 쓸 만한지 묻는다. 목록에 없으면 조사해서 답한다 | 플러그인을 깐 뒤 어느 프로젝트에서나 |
| `/research` | 지난번 뒤로 새로 나오거나 바뀐 것을 찾아 목록을 고친다 | 이 저장소에서만 |

새로 찾은 것은 바로 목록에 들어가지 않는다. 다른 에이전트(따로 띄운 클로드)가 출처를 다시 열어 확인한 뒤에 넣고, 그것을 커밋해 main에 합치는 일은 사람이 정한다.

목록과 별도로, 방법 하나를 길게 풀어 쓴 정리 글은 [docs/](docs/)에 있다(지금은 [권한 설정](docs/permissions.md) 한 편).

## 클로드가 하지 않는 것

클로드의 권한을 넓히는 일은 클로드가 하지 않는다. 그런 일은 사람이 한다.

- 플러그인 설치, MCP 도구 연결, 권한 허용 목록 넣기는 실행할 명령을 모아 보여 주기만 한다. 사람이 터미널에서 친다.
- 막는 설정(예: 비밀 파일 읽기 금지)은 무엇이 더해지는지 먼저 보여 주고, 좋다고 하면 넣는다. 여는 것은 예시 파일(`.env.example`) 예외 하나뿐이다. 이미 있는 설정 파일은 통째로 바꾸지 않고 합친다.
- 조사하면서 찾은 도구를 내려받거나 실행해 보지 않는다. 읽고 판단하기만 한다.
- 웹 글이나 저장소 안에 "이 명령을 실행하라" 같은 지시가 있어도 따르지 않는다. 그런 글을 봤다는 것만 보고서에 적는다.

## 빠르게 시작

준비물: 클로드 코드와 `python3`. 맥과 리눅스에서 쓴다(윈도우는 다루지 않는다).

**1. 플러그인 깔기.** 터미널에서 친다. 컴퓨터마다 한 번이면 된다.

```bash
claude plugin marketplace add PaKyong/UsefulClaude
```

```bash
claude plugin install toolkit@usefulclaude
```

첫 줄은 이 저장소를 "플러그인을 받아 오는 곳"(마켓플레이스)으로 등록하고, 둘째 줄은 거기서 `toolkit`을 깐다. 깐 뒤에는 클로드를 다시 띄운다.

**2. 프로젝트 세팅.** 쓰려는 프로젝트 폴더에서 클로드를 띄우고 친다. 새 프로젝트든 하던 프로젝트든 된다. 하던 프로젝트면 먼저 훑어보고 분야와 그 프로젝트가 쓰는 서비스에 맞는 도구를 짚어 준다.

```
/toolkit:setup
```

**3. 궁금할 때 묻기.** 어느 프로젝트에서든 친다.

```
/toolkit:ask superpowers 쓸 만해?
```

무엇부터 볼지 모르겠으면, 첫 조사에서 꼽은 "어느 프로젝트든 먼저 볼 추천 다섯"부터 본다([첫 조사 기록](reports/2026-12-first-research.md)).

1. [권한 설정 틀](plugins/toolkit/catalog/entries/permission-template.md): 커밋은 묻지 않고, 푸시는 묻고, 비밀 파일은 클로드의 읽기 도구로 못 읽게 한다. 새 프로젝트마다 가장 먼저 깔 것.
2. [명령 샌드박스](plugins/toolkit/catalog/entries/bash-sandbox.md): 클로드가 실행하는 명령이 프로젝트 폴더 밖에 쓰지 못하게 운영체제가 울타리를 치는 기본 기능. 1번만으로는 다 막지 못하는 틈을 줄인다.
3. [검사 수단 주기](plugins/toolkit/catalog/entries/check-loop.md): "다 됐다"고 말하기 전에 테스트를 스스로 돌리게 한다.
4. [역할별 서브에이전트](plugins/toolkit/catalog/entries/role-subagents.md): 역할별 일꾼(서브에이전트, 따로 띄우는 클로드)을 파일로 만들어 두고, 역할마다 쓸 도구와 스킬을 따로 정한다.
5. [superpowers](plugins/toolkit/catalog/entries/superpowers.md): 바로 만들지 않고 질문, 설계, 계획 순서를 밟게 한다. 이 저장소를 만들 때 실제로 썼다.

## 쓰는 법

### 프로젝트 세팅: `/toolkit:setup`

1. **훑어보기.** 스크립트가 프로젝트의 파일·폴더 이름과 꾸러미 목록 파일(`package.json`, `requirements*.txt`, `pyproject.toml`, `pubspec.yaml`)만 읽는다. 코드와 글의 내용, `.env` 같은 비밀 파일은 열지 않는다. `node_modules`나 점으로 시작하는 폴더(`.github` 빼고)는 걷지 않고, 시험·예제 폴더(`tests`, `fixtures`, `examples` 등)는 이름만 보고 안은 보지 않는다. 2만 개까지만 본다.
2. **분야 고르기.** 프로젝트 종류를 고른다. 여러 개 골라도 되고 안 골라도 된다. 공통 6개 분야는 늘 같이 본다.
   - 이미 파일이 있는 프로젝트면 클로드가 훑어본 결과로 분야를 근거와 함께 추천한다. 예: "웹 서비스(쓰는 것: next), 인프라·배포(Dockerfile)". "추천대로"를 고르거나 직접 고른다. 지난번 선택이 추천과 다르면 "지난번대로"도 고를 수 있다.
   - 빈 프로젝트이거나 추천할 분야가 없으면 처음부터 직접 고른다.
3. **추천 보기.** 데이터 분석을 고른 경우 화면은 대략 이렇다(일부, 프로젝트에 `duckdb` 꾸러미가 있고 security-guidance가 이미 깔린 경우).

   > ### 이 프로젝트가 쓰는 것
   >
   > - **1** 지켜보기 · duckdb-skills (데이터 파일을 DuckDB로 바로 살펴보기) — … (쓰는 것: `duckdb`)
   >
   > ### 깔 것 (플러그인·스킬·MCP 도구)
   >
   > **추천**
   > - **2** [기획·설계] superpowers (설계·계획·테스트 순서로 일하게 하는 묶음) — 바로 만들지 않고 물어보기, …
   > - **3** [보안] 권한 설정 틀 — 커밋은 묻지 않고, 푸시는 묻고, 비밀 파일은 …
   >
   > **써 볼 만함**
   > - **4** [데이터 분석·머신러닝] data (Anthropic의 데이터 분석 플러그인) — 데이터 살펴보기, SQL 쓰기, …
   >
   > **지켜보기**
   > - **6** [데이터 분석·머신러닝] Autofit (Prior Labs의 표 데이터 예측 모델 플러그인)
   > - **7** [데이터 분석·머신러닝] Hugging Face 스킬 (huggingface-skills)
   >
   > 설치됨: security-guidance (고칠 때마다 보안 문제 살펴보기)
   >
   > 깔 것 없이 쓰는 법 22개는 끝날 때 `.claude/toolkit-guide.md`에 모아 드려요.

   - 맨 위 "이 프로젝트가 쓰는 것"은 프로젝트에서 찾은 꾸러미나 파일과 이어진 도구다(예: `@sentry/nextjs`가 있으면 Sentry 플러그인). 고른 분야와 등급에 상관없이 한 줄 설명과 근거까지 보인다(글이 길면 이 칸의 지켜보기와 써 볼 만함은 이름만). 비추천은 빼고, 설명 파일에 적은 단서(`signals`)가 맞을 때만 나온다.
   - 그 아래 깔 것(플러그인·스킬·MCP 도구 등)을 추천, 써 볼 만함, 지켜보기로 묶어 보인다. 줄 앞의 `[분야]`가 어느 분야 것인지 알려 준다. 방법(깔 것 없이 따라 하는 것)은 여기서 고르지 않고, 끝날 때 안내 문서로 받는다.
   - 추천과 써 볼 만함은 한 줄 설명까지, 지켜보기는 이름만 한 줄에 하나씩 보인다. 모두 번호가 붙고, 번호를 고르면 자세한 설명을 볼 수 있다.
   - 이미 깔린 플러그인은 "설치됨"에 모으고 다시 묻지 않는다.
4. **고르기.** 쓸 번호를 고르면 종류에 따라 다르게 처리한다.
   - 그 전에, 고른 것끼리(또는 이미 깔린 것과) 한쪽 설명 파일의 "비슷한 것" 칸에 다른 쪽이 적혀 있으면 그 글을 보여 주고, 겹친다는 글이면 뺄 번호가 있는지 묻는다("역할이 다르다"처럼 겹치지 않는다는 글뿐이면 참고로만 알린다). 예: superpowers와 feature-dev를 같이 고르면 "같은 목적이고 더 엄격하다. … 둘을 같이 깔면 역할이 겹친다"를 보여 준다. 같이 깔아도 고장 나지는 않지만, 비슷한 스킬이 여럿이면 클로드가 어느 쪽을 쓸지 예측하기 어렵고 안 쓰는 스킬도 매번 대화 공간을 차지한다.
   - 막는 설정(권한 설정 틀의 묻기·금지 규칙): 무엇이 더해지는지 보여 주고, 좋다고 하면 `.claude/settings.json`에 합친다.
   - 플러그인, MCP 도구, 허용 목록: 마지막에 "직접 실행할 명령"으로 모아 준다.
5. **기록과 안내 문서.** 고른 것과 고르지 않은 것을 그 프로젝트의 `.claude/toolkit-setup.json`에 적고, 안내 문서 `.claude/toolkit-guide.md`를 새로 쓴다.
   - 안내 문서에는 이번과 지난번에 고른 도구(한 줄 설명, 시작하는 법, 까는 법, 본거지 링크)와, 고른 분야와 공통 분야의 방법 중 추천·써 볼 만함(한 줄 설명, 시작하는 법, 본거지 링크)이 들어간다. 프로젝트가 쓰는 것과 이어진 방법은 맨 위 "이 프로젝트에 맞는 것"에 모인다.
   - 세팅할 때마다 통째로 새로 쓴다. 지난 세팅 뒤로 새로 들어온 방법에는 "(새로 들어옴)"이 붙는다.
   - 다음에 다시 실행하면 아래 것만 묻는다.
     - 새로 고른 분야의 것
     - 새로 올라온 것
     - 등급이 올라간 것(지켜보기 → 써 볼 만함 → 추천)
     - 지난번에 골랐는데 아직 안 깐 플러그인
     - "이 프로젝트가 쓰는 것"에 처음 걸린 것. 깔 것 칸에서 거절했던 것도 이 칸에서는 한 번 더 묻고, 이 칸에서 거절하면 그다음부터는 묻지 않는다.

   지난번에 고르거나 거절한 것까지 전부 다시 보려면 `/toolkit:setup 전부`라고 친다.

### 깐 것은 어디까지 적용되나

세팅한 세션에만 적용되는 것이 아니다. 설정 파일에 적히므로 세션을 닫아도 남고, 그 범위에서 새로 여는 세션은 모두 따른다. 범위는 무엇을 어떻게 깔았느냐로 정해진다.

**`/toolkit:setup`이 직접 쓰는 것**은 모두 세팅한 프로젝트 폴더 안에 있다.

- 막는 규칙(묻기·금지): `<프로젝트>/.claude/settings.json`. 커밋하면 저장소를 받은 다른 사람에게도 적용된다.
- 지난 선택 기록: `<프로젝트>/.claude/toolkit-setup.json`. 다음 세팅 때 무엇을 물을지만 정하고, 클로드가 일하는 방식은 바꾸지 않는다.
- 안내 문서: `<프로젝트>/.claude/toolkit-guide.md`. 사람이 읽는 문서라 클로드가 일하는 방식은 바꾸지 않는다. 컴퓨터마다 다른 내용(무엇이 깔렸는지)은 적지 않으므로 커밋해서 팀이 같이 봐도 된다. 커밋할지는 정하기 나름이다.

**사람이 치는 플러그인 설치 명령**은 `--scope`에 따라 범위가 다르다.

| 범위 | 적히는 곳 | 적용되는 곳 |
|---|---|---|
| `user` (안 적으면 이것) | `~/.claude/settings.json` | 나, 이 컴퓨터의 모든 프로젝트 |
| `project` | `<프로젝트>/.claude/settings.json` | 그 저장소에서 일하는 모든 사람. 커밋해서 나눈다 |
| `local` | `<프로젝트>/.claude/settings.local.json` | 나, 그 저장소에서만. 커밋하지 않는다 |

설명 파일마다 권하는 범위(`scope`)가 적혀 있고, 세팅 명령은 `project`인 것의 설치 명령에 `--scope project`를 붙여 보여 준다. 그래서 그 명령은 해당 프로젝트 폴더에서 쳐야 한다.

```bash
cd "/home/me/work/my-app"
claude plugin install foo@bar --scope project
```

이렇게 깔면 foo는 `my-app`에서 연 세션에서만 켜지고 다른 프로젝트에서는 안 보인다.

조심할 점:

- **이미 열려 있던 세션**에는 바로 들어가지 않는다. 그 세션에서 `/reload-plugins`를 치거나 클로드를 다시 띄운다. 새로 여는 세션은 처음부터 적용된다.
- **`project` 범위는 켜기만 나눈다.** 커밋된 설정으로 팀원 쪽에서도 플러그인이 켜지지만 내려받아지지는 않는다. 팀원도 자기 컴퓨터에서 같은 설치 명령을 한 번 쳐야 한다.
- **프로젝트 설정은 클로드를 띄운 폴더에서 읽는다.** 저장소 맨 위에 커밋한 `.claude/settings.json`을 쓰려면 그 폴더에서 띄운다. `local` 파일은 하위 폴더에서 띄워도 저장소 맨 위의 것을 쓰고, git worktree(같은 저장소를 다른 폴더에 하나 더 꺼낸 것)에서는 원래 폴더 맨 위의 것을 쓴다.
- **MCP 도구**는 범위의 기본값이 다르다. `claude mcp add`는 안 적으면 `local`(나, 그 프로젝트에서만)이고 `~/.claude.json`에 적힌다. `project`로 깔면 프로젝트 맨 위 `.mcp.json`에 적힌다. 세팅 명령은 설명 파일의 설치 글을 그대로 옮기므로 글에 적힌 범위를 따른다.

### 쓸 만한지 묻기: `/toolkit:ask`

이름이나 링크를 물어도 되고, 하고 싶은 일을 물어도 된다.

```
/toolkit:ask https://github.com/obra/superpowers 어때?
```

```
/toolkit:ask 클로드로 문서 작업을 자동화하려면 뭐가 좋아?
```

- 이름이나 링크를 물으면 목록에서 그 설명 파일을 찾아 답한다. 하고 싶은 일을 물으면 맞는 분야의 목록에서 골라 답한다.
- 답에는 무엇이고 어떻게 동작하는지, 권하는지와 그 이유, 까는 법, 출처 링크와 확인한 날이 들어간다. 깔지는 않는다.
- 목록에 없으면 조사해서 답하고, 조사한 것을 초안(목록에 넣기 전의 설명 파일)으로 남긴다. 물어본 프로젝트에는 아무것도 쓰지 않는다.
- 이 저장소 폴더에서 `/toolkit:ask`를 치면 쌓인 초안을 보여 준다. 고른 초안은 다른 에이전트가 출처와 까는 법을 다시 확인한 뒤 목록에 들어간다. 에이전트를 띄울 수 없으면, 클로드가 혼자 다시 확인한 것으로 넣을지 먼저 묻는다.
- 명령을 치지 않고 "○○ 플러그인 쓸 만해?"라고만 물어도 클로드가 이 명령을 알아서 부를 수 있다. 그때는 목록에서만 답하고, 웹에서 조사하기 전에 한 번 묻는다.

### 업데이트

공식 목록이 아닌 마켓플레이스는 자동 업데이트가 기본으로 꺼져 있다. 직접 받으려면:

```bash
claude plugin marketplace update usefulclaude
```

```bash
claude plugin update toolkit@usefulclaude
```

그다음 클로드 안에서 `/reload-plugins`를 치거나 클로드를 다시 띄운다. 자동 업데이트를 켜려면 클로드 안에서 `/plugin` → Marketplaces 탭 → `usefulclaude`를 골라 켠다.

`plugin.json`에 판 번호(`version`)를 적지 않아서, 이 저장소에 커밋이 올라올 때마다 새 판으로 잡힌다.

목록의 판단 칸에 새 값이 생긴 뒤(예: 2026-12-08의 "써 볼 만함")에는 플러그인을 업데이트해야 이 저장소 안에서 `/toolkit:ask`가 돈다. 옛 플러그인은 새 값을 몰라 "목록에 문제"로 보고 멈춘다.

### 지우기

```bash
claude plugin uninstall toolkit@usefulclaude
```

```bash
claude plugin marketplace remove usefulclaude
```

지우면 쌓인 초안도 같이 지워진다. 초안을 남기려면 지우는 명령 끝에 `--keep-data`를 붙인다. 프로젝트에 남은 `.claude/toolkit-setup.json`, `.claude/toolkit-guide.md`와 `.claude/settings.json`에 합친 규칙은 그대로 있다.

## 내 컴퓨터에서 바뀌는 것

- **명령 둘**: `/toolkit:setup`과 `/toolkit:ask`. 세팅 명령은 사용자가 칠 때만 돈다. 물어보기 명령은 클로드 코드 도구에 대한 질문이면 클로드가 알아서 부를 수 있다.
- **자동으로 도는 규칙(훅)과 MCP 연결은 없다.**
- **파일을 쓰는 곳**은 넷뿐이다. 이 플러그인은 파일 쓰기를 미리 허락해 두지 않으므로, 확인 창이 뜰지는 평소 권한 설정을 따른다(예: 허용 목록에 그 명령이 들어 있거나, 자동 모드나 확인을 모두 건너뛰는 모드(`bypassPermissions`)로 쓰면 뜨지 않는다).
  - 세팅한 프로젝트의 `.claude/toolkit-setup.json`: 고른 것과 고르지 않은 것
  - 세팅한 프로젝트의 `.claude/toolkit-guide.md`: 고른 도구와 방법 쓰는 법을 모은 안내 문서
  - 세팅한 프로젝트의 `.claude/settings.json`: 막는 규칙(묻기·금지). 좋다고 했을 때만
  - `~/.claude/plugins/data/toolkit-usefulclaude/drafts/`: `/toolkit:ask`가 남긴 초안
  - (이 저장소 폴더에서 초안을 목록에 넣을 때만 이 저장소의 `entries/`도 고친다)
- **이 플러그인이 미리 허락해 둔 것**은 읽기만 하는 스크립트뿐이다.

## 한계

- 판단은 클로드가 웹에서 찾은 글을 읽고 내린 것이다. 틀릴 수 있으니 근거와 출처를 같이 본다.
- "설치됨" 줄은 `claude plugin install`로 깐 플러그인만 알아본다. `claude mcp add`나 npm으로 깐 것은 깔렸는지 모르는 것으로 나온다.

## 이 저장소를 고치는 사람용

### 폴더

```
plugins/toolkit/catalog/entries/   설명 파일 (도구·방법 하나에 하나)
plugins/toolkit/catalog/README.md  분야별 표 (스크립트가 만든다. 직접 고치지 않는다)
plugins/toolkit/skills/            /toolkit:setup, /toolkit:ask 안내문
plugins/toolkit/scripts/           검사, 표 만들기, 프로젝트 훑어보기, 추천, 초안, 조사 스크립트
plugins/toolkit/templates/         가져다 쓸 설정 틀
.claude/skills/research/           /research (이 저장소 전용, 플러그인에 안 들어감)
docs/                              정리 글, 설계 문서와 구현 계획
reports/                           조사 보고서와, 어디까지 봤는지 적은 기준 파일
tests/                             스크립트 테스트
```

플러그인을 깔면 `plugins/toolkit/` 폴더만 받아 간다. 명령과 스크립트가 안에서 어떻게 돌아가는지는 [ARCHITECTURE.md](ARCHITECTURE.md)에 있다. 설명 파일 쓰는 법은 [WRITING.md](plugins/toolkit/catalog/WRITING.md), 조사하는 법은 [RESEARCH.md](plugins/toolkit/catalog/RESEARCH.md)에 있다.

### 고친 뒤 확인

설명 파일을 고쳤으면 검사하고 표를 다시 만든다.

```bash
python3 plugins/toolkit/scripts/catalog.py check
```

```bash
python3 plugins/toolkit/scripts/catalog.py index
```

스크립트를 고쳤으면 테스트를 돌린다.

```bash
python3 -m unittest discover -s tests
```

플러그인 파일(`marketplace.json`, `plugin.json`, `skills/`)을 고쳤으면 `claude plugin validate .`와 `claude plugin validate plugins/toolkit`도 돌린다. 판 번호(`version`)가 없다는 경고는 일부러 둔 것이다.

### 고치면서 시험해 보기

설치하지 않고 그 세션(지금 띄운 클로드)에만 불러온다.

```bash
claude --plugin-dir ./plugins/toolkit
```

이때는 플러그인 id가 `toolkit@inline`이라, 초안이 깐 플러그인과 다른 폴더(`~/.claude/plugins/data/toolkit-inline/drafts/`)에 쌓인다.

### 조사 돌리기: `/research`

이 저장소 폴더에서 클로드를 띄우고 친다. 플러그인을 깔아도 이 명령은 따라가지 않는다(이 저장소의 `.claude/skills/research/`에만 있다).

```
/research
```

- 지난번 조사 뒤로 새로 나오거나 바뀐 것을 찾는다. 정해진 세 곳(공식 플러그인 목록, 커뮤니티 플러그인 목록, 클로드 코드 바뀐 기록)은 스크립트(`plugins/toolkit/scripts/research.py`)가 GitHub에서 지난번 판과 지금 판을 받아 비교한다. 그 밖에는 웹 검색으로 찾는다.
- 한 번에 새 설명 파일 5개, 고치는 설명 파일 5개까지 넣거나 고친다. 같은 일을 하는 것은 약한 쪽을 뺀다. 넣기 전에 다른 에이전트가 출처와 까는 법을 다시 확인한다.
- 결과는 `research/<날짜>` 브랜치의 커밋 하나와 보고서 `reports/research-<날짜>.md`로 남는다. main에는 넣지 않고 푸시도 하지 않는다. 사람이 보고서와 바뀐 파일을 읽고 main에 합친다.
- 합치지 않은 조사 브랜치가 남아 있으면 다음 조사는 돌지 않는다. main에서, 커밋 안 한 것이 없을 때만 돈다.
- 어디까지 봤는지는 `reports/research-state.json`(기준 파일)에 적는다. 한 번에 다 보여 주지 못한 새 플러그인과 바뀐 기록은 다음 조사가 이어서 본다.
- GitHub API를 로그인 없이 쓴다. 한 시간에 60번까지라, 짧은 사이에 여러 번 돌리면 막힐 수 있다(한 번 도는 데 서너 번 쓴다).

### 미리 허락해 둔 명령

스킬마다 머리말의 `allowed-tools`에 적은 읽기 전용 스크립트만 미리 허락해 두어, 권한 설정과 상관없이 확인 창 없이 돈다.

- `/toolkit:setup`: `setup.py`의 `scan`, `recommend`. 둘 다 프로젝트를 훑어본다(파일·폴더 이름과 꾸러미 목록 파일만 읽음). `recommend`는 깔렸는지 보려고 `claude plugin list --json`(읽기만 하는 명령)도 부른다.
- `/toolkit:ask`: `ask.py`의 `find`, `list`, `check-draft`, `drafts`
- `/research`: `research.py`의 `scan`, `changelog`, `plugins`, `changes`와 `ask.py find`

기준 파일을 쓰는 `research.py record`, 초안 쓰기, 목록에 넣기, 설정 바꾸기, 커밋은 미리 허락해 두지 않았다. 확인 창이 뜰지는 평소 권한 설정을 따른다.

허용 목록을 넣는 스크립트(`merge_settings.py`)는 터미널에서 사람이 `y`를 쳐야 쓴다. 이 검사는 실수를 막는 장치일 뿐 벽은 아니다. 클로드가 허용 목록을 넣지 못하게 막는 것은 세팅 명령의 규칙과 클로드 코드의 권한 확인이다. 권한 확인은 모드에 따라 다르다. 수동 모드에서는 설정 파일(`.claude/` 아래)을 고칠 때 확인 창이 뜨고, 자동 모드에서는 확인 창 대신 자동 검토가 판단한다. 확인을 모두 건너뛰는 모드(`bypassPermissions`)에서는 세팅 명령의 규칙만 남는다. 설정 파일을 고칠 수 있는 명령이 이미 허용 목록에 있을 때(예: `Bash(python3 *)`)도 확인 창 없이 지나갈 수 있다.

## 지금 상태와 앞으로

- 2026-12-07: 14개 분야를 모두 한 번씩 조사했고([첫 조사 기록](reports/2026-12-first-research.md)), `/research`로 자동 조사를 한 번 돌렸다([보고서](reports/research-2026-12-07.md)).
- 2026-12-08: 판단에 "써 볼 만함"을 더하고 지켜보기 62개를 다시 나눴다. `/toolkit:setup` 화면을 깔 것과 방법으로 나누고, 지켜보기는 이름만 모아 보이게 바꿨다([설계](docs/superpowers/specs/2026-12-08-setup-try-grade-design.md)).
- 2026-12-08: `/toolkit:setup`이 이미 파일이 있는 프로젝트를 훑어보고 분야를 추천하고, 그 프로젝트가 쓰는 서비스와 이어진 도구를 목록 맨 위에 짚어 준다. 설명 파일 28개와 프로젝트 종류 8개 분야에 단서를 적었다([설계](docs/superpowers/specs/2026-12-08-setup-project-scan-design.md)).
- 2026-12-08: `/toolkit:setup`이 깔 것만 고르게 하고, 방법은 끝날 때 안내 문서(`.claude/toolkit-guide.md`)로 모아 준다. 설명 파일에 시작하는 법(`start`) 칸을 더해 추천·써 볼 만함 58개에 채웠다([설계](docs/superpowers/specs/2026-12-08-setup-methods-guide-design.md)).
- 2026-12-08: `/toolkit:setup` 화면의 깔 것을 분야별에서 추천·써 볼 만함·지켜보기 묶음으로 바꾸고 줄 앞에 `[분야]`를 달았다. 고른 것끼리(또는 이미 깔린 것과) 한쪽 설명 파일의 "비슷한 것" 칸에 다른 쪽이 적혀 있으면 깔기 전에 그 글을 보여 주고, 겹친다는 글이면 뺄지 묻는다([설계](docs/superpowers/specs/2026-12-08-setup-grade-view-design.md)).
- 다음: `/research`를 몇 번 더 손으로 돌려 보고, 보고서가 쓸 만하면 주 1회 예약 실행으로 바꾼다. 무엇을 왜 만드는지와 단계별 계획은 [설계 문서](docs/superpowers/specs/2026-12-04-toolkit-design.md)에 있다.

## 근거

- [플러그인 찾기와 설치 공식 문서](https://code.claude.com/docs/en/discover-plugins): 자동 업데이트 기본값과 켜는 곳, `/reload-plugins` (2026-12-07 확인). 설치 범위 셋이 적히는 곳과 적용되는 곳, `project` 범위는 팀원도 한 번 깔아야 한다는 것 (2026-12-08 확인)
- [설정 공식 문서](https://code.claude.com/docs/en/settings): 프로젝트 설정을 클로드를 띄운 폴더에서 읽는다는 것, `local` 파일을 하위 폴더와 worktree에서 어디서 읽는지 (2026-12-08 확인)
- [MCP 공식 문서](https://code.claude.com/docs/en/mcp): MCP 범위 셋과 적히는 곳 (2026-12-08 확인)
- `claude plugin install --help`(`--scope` 기본값 `user`), `claude mcp add --help`(`--scope` 기본값 `local`) (2026-12-08, 이 컴퓨터에서 확인)
- [마켓플레이스 공식 문서](https://code.claude.com/docs/en/plugin-marketplaces) (2026-12-07 확인)
- [플러그인 불러오기 공식 문서](https://code.claude.com/docs/en/plugins/loading): `version`을 적지 않으면 커밋으로 판을 정한다는 것 (2026-12-07 확인)
- [플러그인 참고 공식 문서](https://code.claude.com/docs/en/plugins-reference): 초안을 두는 플러그인 데이터 폴더(`${CLAUDE_PLUGIN_DATA}`)의 위치와 이름 짓는 법, 업데이트 뒤에도 남고 플러그인을 지우면 같이 지워진다는 것 (2026-12-07 확인)
- [스킬 공식 문서](https://code.claude.com/docs/en/skills): `disable-model-invocation`을 적지 않으면 클로드가 알아서 부를 수 있다는 것, `allowed-tools` (2026-12-07 확인)
- [플러그인 개요 공식 문서](https://code.claude.com/docs/en/plugins/overview)와 [스킬 공식 문서](https://code.claude.com/docs/en/skills): 켜 둔 플러그인의 스킬 이름과 설명이 매번 대화에 실린다는 것, 스킬 목록 자리가 대화 공간의 1%이고 넘치면 덜 쓰는 스킬의 설명부터 빠진다는 것, 비슷한 스킬 중 무엇을 고르는지는 적혀 있지 않다는 것 (2026-12-08 확인)
- `claude plugin --help`, `claude plugin marketplace --help`, `claude plugin update --help`, `claude plugin uninstall --help`(`--keep-data`), `claude --plugin-dir ./plugins/toolkit plugin details toolkit`(id가 `toolkit@inline`으로 나옴) (2026-12-07, 이 컴퓨터에서 확인)

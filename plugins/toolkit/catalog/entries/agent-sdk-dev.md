---
id: agent-sdk-dev
name: Claude Agent SDK와 agent-sdk-dev 플러그인
kind: plugin
categories: [ai-app]
signals: ["package:@anthropic-ai/claude-agent-sdk", "package:claude-agent-sdk"]
verdict: try
evidence: official
summary: 클로드 코드를 내 프로그램 안에 넣어 에이전트를 만드는 꾸러미(Claude Agent SDK)로 새 프로젝트를 차려 주고, 다 만든 뒤 제대로 짰는지 검사해 주는 Anthropic 공식 플러그인
start: 빈 폴더에서 `/new-sdk-app 이름`을 친다. 예: `/new-sdk-app release-notes`. 언어와 에이전트 종류 등을 하나씩 묻고 뼈대를 만들어 준다
install: claude plugin install agent-sdk-dev@claude-plugins-official
grants: 부를 때만 동작하고, 자동 실행 규칙(훅)과 MCP 서버(클로드에 도구를 더해 주는 프로그램) 설정은 없다. /new-sdk-app 명령을 부르면 웹에서 문서와 최신 판을 찾아보고, npm이나 pip로 Claude Agent SDK(클로드 코드를 내 프로그램에 넣는 꾸러미)를 내려받아 설치하고, 예시 코드와 .env.example, .gitignore 파일을 만든다(원하면 `.claude/` 폴더도). 검사용 에이전트 2개(파이썬용, 타입스크립트용)는 sonnet 모델로 돌고 웹에서 SDK 문서를 읽는다. 이 SDK로 만든 제품은 미리 허락받지 않은 한 구독 사용량이 아니라 API 키를 써야 하고, 쓴 만큼 비용이 나간다
scope: user
sources:
  - https://github.com/anthropics/claude-plugins-official/tree/main/plugins/agent-sdk-dev
  - https://code.claude.com/docs/en/agent-sdk/overview.md
  - https://docs.claude.com/en/api/agent-sdk/overview
  - https://www.ml6.eu/en/blog/inside-the-claude-agents-sdk-lessons-from-the-ai-engineer-summit
  - https://dev.to/raxxostudios/i-built-3-production-agents-with-the-claude-agent-sdk-in-one-weekend-2ck7
checked: 2026-12-07
---

## 무엇인가

먼저 **Claude Agent SDK**가 무엇인지부터. 공식 문서는 "클로드 코드를 꾸러미(라이브러리)로 쓰는 것"이라고 설명한다. 클로드 코드가 쓰는 도구(파일 읽기·쓰기, 명령 실행, 웹 검색), 일을 반복해서 처리하는 흐름, 대화 길이 관리를 파이썬이나 타입스크립트 코드에서 그대로 쓸 수 있다. 훅, 서브에이전트, MCP, 권한, 세션, 스킬, 플러그인도 쓸 수 있다.

공식 문서는 비슷한 선택지 넷을 이렇게 나눈다.

| 하고 싶은 것 | 쓸 것 |
|---|---|
| 내 프로그램 안에 클로드 코드 같은 에이전트를 넣는다 | Agent SDK |
| 터미널에서 직접 일한다 | 클로드 코드 |
| 클로드 API를 직접 부르고 반복 처리는 내가 짠다 | Client SDK |
| Anthropic이 에이전트를 대신 돌려 준다 | Managed Agents |

**agent-sdk-dev 플러그인**은 이 SDK로 새 프로젝트를 시작하게 돕는다.

- `/new-sdk-app 이름`: 언어(타입스크립트/파이썬), 이름, 에이전트 종류, 시작 모양, 꾸러미 관리 도구를 하나씩 묻는다. 그다음 최신 SDK 판을 웹에서 확인하고 설치한 뒤, 예시 코드, `.env.example`(API 키 자리), `.gitignore`를 만든다. 타입스크립트면 타입 검사를 통과할 때까지 고친다. 원하면 새 프로젝트 안에 `.claude/` 폴더(클로드 코드용 에이전트, 명령, 설정을 두는 곳)와 예시 서브에이전트, 명령도 만들어 준다(명령 파일에 "만들지 물어보라"고 적혀 있다).
- 검사 에이전트 2개: 다 만든 뒤 SDK를 문서대로 썼는지, API 키를 안전하게 다루는지 등을 보고 "통과 / 경고 있음 / 실패"로 알려 준다. 비교할 때 웹에서 공식 SDK 문서를 받아 읽는다.

## 언제 쓰나

클로드 코드처럼 파일을 읽고 명령을 돌리는 에이전트를 내 서비스 안에 넣고 싶을 때. 예: 매일 밤 저장소를 훑어 릴리스 노트를 쓰는 프로그램을 만들 때 `/new-sdk-app release-notes`로 뼈대를 잡는다.

## 왜 이렇게 판단했나

**써 볼 만함.** Claude Agent SDK로 새 프로젝트를 차린다면 깔아 볼 만하다. SDK 자체는 공식이고 써 본 글도 있으며, 플러그인은 명령 1개와 에이전트 2개뿐이라 가볍다. 다만 플러그인이 하는 일은 얇고 써 본 평은 찾지 못했다.

- SDK에 대한 근거: 공식 문서가 자세하다. ML6의 글은 AI Engineer Summit에서 Anthropic이 발표한 내용을 정리한 것인데(직접 써 본 글은 아니다), "확인할 수 있는 일이면 에이전트로 만들기 좋다"는 기준과 함께, 같은 모델이라도 클로드 코드의 틀로 돌렸을 때 점수가 더 높았다는 예를 소개했다. raxxostudios의 dev.to 글은 SDK로 에이전트 3개를 직접 만들어 돌린 기록이다. 한 번 도는 데 약 0.17~0.29유로가 들었고, 파일 접근 권한 설정이 번거롭고 문서가 빈 곳이 있었다고 적었다. 다만 글쓴이는 쇼핑몰을 운영하고 제휴 링크를 달았다.
- 플러그인에 대한 근거: 저장소에서 명령 1개와 에이전트 2개만 확인했다. 플러그인을 써 본 사람의 글은 찾지 못했다(검색에 걸린 것은 옮겨 놓은 목록 사이트뿐). 클로드에게 "Agent SDK로 프로젝트 만들어 줘"라고 하는 것보다 얼마나 나은지 알 수 없다.
- 플러그인 명령 안의 문서 주소는 옛 주소(docs.claude.com/en/api/agent-sdk/...)지만 제대로 넘어간다. 2026-12-07에 열어 보니 docs.claude.com → platform.claude.com → code.claude.com/docs/en/agent-sdk/overview 순서로 지금 공식 문서에 닿았다.

## 조심할 점

- **로그인 제한**: 공식 문서에 따르면, 미리 허락받지 않은 한 SDK로 만든 제품에서 claude.ai 로그인이나 구독 사용량을 쓰게 할 수 없다. API 키를 써야 하고, 쓴 만큼 비용이 나간다.
- **이름 규칙**: 내 제품을 "Claude Code"라고 부르거나 클로드 코드처럼 보이게 꾸미면 안 된다(공식 문서의 상표 안내).
- `/new-sdk-app`은 실제로 꾸러미를 내려받아 설치하고 파일을 만든다. 빈 폴더에서 돌린다.
- SDK 사용 조건은 Anthropic 상업 약관을 따른다(공식 문서).

## 비슷한 것

- [/claude-api](claude-api-skill.md): 클로드 API와 Managed Agents 쪽 참고 자료와 작업 순서. Agent SDK까지 다루는지는 확인하지 못했다.
- [AI 앱은 평가 세트부터](agent-evals-first.md): 만든 에이전트가 잘 도는지 재는 방법.
- [promptfoo](promptfoo.md): Agent SDK로 만든 에이전트를 시험하는 연결 기능이 있다.
- 다른 언어에서 쓰려면 `claude -p ... --output-format json`으로 클로드 코드를 불러 쓸 수 있다(공식 문서).

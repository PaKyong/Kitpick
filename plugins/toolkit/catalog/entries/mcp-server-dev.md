---
id: mcp-server-dev
name: mcp-server-dev (MCP 서버 만들기 공식 플러그인)
kind: plugin
categories: [ai-app]
verdict: recommended
evidence: official
summary: 클로드가 쓸 도구를 내가 직접 만들 때(MCP 서버 만들기) 무엇을 어떤 모양으로 만들지 먼저 묻고, 그에 맞는 뼈대를 잡아 주는 Anthropic 공식 스킬 3개 묶음
start: 클로드에게 "사내 일정 API를 클로드에서 쓰게 MCP 서버를 만들어 줘"처럼 만들 도구를 말한다. 무엇에 연결하는지 등 몇 가지를 묻고 뼈대를 잡아 준다
install: claude plugin install mcp-server-dev@claude-plugins-official
grants: 클로드에 도구를 더해 주는 프로그램(MCP 서버)을 만드는 스킬 3개가 생긴다. MCP 서버를 만들자고 하면 클로드가 알아서 읽고, 몇 가지를 물은 뒤 뼈대를 만든다. 그 밖에는 동작하지 않는다. 스킬을 쓰면 시작할 때 Anthropic 문서 전체를 인터넷에서 내려받아 읽도록 적혀 있어, 대화 공간을 많이 쓸 수 있다(얼마나 쓰는지는 확인하지 못함). 자동 실행 규칙(훅)과 MCP 서버 설정은 없다
scope: user
sources:
  - https://github.com/anthropics/claude-plugins-official/tree/main/plugins/mcp-server-dev
  - https://modelcontextprotocol.io/docs/develop/build-with-agent-skills.md
  - https://github.com/anthropics/skills/tree/main/skills/mcp-builder
checked: 2026-12-07
---

## 무엇인가

MCP(Model Context Protocol)는 클로드 같은 AI가 바깥 서비스나 프로그램을 도구로 쓰게 해 주는 연결 규칙이다. MCP 서버는 "이런 도구가 있다"고 AI에게 알려 주고, 부르면 실제로 일을 하는 프로그램이다. 예를 들어 회사 내부 API를 클로드가 쓰게 하려면 그 API를 감싸는 MCP 서버를 만든다.

이 플러그인은 Anthropic이 만든 스킬 3개 묶음이다.

- **build-mcp-server**: 입구. 코드를 쓰기 전에 먼저 묻는다. 무엇에 연결하나(클라우드 API, 내 컴퓨터의 파일, 데스크톱 앱), 누가 쓰나(나만, 팀, 누구나), 도구가 몇 개쯤인가, 로그인은 어떻게 하나. 답에 따라 네 가지 중 하나를 권하고 뼈대를 만든다.
  - 인터넷에 올려 두는 서버(원격 HTTP): 클라우드 API를 감쌀 때 기본으로 권한다.
  - 채팅 안에 입력 양식이나 선택 창을 띄우는 MCP 앱: build-mcp-app으로 넘긴다.
  - 내 컴퓨터에서 도는 서버를 설치 파일 하나로 묶기(MCPB): build-mcpb로 넘긴다.
  - 시험용으로 내 컴퓨터에서만 도는 서버(stdio).
- **build-mcp-app**: 채팅 안에 뜨는 화면 조각을 붙인다.
- **build-mcpb**: 노드나 파이썬을 따로 깔지 않아도 되게 서버와 실행 환경을 한 파일로 묶는다.

스킬마다 로그인 방식, 도구 설명 쓰는 법, 보안 등 참고 문서가 딸려 있고, 필요할 때만 읽는다.

## 언제 쓰나

클로드(또는 다른 AI)가 쓸 도구를 직접 만들어야 할 때. 예: "우리 사내 일정 API를 클로드에서 쓰게 MCP 서버를 만들어 줘"라고 하면 질문 몇 개를 거쳐 원격 서버 뼈대를 잡는다.

## 왜 이렇게 판단했나

**추천.** 다만 이 추천은 공식 자료에만 기댄 것이다. 써 본 사람의 독립된 글은 찾지 못했다. 출처 셋(플러그인 저장소, MCP 공식 문서, anthropics/skills 저장소)은 모두 Anthropic이나 MCP 프로젝트 쪽에서 나온 것이다. 그래도 추천으로 둔 까닭은, Anthropic이 직접 내놓았고 시험판(베타) 표시가 없으며, MCP 공식 문서가 MCP 개발용 기준 스킬 묶음으로 이 플러그인을 직접 가리키기 때문이다.

- MCP 공식 문서(modelcontextprotocol.io)의 "Build with Agent Skills" 페이지가 MCP 개발용 기본 스킬 묶음으로 이 플러그인을 소개하고, 클로드 코드에서 까는 법을 적었다.
- 깔면 스킬만 생긴다. 저장소에서 훅 설정, MCP 서버 설정 파일(`.mcp.json`), 명령 파일을 찾아봤는데 없었다. 부를 때만 동작한다.
- 저장소 기록상 스킬 내용이 마지막으로 크게 고쳐진 것은 2026-04-28이다. 2026-12-16에는 Anthropic 서버 주소 목록에 한 줄이 더해졌다(2026-12-22 확인).

아쉬운 점: 검색에 걸린 것은 대부분 같은 스킬을 옮겨 놓은 목록 사이트였다. 그래서 "만드는 순서가 좋다"는 판단도 공식 문서의 설명에 기댄 것이다. 써 본 사람의 글이 나오면 다시 본다.

## 조심할 점

- 스킬이 시작할 때 Anthropic 문서 전체(claude.com/docs/llms-full.txt)를 받아 읽으라고 적혀 있다. 문서가 길면 대화 공간을 많이 쓸 수 있다. 얼마나 쓰는지는 확인하지 못했다.
- 만든 서버를 시험하고 고치는 일은 스킬 밖이다. MCP 공식 문서는 다음 단계로 MCP Inspector(서버의 도구를 하나씩 눌러 보는 도구)를 권한다.
- 비슷한 이름의 `mcp-tunnels` 플러그인은 다른 일(사설 MCP 서버에 연결)을 한다.

## 비슷한 것

- **mcp-builder 스킬**(github.com/anthropics/skills): Anthropic의 예시 스킬 모음에 있는 MCP 서버 만들기 안내. 조사와 계획, 구현, 검토와 시험, 평가 만들기 네 단계로 나누고, 마지막에 "AI가 이 서버로 실제 질문 10개를 풀 수 있는가"를 시험하는 평가 스크립트가 딸려 있다. 이 스크립트는 클로드 API를 직접 부르므로 API 키와 비용이 든다. 기본 모델 값이 `claude-3-7-sonnet-20250219`로 오래된 모델이라, 쓰려면 바꿔야 할 수 있다. 처음 시작이라면 MCP 공식 문서가 직접 가리키는 mcp-server-dev를 먼저 권한다(mcp-builder 폴더는 2026-10-28에 마지막으로 고쳐졌다).
- [/claude-api](claude-api-skill.md): MCP 서버가 아니라 클로드를 부르는 앱 쪽을 도와준다.
- 이미 만들어진 MCP 서버를 클로드에 붙이는 것은 기본 명령 `/mcp`로 한다.

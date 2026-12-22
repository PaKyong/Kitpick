---
id: drawio-plugin
name: draw.io 플러그인 (손으로 고칠 수 있는 그림 파일 만들기)
kind: plugin
categories: [docs]
signals: ["file:*.drawio"]
verdict: try
evidence: single
summary: draw.io를 만든 회사가 내놓은 플러그인. 클로드에게 흐름도나 구조도를 부탁하면 draw.io에서 바로 열어 손으로 고칠 수 있는 .drawio 파일로 만들어 주고, PNG·SVG·PDF로도 내보낸다
start: 클로드에게 "이 프로젝트의 데이터 흐름을 draw.io로 그리고 PNG로도 내보내 줘"처럼 그림을 부탁한다. 다 만든 .drawio 파일은 저절로 열린다
install: 클로드 안에서 /plugin marketplace add jgraph/drawio-mcp 다음에 /plugin install drawio@drawio
grants: draw.io 회사의 바깥 MCP 서버(클로드에 도구를 더해 주는 프로그램) 연결이 함께 켜진다(/mcp에서 끈다). 채팅 화면 안에 그림을 띄우면 그림 내용이 그 서버로 간다. 안내에는 그 서버가 그림을 저장하지 않고, 클로드 코드 터미널에서는 파일로 쓴다고 적혀 있다. 그릴 때마다 깃허브에서 최신 참고 문서를 받아 따르므로, 업데이트하지 않아도 내용이 바뀔 수 있다. 아이콘이 필요하면 내 컴퓨터에서 스크립트를 돌려 바깥 사이트에서 찾는다. draw.io 앱이 없으면 브라우저로 파일을 만들면서 draw.io 스크립트와 구글 글꼴을 내려받는다. 프로젝트에 .drawio 파일을 쓰고 저절로 연다. 그림을 부탁하면 클로드가 알아서 쓰는 스킬이 하나 생긴다. 자동 실행 규칙(훅)은 저장소에서 보이지 않았다
scope: project
sources:
  - https://github.com/jgraph/drawio-mcp
  - https://raw.githubusercontent.com/jgraph/drawio-mcp/main/plugins/claude-code/README.md
  - https://raw.githubusercontent.com/jgraph/drawio-mcp/main/plugins/claude-code/.mcp.json
  - https://raw.githubusercontent.com/jgraph/drawio-mcp/main/plugins/claude-code/skills/drawio/SKILL.md
  - https://raw.githubusercontent.com/jgraph/drawio-mcp/main/plugins/claude-code/skills/drawio/scripts/find-shapes.js
  - https://mcp.directory/blog/drawio-vs-excalidraw-vs-mermaid-vs-penpot-skills-2026
  - https://github.com/jgraph/drawio-mcp/commits/main
checked: 2026-12-07
---

## 무엇인가

draw.io는 무료로 쓰는 그림(도표) 편집기다. 이 플러그인은 그 회사(jgraph)가 직접 만들었다. 클로드 공식 플러그인 목록에는 없고, 회사 저장소를 플러그인 목록으로 추가해서 깐다.

"로그인 흐름도를 그려 줘"라고 하면 클로드가 다음 순서로 일한다(플러그인 안내).

1. 흔한 그림(흐름도, 순서도, 표 관계도 등)은 Mermaid 글로 쓰고, 모양을 세밀하게 정해야 하면 draw.io 형식(XML)으로 직접 쓴다.
2. Mermaid는 draw.io 데스크톱 앱이나, 앱이 없으면 내 컴퓨터의 크롬·엣지·크로미움으로 바꿔서 `.drawio` 파일을 만든다. 그림이 아니라 진짜 도형과 연결선으로 바뀌어서 draw.io에서 옮기고 고칠 수 있다.
3. "png로", "pdf로"라고 말하면 데스크톱 앱으로 내보낸다. 내보낸 파일 안에도 원본이 들어 있어서 다시 draw.io로 열어 고칠 수 있다.
4. 만든 파일을 자동으로 연다. 열기에 실패하면 파일 위치만 알려 준다.

AWS, Azure, 쿠버네티스 같은 도형을 찾아 쓰는 기능도 있다. 클로드 코드에서는 바깥 MCP 서버가 아니라 스킬에 든 스크립트(`find-shapes.js`)가 내 컴퓨터에서 돌면서 cdn.jsdelivr.net에서 도형 목록을 받고, 거기 없으면 icons.diagrams.net에 아이콘을 물어본다(스킬 안내문과 스크립트). 인터넷 연결과 Node.js 18 이상이 있어야 한다.

## 언제 쓰나

보고서나 발표 자료에 넣을 구조도를 사람이 나중에 손봐야 할 때. 예: "이 프로젝트의 데이터 흐름을 draw.io로 그리고 PNG로도 내보내 줘". 그림을 깃허브 README에만 넣을 거라면 [글로 그림 그리기](text-diagrams.md)로 충분하다.

## 왜 이렇게 판단했나

**써 볼 만함.** 만든 곳이 확실하고 활발히 고쳐지며, 계정 없이 쓴다. 다만 클로드 코드로 써 본 사람의 독립된 글을 찾지 못했다.

- draw.io를 만든 회사의 공식 저장소다. 확인한 날 이틀 전(2026-12-05)에도 고쳐졌다(커밋 기록). 라이선스는 Apache 2.0이다.
- 저장소에 만든 쪽이 잰 시험이 있다. 클로드 코드로 20개 요청을 세 번씩 돌렸을 때, 클로드가 "빨리 대충 그리기" 도구와 "꼼꼼히 그리기" 도구 중 맞는 쪽을 120번 중 118번 골랐다고 한다(2026-11-15). 만든 쪽 숫자라 무게를 낮춰 본다.
- MCP.Directory 비교 글은 draw.io를 회사 문서(Confluence 등)와 클라우드 구조도에 맞는다고 했다. 다만 이 글이 다룬 것은 다른 사람이 만든 draw.io 스킬이고, 직접 시험한 결과도 없다. 그래서 근거는 한 곳(`single`)으로 셌다.
- 써 본 사람의 글로 보이는 것(levelup.gitconnected.com의 글)은 열리지 않아 확인하지 못함.

## 조심할 점

- **바깥 서버 연결이 같이 켜진다.** 플러그인의 MCP 설정에 draw.io 회사 서버가 들어 있다. 안내에 따르면 그 서버는 채팅 화면 안에 그림을 띄울 때 쓰이고, 받은 그림을 저장하지 않으며, 계정도 필요 없다. 클로드 코드 터미널에서는 그대로 파일을 쓴다고 한다. 회사 그림을 바깥으로 보내면 안 되면 `/mcp`에서 이 서버를 끈다(안내에 나온 방법).
- PNG·SVG·PDF로 내보내기와 자동 배치에는 draw.io 데스크톱 앱이 있어야 한다.
- 앱 없이 Mermaid를 바꿀 때 브라우저가 draw.io 스크립트와 구글 글꼴을 인터넷에서 받는다. Mermaid 글 자체는 보내지 않는다고 적혀 있다.
- 그림 스킬을 둘 이상 깔면 엉뚱한 것이 켜질 수 있다고 비교 글이 적었다. 요청할 때 "draw.io로"라고 이름을 말한다.
- **안내문 일부는 업데이트하지 않아도 바뀐다.** 스킬 본문과 스크립트는 직접 업데이트해야 바뀐다(`claude plugin update drawio@drawio`). 하지만 스킬은 그릴 때마다 깃허브 main 가지의 참고 문서(`shared/mermaid-reference.md`, `shared/xml-essentials.md`, 필요하면 `shared/xml-reference.md`)를 받아 따르라고 하고, 도형 목록도 main 가지의 것을 받는다(플러그인 안내의 "fetches shared guides from GitHub at runtime"). 그래서 같은 판을 깔아 둬도 저장소가 바뀌면 클로드가 따르는 내용이 그날그날 달라진다. 인터넷이 끊기면 이 문서를 못 받는다.

## 비슷한 것

- [글로 그림 그리기](text-diagrams.md): 깔 것 없이 Mermaid 글을 마크다운에 넣는 방법. 먼저 이것을 써 보고, 손으로 고칠 그림이 필요할 때 이 플러그인을 깐다.
- Excalidraw(손그림 느낌의 화이트보드)를 쓰는 커뮤니티 스킬과 MCP 도구도 여럿 있다. 써 본 결과를 확인한 글을 찾지 못해 올리지 않았다.
- [아티팩트로 공유하기](artifacts-share.md)의 `/whiteboard`: claude.ai의 화이트보드에 그린다. 유료 요금제 로그인이 필요하다.

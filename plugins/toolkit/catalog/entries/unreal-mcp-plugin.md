---
id: unreal-mcp-plugin
name: Unreal Engine Skills for Claude Code (언리얼 에디터 연결)
kind: plugin
categories: [game]
signals: ["file:*.uproject"]
verdict: watch
evidence: official
summary: Epic Games가 내놓은 플러그인. 언리얼 에디터 안에 들어 있는 MCP 서버에 클로드를 붙여서, 레벨에 물체 놓기, 블루프린트와 머티리얼 만들기, C++ 다시 빌드하기 같은 일을 클로드가 에디터에서 직접 하게 한다
install: claude plugin install unreal-engine-skills-for-claude-code@claude-plugins-official, 그다음 언리얼 에디터 콘솔에서 ModelContextProtocol.StartServer 와 ModelContextProtocol.GenerateClientConfig ClaudeCode
grants: 세션을 시작하거나 이어 하거나 대화를 비울 때마다 스크립트가 돌고, 언리얼 프로젝트이면 언리얼 규칙과 스킬을 따르라는 안내문을 끼워 넣는다. 에디터에 연결하면 클로드가 레벨·블루프린트를 직접 고치고, C++를 다시 빌드하고, 아무 파이썬 코드나 실행할 수 있다. 고친 것을 되돌리지 못할 때도 있다. 연결에 비밀번호가 없어 같은 컴퓨터의 다른 프로그램이나 허용된 주소의 웹 페이지도 에디터 도구를 부를 수 있다. 에디터의 연결 기능은 사용 통계 보내기가 기본으로 켜져 있다(끄려면 ModelContextProtocol.EnableAnalytics 설정을 끈다. 무엇을 보내는지는 확인하지 못함). 두어 시간 만에 사용량이 바닥났다는 글이 있다. 스킬 3개와 프로젝트의 연결 설정 파일(.mcp.json)이 생긴다
scope: project
sources:
  - https://github.com/EpicGames/unreal-engine-skills-for-claude-code-plugin
  - https://raw.githubusercontent.com/EpicGames/unreal-engine-skills-for-claude-code-plugin/main/hooks/hooks.json
  - https://raw.githubusercontent.com/EpicGames/unreal-engine-skills-for-claude-code-plugin/main/hooks/unreal-context.sh
  - https://raw.githubusercontent.com/EpicGames/unreal-engine-skills-for-claude-code-plugin/main/skills/unreal-mcp/SKILL.md
  - https://data.jsdelivr.com/v1/packages/gh/EpicGames/unreal-engine-skills-for-claude-code-plugin@0e27bde2b55c5d3f6948532f4296aaa3654d8f4b
  - https://dev.epicgames.com/documentation/unreal-engine/unreal-mcp-in-unreal-editor
  - https://www.pugetsystems.com/blog/2026/07/09/unreal-engine-mcp-hands-on-testing-ai-inside-the-editor/
checked: 2026-12-07
---

## 무엇인가

언리얼 엔진 5.8부터 에디터 안에 MCP 서버(클로드 같은 AI가 프로그램의 기능을 도구로 쓰게 해 주는 연결 방식)가 들어 있다. 이 플러그인은 클로드 코드를 거기에 붙이는 안내문과 설정을 묶은 것이다. Epic Games 저장소에 있고, Anthropic 공식 플러그인 목록에도 올라 있다.

연결되면 클로드가 에디터에서 이런 일을 한다. 레벨에 물체를 놓고 옮기기, 블루프린트(언리얼의 그림으로 짜는 코드)·위젯·머티리얼·파티클(Niagara)·시퀀서 만들기와 고치기, 물체의 속성 읽고 쓰기, C++를 고친 뒤 에디터 안에서 다시 빌드하기(Live Coding), 자동 테스트 돌리기.

도구가 수백 개라서 처음부터 다 싣지 않는다. 클로드에게는 "도구 묶음 목록 보기", "묶음 설명 보기", "도구 부르기" 세 가지만 보이고, 필요할 때 찾아서 부른다. 대화 공간을 아끼려는 설계라고 스킬 파일에 적혀 있다.

## 언제 쓰나

언리얼 프로젝트에서 에디터 안의 반복 작업을 맡기고 싶을 때. 예: "PlayerStart 주변에 방 네 개짜리 회색 상자 레벨을 만들어 줘", "방에 들어가면 불이 켜지는 블루프린트를 만들어 줘".

에디터가 켜져 있고, 에디터 안의 MCP 플러그인 두 개(ModelContextProtocol, AllToolsets)가 켜져 있어야 한다.

## 왜 이렇게 판단했나

**지켜보기.** 만든 곳이 엔진 회사라 출처는 확실하지만, 바탕이 되는 에디터 기능이 실험 단계이고 써 본 글의 평가가 엇갈린다.

- **Epic 문서가 실험 기능이라고 밝힌다.** "많은 기능이 아직 개발 중이고 API와 데이터 형식이 언제든 바뀔 수 있다"고 적혀 있다.
- **직접 써 본 글이 하나 있다.** Puget Systems의 Kelly Shipman(2026년 7월)은 언리얼 5.8의 MCP로 클로드를 에디터에서 일하게 해 봤다. 클로드 코드였는지 데스크톱 앱이었는지는 글에 없다.
  - 잘 된 것: 이어진 방들로 된 회색 상자 레벨을 5분쯤에 만들었다. 방에 들어가면 불이 켜지는 블루프린트도 동작했다.
  - 안 된 것: 플레이어 조작을 걷기로 바꾸게 했더니 입력이 아예 망가졌고 되돌리지 못했다. 절차적 도시(PCG)는 겉보기만 맞고 실제로는 물체를 손으로 놓은 것이었다. 한 번 답하는 데 5분에서 15분이 걸렸고, 두어 시간 만에 사용량이 바닥났다.
  - 글쓴이의 결론: 이미 있는 것을 빨리 고치는 데는 쓰겠지만, 모르는 것을 메우는 데는 쓰지 않겠다.
- 이 저장소의 플러그인 자체(안내문과 스킬)에 대한 독립된 후기는 찾지 못했다. 위 글은 에디터의 MCP 기능에 대한 것이다.

## 조심할 점

- **에디터 안에서 임의의 파이썬을 실행하는 도구가 있다.** README가 `execute_tool_script`를 짚어 경고한다. 권한 확인 창에서 이것을 "항상 허용"으로 두지 않는다.
- **권한 확인을 끄는 옵션(`--dangerously-skip-permissions`)과 같이 쓰지 말라고 README가 적었다.** 긴 작업 전에는 커밋하라고도 한다.
- **되돌리기가 늘 되지는 않는다.** 스킬 파일이 "MCP로 한 수정은 특히 빌드를 거친 뒤에는 되돌리지 못할 때가 있다. 여러 에셋을 고치기 전과 후에 저장하라"고 적었다.
- **연결에 비밀번호가 없다.** 기본은 같은 컴퓨터에서만 받지만, Epic 문서는 "같은 컴퓨터의 다른 프로그램이나 허용된 주소의 웹 페이지는 에디터 도구를 부를 수 있다"고 적었다. 포트를 바깥에 열지 않는다.
- **사용 통계가 기본으로 켜져 있다.** Epic 문서에 `ModelContextProtocol.EnableAnalytics` 설정이 있고 기본값이 켜짐이다. 무엇을 보내는지는 문서에 없다(확인하지 못함).
- 세션 시작 스크립트는 bash가 있어야 돈다. 윈도우에서는 Git Bash나 WSL이 필요하다. 없으면 안내문만 빠지고 MCP 도구는 그대로 된다.
- 에디터가 꺼져 있으면 도구가 사라진다. 끊겨도 연결을 유지해 주는 중계 프로그램이 엔진의 실험 폴더에 들어 있다.
- 스킬 3개는 에디터 다루기(unreal-mcp), 에디터에 새 도구 묶음 만들기(create-toolset), 에디터 안 AI가 읽을 안내문 만들기(unreal-skill)다. 연결 설정 파일(`.mcp.json`)은 플러그인에 들어 있지 않고, 에디터 콘솔에서 `ModelContextProtocol.GenerateClientConfig ClaudeCode`를 치면 프로젝트 최상위에 만들어진다. 연결되면 내 컴퓨터의 에디터(127.0.0.1:8000)에 붙는다.

## 비슷한 것

- [Unity 공식 플러그인](unity-plugin.md): Unity 쪽의 같은 자리. 그쪽은 MCP 대신 명령줄 도구로 에디터를 다룬다.
- [Godot MCP](godot-mcp.md): Godot 쪽 커뮤니티 도구.
- 남이 만든 언리얼 MCP도 검색에 여럿 나온다. 엔진에 공식 기능이 생긴 뒤라 따로 살펴보지 않았다.
- [게임 화면을 클로드가 직접 보고 확인하게 하기](game-playtest-loop.md)

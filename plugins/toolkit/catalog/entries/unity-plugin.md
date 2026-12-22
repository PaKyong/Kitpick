---
id: unity-plugin
name: Unity 공식 플러그인 (unity)
kind: plugin
categories: [game]
signals: ["file:ProjectSettings/ProjectVersion.txt"]
verdict: try
evidence: official
summary: Unity를 만든 회사가 내놓은 플러그인. 2D, UI, 물리, 광고, 결제, 멀티플레이 같은 Unity 작업마다 따라 할 안내문(스킬) 30여 개를 넣고, 명령줄 도구(Unity CLI)로 열려 있는 에디터를 직접 다루게 한다
start: Unity 에디터를 열어 둔 채 그 프로젝트에서 Unity 일을 시킨다. 예: "픽셀 아트가 흐릿하게 나오는데 고쳐 줘". 에디터와 이어졌는지는 `unity status`로 본다
install: 두 길이 있고 깔리는 판이 다르다. Unity 자체 목록은 claude plugin marketplace add Unity-Technologies/unity-agent-plugin 다음에 claude plugin install unity@unity-agent-plugin --scope local 이고, 저장소의 최신판(지금 0.1.10-beta)이 온다. 공식 플러그인 목록은 claude plugin install unity@claude-plugins-official --scope local 이고, 목록이 정해 둔 커밋 81b6079(0.1.9-beta)가 온다
grants: Unity 자체 목록으로 깔면 세션을 시작하거나 대화를 비우거나 줄일 때마다 "Unity 프로젝트나 새 게임이면 스킬부터 읽어라"는 안내문이 저절로 들어간다(컴퓨터 전체에 깔면 다른 폴더에서도). 공식 목록으로 깔면 안내문 없이 스킬 33개의 이름과 설명이 늘 실린다. 스킬을 따라가면 클로드가 열린 에디터에서 C# 코드를 실행하고, 장면, 에셋, 스크립트를 고치고, 프로젝트에 연결용 꾸러미를 넣는다. 명령줄 도구(Unity CLI)도 인터넷에서 받은 스크립트로 깔거나 새 판으로 올린다. 이 도구는 실행할 때마다 익명 사용 기록을 기본으로 Unity에 보내고, 오류가 나면 오류 보고도 보낸다(환경 변수 DO_NOT_TRACK=1, UNITY_NO_CRASH_REPORT=1 로 끈다). MCP 서버는 없다
scope: project
sources:
  - https://github.com/Unity-Technologies/unity-agent-plugin
  - https://raw.githubusercontent.com/Unity-Technologies/unity-agent-plugin/main/hooks/hooks.json
  - https://raw.githubusercontent.com/Unity-Technologies/unity-agent-plugin/main/skills/using-unity/SKILL.md
  - https://raw.githubusercontent.com/Unity-Technologies/unity-agent-plugin/main/skills/using-unity/references/unity-cli/unity-cli.md
  - https://docs.unity.com/en-us/ai/unity-plugin/claude-code
  - https://unity.com/blog/unity-plugin-for-claude-code
  - https://discussions.unity.com/t/tips-and-tricks-for-using-claude-code-codex-with-the-unity-cli/1740182
  - https://github.com/anthropics/claude-plugins-official/blob/main/.claude-plugin/marketplace.json
  - https://raw.githubusercontent.com/Unity-Technologies/unity-agent-plugin/81b6079e465246dbca42987469e80b71c2cca9d2/.claude-plugin/plugin.json
  - https://raw.githubusercontent.com/Unity-Technologies/unity-agent-plugin/81b6079e465246dbca42987469e80b71c2cca9d2/skills/unity-cli/SKILL.md
  - https://raw.githubusercontent.com/Unity-Technologies/unity-agent-plugin/81b6079e465246dbca42987469e80b71c2cca9d2/skills/unity-cli/references/diagnostics-maintenance.md
  - https://data.jsdelivr.com/v1/packages/gh/Unity-Technologies/unity-agent-plugin@81b6079e465246dbca42987469e80b71c2cca9d2
checked: 2026-12-07
---

## 무엇인가

게임 엔진 Unity를 만든 Unity Technologies가 직접 내놓은 클로드 코드 플러그인이다. Anthropic 공식 플러그인 목록에도 올라 있다. 아직 시험판이다.

**어디서 까느냐에 따라 받는 판이 다르다.** 공식 플러그인 목록은 커밋 `81b6079`(판 `0.1.9-beta`)에 고정돼 있고, Unity 자체 목록으로 깔면 저장소의 최신판(`0.1.10-beta`)이 온다. 두 판은 이렇게 다르다.

| | 공식 목록 (0.1.9-beta) | Unity 자체 목록 (0.1.10-beta) |
|---|---|---|
| 세션 시작 안내문(훅) | 없음 | 있음 |
| 스킬이 목록에 실리는 모양 | 33개가 하나씩 따로 | 목차 `using-unity` 하나 (안에 35개) |

아래 설명은 주로 저장소 최신판 기준이고, 다른 곳은 따로 적었다.

들어 있는 것은 두 가지다.

1. **작업별 안내문(스킬) 30여 개.** 새 프로젝트 시작, 메뉴와 화면(UI) 만들기, 2D 물리, 픽셀 아트가 흐릿하게 보일 때 고치기, 타일 팔레트, 3D 충돌 고치기, 길 찾기, 광고 넣기, 앱 안 결제, 온라인 멀티플레이, 음성 채팅, 번역, 웹 빌드 줄이기 같은 것이 있다. 최신판에서는 목록에 `using-unity` 하나만 보이는데, 이것이 "목차"다. 클로드가 목차를 읽고 일에 맞는 스킬 파일을 골라 읽는 방식이다. 공식 목록의 판에는 목차가 없고, 스킬마다 이름과 설명이 목록에 따로 실린다.
2. **에디터를 직접 다루는 법.** `unity-cli` 스킬이 Unity의 명령줄 도구(Unity CLI) 쓰는 법을 가르친다. 이 도구로 열려 있는 Unity 에디터에 붙어서 물체를 만들고, 장면을 고치고, 플레이 모드에 들어가고, 화면을 찍고, 테스트와 빌드를 돌린다. 임의의 C# 코드를 에디터 안에서 바로 실행할 수도 있다.

"게임다운 마무리" 스킬(`craft-game-floors`)도 있다. 기능만 되는 게임에 화풍, 조명, 소리, 메뉴, 저장 같은 최소한의 완성도를 채우는 절차다. 시작 전에 되돌아갈 커밋부터 확인하라고 적혀 있다.

## 언제 쓰나

Unity 6 이상으로 게임을 만들 때. 예: "2D 플랫포머에 보상형 광고를 넣어 줘", "픽셀 아트가 흐릿하게 나오는데 고쳐 줘".

Unity 공식 문서가 꼽는 조건은 Unity CLI 설치, 프로젝트에 연결용 꾸러미 설치(`unity pipeline install`), 에디터가 열려 있을 것이다. `unity status`로 연결을 확인한다.

## 왜 이렇게 판단했나

**써 볼 만함.** Unity를 쓴다면 가장 먼저 볼 도구다. 만든 곳이 확실하고, 저장소에서 보면 깔았을 때 늘 도는 것은 안내문 한 줄뿐이라 가볍다. 다만 시험판이고 써 본 글이 없어서 추천으로 올리기에는 이르다.

- **시험판이다.** 판 번호에 `beta`가 붙어 있다.
- **써 본 사람의 글을 찾지 못했다.** 찾은 글은 모두 Unity의 것이다(공식 블로그, 공식 문서, Unity 직원이 쓴 포럼 글). 포럼 글에도 다른 사람의 사용 후기 댓글은 없었다.
- **만든 곳도 효과를 작게 말한다.** 공식 문서의 "한계" 칸에 "간단한 uGUI 작업은 플러그인이 있으나 없으나 별 차이 없다", "Sonnet 5는 플러그인 없이도 대부분의 Unity 기능을 만들지만 옛 방식을 쓴다. 플러그인은 주로 정확성을 더한다"고 적혀 있다. 블로그는 오류와 사용량이 준다고 하지만 잰 숫자는 없다.
- 출처끼리 엇갈리는 숫자가 있다. 2026년 9월 블로그는 스킬 29개라고 했고, 공식 목록이 고정한 판에는 33개, 저장소 최신판의 목차에는 35개가 있다. 판마다 늘어난 것으로 보고 저장소의 두 판을 직접 센 숫자를 적었다.

## 조심할 점

- **두 설치 길이 깔아 주는 것이 다르다.** 공식 목록으로 깔면 0.1.9-beta, Unity 자체 목록으로 깔면 최신판이 온다. 세션 시작 안내문과 목차 스킬은 최신판에만 있다. 남의 글이나 Unity 문서를 따라 할 때 어느 판 이야기인지 확인한다.
- **Unity 프로젝트가 아닌 폴더에서도 안내문이 들어간다(최신판).** 컴퓨터 전체 범위로 깔면 모든 세션에 "Unity 스킬부터 읽어라"는 한 줄이 붙는다. README도 이 점을 밝힌다. 그래서 Unity 프로젝트에만 까는 것(`--scope local`이나 `--scope project`)을 권한다.
- **클로드가 장면, 에셋, 스크립트를 직접 고치고 에디터에서 C#을 실행한다.** README가 스스로 "버전 관리를 쓰고, 큰 변경 전에 커밋하라"고 권한다.
- **스킬이 프로그램 설치를 시킨다.** `unity-cli` 스킬은 "늘 최신 Unity CLI를 쓰라"며 새 판 확인을 시키고, 없으면 클로드가 깔 수 있다고 README에 적혀 있다. 까는 방식은 `curl -fsSL https://unity.com/install.sh | bash`(윈도우는 `irm … | iex`)로, 인터넷에서 받은 스크립트를 내용을 보지 않고 바로 실행한다. 클로드가 이 명령을 내밀면 바로 허락하지 말고, 직접 깔지 클로드에게 맡길지 정한다. 추가 기능(카탈로그 플러그인)은 깔기 전에 사용자에게 물으라고 적혀 있다. 권한 확인 창에서 무엇을 까는지 보고 허락한다.
- **Unity CLI는 사용 기록을 기본으로 보낸다.** CLI 설명서(`diagnostics-maintenance.md`)에 따르면 동의 창에 답하지 않았거나 클로드 같은 프로그램이 돌려도 실행할 때마다 익명 사용 기록 한 건(어느 Unity 도구가 보냈는지, CLI 판, 자동화 환경인지)이 간다. 사용자 번호나 기기 번호는 없다고 적혀 있다. 이것과 별도로 오류가 나면 익명 오류 보고도 기본으로 간다. 끄려면 환경 변수를 둔다.
  ```bash
  export UNITY_NO_CLI_INVOKED_TELEMETRY=1   # 또는 DO_NOT_TRACK=1
  export UNITY_NO_CRASH_REPORT=1            # 오류 보고까지 끄기
  ```
  `unity analytics opt-out`으로 사용 통계를 끄는 것으로도 멈춘다고 적혀 있다. 더 자세한 사용 통계(어떤 명령을 썼는지)는 사용자가 동의해야 보낸다.
- 에디터 명령마다 `--caller plugin --skill <이름>` 표시를 붙이라고 한다. 스킬은 "명령 자체에는 영향이 없고 표시만 한다"고 적었다. 이 표시가 위 사용 기록에 실리는지는 확인하지 못함.
- 라이선스가 MIT 같은 공개 라이선스가 아니라 Unity Companion License다.
- 같은 스킬을 `npx skills add`로 따로 깔 수도 있는데, 둘 다 깔면 같은 스킬이 두 번 잡힌다고 README가 경고한다.
- 최신판은 쓰지 않는 Unity 기능 스킬이 많아도 목록에 목차 하나만 실리므로 대화 공간을 많이 먹지는 않는다. 다만 목차 파일 자체는 길다. 공식 목록의 판은 스킬 33개의 이름과 설명이 모두 늘 실린다.

## 비슷한 것

- Unity MCP 서버: Unity가 따로 내놓은 것으로, `unity mcp configure`로 설정한다. 공식 문서는 이 플러그인에는 MCP가 없다고 하고, `unity-cli` 스킬은 "명령줄을 쓸 수 있으면 MCP 서버 말고 CLI를 쓰라. MCP는 명령줄이 없는 프로그램용"이라고 한다. 클로드 코드에서는 이 플러그인 쪽이 맞다.
- 커뮤니티 Unity MCP(CoplayDev/unity-mcp 등): 에디터를 MCP로 다루는 남이 만든 도구들이다. 독립된 후기를 찾지 못해 따로 올리지 않았다.
- [게임 화면을 클로드가 직접 보고 확인하게 하기](game-playtest-loop.md): 이 플러그인의 플레이 모드 확인 절차도 여기서 다룬다.
- [역할별 서브에이전트](role-subagents.md), [CLAUDE.md 쓰기](claude-md-writing.md): Unity 포럼 글이 권하는 기본 습관(게임 기획 문서를 따로 두고 CLAUDE.md에서 가리키기 등)과 겹친다.

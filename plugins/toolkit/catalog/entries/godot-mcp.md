---
id: godot-mcp
name: Godot MCP (클로드가 Godot 게임 엔진을 다루게 하는 도구)
kind: mcp
categories: [game]
signals: ["file:project.godot"]
verdict: watch
evidence: single
summary: 무료 게임 엔진 Godot을 클로드가 다루게 해 주는 커뮤니티 MCP 도구. 에디터 열기, 게임 실행하고 오류 기록 읽기, 장면 만들고 노드 붙이기를 클로드가 직접 한다
install: claude mcp add godot -- npx @coding-solo/godot-mcp (Godot과 Node.js 18 이상이 깔려 있어야 한다)
grants: MCP 서버(클로드에 도구를 더해 주는 프로그램)를 띄울 때 npm에서 그때의 최신판을 받아 돌린다. 2026년 12월에 본 npm 판에는 아무 Godot 코드(GDScript)나 실행될 수 있는 구멍이 그대로 있다. 고친 판을 쓰려면 저장소를 받아 직접 빌드해야 한다. 클로드가 내 컴퓨터의 Godot으로 에디터를 열고, 게임을 실행하고(그 프로젝트의 코드가 돈다), 실행 기록을 읽고, 장면을 만들고 고쳐 프로젝트 파일을 바꾼다. 원본 코드에서 바깥 서버로 보내는 부분은 찾지 못했다. 자동 실행 규칙(훅)이나 끼워 넣는 안내문은 없다
scope: project
sources:
  - https://github.com/Coding-Solo/godot-mcp
  - https://raw.githubusercontent.com/Coding-Solo/godot-mcp/main/src/index.ts
  - https://raw.githubusercontent.com/Coding-Solo/godot-mcp/main/package.json
  - https://github.com/Coding-Solo/godot-mcp/commits/main
  - https://vivecuervo7.github.io/dev-blog/p/claude-code-godot
  - https://registry.npmjs.org/@coding-solo%2fgodot-mcp
  - https://github.com/Coding-Solo/godot-mcp/commit/d4cc0f9
checked: 2026-12-07
---

## 무엇인가

Godot은 무료로 쓰는 공개 게임 엔진이다. Godot MCP는 클로드가 Godot을 도구로 쓰게 해 주는 MCP 도구(클로드에게 프로그램 기능을 붙여 주는 연결 방식)다. 개인 개발자(Coding-Solo)가 만들었고, Godot 재단이나 Anthropic이 만든 것이 아니다.

깔면 클로드가 이런 일을 한다.

- Godot 에디터를 열고, 게임을 디버그 모드로 실행하고, 멈춘다.
- 실행 중에 나온 출력과 오류 기록을 읽는다.
- 새 장면을 만들고, 노드(Godot에서 장면을 이루는 부품)를 붙이고, 그림을 붙이고, 저장한다.
- 프로젝트 구조 보기, 3D 장면을 타일맵용 묶음으로 내보내기, 리소스 번호(UID) 정리.

간단한 일은 Godot 명령줄로 하고, 복잡한 일은 함께 들어 있는 GDScript 파일 하나에 일의 종류와 값을 넘겨서 한다.

## 언제 쓰나

Godot 4 프로젝트에서 클로드에게 "게임을 돌려 보고 오류가 나면 고쳐"를 시키고 싶을 때. 예: "메인 장면을 실행해서 오류 기록을 보고, 나온 오류를 고쳐 줘."

## 왜 이렇게 판단했나

**지켜보기.** Godot용으로 가장 많이 알려진 도구지만, 8개월째 고쳐지지 않고 있고 마지막 보안 수정이 npm 판에 들어 있지 않다. MCP 없이 클로드 코드만으로 Godot 게임을 만든 사용기도 있다.

- GitHub 별이 약 6,900개이고 라이선스는 MIT다.
- **최근에 고쳐지지 않는다.** 마지막 커밋이 2026년 4월 16일이다(확인한 날 기준 약 8개월 전). 열린 문제 제기가 39개, 열린 변경 요청이 37개다.
- 마지막 커밋은 보안 수정이다. "노드 붙이기와 장면 만들기로 임의의 GDScript를 실행할 수 있던 문제를 막는다"는 내용이다. 그런데 이 수정은 npm에 올라간 판에 들어 있지 않다(아래 조심할 점).
- **써 본 사람의 글을 찾지 못했다.** 검색에는 MCP 목록 사이트와 비슷한 도구(다른 사람이 만든 Godot MCP 여럿)의 소개만 나왔다.
- **MCP 없이도 된다는 사용기가 있다.** Isaac Dedini(2026년 3월)는 Godot 카드 게임의 화면을 거의 클로드 코드만으로 만들었는데, MCP를 쓰지 않았다. Godot의 장면 파일(`.tscn`)이 글로 된 파일이라 클로드가 바로 고칠 수 있고, 명령줄로 게임을 띄울 수 있어서다. 그는 자기 게임에 스크린샷과 기록을 남기는 시험 장치를 만들어 클로드가 읽게 했다. 자세한 것은 [게임 화면을 클로드가 직접 보고 확인하게 하기](game-playtest-loop.md)에 있다.
- 이 도구에는 게임 화면을 찍는 도구가 없다(원본 코드의 도구 목록에서 확인). 화면이 어긋났는지는 볼 수 없고, 글로 된 실행 기록만 읽는다.

## 조심할 점

- **npm으로 깔면 보안 수정이 빠진 판을 받는다.** npm의 최신판은 0.1.1(2026년 2월 3일)이고, 임의의 GDScript 실행을 막는 수정(커밋 `d4cc0f9`)은 2026년 4월 16일에 들어갔다. 그 뒤로 npm에 새 판이 나오지 않았다. 그래서 설치 명령의 `npx @coding-solo/godot-mcp`는 이 구멍이 그대로 있는 판을 돌린다. 수정된 판을 쓰려면 저장소를 받아 직접 빌드해야 한다.
- **판이 고정돼 있지 않다.** `npx @coding-solo/godot-mcp`는 그때그때 npm에 올라 있는 판을 받아 돌린다. 나중에 새 판이 올라오면 말없이 바뀐다.
- **게임을 실행하면 그 프로젝트의 코드가 돈다.** 믿을 수 있는 프로젝트에만 쓴다.
- README의 예시 설정 중에 다른 도구(Cline)에서 파일을 고치는 도구까지 자동 허락하는 것이 있다. 클로드 코드에서는 권한 확인 창에서 하나씩 보고 허락한다.
- 리소스 번호 기능은 Godot 4.4 이상에서 된다.
- 비슷한 이름의 Godot MCP가 아주 많다. 깔 때 저장소 이름(Coding-Solo/godot-mcp)과 npm 꾸러미 이름(`@coding-solo/godot-mcp`)을 확인한다.

## 비슷한 것

- [게임 화면을 클로드가 직접 보고 확인하게 하기](game-playtest-loop.md): Godot은 장면이 글 파일이라, 이 도구 없이 명령줄과 스크린샷만으로도 클로드가 고치고 확인할 수 있다.
- [Unity 공식 플러그인](unity-plugin.md), [언리얼 에디터 연결](unreal-mcp-plugin.md): 다른 엔진의 같은 자리. 둘 다 엔진 회사가 직접 만들었다.

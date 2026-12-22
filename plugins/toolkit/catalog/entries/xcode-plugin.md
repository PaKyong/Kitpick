---
id: xcode-plugin
name: xcode (애플이 만든 Xcode 플러그인)
kind: plugin
categories: [app]
signals: ["file:*.xcodeproj", "file:*.xcworkspace"]
verdict: watch
evidence: single
summary: 맥에 깔린 Xcode(애플의 앱 개발 프로그램)가 직접 만들어 내놓는 플러그인. 클로드가 Xcode를 통해 앱을 빌드·테스트하고, 화면 미리보기를 그리고, 애플 개발 문서를 찾게 해 준다
install: 사람이 자기 터미널에서 claude plugin install xcode@claude-plugins-official (클로드가 대신 깔 수 없다)
grants: 깔 때와 그 뒤 세션마다 한 번, 내 맥의 Xcode가 플러그인 폴더를 만드는 명령이 돈다. 그래서 내용물이 Xcode 판에 따라 달라진다. 폴더를 열어 본 한 사람의 글로는 스킬 16개와 MCP 서버(클로드에 도구를 더해 주는 프로그램) 하나가 생기고 자동 실행 규칙(훅)은 없다. 파일을 휴지통으로 옮기는 도구, 돌고 있는 디버거에 명령을 보내는 도구, 애플 서비스에서 내 앱의 충돌 기록을 가져오는 도구(바깥 연결)가 있다. 세션마다 클로드가 읽는 글이 약 4,463토큰 늘어난다고 한다. 클로드가 Xcode 도구를 쓰는 것은 Xcode 설정의 Intelligence에서 막을 수 있다. 프로젝트 범위로 깔면 저장소 설정 파일에 적혀 팀 모두에게 켜진다(나만 쓰려면 --scope local)
scope: project
sources:
  - https://github.com/anthropics/claude-plugins-official/blob/main/.claude-plugin/marketplace.json
  - https://developer.apple.com/documentation/xcode/giving-external-agents-access-to-xcode
  - https://blakecrosley.com/blog/xcode-plugin-claude-code
  - https://blakecrosley.com/blog/xcode-mcp-claude-code
  - https://raw.githubusercontent.com/getsentry/xcodebuildmcp.com/main/app/docs/_content/clients.mdx
checked: 2026-12-07
---

## 무엇인가

Anthropic의 공식 플러그인 목록에 `xcode`라는 이름으로 올라 있고, 만든 곳이 Apple Inc.로 적혀 있다. 목록의 설명은 이렇다: 빌드하고 띄우고 테스트하기, SwiftUI 화면 미리보기 그리기, 시뮬레이터와 기기 다루기, 빌드 기록 읽기, 애플 개발 문서 찾기.

다른 플러그인과 다른 점이 하나 있다. **목록에 파일이 들어 있지 않다.** 목록에는 "이 명령을 돌려서 나온 폴더를 플러그인으로 써라"만 적혀 있다(이 컴퓨터에 받아 둔 공식 목록 파일에서 확인했다).

```
xcrun agent plugin path --plugin-format claude
```

이 명령을 받으면 내 맥에 깔린 Xcode가 플러그인 폴더를 만들어 그 위치를 알려 준다. 그래서 플러그인의 내용물은 Anthropic도 저장소도 아닌 **내 Xcode 판**이 정한다.

안에 든 것은 한 사람(Blake Crosley, 2026-11-11)이 Xcode 27.2에서 폴더를 열어 보고 적은 글로만 확인했다.

- 스킬 16개. 이름으로는 SwiftUI 전문가, 보안 설정 점검, 번역, 기기 다루기 같은 것들이다.
- MCP 서버 하나. `xcrun mcpbridge`라는 애플의 연결 프로그램을 띄우고, 그 글에서는 도구가 54개 보였다.
- 훅, 에이전트는 없다.

이 MCP 연결 자체는 애플 문서에 따로 설명돼 있다. Xcode 설정의 Intelligence 항목에서 "바깥 에이전트가 Xcode 도구를 쓰게 허락"을 "항상", "Xcode가 열려 있는 동안", "안 함" 중에 고른다. 플러그인 없이 이 연결만 다는 명령(`claude mcp add --transport stdio xcode -- xcrun mcpbridge`)도 애플 문서에 있다.

## 언제 쓰나

맥에서 Xcode로 앱을 만들고, 클로드가 애플 문서를 찾거나 SwiftUI 미리보기를 그려서 보게 하고 싶을 때. Crosley의 다른 글은 이 연결을 "열려 있는 Xcode만 줄 수 있는 것(문서 찾기, 미리보기)"에 쓰고, 빌드와 테스트는 [MobileBuildMCP](mobilebuildmcp.md)에 맡긴다고 한다.

## 왜 이렇게 판단했나

**지켜보기.** 애플이 만들었고 공식 목록에도 있지만, 무엇이 깔리는지조차 한 사람의 글로만 알 수 있고 내용물이 고정돼 있지 않다. 파일을 휴지통으로 옮기거나 디버거에 명령을 보내는 힘센 도구도 섞여 있다.

- **두 회사 어느 쪽도 발표하지 않았다.** Crosley의 글에 따르면 목록에 올라간 것이 2026년 11월 6일이고, 애플도 Anthropic도 따로 알리지 않았다. 애플 문서에는 MCP 연결 설명만 있고 이 플러그인 이야기는 없다(내가 연 문서 페이지에서도 없었다).
- **깔아서 써 본 글이 없다.** 내용물을 적은 글은 Crosley 한 곳뿐이고, 본인도 폴더를 읽고 시험 세션에 실어 봤을 뿐 설치를 끝까지 하지는 않았다고 적었다. 그래서 근거를 "한 곳"으로 적었다.
- **어느 Xcode부터 되는지 모른다.** 그 글은 27.2와 27.1 출시 후보판에서 명령이 돌았다고만 한다. 그보다 옛 판은 확인하지 못함.
- **내용물이 고정돼 있지 않다.** 공식 목록에서 바깥 저장소를 가리키는 플러그인(예: expo)은 "저장소의 이 판"으로 못 박혀 있는데, 이것은 명령이라 그런 고정이 없다. Xcode를 올리면 플러그인도 바뀐다. 그 글은 27.2 시험판에서 스킬 이름 하나가 바뀐 것을 봤다.

Xcode를 쓰는 사람에게 쓸모는 분명해 보인다. 써 본 글이 나오면 다시 본다.

## 조심할 점

- **클로드에게 깔아 달라고 해도 안 된다.** 깔 때 "이 명령을 지금 돌릴까요?"를 묻는데, 사람이 터미널에서 직접 답해야 한다. 회사는 관리 설정(`disableCommandPluginSources`)으로 이런 종류의 플러그인을 막을 수 있다. 여기까지는 Crosley의 글 내용이고 직접 확인하지는 못함.
- **힘이 센 도구가 섞여 있다.** 그 글에 따르면 파일을 휴지통으로 옮기는 도구와, Xcode에서 돌고 있는 디버거에 명령을 보내는 도구가 있다.
- **바깥 서비스에 연결하는 도구가 있다.** 그 글의 도구 표에 "충돌과 현장 성능 보고" 묶음(도구 4개)이 있고, 그중 `GetTopCrashIssues`는 애플의 앱 충돌 보고 서비스에서 내 앱의 충돌 기록(충돌 유형)을 가져온다고 스스로 설명한다. 내 맥 안에서만 도는 도구가 아니다.
- **매 세션에 실리는 글이 늘어난다.** 약 4,463토큰이라고 한다. 그래서 컴퓨터 전체가 아니라 iOS 프로젝트에만 까는 편이 낫다.
- **프로젝트 범위로 깔면 팀 전체에 켜진다.** Crosley의 글에 따르면 `--scope project`는 저장소에 함께 올리는(커밋하는) 설정 파일 `.claude/settings.json`에 적힌다. 그러면 그 저장소에서 일하는 모든 사람에게 플러그인이 켜진다. 내려받는 것은 없어서 사람마다 자기 컴퓨터에서 한 번씩 깔아야 하고, "이 명령을 돌릴까요"도 사람마다 따로 답한다. 나 혼자만 쓰려면 `--scope local`(이 저장소에서 나에게만)을 쓴다. Crosley 본인도 `--scope local`로 시도했다.
- 애플 문서는 클로드에게 일을 시키기 전에 Xcode에서 프로젝트를 열어 두라고 한다. 바깥 에이전트가 붙으면 Xcode가 알림을 띄운다.
- 이미 손으로 `xcode`라는 MCP 연결을 달아 뒀다면 플러그인 쪽 연결은 겹쳐서 뜨지 않는다고 한다.

## 비슷한 것

- [MobileBuildMCP](mobilebuildmcp.md): Xcode를 열지 않고 빌드, 테스트, 시뮬레이터 누르기를 한다. 써 본 글이 있다.
- [iOS 시뮬레이터 창](ios-simulator-pane.md): 데스크톱 앱 기본 기능. 시뮬레이터에서 눌러 보는 일은 이것으로 된다.
- [언어 서버 플러그인](lsp-plugins.md): Swift용(`swift-lsp`)이 공식 목록에 있다. 고친 직후 타입 오류를 알려 주는 일은 그쪽이 한다.
- Xcode 안에서 클로드를 쓰는 길도 있다(MobileBuildMCP 문서에 따르면 Xcode 26.3부터). 이 목록은 Claude Code 쪽만 다룬다.

---
id: mobilebuildmcp
name: MobileBuildMCP (옛 이름 XcodeBuildMCP)
kind: mcp
categories: [app]
signals: ["file:*.xcodeproj", "file:*.xcworkspace"]
verdict: recommended
evidence: multiple
summary: 클로드가 Xcode 창을 열지 않고도 아이폰·맥 앱을 빌드하고, 테스트를 돌리고, 시뮬레이터에 띄워 눌러 볼 수 있게 해 주는 MCP 도구. Sentry라는 회사가 관리한다
start: 클로드에게 "빌드하고 테스트를 돌린 다음, 시뮬레이터에 띄워서 새로 만든 화면까지 눌러 가서 캡처해 줘"처럼 부탁한다
install: claude mcp add MobileBuildMCP -- npx -y mobilebuildmcp@latest mcp
grants: 빌드, 테스트, 시뮬레이터와 실제 기기 다루기, 화면 누르기와 캡처, 디버거 붙이기 도구가 생긴다. 띄울 때마다 npm에서 가장 새 판을 받아 내 맥에서 돌린다. 도구 자체가 고장 나면 오류 보고가 Sentry(이 도구를 관리하는 회사)로 간다. 기본으로 켜져 있고, 끄려면 등록 명령의 -- 앞에 -e MOBILEBUILDMCP_SENTRY_DISABLED=true 를 넣는다. 서버가 붙을 때마다 도구 쓰는 법을 적은 안내문을 클로드에게 넣어 준다. 훅은 없다. mobilebuildmcp init 을 따로 돌리면 찾아낸 AI 도구들의 스킬 폴더에 사용 안내 스킬을 넣는다
scope: project
sources:
  - https://github.com/getsentry/MobileBuildMCP
  - https://github.com/getsentry/MobileBuildMCP/releases
  - https://raw.githubusercontent.com/getsentry/MobileBuildMCP/main/CHANGELOG.md
  - https://raw.githubusercontent.com/getsentry/xcodebuildmcp.com/main/app/docs/_content/clients.mdx
  - https://raw.githubusercontent.com/getsentry/xcodebuildmcp.com/main/app/docs/_content/privacy.mdx
  - https://raw.githubusercontent.com/getsentry/xcodebuildmcp.com/main/app/docs/_content/skills.mdx
  - https://blog.sentry.io/sentry-acquires-xcodebuildmcp
  - https://dev.to/shimo4228/i-gave-claude-code-a-simulator-and-it-started-tapping-and-taking-screenshots-on-its-own-57bj
  - https://blakecrosley.com/blog/xcode-mcp-claude-code
checked: 2026-12-07
---

## 무엇인가

아이폰·맥 앱은 애플의 빌드 명령(`xcodebuild`)으로 만든다. 클로드가 이 명령을 그냥 돌릴 수도 있지만, 결과가 수천 줄짜리 글로 쏟아져서 오류 한 줄을 찾기 어렵다. MobileBuildMCP는 그 명령을 감싸서 "빌드 성공, 경고 3개, 실패한 테스트 5개"처럼 정리된 결과를 클로드에게 돌려주는 MCP 도구다. Xcode 창을 열어 두지 않아도 돈다.

하는 일:

- 앱 빌드와 테스트 돌리기
- 시뮬레이터(화면 속 가짜 아이폰) 켜기, 앱 깔고 띄우기
- 화면에 어떤 버튼이 있는지 읽기, 누르기, 화면 캡처
- 실제 기기에 올리기(Xcode에서 코드 서명이 설정돼 있어야 한다)
- 디버거 붙이기, 로그 모으기

**이름이 바뀌었다.** 원래 Cameron Cooke라는 개발자가 만든 XcodeBuildMCP였다. 2026년 2월에 Sentry가 인수했고 만든 사람도 Sentry에 들어갔다. 9월 23일에 나온 2.7.1판에서 이름이 MobileBuildMCP로 바뀌면서 npm 꾸러미 이름, 명령 이름, 환경 변수 이름, 설정 폴더 이름이 모두 바뀌었다. 웹에 있는 글은 거의 다 옛 이름과 옛 명령(`xcodebuildmcp`)으로 적혀 있다.

필요한 것: macOS 14.5 이상, Xcode 16 이상, Node.js 18 이상.

## 언제 쓰나

맥에서, 터미널의 클로드로 iOS·맥 앱을 만들 때. 예: "빌드하고 테스트를 돌린 다음, 시뮬레이터에 띄워서 새로 만든 화면까지 눌러 가서 캡처해 줘."

데스크톱 앱을 쓴다면 기본 기능인 [iOS 시뮬레이터 창](ios-simulator-pane.md)을 먼저 써 본다. 테스트 결과를 정리해서 받거나, 디버거를 붙이거나, 실제 기기까지 다루려면 이쪽이 필요하다.

## 왜 이렇게 판단했나

**추천.** 직접 써 본 글이 서로 다른 두 곳에 있고, 회사가 맡아서 지금도 고치고 있다. 터미널의 클로드가 시뮬레이터 화면을 다루는 기본 수단은 화면을 통째로 넘겨받는 [컴퓨터 사용](computer-use.md)뿐이라 이 도구가 메우는 자리가 분명하다.

써 본 글 두 곳(둘 다 옛 이름일 때 쓴 글이다):

- **Tatsuya Shimomoto**: 자기 퀴즈 앱에 기능 하나를 통째로 맡겼다. 클로드가 빌드, 테스트, 앱 띄우기, 화면 누르기, 캡처 확인까지 했고, 테스트 608개 중 605개 통과에 3개 건너뜀, 실제 기기에서 고칠 것이 없었다고 적었다. 프로젝트 하나에서 본인이 잰 숫자다. 문제도 적었다. 버튼을 글자로 찾으면 언어를 바꿨을 때 흔들려서 버튼마다 이름표(접근성 ID)를 미리 달아야 했고, 화면 누르기는 애플의 화면 테스트(XCUITest)보다 느리다.
- **Blake Crosley**: 자기 앱의 상태 점검(다섯 단계)을 한 번에 시켰더니 90초쯤 걸렸고, 손으로 하면 8분에서 10분쯤 걸리던 일이라고 했다(본인 어림). 이 도구는 빌드·테스트·디버그에, 애플의 Xcode 연결은 문서 찾기와 화면 미리보기에 쓴다고 한다.

저장소에서 본 것:

- GitHub 별 6,600개쯤, 라이선스는 MIT. 마지막 커밋은 2026년 10월 22일이었다.
- 2.7.0판에서 Xcode 27 시뮬레이터 지원을 넣었고, 보안을 손본 내용(환경 변수 값이 명령으로 실행되지 않게 함, 내려받는 도구 검증)이 변경 기록에 있다.

도구가 지금 몇 개인지는 확인하지 못함(문서의 도구 표가 글로 읽히지 않았다). 옛 글에는 59개, 82개라는 숫자가 있다.

## 조심할 점

- **오류 보고가 기본으로 켜져 있다.** 문서에 따르면 보내는 것은 도구 자체의 고장뿐이고, 내 빌드 오류, 도구에 넘긴 값, 소스 코드, 환경 변수는 보내지 않는다. 끄려면 등록 명령의 `--` 앞에 `-e MOBILEBUILDMCP_SENTRY_DISABLED=true`를 넣는다(`--` 뒤에 넣으면 듣지 않는다). 옛 글에 나오는 `XCODEBUILDMCP_SENTRY_DISABLED`는 옛 이름이다.
- **판이 고정돼 있지 않다.** 설치 명령의 `@latest`는 띄울 때마다 가장 새 판을 받는다는 뜻이다. 2.7.0판처럼 결과 형식이나 기본값이 바뀌는 판이 나올 수 있다.
- **옛 이름으로 깔지 않게 조심한다.** 옛 꾸러미(`xcodebuildmcp`)가 지금도 새 판을 받는지는 확인하지 못함. 변경 기록에도 적혀 있지 않다.
- Swift 매크로 검증을 건너뛰도록 빌드 명령에 옵션을 준다. 매크로를 쓰는 프로젝트가 오류 없이 빌드되게 하려는 것이라고 저장소에 적혀 있다.
- Crosley가 적은 한계: 화면이 "보기에 괜찮은지"는 따로 봐야 하고, 빌드를 매번 처음부터 다시 하고, 코드 서명 오류는 정리되지 않은 글 그대로 돌아온다. 2026년 5월에 고친 글의 내용이라 지금은 달라졌을 수 있다.
- 클로드가 화면을 잘 누르게 하려면 버튼에 이름표(접근성 ID)를 달아 둔다. Shimomoto가 겪은 문제다.

## 비슷한 것

- [iOS 시뮬레이터 창](ios-simulator-pane.md): 데스크톱 앱 기본 기능. 깔 것이 없다. 터미널에서는 못 쓴다.
- [xcode 플러그인](xcode-plugin.md): 애플이 만든 것. 열려 있는 Xcode를 통해 일한다. Crosley는 둘을 같이 쓴다.
- [agent-device](agent-device.md): 안드로이드까지 같은 방식으로 눌러 보려면.
- [검사 수단 주기](check-loop.md): 클로드에게 스스로 확인할 수단을 주라는 방법. 이 도구가 iOS 쪽의 그 수단이다.

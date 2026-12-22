---
id: agent-device
name: agent-device (폰 앱을 눌러 보는 명령줄 도구)
kind: tool
categories: [app]
verdict: try
evidence: single
summary: 클로드가 아이폰 시뮬레이터, 안드로이드 에뮬레이터, 실제 폰에서 앱을 열고 화면에 무엇이 있는지 읽고 누르며 확인하게 해 주는 명령줄 도구. iOS와 안드로이드를 같은 명령으로 다룬다
start: 클로드에게 "iOS와 안드로이드에서 로그인 흐름을 눌러 보고 단계마다 화면을 남겨 줘"처럼 부탁한다. 손으로 해 보려면 `agent-device open 앱이름 --platform ios`로 앱을 연다
install: npm install -g agent-device@latest 다음에 agent-device doctor. 사용 안내 스킬은 npx skills add callstack/agent-device
grants: 클로드가 터미널 명령으로 시뮬레이터나 실제 폰의 앱을 열고, 화면을 읽고, 누를 수 있게 된다. 명령은 뒤에서 도는 프로그램을 거친다(내 컴퓨터 안에서 온 연결만 받는다). 화면 캡처, 영상, 로그, 통신 기록을 남길 수 있고, 거기에 로그인 정보나 고객 정보가 섞일 수 있다. 사용 기록을 바깥으로 보내는지는 만든 곳의 보안 문서에 언급이 없다. 사람이 직접 명령을 치면 npm에 새 판이 있는지 확인한다(환경 변수 AGENT_DEVICE_NO_UPDATE_NOTIFIER=1 로 알림을 끈다). 맥 앱을 다루려면 손쉬운 사용 권한이 필요하고, 화면을 찍으려면 화면 기록 권한도 필요할 수 있다. 사용 안내 스킬과 MCP 서버(클로드에 도구를 더해 주는 프로그램)는 따로 더할 때만 생긴다
scope: project
sources:
  - https://github.com/callstack/agent-device
  - https://raw.githubusercontent.com/callstack/agent-device/main/README.md
  - https://agent-device.dev/docs/agent-setup
  - https://raw.githubusercontent.com/callstack/agent-device/main/website/docs/docs/security-trust.md
  - https://docs.expo.dev/agents/agent-device/
  - https://github.com/mobile-next/mobile-mcp
  - https://docs.maestro.dev/getting-started/maestro-mcp
checked: 2026-12-07
---

## 무엇인가

Callstack이라는 회사가 만든 공개 도구다(MIT 라이선스). 클로드가 터미널 명령으로 폰 앱을 직접 다뤄 보게 해 준다. 앱 코드에 무엇을 넣을 필요 없이, 깔려 있는 앱을 바깥에서 조작한다.

동작 방식은 "화면 목록을 받고, 번호로 누른다"이다.

```
agent-device open MyApp --platform ios
agent-device snapshot -i        # 화면에 있는 것들이 번호와 함께 나온다. 예: @e2 [button] "Add"
agent-device press @e2 --settle # 누르고, 무엇이 바뀌었는지 돌려받는다
agent-device screenshot ./artifacts/step1.png
```

화면을 그림으로 보고 좌표를 찍는 것이 아니라, 화면에 어떤 버튼과 글자가 있는지 정리한 목록(접근성 정보)을 읽는다.

그 밖에 하는 일:

- 화면 캡처, 영상, 로그, 통신 기록, 성능 기록을 "확인한 증거"로 모으기
- 잘 된 순서를 스크립트 파일(`.ad`)로 남겨 다시 돌리기, 자동 빌드 환경에서 돌리기
- React Native 앱이면 화면 부품과 다시 그려지는 횟수 들여다보기

되는 곳: iOS, 안드로이드, HarmonyOS(화웨이의 폰 운영체제)의 시뮬레이터·에뮬레이터와 실제 기기가 중심이고, TV, 웹, 맥, 리눅스도 적혀 있다. 대상마다 되는 정도가 다르고, HarmonyOS 같은 일부 대상은 명령의 일부만 된다고 한다. Node.js 22.12 이상이 필요하다. 내 컴퓨터에서 쓰려면 안드로이드는 `adb`, iOS는 Xcode가 있어야 한다.

명령줄로 쓰는 것이 기본이고, MCP 서버로도 띄울 수 있다(`agent-device mcp`).

## 언제 쓰나

iOS와 안드로이드를 둘 다 만드는 앱(React Native, Expo, Flutter, 또는 각각 따로 만든 앱)에서, 클로드가 고친 것을 두 쪽 모두 같은 방식으로 눌러 확인하게 하고 싶을 때. 예: "iOS와 안드로이드 양쪽에서 로그인 흐름을 눌러 보고 단계마다 화면을 남겨 줘."

한쪽만 만든다면 그쪽 전용 수단이 먼저다. iOS는 [iOS 시뮬레이터 창](ios-simulator-pane.md)이나 [MobileBuildMCP](mobilebuildmcp.md), 안드로이드는 [Android CLI](android-cli.md).

## 왜 이렇게 판단했나

**써 볼 만함.** iOS와 안드로이드를 둘 다 만든다면 여러 기기를 한 가지 방식으로 다루는 도구 가운데 가장 눈에 띈다. 명령을 받는 뒤쪽 프로그램은 내 컴퓨터 안에서 오는 연결만 받는다. 다만 써 본 글을 찾지 못했고, 사용 기록을 바깥에 보내는지는 만든 곳의 문서에 언급이 없다.

- **근거는 만든 곳의 글과, 그것을 안내한 Expo 문서다.** Expo 문서에 이 도구의 안내 페이지가 따로 있고, Expo 자기 도구를 "보완한다"고 적는다. 다른 회사가 자기 문서에 실었다는 점은 좋은 신호다. 다만 그 페이지는 쓰는 법을 옮겨 적은 안내이지 써 본 평가가 아니다. 그래서 근거를 "한 곳"으로 적었다.
- **Claude Code에서 써 보고 쓴 독립된 글은 찾지 못했다.**
- **만든 곳도 한계를 적는다.** 안정적으로 되풀이할 테스트 묶음이 필요하면 전용 테스트 도구가 더 맞다고 한다. 화면 목록이 잘 나오려면 앱의 버튼에 이름표, 역할, 테스트용 ID가 붙어 있어야 한다.

저장소에서 본 것: GitHub 별 5,600개쯤, 커밋 3,641개. 이슈 탭의 숫자는 144였다. 마지막 커밋은 2026-12-07이다(2026-12-08에 GitHub에서 확인).

## 조심할 점

- **CLAUDE.md를 직접 고치라고 안내한다.** 만든 곳의 설정 안내는 프로젝트 `CLAUDE.md`에 규칙 글을 붙여 넣으라고 한다. 자동으로 고치는 것은 아니고 사람이 넣는다. 넣기 전에 무슨 규칙인지 읽어 본다.
- **MCP로 달 때 도구에 붙은 "읽기 전용, 쓰기, 위험" 표시는 안내일 뿐이다.** 실제로 막아 주지는 않는다고 만든 곳이 적었다.
- **바깥 연결.** 만든 곳의 "보안과 믿음" 문서에 따르면, 사람이 직접 치는 명령은 npm에 새 판이 있는지 확인하고 올리라는 알림을 띄울 수 있다. `AGENT_DEVICE_NO_UPDATE_NOTIFIER=1`로 이 알림을 끈다. 사용 기록을 바깥으로 보내는지는 그 문서에 언급이 없다("보내지 않는다"고 적힌 것도 아니다).
- **뒤쪽 프로그램은 내 컴퓨터 안에서만 연결을 받는다.** 명령은 사용자마다 하나씩 뜨는 뒤쪽 프로그램(데몬)을 거쳐 돈다. 같은 문서에 따르면 이 프로그램은 내 컴퓨터 안 주소(`127.0.0.1`)로만 연결을 받고, 켤 때마다 새로 만드는 비밀 값(토큰)이 있어야 명령을 받는다. 실제 아이폰을 다룰 때는 기기 쪽 시험 프로그램이 기기의 네트워크로 연결을 받지만, 다른 통로로 온 연결은 끊는다고 적혀 있다.
- **권한이 필요하다.** 맥 앱을 다루려면 맥의 "손쉬운 사용"(Accessibility) 권한이 필요하고, 화면을 찍으려면 "화면 기록" 권한이 필요할 수 있다.
- **찍은 것에 비밀이 섞일 수 있다.** 같은 문서는 화면 캡처, 영상, 로그, 통신 기록에 로그인 정보나 고객 정보가 담길 수 있으니 따로 두고, 나누기 전에 살펴보고, 저장소에 올리지 말라고 한다.
- 실제 기기는 기기마다 연결, 서명, 믿기 설정이 따로 필요하다.
- 상태를 바꾸는 명령은 한 세션 안에서 차례대로 돌려야 한다.
- 클라우드의 기기를 쓰려면 바깥 기기 대여 서비스가 필요하다.
- MCP 서버로 쓰려면 따로 등록해야 한다: `claude mcp add --transport stdio --scope project agent-device -- agent-device mcp`

## 비슷한 것

- **mobile-mcp** (mobile-next): 같은 일을 하는 MCP 도구. GitHub 별이 11,200개쯤으로 더 많고 Apache-2.0 라이선스다. 저장소에 따르면 이름 없는 사용 기록을 기본으로 바깥(PostHog, Scarf)에 보내고(`MOBILEMCP_DISABLE_TELEMETRY=1`로 끈다), 만든 곳의 유료 클라우드 기기를 쓰는 도구가 같이 들어 있다. 이것도 써 본 글은 찾지 못했다.
- **Maestro MCP**: 폰 앱 테스트 도구 Maestro에 들어 있는 MCP 서버(`maestro mcp`). 한 번씩 누르기보다 테스트 순서 파일을 돌리는 쪽이다. agent-device는 자기 스크립트를 Maestro 형식으로 내보낼 수 있다고 한다.
- [MobileBuildMCP](mobilebuildmcp.md): iOS·맥만. 빌드와 테스트까지 한다. 써 본 글이 있다.
- [Android CLI](android-cli.md): 안드로이드만. 구글 것.
- [expo 플러그인](expo-plugin.md)의 내 컴퓨터 쪽 도구에도 화면 찍기와 누르기가 있다.

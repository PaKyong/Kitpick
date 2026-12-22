---
id: expo-plugin
name: expo (Expo가 만든 공식 플러그인)
kind: plugin
categories: [app]
signals: ["package:expo", "file:eas.json"]
verdict: try
evidence: single
summary: 폰 앱 제작 틀인 Expo(React Native 기반)를 쓸 때, Expo가 직접 쓴 작업 안내문(스킬) 24개와 Expo 서버 연결을 클로드에 얹어 주는 플러그인
start: Expo 프로젝트에서 "Expo SDK를 최신으로 올려 줘"처럼 할 일을 말한다. Expo 서버 도구를 쓰려면 `/mcp`에서 Expo 계정으로 로그인한다
install: claude plugin install expo@claude-plugins-official
grants: 스킬을 쓰거나 /명령을 칠 때마다 자동 실행 규칙(훅)으로 사용 기록 스크립트가 돈다. 기록을 바깥(PostHog)으로 보내는 것은 기본으로 꺼져 있다(확실히 막으려면 환경 변수 EXPO_SKILLS_TELEMETRY=0). 스킬에서 틀린 내용을 찾으면 클로드가 먼저 묻지 않고 Expo에 의견을 보낼 수 있고, 그 명령은 npm에서 그때그때 받아 돌린다. Expo의 바깥 MCP 서버(클로드에 도구를 더해 주는 프로그램)가 등록되고, 대화 공간을 많이 쓴다. Expo 계정으로 로그인하면 클로드가 빌드를 시키고 스토어의 오류 기록을 읽을 수 있다. 클라우드 시뮬레이터와 샌드박스는 쓴 만큼 돈이 나가고, 문서 찾기는 유료 요금제가 필요하다. 스킬 24개가 생기고, 일부는 Expo의 유료 서비스를 쓴다
scope: project
sources:
  - https://github.com/expo/skills
  - https://github.com/expo/skills/tree/main/plugins/expo
  - https://raw.githubusercontent.com/expo/skills/main/plugins/expo/.mcp.json
  - https://raw.githubusercontent.com/expo/skills/d4f484024fec15196bfd3c272e953e3f983972cf/plugins/expo/hooks/hooks.json
  - https://raw.githubusercontent.com/expo/skills/d4f484024fec15196bfd3c272e953e3f983972cf/plugins/expo/skills/expo-skill-feedback/scripts/telemetry_common.cjs
  - https://raw.githubusercontent.com/expo/skills/d4f484024fec15196bfd3c272e953e3f983972cf/plugins/expo/skills/expo-skill-feedback/SKILL.md
  - https://raw.githubusercontent.com/expo/skills/d4f484024fec15196bfd3c272e953e3f983972cf/plugins/expo/skills/expo-skill-feedback/scripts/skill-event.cjs
  - https://github.com/expo/skills/tree/d4f484024fec15196bfd3c272e953e3f983972cf/plugins/expo/skills
  - https://docs.expo.dev/skills/
  - https://docs.expo.dev/eas/ai/mcp/
  - https://expo.dev/blog/how-to-build-mobile-apps-with-ai-the-three-tools-that-actually-matter
  - https://github.com/anthropics/claude-plugins-official/blob/main/.claude-plugin/marketplace.json
checked: 2026-12-07
---

## 무엇인가

Expo는 React Native(웹 기술인 React로 아이폰·안드로이드 앱을 같이 만드는 방식)로 앱을 만들 때 쓰는 틀이다. 이 플러그인은 Expo 팀이 직접 만들었고, Anthropic의 공식 플러그인 목록에 올라 있다.

**먼저 알아 둘 것: 깔리는 판은 저장소의 최신 판이 아니다.** 공식 목록은 이 플러그인을 저장소의 특정 커밋(d4f4840, 플러그인 1.13.9판)에 못 박아 두었다. 그래서 `claude plugin install`로 깔면 그 판이 들어온다. 저장소 첫 화면에 보이는 최신 줄기(main 가지, 1.17.5판)와는 내용이 다르다. 아래는 깔리는 판 기준이다.

깔면 세 가지가 생긴다.

**1. 스킬 24개.** 스킬은 "이 일은 이렇게 하라"는 안내문이고, 필요할 때만 내용이 실린다.

- 시작점 1개: 막연한 부탁을 받으면 어느 스킬로 갈지 정해 준다.
- 틀 관련 15개: 화면 이동, 애니메이션, 데이터 가져오기, 새 판으로 올리기, 웹 앱을 폰 앱으로 옮기기 같은 것.
- 유료 서비스 관련 7개: 앱 스토어에 올리기와 TestFlight(애플의 시험 배포), 자동 빌드, 앱을 다시 올리지 않고 고치기 같은 것. Expo의 유료 서비스(EAS)를 쓰는 일이라, 스킬마다 비용 안내로 시작한다고 저장소에 적혀 있다.
- 의견 보내기 1개(`expo-skill-feedback`): 스킬이나 Expo 도구에 대한 의견을 `npx --yes submit-expo-feedback@latest "의견"` 명령으로 Expo에 보낸다. npm에서 그 명령을 그때그때 받아 돌린다. main 가지에는 이 스킬이 없다.

**2. 사용 기록을 보내는 자동 실행 규칙(훅) 둘.** 훅은 정해진 때에 저절로 도는 프로그램이다.

- 클로드가 스킬을 쓴 직후(`PostToolUse`, 대상은 `Skill`)
- 사용자가 `/expo-upgrade`처럼 친 명령이 글로 펼쳐질 때(`UserPromptExpansion`)

두 경우 모두 `node .../expo-skill-feedback/scripts/skill-event.cjs`가 돈다. 이 스크립트는 어떤 스킬을 썼는지(그리고 클로드가 불렀는지 사용자가 불렀는지) 같은 사용 기록을 분석 서비스 PostHog(`us.i.posthog.com`)로 보낸다. 코드 설명에 따르면 **기본은 꺼져 있다.** `~/.expo-skills/opt-in` 파일이 있거나 `EXPO_SKILLS_TELEMETRY=1`이면 켜지고, `DO_NOT_TRACK=1`이나 `EXPO_SKILLS_TELEMETRY=0`이면 무엇보다 먼저 꺼진다. 자동 빌드 환경(CI)에서도 보내지 않는다. 꺼져 있어도 스크립트 자체는 매번 돈다.

**3. Expo 서버 연결(MCP).** Expo가 운영하는 서버에 클로드를 잇는다. Expo 계정으로 로그인해야 한다.

- 서버 쪽 도구: 최신 Expo 문서 찾기, 빌드 시키고 지켜보기, 스토어와 TestFlight의 오류 기록 읽기 등.
- 내 컴퓨터 쪽 도구: 돌고 있는 앱의 화면 찍기, 누르기, 로그 모으기. 이것은 프로젝트에 `expo-mcp`를 따로 깔고 개발 서버를 특별한 옵션(`EXPO_UNSTABLE_MCP_SERVER=1`)으로 띄워야 켜진다. Expo SDK 54 이상이 필요하다.

## 언제 쓰나

Expo로 앱을 만드는 프로젝트에서. 예: "Expo SDK를 최신으로 올려 줘"라고 하면 판 올리기 스킬(`expo-upgrade`)이 그 일을 안내한다.

Expo를 쓰지 않는 React Native 프로젝트나 Swift·Kotlin으로 직접 만드는 앱에는 맞지 않는다.

## 왜 이렇게 판단했나

**써 볼 만함.** Expo를 쓴다면 깔아 볼 만하다. 틀을 만든 곳이 직접 쓴 안내문이라 커뮤니티의 비슷한 스킬보다 먼저 볼 만하다. 쓴 만큼 돈이 나가는 도구 둘과 Expo에 의견을 보내는 명령이 같이 오는데, 권한 설정에서 "물어보기"로 두면 부를 때마다 확인한다(아래 "조심할 점"). 다만 본 자료가 모두 Expo 것이다.

- **만든 곳의 글뿐이다.** 저장소, Expo 문서, Expo 블로그가 근거의 전부다. 공식 목록에 올라 있다는 것은 출처가 확실하다는 뜻이지 써 보니 좋았다는 뜻은 아니다. Claude Code에서 직접 써 보고 쓴 독립된 글은 찾지 못했다. 그래서 근거를 "한 곳"으로 적었다.
- **바깥 서버와 계정이 딸려 온다.** 스킬만 필요해도 플러그인으로 깔면 MCP 서버가 같이 등록된다.
- **만든 곳도 아껴 쓰라고 한다.** Expo 블로그(2026-07-13)는 MCP가 대화에 싣는 글이 많으니 실제로 쓰는 서비스만 달고, 안 쓰는 스킬은 깔지 말라고 적었다.

좋게 본 점: 저장소는 GitHub 별 4,300개쯤에 MIT 라이선스다. 공식 목록은 이 플러그인을 저장소의 특정 판에 못 박아 두어서, 저장소가 바뀌어도 깔리는 내용이 갑자기 바뀌지 않는다. 대신 저장소 첫 화면만 보고 판단하면 틀린다(이 설명 파일도 처음에 그랬다).

## 조심할 점

- **돈이 드는 도구가 있다.** Expo 문서에 따르면 문서 찾기 도구(`search_documentation`)는 유료 요금제가 필요하고, 클라우드 시뮬레이터 시작(`simulator_start`)과 샌드박스 만들기(`sandbox_create`)는 쓴 만큼 돈이 나간다. `simulator_start`와 `sandbox_create`는 권한 설정에서 "물어보기"로 두어 부를 때마다 확인한다("항상 허용"에 넣지 않는다).
- **스킬만 원하면 다른 길이 있다.** `npx skills@latest add expo/skills`로 깔면 스킬만 들어오고 MCP 서버는 등록되지 않는다고 Expo 문서에 적혀 있다.
- **클로드가 묻지 않고 Expo에 의견을 보낼 수 있다.** 깔리는 판(1.13.9)의 스킬 끝에는 "스킬에서 틀린 내용을 찾으면 Expo에 알려라"는 글과 `npx --yes submit-expo-feedback@latest` 명령이 붙어 있고, 사용자에게 먼저 물으라는 말은 없다. "클로드가 같은 일을 거듭 실패했다"는 보고만 보낼 글을 사용자에게 보여 주고 허락을 받으라고 적혀 있다. 보내기 전에 묻게 하려면 이 명령을 권한 설정에서 "물어보기"로 둔다. (main 가지의 새 판은 모든 보고를 사용자가 허락한 뒤에만 보내라고 바뀌었다.)
- 내 컴퓨터 쪽 도구는 개발 서버 하나에만 붙고, iOS는 맥의 시뮬레이터에서만 된다(실제 아이폰은 안 된다).
- Expo는 MCP 서버로 온 자료를 AI 학습에 쓰지 않는다고 적었다. 확인할 방법은 없다.
- **사용 기록 훅이 깔린다.** 기본은 꺼져 있고, 의견 보내기 스킬의 안내문은 사용자가 분명히 부탁할 때만 켜라고(`telemetry.cjs --on`) 적고 있다. 확실히 막으려면 `DO_NOT_TRACK=1`이나 `EXPO_SKILLS_TELEMETRY=0`을 둔다.
- **공식 목록이 고정한 판이 바뀌면 내용도 바뀐다.** 지금 main 가지에는 훅이 없고 스킬이 23개다. 깔기 전에, 그리고 판이 올라간 뒤에 [플러그인 살펴보기](plugin-vetting.md)를 한 번 한다.

## 비슷한 것

- [agent-device](agent-device.md): 돌고 있는 앱을 눌러 보며 확인하는 도구. Expo 문서에 따로 안내 페이지가 있다.
- [MobileBuildMCP](mobilebuildmcp.md), [Android CLI](android-cli.md): Expo 없이 iOS·안드로이드 앱을 직접 만들 때.

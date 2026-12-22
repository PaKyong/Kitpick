---
id: android-cli
name: Android CLI와 Android 스킬 (구글)
kind: tool
categories: [app]
signals: ["file:AndroidManifest.xml"]
verdict: try
evidence: single
summary: 구글이 AI 에이전트가 쓰기 좋게 만든 안드로이드 개발 명령줄 도구. 클로드가 프로젝트를 만들고, 빌드하고, 화면 속 가짜 폰(에뮬레이터)에 띄워 화면을 읽고 누를 수 있다. 구글이 쓴 스킬 묶음도 같이 나온다
start: 클로드에게 "새 화면을 만들고, 에뮬레이터에 띄워서 목록이 스크롤되는지 눌러 봐"처럼 부탁한다
install: 구글 안내 페이지(https://developer.android.com/tools/agents)에서 Android CLI를 받아 깐 뒤 android init. 스킬 묶음만 쓰려면 클로드 안에서 /plugin marketplace add android/skills 다음에 /plugin install android-skills@android-skills
grants: android 명령을 쓰면 어떤 명령과 옵션을 썼는지와 이름을 지운 오류 기록을 구글이 모은다(끄려면 명령마다 --no-metrics 를 붙인다). 터미널에 이 명령이 생겨, 클로드가 개발 환경(Android SDK)을 깔고 앱을 빌드해서 에뮬레이터(화면 속 가짜 폰)나 연결된 폰에 띄워 눌러 볼 수 있다. 구글의 원격 실제 기기도 쓸 수 있는데 비용은 확인하지 못했다. 설치 단계의 android init 은 이 프로젝트만이 아니라 컴퓨터에서 찾아낸 모든 AI 도구의 스킬 폴더에 사용 안내 스킬을 넣는다. 스킬 플러그인까지 깔면 스킬 42개가 한꺼번에 들어와 매번 실리는 글이 길어진다. 플러그인 설정 파일에 훅(자동 실행 규칙)이나 MCP 서버는 적혀 있지 않다
scope: project
sources:
  - https://developer.android.com/tools/agents/android-cli
  - https://developer.android.com/tools/agents/android-cli/commands/init
  - https://github.com/android/skills
  - https://raw.githubusercontent.com/android/skills/main/.claude-plugin/plugin.json
  - https://android-developers.googleblog.com/2026/04/build-android-apps-3x-faster-using-any-agent.html
  - https://developer.android.com/blog/posts/android-cli-now-stable-1-accelerate-developing-for-android-using-any-agent
  - https://developer.android.com/blog/posts/android-cli-device-streaming-and-skills
  - https://dev.to/markkazakov/essential-claude-code-skills-for-mobile-developers-3mc5
checked: 2026-12-07
---

## 무엇인가

안드로이드 앱을 클로드와 만든다면 먼저 살펴볼 구글의 공식 도구다. 두 가지로 되어 있다.

**1. Android CLI.** `android`라는 명령 하나로 안드로이드 개발의 여러 일을 하게 해 준다. 구글 문서에 적힌 일:

- 개발 환경(Android SDK) 깔기, 틀에서 새 프로젝트 만들기
- 빌드하고, 연결된 폰이나 에뮬레이터(화면 속 가짜 폰)에 깔아서 띄우기
- 에뮬레이터 만들고 켜고 끄기
- 돌고 있는 화면을 찍고, 화면에 무엇이 있는지 읽고, 누르기
- Compose(안드로이드의 화면 만드는 방식) 미리보기를 기기 없이 그림으로 뽑기
- 열려 있는 Android Studio에 붙어서 오류 검사, 정의 찾기, 쓰이는 곳 찾기
- "여정"(Journeys): 사용자가 앱에서 하는 일을 말로 적어 프로젝트에 저장해 두고, 에이전트가 그대로 따라 눌러 보며 확인하기

2026년 4월에 시험판으로 나왔고 5월 19일에 1.0 정식판이 됐다. 구글의 글은 Claude Code를 이름으로 든다.

**2. Android 스킬.** 구글이 쓴 작업 안내문 묶음이다. 화면 가장자리까지 그리기, 옛 화면 방식에서 Compose로 옮기기, 빌드 도구 판 올리기, Play 정책 점검 같은 것. 클로드용 플러그인 설정 파일에는 42개가 적혀 있었다(확인한 날 기준, 1.0.25판).

## 언제 쓰나

안드로이드 앱(Kotlin, Compose)을 만들 때. 예: "새 화면을 만들고, 에뮬레이터에 띄워서 목록이 스크롤되는지 눌러 봐." 맥이 아니어도 된다. 구글 글에 따르면 apt-get, winget, Homebrew로 깔 수 있다.

## 왜 이렇게 판단했나

**써 볼 만함.** 안드로이드 앱을 만든다면 먼저 써 볼 만하다. 안드로이드를 만든 곳이 직접 낸 도구이고 Claude Code를 대상으로 든다. 사용 기록을 끄는 법도 문서에 있다. 다만 본 자료가 모두 구글 것이다.

- **만든 곳의 글뿐이다.** 구글 문서와 구글 블로그 세 편이 근거의 전부다. Claude Code와 같이 써 보고 쓴 독립된 글은 찾지 못했다(검색에 나온 것은 구글 글과 발표를 옮긴 기사였다). 그래서 근거를 "한 곳"으로 적었다.
- **숫자는 구글이 잰 것이다.** 구글은 "프로젝트와 환경을 차리는 일에서 토큰(AI 사용량)을 70% 넘게 줄이고 3배 빨리 끝냈다"고 한다. 자기들끼리 한 실험이라고만 적었고, 무슨 일을 몇 번 시켰는지는 없다.
- 구글 글에 실린 사용 사례는 하나다. FotMob이라는 회사의 개발자가 워치용 스킬로 "한나절에 목록 여덟 개를 옮겼다"고 한 말인데, 구글이 골라 실은 말이라 무게를 낮춰 본다.

좋게 본 점: 스킬 저장소는 GitHub 별 10,900개쯤에 Apache-2.0 라이선스다. 구글은 스킬마다 평가를 거친다고 적었다(평가 내용은 확인하지 못함).

안드로이드 프로젝트를 한다면 커뮤니티의 비슷한 스킬보다 이것을 먼저 써 볼 만하다.

## 조심할 점

- **사용 기록을 구글이 모은다.** 문서에 따르면 모으는 것은 어떤 명령과 옵션 이름을 썼는지, 정해진 값(에뮬레이터 종류, 에이전트 이름 `CLAUDE` 등), 이름을 지운 오류 기록이다. 명령의 결과, 프로젝트 이름, 파일 경로는 모으지 않는다고 한다. 끄려면 명령에 `--no-metrics`를 붙인다. 옵션을 매번 자동으로 붙여 주는 설정 파일(`~/.androidrc`)이 있는데, 이 옵션도 거기에 넣을 수 있는지는 확인하지 못함.
- **`android init`은 프로젝트 하나가 아니라 컴퓨터 전체에 넣는다.** 찾아낸 모든 AI 도구의 스킬 폴더에 넣는다고 문서에 적혀 있다. 클로드의 어느 폴더에 들어가는지는 확인하지 못함.
- **스킬은 필요한 것만 프로젝트에 넣는다.** `android skills add 이름 --project=.`으로 하나씩 넣을 수 있다. 플러그인으로 깔면 42개가 한꺼번에 들어와서, 매번 실리는 스킬 설명이 길어진다.
- Android Studio에 붙는 기능은 Android Studio 시험판(Quail)에서 프로젝트를 열어 둬야 한다고 5월 글에 적혀 있다.
- 구글의 원격 실제 기기(Android Device Streaming)도 이 명령으로 쓸 수 있다(2026년 10월 글). 비용과 한도는 확인하지 못함.
- 스킬 저장소에 "AI는 틀릴 수 있으니 결과를 꼭 다시 확인하라"고 적혀 있다.

## 비슷한 것

- [agent-device](agent-device.md): iOS와 안드로이드를 같은 방식으로 눌러 본다. 구글 것이 아닌 커뮤니티 도구다.
- [언어 서버 플러그인](lsp-plugins.md): Kotlin용(`kotlin-lsp`)이 공식 목록에 있다. 고친 직후 타입 오류를 알려 준다.
- [iOS 시뮬레이터 창](ios-simulator-pane.md): 클로드 데스크톱 앱에는 iOS용 창만 있고 안드로이드용은 없다.
- 커뮤니티가 만든 안드로이드 스킬도 있다. Mark Kazakov의 소개 글에 몇 개가 실려 있는데, 써 봤다는 내용이 없는 글이라 올리지 않았다.

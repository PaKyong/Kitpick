---
id: dart-flutter-plugin
name: dart-flutter (Flutter 팀이 만든 플러그인)
kind: plugin
categories: [app]
signals: ["file:pubspec.yaml"]
verdict: try
evidence: single
summary: 코드 한 벌로 폰·웹·데스크톱 앱을 만드는 틀인 Flutter를 쓸 때, Flutter 팀이 쓴 스킬과 "돌고 있는 앱에 붙어서 오류를 읽고 고친 코드를 바로 반영하는" MCP 도구를 클로드에 얹어 주는 플러그인
start: 오류가 나면 클로드에게 "돌고 있는 앱의 오류를 읽고, 화면 구성을 보고 고친 다음 바로 반영해 줘"처럼 부탁한다
install: claude plugin marketplace add flutter/agent-plugins 다음에 claude plugin install dart-flutter@dart-flutter
grants: MCP 서버(클로드에 도구를 더해 주는 프로그램) 하나가 내 컴퓨터에서 뜬다. 이 서버는 켜질 때와 도구를 부를 때마다 사용 기록(도구 이름, 성공 여부, 걸린 시간, 실패 이유 등)을 보내게 짜여 있다(Dart 공용 사용 기록 꾸러미 unified_analytics를 쓴다). 끄는 법은 확인하지 못했다(Dart 전체의 사용 기록을 끄는 dart --disable-analytics 를 이 서버도 따르는지 모른다). 클로드가 이 서버로 돌고 있는 앱의 오류를 읽고, 고친 코드를 바로 반영하고, 화면을 찍거나 누르고(앱 쪽 준비가 필요하다), 프로젝트에 꾸러미를 더하고 빼고 내려받을 수 있다. 스킬 25개도 생긴다. 자동 실행 규칙(훅)은 찾지 못했다
scope: project
sources:
  - https://docs.flutter.dev/ai/get-started
  - https://docs.flutter.dev/ai/mcp-server
  - https://github.com/flutter/agent-plugins
  - https://raw.githubusercontent.com/flutter/agent-plugins/main/.claude-plugin/plugin.json
  - https://raw.githubusercontent.com/flutter/agent-plugins/main/.claude-plugin/marketplace.json
  - https://github.com/flutter/agent-plugins/tree/main/skills
  - https://raw.githubusercontent.com/dart-lang/ai/main/pkgs/dart_mcp_server/README.md
  - https://raw.githubusercontent.com/dart-lang/ai/main/pkgs/dart_mcp_server/pubspec.yaml
  - https://raw.githubusercontent.com/dart-lang/ai/main/pkgs/dart_mcp_server/lib/src/mixins/analytics.dart
  - https://raw.githubusercontent.com/dart-lang/ai/main/pkgs/dart_mcp_server/lib/src/mixins/pub.dart
  - https://github.com/anthropics/claude-plugins-official/blob/main/.claude-plugin/marketplace.json
checked: 2026-12-07
---

## 무엇인가

Flutter는 코드 한 벌로 폰, 웹, 데스크톱 앱을 같이 만드는 틀이고, Dart는 거기서 쓰는 언어다. 이 플러그인은 Flutter 팀이 관리하는 저장소(`flutter/agent-plugins`)에서 나온다. Anthropic의 공식 플러그인 목록에는 없어서(이 컴퓨터에 받아 둔 목록 파일에서 확인했다), 저장소를 플러그인 목록으로 먼저 더한 뒤에 깐다.

깔면 두 가지가 생긴다.

**1. 스킬 25개.** 플러그인 목록 파일이 저장소 최상위 전체를 플러그인으로 쓰게 돼 있어서(`source: "./"`), 최상위 `skills/` 폴더의 스킬이 모두 실린다.

- Flutter용 10개: 화면 테스트 붙이기, 여러 화면 크기에 맞추기, 화면 배치 오류 고치기, 화면 이동 설정, 여러 언어 지원 같은 일.
- Dart용 15개: 단위 테스트 붙이기, 코드를 돌리지 않고 검사하기(정적 분석), 실행 중 오류 고치기, 꾸러미 충돌 풀기, 문서 쓰기 같은 일.

저장소 안내문(README)의 표에는 Flutter용 10개만 적혀 있어서, 안내문만 보면 10개로 잘못 알기 쉽다.

**2. Dart·Flutter MCP 서버.** 내 컴퓨터에 깔린 Dart 도구가 띄우는 프로그램이다(`dart mcp-server`). 클로드가 돌고 있는 앱과 코드 분석기에 직접 물어볼 수 있게 해 준다.

- 코드 분석: 오류와 경고 읽기, 정의 찾기
- 돌고 있는 앱: 실행 중에 난 오류 읽기, 화면이 어떤 부품(위젯)으로 짜였는지 읽기
- 고친 코드 바로 반영하기(핫 리로드): 앱을 껐다 켜지 않고 상태를 유지한 채 바뀐 코드를 넣는다
- 앱 조작: 화면 찍기, 누르기, 글자 넣기(Flutter Driver라는 테스트 장치를 거친다)
- 꾸러미 저장소(pub.dev) 검색
- 꾸러미 명령 돌리기(`pub` 도구, 기본으로 켜져 있음): `pub add`, `pub remove`, `pub get`, `pub upgrade` 같은 명령을 돌린다

## 언제 쓰나

Flutter 앱을 만들 때. 예: 화면이 넘친다는 오류가 날 때 "돌고 있는 앱의 오류를 읽고, 화면 구성을 보고 고친 다음 바로 반영해 줘."

## 왜 이렇게 판단했나

**써 볼 만함.** Flutter를 쓴다면 깔아 볼 만하다. Flutter를 만든 팀이 직접 관리하는 것이라 출처는 확실하고, 프로젝트의 꾸러미 목록을 고치는 도구는 권한 설정에서 "물어보기"로 두면 된다(아래 "조심할 점"). MCP 서버가 사용 기록(도구 이름, 성공 여부, 걸린 시간 같은 것)을 보내는데, 끄는 법은 확인하지 못했다. 추천까지 올리기에는 두 가지가 더 걸린다.

- **만든 곳의 글뿐이다.** Flutter 문서와 저장소가 근거의 전부다. Claude Code에서 써 보고 쓴 독립된 글은 찾지 못했다. 그래서 근거를 "한 곳"으로 적었다.
- **MCP 서버가 실험 단계다.** 서버의 안내문에 "만드는 중"이고 "빠르게 바뀔 수 있다"고 적혀 있다.

좋게 본 점: 플러그인 저장소는 GitHub 별 3,200개쯤에 BSD-3-Clause 라이선스다. Flutter 문서의 이 부분은 2026년 12월 4일에 고쳐졌다. 클로드가 돌고 있는 앱의 오류를 직접 읽고 바로 반영해 보는 것은 [검사 수단 주기](check-loop.md)가 말하는 "스스로 확인할 수단"에 딱 맞는 기능이다.

## 조심할 점

- **규칙 글은 따라오지 않는다.** Flutter 문서에 따르면 클로드 플러그인은 스킬과 MCP 서버만 실어 주고 규칙은 자동으로 싣지 않는다. 예를 들어 "화면 코드를 고치면 알아서 바로 반영하라" 같은 규칙을 쓰려면 저장소의 규칙 폴더에서 골라 프로젝트의 `CLAUDE.md`에 직접 넣는다.
- **앱을 누르게 하려면 앱 쪽 준비가 필요하다.** 서버 안내문에 따르면 앱 코드에서 Flutter Driver 확장을 켜 둬야 하고, 화면의 좌표로는 누를 수 없다. 글자, 종류, 이름표로 부품을 찾아서 누른다.
- 돌고 있는 앱에 붙는 도구들은 Dart 도구 연결(DTD)이 먼저 맺어져 있어야 한다.
- 서버 안내문의 설치 설명은 대부분 Dart 3.9 이상을 요구한다. 플러그인으로 깔 때의 최소 판은 문서에서 확인하지 못함.
- 테스트 돌리기, 코드 자동 고치기, 앱 띄우고 끄기 도구는 기본으로 꺼져 있다고 적혀 있다. 켜는 법은 확인하지 못함.
- **MCP 서버가 사용 기록을 보낸다.** 서버 코드(`pubspec.yaml`, `lib/src/mixins/analytics.dart`)를 보면 Dart 공용 사용 기록 꾸러미(`unified_analytics`)를 쓰고, 서버가 켜질 때와 도구를 부를 때마다 기록을 보내게 짜여 있다. 담기는 것은 도구 이름, 성공했는지, 걸린 시간, 실패 이유 같은 것이다. 플러그인 설정은 서버에 `AGENT_PLUGIN=claude-code` 값을 넘긴다(무엇에 쓰는지는 확인하지 못함). Dart 전체의 사용 기록 끄기(`dart --disable-analytics`)를 이 서버도 따르는지는 확인하지 못함. 서버 안내문에도 사용 기록 이야기는 없었다.
- **꾸러미 명령이 프로젝트를 고치고 바깥에 연결한다.** 기본으로 켜진 `pub` 도구는 `pub add`, `pub remove`로 프로젝트의 꾸러미 목록 파일(`pubspec.yaml`)에 꾸러미를 더하고 빼며(코드 설명에 remove는 "pubspec.yaml에서 뺀다"고 적혀 있다), `pub get`, `pub upgrade`로 꾸러미를 받아 온다. 클로드가 꾸러미를 마음대로 더하지 않게 하려면 이 도구를 권한 설정에서 "물어보기"로 둔다.
- 저장소는 지금 바깥 사람의 고침(풀 리퀘스트)을 받지 않는다. 의견은 듣겠다고 적혀 있다.

## 비슷한 것

- [agent-device](agent-device.md): Flutter 앱도 눌러 볼 수 있다고 한다. 앱 코드를 고치지 않고 바깥에서 누른다.
- [Android CLI](android-cli.md), [MobileBuildMCP](mobilebuildmcp.md): Flutter 없이 안드로이드·iOS 앱을 직접 만들 때.
- [expo 플러그인](expo-plugin.md): 같은 "코드 한 벌로 여러 기기" 계열의 다른 틀(React Native)용.

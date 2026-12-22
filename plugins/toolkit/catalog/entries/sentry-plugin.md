---
id: sentry-plugin
name: Sentry 플러그인 (운영 오류를 클로드가 직접 보기)
kind: plugin
categories: [infra]
signals: ["package:@sentry/*", "package:sentry-sdk", "package:sentry_flutter"]
verdict: try
evidence: official
summary: 오류 추적 서비스 Sentry에 쌓인 실제 사용자 화면의 오류 기록과 호출 흐름을 클로드가 직접 찾아 읽고 원인을 좇게 해 주는, Sentry가 만든 공식 플러그인
start: 클로드에게 "지난 일주일 운영 환경에서 해결 안 된 오류 중 가장 많은 것을 찾아서 원인을 코드에서 찾아 줘"처럼 시킨다. 처음 쓸 때 한 번 브라우저로 Sentry에 로그인한다
install: claude plugin install sentry@claude-plugins-official
grants: Sentry가 운영하는 바깥 MCP 서버(클로드에 도구를 더해 주는 프로그램)에 연결하고, 처음 쓸 때 브라우저로 Sentry 계정에 로그인한다. 기본 연결은 읽기뿐 아니라 쓰기까지 열려, 클로드가 Sentry 쪽 내용(오류 분류, 프로젝트 관리 등)도 바꿀 수 있다. 클로드가 읽은 오류 기록은 대화로 들어가고, 거기에 개인 정보가 섞여 있을 수 있다. 일부 검색 도구는 서버 쪽에서 AI를 따로 부르는데, 그 비용을 누가 내는지는 확인하지 못했다. Sentry가 플러그인을 거친 사용량, 도구 사용, 오류율을 센다. 스킬이 여럿 생긴다(오류 조사, 코드에 Sentry 심기, 알림 만들기 등). 자동 실행 규칙(훅)과 끼워 넣는 안내문은 저장소에서 찾지 못했다
scope: user
sources:
  - https://github.com/getsentry/plugin-claude
  - https://raw.githubusercontent.com/getsentry/plugin-claude/main/.claude-plugin/plugin.json
  - https://raw.githubusercontent.com/getsentry/plugin-claude/73e53541d7af21672e27428c7067f4264b8a3d65/.claude-plugin/plugin.json
  - https://github.com/getsentry/sentry-for-ai
  - https://raw.githubusercontent.com/getsentry/sentry-for-ai/main/TELEMETRY.md
  - https://github.com/getsentry/sentry-mcp
  - https://mcp.sentry.dev/
  - https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/.claude-plugin/marketplace.json
checked: 2026-12-07
---

## 무엇인가

Sentry는 서비스가 돌다가 난 오류를 모아 주는 서비스다. 어떤 줄에서 터졌는지(호출 흐름, stack trace), 몇 명이 겪었는지, 어떤 배포 뒤에 늘었는지를 보여 준다.

이 플러그인을 깔면 클로드가 Sentry에 직접 접속해 그 기록을 읽는다. Sentry가 운영하는 원격 MCP 서버에 연결하는 설정과, Sentry 스킬 묶음이 들어 있다. 저장소 설명에 따르면 몇 개의 "길잡이" 스킬만 늘 보이고 나머지는 필요할 때 불러온다.

저장소에서 본 스킬 폴더: 시작하기(`sentry-get-started`), 코드에 Sentry 심기(`sentry-instrument`), 오류 조사(`sentry-debug-issue`), 호출 흐름 바로잡기, 배포 판 설정, 알림 만들기, OpenTelemetry 내보내기 설정, iOS 화면 비교.

플러그인 저장소(`getsentry/plugin-claude`)는 다른 저장소(`getsentry/sentry-for-ai`)에서 자동으로 만들어진다고 저장소가 적는다.

## 언제 쓰나

운영 중인 서비스에서 오류 알림이 왔을 때. 예: "지난 일주일 운영 환경에서 해결 안 된 오류 중 가장 많은 것을 찾아서 원인을 코드에서 찾아 줘." 클로드가 Sentry에서 오류 기록을 가져오고, 저장소 코드와 맞춰 본다.

새 프로젝트에 Sentry를 처음 심을 때도 스킬이 안내한다.

## 왜 이렇게 판단했나

**써 볼 만함.** Sentry를 이미 쓴다면 깔아 볼 만하다. Sentry가 직접 만든 공식 플러그인이다. 기본 연결이 쓰기까지 열리는 것은 [Supabase 플러그인](supabase-plugin.md)과 같지만, 다루는 것이 고객 데이터베이스가 아니라 오류 기록이고 알려진 공격 사례도 찾지 못했다. 쓰기 도구는 권한 설정에서 "물어보기"로 두면 된다(아래 "조심할 점"). 다만 클로드와 함께 써 본 사람의 독립된 글을 찾지 못했다.

- 플러그인과 MCP 서버 모두 Sentry가 관리한다. MCP 서버 저장소(`getsentry/sentry-mcp`)는 별 약 990개, 스킬 원본 저장소는 별 약 284개다. 플러그인 저장소 자체는 별 4개다(모두 2026-12-07에 본 숫자). 공식 플러그인 목록이 고정한 커밋(`73e5354`)의 플러그인 판은 1.4.0이다(저장소 최신판은 본 날 1.4.8).
- 직접 써 봤다는 글은 하나 보였지만(84em 블로그), 원래 주소가 아닌 사본만 열려서 출처로 쓰지 않았다. 나머지 글은 Sentry의 안내서와 기능 설명이다.
- "운영 오류를 바로 코드 수정으로 잇는다"는 쓰임새 자체는 인프라 일에서 분명하다. Sentry를 이미 쓰는 사람만 해당된다.

## 조심할 점

- **기본 연결은 쓰기 권한까지 열린다.** MCP 서버 설명서에 따르면 기능 묶음이 넷(살펴보기, 분류, 프로젝트 관리, Seer)이고, 원격으로 바로 붙으면 "켜진 묶음 전부"가 기본이다. 연결 주소에 `?skills=inspect,triage`처럼 적어 좁힐 수 있다. 조직이나 프로젝트 하나로 좁히는 주소도 쓸 수 있다. 플러그인으로 깐 채 이 주소를 바꿀 수 있는지는 확인하지 못함. 그대로 쓴다면 쓰기 도구는 권한 설정에서 "물어보기"로 두어 부를 때마다 확인한다.
- **일부 검색 도구는 서버 쪽에서 AI를 따로 부른다.** 설명서에 따르면 오류·추적·로그 검색 도구는 AI 제공자가 있어야 동작한다. Sentry가 운영하는 서버에서 그 비용을 누가 내는지는 확인하지 못함.
- **오류 기록에 개인 정보가 섞여 있을 수 있다.** 클로드가 읽는 내용은 클로드 대화로 들어간다.
- **사용량 집계 표시가 붙는다.** 플러그인 설정의 연결 주소에 `utm_source=plugin`이 붙어 있고, Sentry의 원격 측정 문서는 이 표시로 플러그인 경유 사용량, 도구 사용, 오류율을 센다고 적는다. 같은 문서는 "클로드 플러그인에는 이 표시가 없다"고도 적는데, 지금 플러그인 설정에는 붙어 있다. 문서가 늦은 것으로 보고 설정 파일 쪽을 따랐다.
- 일부 스킬은 GitHub 명령줄 도구(`gh`)가 있어야 한다(스킬 원본 저장소).

## 비슷한 것

- 공식 플러그인 목록에는 감시(monitoring) 분야 플러그인이 여럿 있다: datadog(시험판이라고 적혀 있다), grafana-mcp, newrelic, honeycomb, dynatrace, pagerduty, incident-io, rootly 등. 이번에는 열어 보지 않았다.
- [이슈 관리 도구 잇기](issue-tracker-mcp.md): 이슈 쪽 MCP 연결.

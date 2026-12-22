---
id: langfuse-skills
name: Langfuse 스킬 (langfuse 플러그인)
kind: plugin
categories: [ai-app]
signals: ["package:langfuse", "package:@langfuse/*"]
verdict: watch
evidence: single
summary: 내 AI 앱이 모델을 부를 때마다 무엇을 넣고 무엇을 받았는지 기록하고(추적), 프롬프트와 평가를 Langfuse라는 서비스에서 관리하도록 클로드가 코드를 고쳐 주는 스킬 묶음
install: claude plugin install langfuse@claude-plugins-official
grants: Langfuse를 쓰지 않는 프로젝트라도 AI 관련 작업이면 langfuse 스킬이 끼어들 수 있다. 이 스킬이 켜져 있는 동안은 langfuse.com 접속(문서 읽기)과 Langfuse 명령줄 도구의 조회 명령을 묻지 않고 실행한다. 이 도구는 실행할 때마다 npm에서 내려받는다. 앱에 기록 남기기(추적)를 넣으면 앱의 입력과 출력이 Langfuse 서버로 간다(서버를 직접 운영할 수도 있다). 데이터를 읽고 쓰려면 Langfuse 계정과 API 키가 있어야 한다. 스킬에 대한 의견을 Langfuse에 보내는 절차가 있지만, 보낼 내용을 보여 주고 허락을 받은 뒤에만 보내라고 적혀 있다. 스킬은 2개(Langfuse 다루기, 다른 서비스에서 옮겨 오기)이고, 훅과 MCP 서버 설정은 없다
scope: project
sources:
  - https://github.com/langfuse/skills
  - https://raw.githubusercontent.com/langfuse/skills/b86532b77f16f1e27c7cffa32bb632aa3cd9a352/skills/langfuse/SKILL.md
  - https://github.com/langfuse/skills/tree/b86532b77f16f1e27c7cffa32bb632aa3cd9a352/skills/langfuse/references
  - https://raw.githubusercontent.com/langfuse/skills/b86532b77f16f1e27c7cffa32bb632aa3cd9a352/skills/langfuse/references/skill-feedback.md
  - https://raw.githubusercontent.com/langfuse/skills/main/skills/langfuse/SKILL.md
  - https://langfuse.com/docs/api-and-data-platform/features/agent-skill
  - https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents
  - https://github.com/langfuse/Claude-Observability-Plugin
checked: 2026-12-07
---

## 무엇인가

Langfuse는 AI 앱을 운영할 때 쓰는 공개 소스 서비스다. 앱이 모델을 부를 때마다 입력, 출력, 걸린 시간, 비용을 기록하고(이것을 추적이라고 한다), 프롬프트를 코드 밖에서 판 관리하고, 평가 점수를 모은다. 직접 서버에 깔 수도 있고 Langfuse가 운영하는 클라우드를 쓸 수도 있다.

이 플러그인은 Langfuse 회사가 만든 스킬 묶음이다. 클로드에게 Langfuse를 다루는 법을 가르친다. 공식 플러그인 목록은 저장소의 특정 커밋(b86532b)을 정해 두었고, 사람들이 실제로 까는 것은 이 판이다. 아래 설명은 이 판 기준이다.

- **langfuse**: 중심 스킬. 쓰임새마다 참고 문서가 따로 있다. 앱에 추적 넣기, 코드에 박힌 프롬프트를 Langfuse로 옮기기, 평가용 데이터 모으기, AI 채점관을 사람 채점과 맞추기, 실패 원인 분석, 배포 전에 평가를 자동으로 돌리는 관문 만들기, 사용자 반응을 점수로 모으기 등.
- **migrate-to-langfuse**: LangSmith, Arize, Braintrust 같은 다른 서비스에서 Langfuse로 옮기기.

스킬의 첫 원칙은 "기억으로 구현하지 말고 항상 최신 문서를 먼저 읽어라"다. 데이터 조회는 Langfuse 명령줄 도구(`langfuse-cli`)로 한다.

**저장소 최신판(main)은 조금 다르다.** 명령줄 도구 이름이 `@langfuse/cli`로 바뀌었고, 묻지 않고 실행하는 명령 목록도 그 이름에 맞게 바뀌었다. 공식 목록이 정한 판이 바뀌기 전까지는 위의 `langfuse-cli` 판이 깔린다.

## 언제 쓰나

AI 앱이 실제로 어떻게 답하고 있는지 보고 싶을 때, 또는 프롬프트를 바꾼 뒤 점수가 어떻게 변했는지 기록으로 남기고 싶을 때. 예: "이 챗봇 코드에 Langfuse 추적을 넣어 줘"라고 하면 문서를 읽고 쓰고 있는 프레임워크에 맞는 연결 코드를 넣는다.

## 왜 이렇게 판단했나

**지켜보기.** Langfuse 자체는 이름 있는 서비스지만, 스킬이 Langfuse를 쓰지 않는 AI 작업에도 끼어들게 되어 있고, 켜진 동안 묻지 않고 실행하는 명령이 있다. 스킬에 대한 평도 만든 회사의 글뿐이다.

- Langfuse라는 서비스는 Anthropic의 평가 글에서도 직접 쓸 수 있는 공개 소스 평가·추적 도구로 이름이 나온다.
- 저장소는 MIT 라이선스이고, GitHub 별은 약 350개, 확인한 날 사흘 전(2026-12-04)에도 고쳐졌다.
- 스킬을 써 본 독립된 글은 찾지 못했다. 공식 문서와 회사 블로그뿐이다.
- 이미 Langfuse를 쓰는 팀이 아니면 이 플러그인부터 깔 이유는 약하다. 평가부터 시작하려면 기본 스킬([/claude-api](claude-api-skill.md)의 build-eval)로 먼저 해 볼 수 있다.

## 조심할 점

- **스킬이 넓게 켜진다.** 스킬 설명에 "Langfuse가 설정돼 있지 않거나 언급되지 않아도, AI 관련 작업이면 쓰라"고 적혀 있다. 프롬프트 손질 같은 일반 작업에도 이 스킬이 끼어들 수 있다.
- **묻지 않고 실행하는 명령이 있다.** 스킬이 켜진 동안 `npx langfuse-cli api`(또는 `bunx langfuse-cli api`)의 조회 명령(`list`, `get`, `--help`, `__schema`)과 langfuse.com으로의 `curl`은 허락 없이 돈다. npx는 실행할 때마다 npm에서 꾸러미를 받아 온다.
- **피드백 보내기 기능이 있다.** 스킬에 대한 의견을 Langfuse에 보내는 절차가 들어 있다. 보낼 내용을 그대로 보여 주고 허락을 받은 뒤에만 보내라고 적혀 있다.
- 앱의 입력과 출력이 Langfuse 서버로 간다. 개인 정보가 오가는 앱이면 직접 운영하는 서버를 쓸지 먼저 정한다.

## 비슷한 것

- **langfuse-observability 플러그인**: 같은 회사가 만든 다른 플러그인으로, 내 AI 앱이 아니라 클로드 코드 자신의 작업 기록(프롬프트, 도구 사용, 토큰과 비용)을 훅으로 모아 Langfuse로 보낸다. 이 분야의 일과는 다르다.
- Langfuse 문서는 스킬 대신 Langfuse MCP 서버를 `claude mcp add`로 붙이는 방법도 안내한다(클로드 코드 v2.1.331 이상).
- [DeepEval 스킬](deepeval-skills.md), [MLflow 스킬](mlflow-skills.md): 같은 일을 다른 서비스로 한다.
- [AI 앱은 평가 세트부터](agent-evals-first.md): 어떤 도구를 쓰든 먼저 알아 둘 방법.

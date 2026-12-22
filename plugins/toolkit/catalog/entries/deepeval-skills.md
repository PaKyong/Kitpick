---
id: deepeval-skills
name: DeepEval 스킬 (deepeval 플러그인)
kind: plugin
categories: [ai-app]
signals: ["package:deepeval"]
verdict: watch
evidence: single
summary: 공개 소스 평가 도구 DeepEval로 내 AI 앱이나 에이전트의 평가 세트를 만들고, 테스트로 돌리고, 실패를 보고 고치는 과정을 클로드가 대신 차려 주는 스킬 묶음
install: claude plugin install deepeval@claude-plugins-official
grants: 스킬이 내 프로젝트에 deepeval 파이썬 꾸러미를 깔게 하는데, 이 꾸러미는 기본으로 사용 통계를 바깥 분석 서비스(PostHog)로 보낸다(환경 변수 DEEPEVAL_TELEMETRY_OPT_OUT=1 로 끈다. 무엇을 보내는지는 자세히 확인하지 못함). 앱에 모델 호출 기록을 남기는 코드를 넣고, 그 기록과 평가 결과를 Confident AI(DeepEval을 만든 회사)의 클라우드로 보내도록 이끈다(실제로 보내려면 로그인이나 API 키가 필요하다). 시험 파일을 만들어 커밋하고, 시험을 돌려 실패를 고치는 일을 기본 5번 되풀이한다. 채점과 문제 만들기에 AI 모델을 따로 불러 돌릴 때마다 비용이 든다. 스킬 3개가 생기고, 관련 작업이면 클로드가 알아서 읽는다. 훅과 MCP 서버 설정은 없다
scope: project
sources:
  - https://github.com/confident-ai/deepeval/tree/main/skills
  - https://raw.githubusercontent.com/confident-ai/deepeval/da9b2c969f8a15e8aa4ef67c372157ce060cd63e/skills/deepeval/SKILL.md
  - https://raw.githubusercontent.com/confident-ai/deepeval/da9b2c969f8a15e8aa4ef67c372157ce060cd63e/skills/deepeval/references/intake.md
  - https://raw.githubusercontent.com/confident-ai/deepeval/da9b2c969f8a15e8aa4ef67c372157ce060cd63e/skills/deepeval-tracing/SKILL.md
  - https://raw.githubusercontent.com/confident-ai/deepeval/da9b2c969f8a15e8aa4ef67c372157ce060cd63e/skills/deepeval-otel/SKILL.md
  - https://raw.githubusercontent.com/confident-ai/deepeval/main/deepeval/telemetry/__init__.py
  - https://github.com/confident-ai/deepeval
checked: 2026-12-07
---

## 무엇인가

DeepEval은 AI 앱을 시험하는 공개 소스 파이썬 도구다. 파이썬의 테스트 도구(pytest)처럼 시험 파일을 써 두고 `deepeval test run`으로 돌린다. 답이 질문에 맞는지, 근거 자료에 충실한지 같은 채점 기준을 여러 가지 갖추고 있다. Confident AI라는 회사가 만든다.

이 플러그인은 같은 회사가 만든 스킬 3개다. 공식 플러그인 목록은 저장소의 특정 커밋(da9b2c9)을 정해 두었고, 아래 설명은 이 판 기준이다.

- **deepeval**: 중심 스킬. 순서가 정해져 있다. 앱을 살펴보고 → 필요한 질문을 하고 → 이미 있는 채점 기준과 데이터를 다시 쓰고 → 데이터가 없으면 `deepeval generate`로 시험 문제를 만들고 → 시험 파일을 만들어 커밋하고 → `deepeval test run`으로 돌리고 → 실패를 보고 고치기를 정한 횟수(기본 5번)만큼 되풀이한다. 에이전트, 여러 번 주고받는 챗봇, 자료 검색 후 답하는 앱(RAG)을 주로 겨냥한다.
- **deepeval-tracing**: 앱 코드에 추적(모델 호출 기록)을 넣어서, 그 기록을 Confident AI의 클라우드 화면에서 볼 수 있게 한다.
- **deepeval-otel**: DeepEval 꾸러미 없이 표준 추적 형식(OpenTelemetry)으로 기록을 Confident AI의 클라우드로 보낸다. Confident AI 계정과 API 키가 있어야 한다.

## 언제 쓰나

파이썬으로 만든 AI 앱에 "고칠 때마다 돌리는 평가 테스트"를 붙이고 싶을 때. 예: "이 상담 에이전트에 DeepEval 평가를 붙여 줘"라고 하면 질문 몇 개를 하고 시험 파일과 문제 세트를 만든다.

## 왜 이렇게 판단했나

**지켜보기.** DeepEval 자체는 널리 쓰이는 도구지만, 돌릴 때마다 AI 비용이 따로 나가고 앱의 기록과 평가 결과를 회사 클라우드(Confident AI)로 보내도록 이끈다. 스킬에 대한 평도 만든 회사의 글뿐이다.

- DeepEval 저장소는 GitHub 별 약 19,900개, Apache-2.0 라이선스이고, 확인한 날 사흘 전(2026-12-04)에도 고쳐졌다.
- 스킬을 직접 써 본 독립된 글은 찾지 못했다. 검색에 걸린 것은 회사 문서와 플러그인 목록 사이트였다.
- 일하는 순서(시험 문제 만들기 → 돌리기 → 실패 보고 고치기)는 [평가 세트부터 만들기](agent-evals-first.md)와 같은 방향이다. 기본 스킬([/claude-api](claude-api-skill.md)의 build-eval, hillclimb)로도 비슷한 일을 할 수 있어서, DeepEval을 이미 쓰거나 파이썬 테스트로 묶고 싶을 때 더 맞다.

## 조심할 점

- **사용 통계가 나간다.** deepeval 꾸러미 코드에 따르면 기본으로 사용 통계를 PostHog로 보낸다. 끄려면 `DEEPEVAL_TELEMETRY_OPT_OUT=1`을 설정한다. 정확히 무엇을 보내는지는 자세히 확인하지 못했다.
- **AI 비용이 따로 든다.** 채점 기준 대부분과 시험 문제 만들기는 AI 모델을 부른다. 모델 접속 정보(API 키)가 있어야 하고, 돌릴 때마다 비용이 나간다. 고치기를 기본 5번 되풀이하므로 그만큼 늘어난다.
- 파이썬 3.9 이상이 필요하다. 다른 언어로 만든 앱에는 deepeval-otel 쪽만 맞을 수 있다.
- **앱의 기록과 결과가 회사 클라우드로 가도록 이끈다.** 추적 스킬 둘은 처음부터 기록을 Confident AI로 보내려고 만든 것이다. 중심 스킬도 처음 질문(references/intake.md)에서 "무료이고 보고서, 기록, 대시보드를 준다"며 평가 결과를 Confident AI로 보내자고 권하고, 사용자가 "추적", "대시보드" 같은 말을 하면 Confident AI를 켜라고 권하도록 적혀 있다. 고르는 칸에는 "나중에"도 있다. 앱의 입력과 출력에 개인 정보가 있으면, 회사 클라우드로 보내도 되는지 먼저 정하고 답한다. 실제로 보내려면 `deepeval login`이나 API 키가 필요하다.

## 비슷한 것

- [MLflow 스킬](mlflow-skills.md), [Langfuse 스킬](langfuse-skills.md): 같은 일을 다른 도구로 한다.
- [promptfoo](promptfoo.md): 설정 파일 하나로 평가를 돌리는 명령줄 도구. npm으로 까는 도구라 파이썬이 아니어도 된다.

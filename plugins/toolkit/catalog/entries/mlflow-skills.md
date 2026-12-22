---
id: mlflow-skills
name: MLflow 스킬 (mlflow 플러그인)
kind: plugin
categories: [ai-app]
signals: ["package:mlflow", "file:MLproject"]
verdict: watch
evidence: single
summary: 실험 결과와 AI 앱의 모델 호출 기록(추적)을 남기는 공개 소스 도구 MLflow를 클로드가 다루게 해 주는 스킬 묶음. 내 AI 에이전트에 기록 코드를 넣고, 기록을 분석하고, 평가를 돌리고, 고친 뒤 다시 확인하는 과정을 가르친다
install: claude plugin install mlflow@claude-plugins-official
grants: 메시지를 보낼 때마다 스크립트(자동 실행 규칙, 훅)가 돌아, "cost", "session", "evaluat" 같은 글자가 들어 있으면 상관없는 대화에도 MLflow 스킬을 쓰라는 안내를 끼워 넣는다. 평가 스킬이 켜지면 클로드가 묻지 않고 어떤 명령이든 실행하고, 파일을 쓰고, 웹 페이지를 읽는다. 채점 기준 만들기 스킬도 웹 읽기만 빼고 같다. 이 허락은 다음 메시지를 보내면 풀리지만, "평가해 줘" 같은 말에 클로드가 평가 스킬을 알아서 켤 수 있다. AI 채점을 쓰면 모델 비용이 더 든다. 스킬 13개가 생기고, 일부는 MLflow 서버나 Databricks, SageMaker에 연결한다(뒤의 둘은 계정과 비용이 필요하다). MCP 서버 설정은 없다
scope: project
sources:
  - https://github.com/mlflow/skills
  - https://github.com/mlflow/skills/tree/51a42ea2b07fadb45fb34c7cecf0c87edbe05686
  - https://raw.githubusercontent.com/mlflow/skills/51a42ea2b07fadb45fb34c7cecf0c87edbe05686/.claude-plugin/plugin.json
  - https://raw.githubusercontent.com/mlflow/skills/51a42ea2b07fadb45fb34c7cecf0c87edbe05686/hooks/mlflow-suggest-hook.py
  - https://raw.githubusercontent.com/mlflow/skills/51a42ea2b07fadb45fb34c7cecf0c87edbe05686/agent-evaluation/SKILL.md
  - https://raw.githubusercontent.com/mlflow/skills/51a42ea2b07fadb45fb34c7cecf0c87edbe05686/build-a-scorer/SKILL.md
  - https://raw.githubusercontent.com/mlflow/skills/main/.claude-plugin/plugin.json
  - https://code.claude.com/docs/en/skills.md
  - https://github.com/mlflow/mlflow
  - https://www.mlflow.org/blog/evaluating-skills-mlflow
checked: 2026-12-07
---

## 무엇인가

MLflow는 공개 소스 도구로, 원래는 머신러닝 실험(어떤 설정으로 학습했고 점수가 얼마였는지)을 기록하는 데 많이 쓰였다. 지금은 AI 앱 쪽 기능도 크다. 앱이 모델을 부를 때마다 무엇을 넣고 무엇을 받았는지 남기고(이것을 추적이라고 한다), 그 기록을 검색하고, 평가를 돌린다.

이 플러그인은 MLflow 팀이 만든 스킬 묶음이다. 공식 플러그인 목록은 저장소의 특정 커밋(51a42ea, 2026-10-09)을 정해 두었고, 사람들이 실제로 까는 것은 이 판이다. 이 판에는 스킬이 13개 있다.

- 길 안내(mlflow-agent), 처음 설정(mlflow-onboarding), 문서 찾기(searching-mlflow-docs), SageMaker 연결(sagemaker-mlflow)
- 추적 넣기(instrumenting-with-mlflow-tracing): 파이썬, 타입스크립트 앱에 기록 코드를 넣는다
- 기록 찾기(retrieving-mlflow-traces), 기록 하나 분석(analyze-mlflow-trace), 여러 번 주고받은 대화 분석(analyze-mlflow-chat-session), 토큰 사용량·응답 시간 같은 수치 집계(querying-mlflow-metrics)
- 평가(agent-evaluation): 평가용 데이터와 채점 기준을 만들고 평가를 돌린다
- 채점 기준 만들기(build-a-scorer): 무엇을 잘해야 하는지 같이 정하고, 코드 검사나 AI 채점관 중 싼 방법부터 고른다
- 원인 찾기(debug-agent): 남아 있는 기록만 보고 에이전트가 왜 실패했는지 찾는다
- 고치기(fix-agent-issue): 먼저 원인을 찾고, 테스트를 계획하고, 가장 작게 고치고, 기존 동작이 깨지지 않았는지 확인한다

**저장소 최신판(main)은 다르다.** 스킬이 10개로 줄었고 이름도 바뀌었다(mlflow-docs, mlflow-trace-instrumentation, mlflow-evaluation, mlflow-agent-improvement 등). 메시지마다 도는 훅은 최신판에도 있다. 공식 목록이 정한 판이 바뀌기 전까지는 위의 13개가 깔린다.

## 언제 쓰나

이미 MLflow나 Databricks를 쓰는 팀이 AI 에이전트를 만들 때. 예: "이 에이전트가 어제 왜 도구를 안 불렀는지 기록을 보고 고쳐 줘."

## 왜 이렇게 판단했나

**지켜보기.** 만든 곳은 확실하지만, 평은 만든 쪽의 글뿐이고 자동 실행 규칙과 묻지 않고 하는 일이 꽤 넓다.

- MLflow 팀이 관리하고, 저장소 최신판은 확인한 날 나흘 전(2026-12-03)에도 고쳐졌다. GitHub 별은 약 90개로 아직 적다. 라이선스는 Apache-2.0이다.
- 써 본 독립된 글은 찾지 못했다. MLflow 블로그 글(클로드 코드 스킬을 MLflow로 시험하기)은 만든 쪽의 글이다.
- 고치기 스킬의 순서(원인 찾기 → 테스트 계획 → 작게 고치기 → 확인)는 좋은 방법이지만, 기본 스킬([/claude-api](claude-api-skill.md)의 hillclimb)과 겹치는 부분이 있다.

## 조심할 점

- **두 스킬이 켜지면 클로드가 묻지 않고 일한다.** 스킬 파일 맨 위에는 "이 스킬이 켜진 동안 허락 없이 써도 되는 도구" 목록(`allowed-tools`)을 적을 수 있다. 이 판의 agent-evaluation은 `Read, Write, Bash, Grep, Glob, WebFetch`를, build-a-scorer는 `Read, Write, Bash, Grep, Glob`을 적었다. 명령 종류를 좁히지 않았으므로, 그 스킬을 부른 차례에는 어떤 명령이든 실행하고 파일을 쓸 때 확인 창이 뜨지 않는다(agent-evaluation은 웹 읽기도). 공식 문서에 따르면 이 허락은 내가 다음 메시지를 보내면 풀리고, 자동 모드(auto mode)라면 판정 기능이 위험한 명령을 막을 수는 있다. 평가 스킬은 "평가해 줘", "에이전트를 개선해 줘" 같은 말에 클로드가 알아서 켤 수 있으니, 믿는 프로젝트에서만 쓴다.
- **훅이 모든 메시지에 돈다.** 훅 스크립트는 낱말 조각만 보고 판단한다. "span", "evaluat", "latency", "session", "conversation", "cost", "metrics", "dataset", "why did" 같은 흔한 말에도 걸리므로, MLflow와 상관없는 대화에도 "MLflow 스킬을 써라"는 안내가 끼어들 수 있다. 특히 "evaluat"에 걸리면 위의 agent-evaluation 스킬을 권한다. 다른 프로젝트에 방해가 되지 않게 이 플러그인은 MLflow를 쓰는 프로젝트에만 깐다.
- 훅은 파이썬 3으로 돈다. 바깥으로 연결하지는 않는다(스크립트에서 확인).
- 일부 스킬은 Databricks나 AWS SageMaker 연결을 전제로 한다. 각 서비스의 비용과 계정이 필요하다.
- 평가에 AI 채점을 쓰면 그만큼 모델 비용이 든다.

## 비슷한 것

- [DeepEval 스킬](deepeval-skills.md), [Langfuse 스킬](langfuse-skills.md): 같은 일을 다른 도구로 한다.
- 머신러닝 모델 학습과 실험 기록 쪽 MLflow 사용은 데이터 분석·머신러닝 분야 이야기다.

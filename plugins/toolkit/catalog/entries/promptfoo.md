---
id: promptfoo
name: promptfoo (AI 앱을 시험 문제로 채점하는 도구)
kind: tool
categories: [ai-app]
signals: ["package:promptfoo", "file:promptfooconfig.yaml"]
verdict: watch
evidence: multiple
summary: 시험 문제와 채점 기준을 설정 파일에 적어 두고 명령 하나로 AI 앱이나 에이전트를 평가하는 공개 소스 명령줄 도구. Claude Agent SDK로 만든 에이전트도 시험할 수 있다
install: 평가 설정이 있는 프로젝트에서 npm install promptfoo @anthropic-ai/claude-agent-sdk@^0.3.273 (Agent SDK 에이전트를 시험할 때. SDK는 0.3.x 안에서 0.3.273 이상이어야 한다. 일반 클로드 API만 쓸 때는 promptfoo만)
grants: 클로드 코드에 붙는 것은 없다. 내가 실행할 때만 돌고, 시험마다 클로드 API를 불러 비용이 든다(비용 한도는 정하지 않으면 없다). 사용 통계(어떤 명령과 채점 방식을 썼는지)를 기본으로 보내고, 계정에 로그인해 두면 사용자 ID와 이메일도 같이 간다. 프롬프트, 모델 답, 시험 문제, API 키는 보내지 않는다고 문서에 적혀 있다. 끄려면 환경 변수 PROMPTFOO_DISABLE_TELEMETRY를 1로 둔다. npm 꾸러미 저장소에 새 판이 나왔는지도 확인해 알린다(끄려면 환경 변수 PROMPTFOO_DISABLE_UPDATE를 1로 둔다). 에이전트 시험은 기본으로 임시 폴더에서 도구 없이 돌고, 작업 폴더를 지정하면 그 폴더를 읽는다. 파일 쓰기나 명령 실행은 설정에서 켜야 된다
scope: project
sources:
  - https://www.promptfoo.dev/docs/providers/claude-agent-sdk/
  - https://promptfoo.dev/docs/guides/evaluate-coding-agents/
  - https://www.promptfoo.dev/docs/configuration/telemetry/
  - https://dev.to/jonesrussell/build-an-eval-harness-for-184-ai-agent-prompts-with-promptfoo-13ac
  - https://openai.com/index/openai-to-acquire-promptfoo/
checked: 2026-12-07
---

## 무엇인가

promptfoo는 AI 앱을 시험하는 공개 소스 명령줄 도구다. 설정 파일에 "어떤 모델(또는 에이전트)에", "어떤 입력을 넣고", "답을 어떻게 채점할지"를 적고 실행하면 결과 표가 나온다. 채점은 글자 포함 여부, JSON 형식, 직접 짠 자바스크립트, AI 채점관(기준표로 점수 매기기), 비용과 응답 시간 한도 등으로 한다.

클로드와는 두 가지로 쓴다.

- 클로드 API를 직접 부르는 앱의 프롬프트를 시험한다.
- **Claude Agent SDK로 만든 에이전트**를 시험한다. 이름은 `anthropic:claude-agent-sdk`(줄여서 `anthropic:claude-code`)다. 기본으로 임시 폴더에서 도구 없이 돌고, 작업 폴더를 지정하면 읽기 도구(Read, Grep, Glob, LS)만 받는다. 파일 쓰기나 명령 실행은 설정에서 일부러 켜야 한다. 한 번 돌릴 때 쓸 수 있는 최대 비용(`max_budget_usd`)도 정할 수 있다.

## 언제 쓰나

프롬프트나 에이전트를 고칠 때마다 같은 시험을 자동으로 돌리고 싶을 때. 예: 에이전트 설정을 바꾼 뒤 promptfoo의 `eval` 명령으로 시험 30개를 돌려 이전보다 몇 개가 나빠졌는지 본다. npm으로 까는 도구라 파이썬 프로젝트가 아니어도 쓸 수 있다.

## 왜 이렇게 판단했나

**지켜보기.** 써 본 사람의 기록이 있고 문서도 자세하지만, 회사 소유가 바뀌는 중이다.

- 문서에 Claude Agent SDK 연결과 안전 기본값(임시 폴더, 도구 없음, 읽기 전용)이 자세히 적혀 있다. 에이전트 평가 안내서도 "부작용, 도구 권한, 세션 상태"를 일반 프롬프트 평가와 다른 점으로 짚는다.
- jonesrussell의 dev.to 글은 promptfoo로 평가 도구를 직접 만들어 클로드 Haiku 4.5로 돌린 기록이다. 에이전트 프롬프트 3개에 과제를 2개씩 주어 시험 6개 중 5개가 통과했고, 하나는 답이 길이 제한에 잘려 실패했다. 비용은 약 0.05달러였다.
- **OpenAI가 2026-03-09에 promptfoo를 사겠다고 발표했다.** 발표문은 공개 소스를 계속 키우겠다고 했지만, 인수가 마무리됐는지와 그 뒤의 방향은 확인하지 못했다. 클로드 연결 기능이 계속 잘 관리될지 지켜볼 필요가 있다.
- Anthropic의 평가 글은 평가 도구로 Harbor, Braintrust, LangSmith, Langfuse, Arize를 들었고 promptfoo는 언급하지 않았다.

## 조심할 점

- **사용 통계가 기본으로 켜져 있다.** 끄려면 `PROMPTFOO_DISABLE_TELEMETRY=1`. 계정에 로그인해 두면 사용자 ID와 이메일도 같이 간다고 문서에 적혀 있다. 이와 따로, 명령줄 도구가 npm 꾸러미 저장소에 새 판이 있는지 확인하고 있으면 알림을 띄운다. 끄려면 `PROMPTFOO_DISABLE_UPDATE=1`.
- **Agent SDK 판을 맞춘다.** 문서는 SDK를 `@anthropic-ai/claude-agent-sdk@^0.3.273`으로 깔라고 한다. promptfoo가 부를 때 0.3.x 안에서 0.3.273 이상인지 확인한다. SDK는 promptfoo에 들어 있지 않아서 따로 깔아야 한다.
- **에이전트 시험은 비싸고 부작용이 있을 수 있다.** 쓰기 도구를 켜면 시험끼리 파일이 섞일 수 있다. 문서는 시험마다 작업 폴더 복사(`copy_working_dir: true`), 하나씩 돌리기, 컨테이너 사용을 권한다. "작업 폴더 복사는 격리 상자가 아니다"라고도 적었다.
- **권한을 모두 푸는 설정**(`bypassPermissions`)은 따로 `allow_dangerously_skip_permissions: true`를 적어야 켜진다. 켜지 않는다.
- **클로드 구독으로 돌리기**: promptfoo 문서는 로컬 클로드 코드 로그인(월 구독)으로 인증하는 방법도 적었다. 한편 Agent SDK 공식 문서는 미리 허락받지 않은 제3자 제품이 claude.ai 로그인을 쓰게 하는 것을 허용하지 않는다고 적었다. 내 평가에 내 구독을 쓰는 것이 여기에 걸리는지는 확인하지 못했다. 안전하게 API 키를 쓴다.
- 비용 한도(`max_budget_usd`)는 기본값이 없다. 정하지 않으면 한도가 없다.

## 비슷한 것

- [/claude-api](claude-api-skill.md)의 build-eval, hillclimb: 깔 것 없이 클로드가 평가 세트를 만들고 고친다. 반복해서 자동으로 돌리는 틀이 필요하면 promptfoo가 더 맞다.
- [DeepEval 스킬](deepeval-skills.md): 파이썬 테스트 방식의 평가 도구.
- [AI 앱은 평가 세트부터](agent-evals-first.md): 어떤 도구를 쓰든 먼저 알아 둘 방법.

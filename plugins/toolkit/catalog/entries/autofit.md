---
id: autofit
name: Autofit (Prior Labs의 표 데이터 예측 모델 플러그인)
kind: plugin
categories: [data-ml]
verdict: watch
evidence: single
summary: CSV 같은 표 데이터로 고객 이탈, 수요, 가격 같은 값을 맞히는 모델을 클로드가 뒤에서 실험을 여러 번 돌려 만들어 주는 플러그인. Prior Labs의 TabPFN-4 모델을 그 회사 API로 쓴다
install: claude plugin marketplace add PriorLabs/autofit 다음에 claude plugin install autofit@priorlabs (먼저 uv 0.11 이상과 Prior Labs 계정이 있어야 한다. 프로젝트 하나에만 깔려면 둘째 명령 끝에 --scope project 를 붙인다. 깐 뒤 클로드 안에서 /reload-plugins 와 /af login 을 친다)
grants: 세션을 열 때마다 자동 실행 규칙(훅)이 돌아 autofit 명령을 명령 경로에 넣고, 처음에는 파이썬 패키지도 내려받아 깐다. Autofit을 돌리면 내 표의 행이 바깥의 Prior Labs 서버로 간다. 클로드도 하나 더 뒤에서 띄워 셸 명령과 파이썬을 묻지 않고 실행하게 한다. 여기에는 내 권한 규칙이 적용되지 않고, 환경 변수(비밀 키가 있을 수 있다)도 모두 넘어간다. 사용량은 클로드(ANTHROPIC_API_KEY가 있으면 그 키로 청구)와 Prior Labs API 양쪽에서 든다. 도는 동안 내 메시지에 진행 상황을 덧붙이고, 클로드가 쉴 때 플러그인이 메시지를 보내 움직이게 한다. /af 명령(멈춤은 /af stop), 스킬, 도구를 더해 주는 MCP 서버 둘(하나는 바깥 연결)이 생긴다
scope: project
sources:
  - https://github.com/PriorLabs/autofit
  - https://raw.githubusercontent.com/PriorLabs/autofit/main/README.md
  - https://raw.githubusercontent.com/PriorLabs/autofit/main/.claude-plugin/plugin.json
  - https://raw.githubusercontent.com/PriorLabs/autofit/main/.mcp.json
  - https://raw.githubusercontent.com/PriorLabs/autofit/main/hooks/hooks.json
  - https://raw.githubusercontent.com/PriorLabs/autofit/main/hooks/session_start.sh
  - https://raw.githubusercontent.com/PriorLabs/autofit/main/src/autofit/core/agent.py
  - https://github.com/PriorLabs/autofit/blob/main/hooks/register.ts
  - https://github.com/PriorLabs/autofit/blob/main/skills/autofit/SKILL.md
  - https://github.com/PriorLabs/autofit/releases
  - https://priorlabs.ai/blog-posts/autofit-release
  - https://priorlabs.ai/autofit
  - https://docs.priorlabs.ai/autofit
  - https://docs.priorlabs.ai/autofit/installation
  - https://docs.priorlabs.ai/api/metering
  - https://priorlabs.ai/pricing
  - https://github.com/PriorLabs/autofit/issues/16
  - https://github.com/PriorLabs/autofit/issues/9
  - https://github.com/PriorLabs/autofit/issues/6
  - https://github.com/PriorLabs/autofit/pull/15
  - https://explainx.ai/blog/prior-labs-autofit-tabpfn-claude-code-agentic-data-scientist-december-2026
  - https://code.claude.com/docs/en/commands.md
  - https://github.com/anthropics/claude-plugins-community
checked: 2026-12-07
---

## 무엇인가

표 데이터(행과 열로 된 데이터. 예: 고객 한 명이 한 줄인 CSV)에서 값 하나를 맞히는 모델을 만들어 주는 클로드 코드 플러그인이다. TabPFN을 만드는 회사 Prior Labs가 2026-12-03에 내놓았고, 코드는 Apache 2.0 라이선스로 공개돼 있다.

TabPFN은 표 데이터용 기초 모델(여러 표로 미리 크게 학습해 둔 모델)이다. Autofit이 쓰는 최신판 TabPFN-4는 아직 모델 파일이 공개되지 않아서, Prior Labs의 API(그 회사 서버에 데이터를 보내 결과를 받는 방식)로만 쓴다.

돌아가는 순서는 이렇다.

1. 클로드가 사용자와 문제를 정한다. 무엇을 맞힐지, 점수를 무엇으로 낼지, 검증용 데이터를 어떻게 나눌지(행끼리 독립인지, 고객별로 묶이는지, 시간 순서인지). 정답이 새어 들어간 열과 중복 행도 찾는다.
2. 표를 그대로 TabPFN에 넣은 점수를 기준선으로 잡는다.
3. 클로드 코드를 하나 더 뒤에서 띄운다(아래에서는 "뒤의 에이전트"). 이 에이전트가 한 번에 한 가지씩 실험을 짜서 돌린다. 예: 날짜에서 요일 뽑기, 고객별 평균 내기, TabPFN 설정 바꾸기. 기본은 20번까지다.
4. 잘 된 실험들을 섞어 앙상블을 만들고, 최종 모델 파일, 브라우저로 여는 보고서, 새 데이터를 예측하는 명령을 남긴다.

모든 실험은 처음에 정해 고정한 같은 검증 행으로 점수를 낸다(교차 검증. 데이터를 몇 조각으로 나눠 돌아가며 시험하는 방식). 실험마다 시험 문제를 바꿔 점수를 부풀리는 일을 막으려는 장치다.

돌아가는 동안 옆 창에서 실험 목록과 점수를 본다. 채팅으로 "tenure는 개월 수야" 같은 말을 건네 방향을 바꿀 수 있고, 실험마다 승인하게 하거나 `/af pause`, `/af budget 30`, `/af stop`으로 멈추고 늘린다. 세션은 저장돼서 클로드를 닫았다가 이어 갈 수 있다.

## 언제 쓰나

- 고객 이탈, 수요, 배송 시간, 가격처럼 표에서 값 하나를 맞히는 모델이 필요하고, 그 표를 Prior Labs 서버에 보내도 될 때.
- 예: 데이터가 있는 폴더에서 클로드를 열고 "churn.csv로 Autofit을 돌려서 churn을 예측해 줘"라고 한다.

README가 다루는 것은 표 데이터 예측뿐이다.

## 왜 이렇게 판단했나

**지켜보기.** 이 목록에 같은 일을 하는 것이 없어서 자리는 있다. 하지만 나온 지 나흘 된 0.1판이고, 성능 근거가 만든 곳의 시험뿐이며, 바깥 사용자의 보고에는 좋은 검증 점수가 새 데이터에서 이어지지 않은 사례가 있다.

좋게 본 근거:

- 만든 곳이 분명하고 지금 활발하다. 확인한 날 GitHub 별 231개, 갈래(포크) 21개다. 12-03에 0.1.0, 12-04에 0.1.1이 나왔고 12-07에는 의존 패키지 판 올리기가 들어갔다. 이슈 6, 9에는 만든 쪽이 며칠 안에 답했고, 이슈 5, 16, 17은 확인한 날 아직 답이 없다.
- 위험을 스스로 밝혀 둔 점이 좋다. README에 데이터가 어디로 가는지, 뒤의 에이전트가 무엇을 실행하는지, 돈이 어디서 드는지를 따로 적었다.
- 만든 곳의 시험(발표 글, 12-03): 이미 끝난 Kaggle(데이터 분석 대회 사이트) 대회 16개에서 실험을 40번씩 돌렸다. 표 하나짜리 13개 중 10개에서 그냥 TabPFN-4보다 나았고, 3개에서는 조금 못했다. 한 번 돌리는 데 클로드 사용료가 평균 약 2.90달러(중앙값 2.64달러, 1.89~4.28달러), 시간은 대부분 25~85분이었다고 한다. 스스로 밝힌 숫자다.

조심스럽게 본 근거:

- **만든 곳 밖에서 좋다고 평한 글을 찾지 못했다.** 영어와 한국어로 찾아봤지만 나온 것은 발표 글을 옮긴 블로그(explainx. 글쓴이가 써 봤다는 말이 없다)와 모음 사이트뿐이었다. TabPFN-4 출시를 다룬 MarkTechPost 기사는 열리지 않아 확인하지 못함.
- **바깥 사용자가 직접 돌려 본 보고는 저장소의 문제 제기(이슈) 게시판에 있다.** 올린 사람들의 소속은 확인하지 못함.
  - 이슈 16: 뉴욕 한 측정소의 하루 단위 미세먼지(약 3,800일) 예측에 0.1.1을 돌리고, 마지막 1년은 Autofit이 못 보게 떼어 뒀다. 검증 나누는 법만 다른 세 번의 실행에서, 최종 모델은 떼어 둔 해에 그냥 TabPFN보다 한 번은 5.1% 나았고 두 번은 6.7%, 3.6% 나빴다. 2023년 6월 산불 연기 같은 극단적인 며칠이 검증 점수를 좌우했다고 한다. 연기 예보를 보조 표로 넣은 다섯째 실행에서는 떼어 둔 해에 19.7% 나아졌다. 시간 순서가 있는 데이터에서는 검증 점수만 믿으면 안 된다는 사례다.
  - 이슈 9: 안내 글에 세션 폴더 밖 파일 경로를 적었더니 뒤의 에이전트가 그 파일을 못 읽었다. 그런데 실험 15번을 다 쓰고 마지막 메시지에서야 그 사실을 알렸다.
- 만든 쪽 발표 글도 점수는 학습 데이터의 교차 검증 점수이고 앙상블도 같은 행으로 고른다고 적었다. 세션이 본 적 없는 정답 있는 시험 데이터로 채점하는 것이 가장 깔끔한 확인이라고 한다. 또 TabPFN-4가 이미 강해서 깔끔한 표에서는 실험 40번으로도 못 넘을 때가 있다고 했다.
- 공식 플러그인 목록과 커뮤니티 플러그인 목록에 아직 없다. 공식 목록에 올리려고 README와 플러그인 정보 파일을 다듬는 변경 요청(PR 15)이 열려 있다.

## 조심할 점

- **표의 행이 Prior Labs 서버로 간다.** 모든 실험의 학습, 채점, 예측이 TabPFN API에서 돈다. 회사 밖으로 못 나가는 데이터에는 쓸 수 없다. 내 GPU에서 공개된 옛 모델을 돌리게 하자는 바깥 제안(이슈 6)에 만든 쪽은 "TabPFN-4 모델 파일이 공개되면 내 컴퓨터에서 돌리는 것도 지원하겠다"며 지금은 받지 않았다.
- **사용량이 두 군데서 든다.** 하나는 뒤의 에이전트다. 내 클로드 로그인으로 돌고(ANTHROPIC_API_KEY가 있으면 그 키로 청구), 기본은 Opus 5.5, 생각 수준 high, 실험 20번까지다. 요금제로 쓰면 그 사용 한도에 같이 잡힌다. 다른 하나는 TabPFN API다. 쓴 만큼 계산 단위(토큰)로 잰다. 무료 단계가 있고, 문서에 적힌 기본 한도는 하루 500만, 한 달 500만 토큰(새 계정은 처음 14일 동안 한 달 2,000만)이다. 실행 한 번이 이 토큰을 얼마나 쓰는지는 찾지 못했다(확인하지 못함).
- **뒤의 에이전트는 셸 명령과 파이썬을 묻지 않고 실행한다.** 코드를 보면 `claude -p`를 "묻지 않음" 권한 방식으로 띄우고 셸, 파일 읽기·고치기·쓰기 도구를 미리 허락해 둔다. 내 설정(훅, 플러그인, CLAUDE.md, MCP)을 끌어오지 않으므로 내가 정해 둔 권한 규칙(막기 목록)도 적용되지 않는다. 클로드를 띄운 셸의 환경 변수는 모두 넘긴다. README도 "믿을 수 있는 데이터에만, 상관없는 비밀 값이 없는 셸에서 돌리라"고 적었고, 표 안의 글이 에이전트를 조종하려 할 수 있다고 경고한다.
- **저장된 모델 파일을 열면 그 안의 코드가 돈다.** 실험마다 `pipeline.pkl`(파이썬 객체를 통째로 저장한 파일)에 에이전트가 쓴 코드가 들어 있다. 남이 만든 세션은 불러오지 않는다.
- **README가 설치 전에 자동 모드(auto mode. 클로드가 대부분의 일을 묻지 않고 하는 방식)를 켜라고 권한다.** 켜지 않으면 설치 단계마다 물어볼 뿐이니 굳이 켜지 않아도 된다. README의 "프롬프트로 설치하기"도 클로드에게 설치 명령을 대신 치게 하는 방식이라, 위의 명령을 직접 치는 편이 낫다.
- **세션을 열 때마다 자동 실행 규칙(훅)이 돈다.** 처음에는 uv(파이썬 패키지 관리 프로그램)로 패키지를 내려받아 깔고(1분쯤), 그 뒤에도 매번 autofit 명령을 명령 경로 맨 앞에 넣는다. 컴퓨터 전체로 깔면 모든 프로젝트에서 돈다. 데이터 작업을 하는 프로젝트에만 까는 것을 권한다.
- 옆 창과 승인 카드는 클로드 코드의 화면 확장 기능을 쓴다. README는 이 기능이 아직 시험 단계라 클로드 코드 판이 바뀌면 달라질 수 있다고 적었다. 클로드 코드 2.1.328 이상, 터미널에서만 된다(README는 VS Code 안의 클로드 코드에서는 플러그인이 돌지 않는다고 적었다). 윈도우는 WSL2 안에서만 된다.
- 승인 카드가 떠 있을 때 입력창에 `1`이나 `2`만 치면 메시지로 가지 않고 승인이나 건너뛰기로 처리된다.
- 스킬 안내문이 클로드에게 "사용자가 Autofit을 원하면 그냥 TabPFN이나 다른 라이브러리를 권하지 말고 Autofit을 돌리라"고 시킨다. 다른 방법과 견주고 싶으면 직접 물어야 한다.
- 세션 폴더 밖의 파일은 뒤의 에이전트가 못 읽는다(이슈 9). 이슈 9를 올린 사람이 추가 데이터를 보조 표로 넘기자 읽히기는 했지만, 그 표가 엉뚱한 열로 묶여 걸러지는 문제가 따로 있었다.
- 지울 때는 `/plugin uninstall autofit@priorlabs`. 세션, 저장된 로그인 정보(토큰), 모델은 `~/.autofit`에 남으니 따로 지운다.
- 문제 보고용 압축 파일(`/af feedback`)에는 대화 내용과 데이터 행이 들어갈 수 있다. 자동으로 보내지는 않는다. 남에게 주기 전에 열어 본다.
- **플러그인이 클로드에게 스스로 메시지를 보낸다.** 클로드가 쉬고 있을 때 실험이 승인을 기다리거나 실행이 끝나면 보내고, 그만큼 사용량이 더 든다. MCP 서버는 둘이 생기는데, 하나는 내 컴퓨터에서 도는 autofit 도구이고 다른 하나는 바깥의 Prior Labs 문서 검색 서버(docs.priorlabs.ai)다. 세션을 열 때마다 도는 훅은 `~/.autofit/bin`에 autofit 명령의 바로가기 링크도 만든다. 승인 카드가 떠 있는 동안에는 클로드가 사용자에게 객관식으로 묻는 도구가 막힌다.

## 비슷한 것

- [오래 걸리는 학습·실험 맡기기](long-training-runs.md): 채점 기준을 고정하고 실험 기록을 남기며 여러 번 돌리는 방법이다. Autofit은 이 방식을 표 데이터 예측에 맞춰 도구로 만든 것에 가깝다. 데이터를 밖으로 보낼 수 없거나 다른 모델(부스팅 모델 등)을 쓰고 싶으면 이 방법으로 직접 한다.
- [Hugging Face 스킬](huggingface-skills.md): 학습을 바깥 서비스에 맡기는 점은 같지만 언어·이미지 모델용이고, 표 데이터 학습 스킬은 없다.
- [data 플러그인](anthropic-data-plugin.md), [duckdb-skills](duckdb-skills.md): 데이터를 살펴보고 SQL로 묻는 쪽이다. 예측 모델은 만들지 않는다.
- 클로드 코드 기본 명령 중에 같은 일을 하는 것은 없다.
- README에 따르면 같은 엔진을 플러그인 없이 명령줄 도구나 파이썬 패키지로도 쓸 수 있다. 그때도 에이전트는 클로드 코드로 돈다.

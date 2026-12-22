---
id: anthropic-data-plugin
name: data (Anthropic의 데이터 분석 플러그인)
kind: plugin
categories: [data-ml]
verdict: try
evidence: official
summary: 데이터 살펴보기, SQL 쓰기, 그림 그리기, 대시보드 만들기, 내보내기 전 검증을 정해진 절차대로 하게 하는 Anthropic의 스킬 묶음. 주로 Cowork(Anthropic의 데스크톱 앱)용으로 만들었고 클로드 코드에서도 쓸 수 있다
start: 처음 받은 표나 CSV 파일을 주고 explore-data로 훑어 달라고 한다. 이어서 analyze로 질문하고, 남에게 보내기 전에 validate-data로 숫자를 점검한다
install: claude plugin marketplace add anthropics/knowledge-work-plugins 다음에 claude plugin install data@knowledge-work-plugins
grants: 스킬 10개가 생기고, 그 설명이 대화마다 클로드가 읽는 글에 더해진다. 바깥 서비스에 잇는 MCP 서버(클로드에 도구를 더해 주는 프로그램) 설정 8개도 같이 들어온다(BigQuery, Snowflake, Databricks, Hex, Definite, Atlassian, Amplitude 둘). 로그인하기 전에는 연결되지 않는다고 하지만, 다른 앱(Cowork)에서 써 본 글에 나온 말이고 클로드 코드에서 어떻게 보이는지는 확인하지 못함. 스킬 하나(data-context-extractor)는 데이터 창고(Snowflake, BigQuery 등)의 표 구조를 훑고, 회사 전용 분석 스킬 파일을 새로 만들거나 이미 있는 것을 고쳐 쓴다. 자동 실행 규칙(훅)은 저장소에서 보이지 않았다
scope: project
sources:
  - https://raw.githubusercontent.com/anthropics/knowledge-work-plugins/main/data/README.md
  - https://github.com/anthropics/knowledge-work-plugins/tree/main/data/skills
  - https://raw.githubusercontent.com/anthropics/knowledge-work-plugins/main/data/.mcp.json
  - https://raw.githubusercontent.com/anthropics/knowledge-work-plugins/main/data/CONNECTORS.md
  - https://raw.githubusercontent.com/anthropics/knowledge-work-plugins/main/data/skills/data-context-extractor/SKILL.md
  - https://github.com/anthropics/knowledge-work-plugins
  - https://github.com/anthropics/knowledge-work-plugins/activity
  - https://www.datacamp.com/tutorial/claude-cowork-plugins
  - https://code.claude.com/docs/en/commands.md
  - https://code.claude.com/docs/en/skills.md
  - https://github.com/anthropics/claude-plugins-official
checked: 2026-12-07
---

## 무엇인가

Anthropic이 직접 만든 플러그인이다. 데이터 분석가가 하는 일을 단계별 스킬(작업 안내문)로 담았다. README는 "주로 Cowork(Anthropic의 데스크톱 앱)용이고 클로드 코드에서도 동작한다"고 소개한다.

저장소의 스킬 폴더는 열 개다. 일곱은 일을 시키는 것이고, 나머지 셋은 이름으로 보면 배경 지식이다.

- `explore-data`: 처음 보는 표나 파일의 모양, 품질(빈 값 등), 경향을 훑는다.
- `analyze`: 데이터에 대한 질문에 답한다. 간단한 조회부터 긴 분석까지.
- `write-query`: 쓰는 데이터베이스 종류에 맞춰 SQL을 쓴다.
- `create-viz`: 파이썬으로 그림을 그린다.
- `build-dashboard`: 거르기 기능이 있는 HTML 대시보드를 만든다.
- `validate-data`: 남에게 보내기 전에 방법, 정확성, 치우침을 점검한다.
- `data-context-extractor`: 회사마다 다른 데이터 지식("고객"이 정확히 무엇을 뜻하는지, 지표 계산법, 자주 쓰는 표)을 분석가에게 물어서, 그 회사 전용 분석 스킬을 만들어 준다. 이미 만든 스킬에 내용을 더하는 모드도 있다. 배경 지식이 아니라 파일을 새로 쓰는 스킬이다.
- 배경 지식: `sql-queries`, `data-visualization`, `statistical-analysis`.

README는 "명령 6개와 스킬 6개"라고 소개하는데 지금 폴더 구성과 이름이 조금 다르다. 클로드 코드에서 정확히 어떤 이름으로 불리는지는 확인하지 못함.

데이터 창고(Snowflake, BigQuery 등)에 연결하지 않아도 쓸 수 있다. 그때는 CSV나 엑셀 파일을 주거나, 클로드가 써 준 SQL을 사람이 돌려서 결과를 붙여 넣는다.

## 언제 쓰나

- SQL과 표 분석이 주된 일일 때. 예: 처음 받은 표를 `explore-data`로 훑고, `write-query`로 주간 매출 질의를 쓰고, `validate-data`로 숫자를 점검한 뒤 공유한다.
- 모델 학습보다는 "숫자를 뽑아 보고서로 만드는" 쪽에 맞는다. 학습과 실험 관리 기능은 없다.

## 왜 이렇게 판단했나

**써 볼 만함.** Anthropic이 만들었고 훅 없이 안내문과 연결 설정뿐이며, 써 본 글도 좋게 평했다. 다만 그 글은 Cowork에서 써 본 것이다. 클로드 코드에서 써 본 기록은 찾지 못했다.

좋게 본 근거:

- Anthropic이 만들었다. 훅 없이 안내문과 연결 설정뿐이다.
- DataCamp의 글(Tim Lu, 2026-10-06)이 직접 깔아서 돌려 봤다. 시험용 SQLite 데이터베이스에 `write-query`를 써 보니, 손으로 짧게 쓴 질의는 순매출을 약 30% 부풀렸는데 플러그인이 쓴 질의는 할인과 주문 상태를 제대로 걸렀다고 한다. "내가 손으로 쳤을 것보다 길고, 그 길어진 부분에 값어치가 있다"고 평했다.

조심스럽게 본 근거:

- 써 본 글이 그 하나이고, 직접 만든 작은 시험용 데이터베이스였다. 실제 데이터 창고에서 돌린 기록은 아니다.
- 그 글도 결과는 스킬의 안내와 사용자가 준 표 구조에 달려 있고, 그림을 믿기 전에 질의를 읽어 보라고 한다.
- 기본 기능과 겹친다. 그림과 대시보드 디자인은 기본 스킬 `/dataviz`가 이미 다룬다. 스킬 없이도 클로드는 SQL과 판다스 코드를 쓴다.
- 저장소 별은 37,693개이고, 마지막으로 코드가 올라온 날은 2026-12-05다(저장소 활동 페이지 기준. 기본 가지의 마지막 커밋은 2026-12-03). 관리는 되고 있다.

## 조심할 점

- **이름이 겹친다.** 공식 플러그인 목록(`claude-plugins-official`)에도 `data`라는 플러그인이 있는데, 그것은 Astronomer가 만든 다른 것(Airflow라는 데이터 작업 예약 도구용)이다. Anthropic 것은 `data@knowledge-work-plugins`로 깐다.
- **쓰지 않는 서비스의 연결 설정까지 같이 들어온다.** Amplitude는 제품 사용 기록을 분석하는 서비스라 분석과 관련은 있지만 안 쓰는 사람에게는 필요 없고, Atlassian(Jira, Confluence)은 일감 관리 도구라 분석과 직접 상관이 없다. 로그인하지 않으면 연결되지 않는다고 하지만(Cowork에서 써 본 글 기준), 클로드 코드에서 이 항목들이 어떻게 보이는지는 확인하지 못함.
- Snowflake와 Databricks 항목은 주소가 비어 있다. 쓰려면 직접 채워야 한다.
- 데이터베이스에 연결할 때는 읽기 전용 계정을 쓴다. 써 본 글도 같은 것을 권한다. 자세한 것은 [읽기 전용 계정으로 잇기](db-readonly-connection.md).
- 스킬 열 개의 설명이 대화마다 클로드가 읽는 글에 더해진다.

## 비슷한 것

- 기본 스킬 `/dataviz`: 그림 종류 고르기, 색 정하기, 색맹이 봐도 구분되는지 검사까지 해 주는 기본 기능. 그림이 목적이면 이것으로 충분할 수 있다.
- [duckdb-skills](duckdb-skills.md): 파일을 실제로 여는 도구 쪽. 이 플러그인은 절차 쪽이라 같이 쓸 수 있다.

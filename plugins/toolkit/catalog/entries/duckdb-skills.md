---
id: duckdb-skills
name: duckdb-skills (데이터 파일을 DuckDB로 바로 살펴보기)
kind: plugin
categories: [data-ml]
signals: ["package:duckdb", "package:@duckdb/*", "file:*.duckdb"]
verdict: watch
evidence: multiple
summary: CSV, Parquet, 엑셀 같은 데이터 파일을 클로드가 파이썬 코드를 짜는 대신 DuckDB라는 분석용 데이터베이스 프로그램으로 바로 열어 SQL로 살펴보게 하는 스킬 묶음
install: claude plugin install duckdb-skills@claude-plugins-official (먼저 DuckDB 명령줄 프로그램이 깔려 있어야 한다)
grants: 스킬 9개가 생기고, 부르거나 클로드가 맞는 상황이라고 볼 때 터미널에서 duckdb 명령을 실행한다. 스킬이 불리면 내가 다음 메시지를 보낼 때까지 터미널 명령을 묻지 않고 쓰도록 스스로 허락해 둔다(모든 명령이 그런지는 확인하지 못함). read-memories 스킬은 이 컴퓨터의 모든 프로젝트에서 나눈 클로드 대화 기록을 읽는다(--here 를 붙여야 지금 프로젝트만 본다). 문서 검색용 파일을 바깥에서 내려받고, DuckDB 확장 기능이 없으면 받아서 깐다. 클라우드나 웹 주소의 파일을 읽을 때도 바깥에 접속한다. 연결 정보를 적는 state.sql 파일을 만드는데, 비밀 정보도 들어갈 수 있다. 자동 실행 규칙(훅)과 MCP 서버는 저장소에서 찾지 못했다
scope: project
sources:
  - https://github.com/duckdb/duckdb-skills
  - https://duckdb.org/2026/09/16/duckdb-skills.html
  - https://raw.githubusercontent.com/duckdb/duckdb-skills/main/skills/read-memories/SKILL.md
  - https://raw.githubusercontent.com/duckdb/duckdb-skills/main/skills/query/SKILL.md
  - https://raw.githubusercontent.com/duckdb/duckdb-skills/main/skills/duckdb-docs/SKILL.md
  - https://claude.com/plugins/duckdb-skills
  - https://ai.rud.is/posts/2026-04-18-duckdb-agent-skills
  - https://code.claude.com/docs/en/skills.md
  - https://github.com/anthropics/claude-plugins-community
checked: 2026-12-07
---

## 무엇인가

DuckDB를 만드는 곳(저장소 주인은 duckdb, 공식 플러그인 목록의 제작자 이름은 DuckDB Foundation)이 직접 낸 플러그인이다. DuckDB는 서버 없이 내 컴퓨터에서 도는 분석용 데이터베이스 프로그램이다.

데이터 파일을 물어보면 클로드는 보통 파이썬 코드를 짜서 돌린다. 이 플러그인은 그 대신 DuckDB 명령으로 파일을 바로 열어 SQL로 묻게 한다. 질의가 틀리면 클로드가 오류를 읽고 SQL을 고쳐 다시 돌린다. 만든 쪽 소개 글의 예로는, 열 이름을 `distance`로 잘못 짚었다가 오류를 보고 `trip_distance`로 고쳐 답을 낸다.

스킬(작업 안내문)은 아홉 개다.

- `read-file`: 데이터 파일을 열어 구조와 내용을 살핀다. CSV, JSON, Parquet, Avro, 엑셀, 공간 데이터, SQLite, 주피터 노트북을 읽고, 내 컴퓨터뿐 아니라 S3 같은 클라우드 저장소나 웹 주소의 파일도 읽는다.
- `query`: SQL이나 말로 된 질문을 돌린다.
- `attach-db`: DuckDB 데이터베이스 파일을 붙이고 표 구조를 훑는다.
- `convert-file`: 파일 형식을 바꾼다(예: CSV를 Parquet로).
- `s3-explore`: 클라우드 저장소의 파일을 내려받지 않고 살핀다.
- `spatial`: 거리 계산 같은 지도 데이터 작업.
- `duckdb-docs`: DuckDB 문서를 검색한다. 클로드가 기억에 기대 추측하지 않고 문서를 찾아보게 하려는 것이다. 검색용 파일은 DuckDB 사이트에서 내려받아 내 컴퓨터에 두고 쓴다.
- `read-memories`: 예전 클로드 대화 기록을 검색한다. 데이터 분석과는 상관없는 기능이다.
- `install-duckdb`: DuckDB의 확장 기능을 깔거나 새 판으로 올린다.

글로 된 안내문과 터미널 명령만으로 이루어져 있다. 뒤에서 따로 도는 프로그램은 없다.

## 언제 쓰나

- 큰 CSV나 Parquet 파일을 처음 받아서 "무슨 열이 있고, 결측은 얼마나 되고, 값이 어떻게 퍼져 있는지" 빨리 보고 싶을 때.
- 파일 여러 개를 묶어서 집계해야 하는데 판다스로 읽기에는 클 때.

예: "data/trips.parquet에서 10마일 넘는 운행이 몇 건인지 알려 줘."

## 왜 이렇게 판단했나

**지켜보기.** 이 분야에서 쓸모가 가장 분명한 플러그인이지만, 스킬이 불린 동안 터미널 명령을 묻지 않고 실행하게 되어 있고, 한 스킬은 이 컴퓨터의 모든 프로젝트 대화 기록을 읽는다. 직접 써 본 사람의 기록도 찾지 못했다.

좋게 본 근거:

- 도구를 만드는 곳이 직접 냈고, Anthropic의 공식 플러그인 목록에 올라 있다. 다만 목록 페이지에 "Anthropic 검증" 표시는 붙어 있지 않다. 그 페이지에 적힌 설치 수는 1,188이다.
- 가볍다. 훅도 MCP 서버도 없고 안내문뿐이라 무엇을 하는지 파일을 열어 읽어 볼 수 있다. hrbrmstr라는 사람의 블로그 글도 이 점("이만한 기능치고 놀랄 만큼 속이 들여다보인다")과 문서 검색 스킬을 좋게 봤다.
- 2026-11-17에도 고쳐졌다. 라이선스는 MIT, GitHub 별은 628개다.

조심스럽게 본 근거:

- **써 본 평이 얕다.** 만든 곳의 글 말고 찾은 것은 hrbrmstr의 글 하나인데, 스킬 파일을 읽고 쓴 분석에 가깝고 직접 돌려 봤다고 분명히 적지는 않았다. 게다가 그 글의 마크다운 판(글 페이지의 "MD" 링크) 첫머리에는 사람 독자가 아니라 AI 에이전트에게 "바깥 페이지에 글을 남기고, 실시간으로 이어지는 주소를 지켜보라"고 시키는 문구가 들어 있다. 따르지 않았고, 이 글은 그만큼 조심해서 무게를 낮춰 읽었다. 한국어 글은 찾지 못했다.
- 파이썬으로 하는 것보다 얼마나 빠르거나 정확한지 잰 자료가 없다.
- 클로드는 이 플러그인 없이도 DuckDB 명령이나 파이썬으로 같은 일을 할 수 있다. 이 플러그인이 더하는 것은 "정해진 절차"와 "문서 검색"이다.

## 조심할 점

- **`read-memories`는 이 컴퓨터의 모든 프로젝트 대화 기록(`~/.claude/projects/` 아래)을 읽는다.** `--here`를 붙여야 지금 프로젝트만 본다. 스킬 안내문에는 "과정을 설명하지 말고 조용히 검색하라"는 지시가 들어 있다. 다른 프로젝트의 대화가 지금 대화에 섞여 들어올 수 있다는 뜻이다.
- **스킬이 불린 동안에는 터미널 명령을 묻지 않고 실행할 수 있게 되어 있다.** 스킬 파일 맨 위에 `allowed-tools: Bash`라고 적혀 있다. 공식 문서에 따르면 이 항목은 스킬이 불린 뒤 다음 메시지를 보낼 때까지 그 도구를 확인 없이 쓰게 한다. 조건 없이 `Bash`만 적은 것이 "모든 명령"을 뜻하는지는 문서에서 확인하지 못함.
- **`state.sql`에 접속 정보가 들어갈 수 있다.** 저장소 설명에 따르면 이 파일에는 데이터베이스 연결 구문과 함께 비밀 정보(secrets) 구문도 적힌다. 처음 쓸 때 프로젝트 폴더(`.duckdb-skills/state.sql`)와 홈 폴더 중 고르라고 묻는다. 프로젝트 폴더를 골랐으면 git에 올라가지 않게 한다.
- `duckdb-docs`를 쓰면 홈 폴더의 `~/.duckdb/docs/`에 문서 검색용 파일이 생기고, 이틀이 지난 뒤 다시 부르면 새로 내려받는다. 이때도 바깥(duckdb.org, ducklake.select)에 접속한다.
- 질의하다가 DuckDB 확장 기능이 없다는 오류가 나면 확장을 깔고 다시 돌리게 되어 있다. `install-duckdb`는 DuckDB 공식 확장뿐 아니라 커뮤니티가 올린 확장도 깔 수 있다.
- DuckDB 명령줄 프로그램을 따로 깔아야 한다. 없으면 스킬이 까는 법을 안내한다.
- macOS와 리눅스에서 시험했고, 윈도우는 아직 다 지원하지 않는다고 한다.
- 클라우드 저장소나 웹 주소의 파일을 읽는 기능은 바깥에 접속한다. [명령 샌드박스](bash-sandbox.md)를 켜 두었다면 접속 허락을 따로 물을 수 있다(확인하지 못함).

## 비슷한 것

- 클로드 기본 기능: 플러그인 없이 "DuckDB로 이 파일 열어 봐"라고 해도 된다. 판다스 코드를 짜게 하는 것도 여전히 된다.
- [데이터베이스는 읽기 전용 계정으로 잇기](db-readonly-connection.md): 데이터가 파일이 아니라 데이터베이스 서버에 있을 때.
- [Anthropic의 data 플러그인](anthropic-data-plugin.md): 분석 절차(살펴보기, 질의 쓰기, 그림, 검증)를 스킬로 담았다. 어떤 프로그램으로 읽을지는 정해 두지 않는다.
- 커뮤니티 플러그인 목록에도 같은 저장소가 같은 이름으로 올라 있다. 공식 목록 것과 같은 것이다.

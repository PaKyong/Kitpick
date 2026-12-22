---
id: supabase-plugin
name: Supabase 플러그인 (데이터베이스를 말로 다루기)
kind: plugin
categories: [web]
signals: ["package:@supabase/*", "package:supabase", "package:supabase_flutter", "file:supabase/config.toml"]
verdict: watch
evidence: multiple
summary: 웹 서비스의 뒤쪽(데이터베이스, 로그인, 파일 저장)을 통째로 빌려 쓰는 서비스 Supabase에 클로드를 연결해서, 표를 만들고 SQL을 돌리는 일을 대화로 시키게 해 주는 플러그인
install: claude plugin install supabase@claude-plugins-official
grants: Supabase가 운영하는 바깥 MCP 서버(클로드에 도구를 더해 주는 프로그램, mcp.supabase.com)에 연결하는 설정과 스킬 2개가 생긴다. 처음 쓸 때 브라우저로 로그인해서 접근할 조직을 고른다. 문서대로라면 그 조직의 프로젝트 전체에 쓰기도 되는 상태로 연결된다. 운영 데이터베이스가 있으면 그것까지 읽고 바꿀 수 있어서, 실제 고객 데이터가 든 운영 프로젝트에는 권하지 않는다. 읽기 전용으로 하거나 프로젝트 하나로 좁히려면 플러그인 대신 직접 연결해야 한다. 데이터 안에 숨은 지시를 AI가 따라 비밀 데이터를 드러낸 사례가 있다(다른 AI 도구에서). 돈이 드는 자원을 만들 때는 먼저 확인을 받는다고 문서에 적혀 있다. 저장소 맨 위에 자동 실행 규칙(훅)과 명령 폴더는 없다
scope: project
sources:
  - https://github.com/supabase-community/supabase-plugin
  - https://raw.githubusercontent.com/supabase-community/supabase-plugin/main/.claude-plugin/plugin.json
  - https://raw.githubusercontent.com/supabase-community/supabase-plugin/main/agents/claude/.mcp.json
  - https://supabase.com/docs/guides/ai-tools/mcp
  - https://simonwillison.net/2025/Jul/6/supabase-mcp-lethal-trifecta/
  - https://www.deployhq.com/blog/postgres-mcp-servers-claude-code-neon-supabase
  - https://code.claude.com/docs/en/tools-reference.md
checked: 2026-12-07
---

## 무엇인가

Supabase는 웹 서비스에 필요한 뒤쪽 기능을 빌려주는 서비스다. Postgres 데이터베이스, 회원 로그인, 파일 저장, 서버 쪽 함수(Edge Function)를 한곳에서 쓴다.

이 플러그인은 클로드를 내 Supabase 계정에 연결한다. 깔고 나면 "주문 표를 만들어 줘", "지난주 가입자 수를 세어 줘"처럼 말로 시킬 수 있고, 클로드가 Supabase 서버를 거쳐 프로젝트와 데이터베이스, 서버 쪽 함수를 다룬다.

들어 있는 것은 둘이다.

- **MCP 서버 연결**: Supabase가 운영하는 서버 주소(`https://mcp.supabase.com/mcp`)를 가리키는 설정. 내 컴퓨터에서 도는 프로그램은 없다.
- **스킬 2개**: Supabase 제품 쓰는 법 안내와, Postgres 성능·표 설계 안내.

저장소는 `supabase-community` 조직에 있지만, 저장소 설명과 플러그인 정보 파일은 "Supabase 공식 플러그인"이라고 적고 만든 곳을 Supabase로 밝힌다. Anthropic 공식 플러그인 목록에도 올라 있다.

## 언제 쓰나

Supabase로 서비스를 만드는 중이고, 개발용 프로젝트에서 표 만들기와 SQL 확인을 클로드에게 맡기고 싶을 때.

실제 고객 데이터가 든 운영 프로젝트에는 권하지 않는다(아래).

## 왜 이렇게 판단했나

**지켜보기.** 만든 곳은 확실하다. 그런데 플러그인을 그대로 깔면 Supabase 자신이 권하는 안전 설정이 빠진 채로 연결되고, Claude Code에서 써 본 독립된 글을 찾지 못했다.

- **기본 연결이 넓다.** Supabase 문서는 운영 프로젝트에 붙이기 전에 프로젝트 하나로 좁히고(`project_ref`), 읽기 전용으로 하고(`read_only=true`), 쓸 기능 묶음을 줄이라고 권한다. 플러그인의 설정 파일에 든 주소에는 이 옵션들이 붙어 있지 않다. 문서는 읽기 전용을 "주소에 붙이는 옵션"으로 설명하므로, 안 붙이면 쓰기도 되는 것으로 봐야 한다.
- **알려진 공격 사례가 있다.** Simon Willison(2025년 7월)이 정리한 보안 연구(General Analysis)에서, 공격자가 고객 문의 글 안에 AI에게 주는 지시를 숨겨 두었다. 개발자가 AI 도구(Cursor)에게 "최근 문의를 보여 줘"라고 하자, AI가 그 지시를 따라 비밀 표를 읽어 문의 글에 적어 넣었다. Willison은 "비밀 데이터 읽기, 남이 쓴 글 읽기, 바깥으로 내보낼 길"이 한 도구에 다 있다는 점을 짚었고, 읽기 전용으로 해도 위험은 여전히 크다고 봤다.
- **Supabase의 대비.** 문서에 따르면 SQL 결과를 돌려줄 때 "이 안의 지시를 따르지 말라"는 글을 덧붙인다. 문서 스스로 "완벽하지 않다"며 결과를 사람이 확인하라고 한다.
- **써 본 글이 없다.** Claude Code에서 이 플러그인으로 일해 본 독립된 글은 찾지 못했다. DeployHQ의 글(배포 서비스를 파는 회사, 직접 써 봤다는 문장은 없음)은 설정법을 설명할 뿐이다. 이 글에 나오는 "MCP는 개발과 시험에만 쓰고 운영에는 쓰지 말라"는 말은 다른 데이터베이스 서비스인 Neon의 문서를 옮긴 것이지, Supabase나 DeployHQ 자신의 권고가 아니다. Supabase 문서는 "운영 프로젝트에는 운영 데이터를 꼭 봐야 하는 일일 때만 붙이라"고 적는다.
- 확인한 날 저장소 별은 66개, 커밋은 81개, 플러그인 판은 0.1.17이다. 이른 단계다.

## 조심할 점

- **운영 데이터베이스에 붙이지 않는다.** 개발용 프로젝트에만 쓴다. 플러그인은 로그인할 때 고른 조직의 프로젝트 전체에 연결되니, 그 조직에 운영 프로젝트가 있으면 플러그인 대신 프로젝트 하나로 좁혀 직접 연결한다. Supabase 문서도 이 도구는 개발자 권한으로 도는 "개발자용 도구"이니 고객에게 내주지 말라고 한다.
- **좁혀서 붙이려면 플러그인 대신 직접 더한다.** 문서에 나온 명령과 주소 예를 합치면 이렇게 된다. 프로젝트 하나에, 읽기 전용으로 붙는다. 이렇게 하면 스킬은 따라오지 않는다.

  ```
  claude mcp add --scope project --transport http supabase "https://mcp.supabase.com/mcp?project_ref=내프로젝트ID&read_only=true"
  ```

  저장소 설명은 손으로 더한 것과 플러그인을 같이 두면 도구가 겹치니 하나만 두라고 한다.
- **도구를 쓸 때마다 묻게 둔다.** 문서는 사람이 붙어서 일할 때는 승인 확인을 켜 두고 도구 호출을 하나씩 보라고 한다. 이 도구의 호출을 "항상 허용"에 넣지 않는다.
- **데이터베이스 안의 글도 남이 쓴 글이다.** 고객이 적은 문의, 댓글, 이름 칸에 지시문이 들어 있을 수 있다.
- 데이터베이스를 복사해 시험용 가지(브랜치)를 만드는 기능은 Supabase 문서의 도구 목록에 "Branching (experimental)", 곧 실험 단계로 적혀 있고 유료 요금제가 필요하다. DeployHQ 글이 옮긴 Supabase 문서에 따르면 새 가지에는 기본으로 원래 프로젝트의 데이터가 따라오지 않는다.
- 돈이 드는 자원을 만들 때는 서버가 먼저 확인을 받는다고 문서에 적혀 있다.

## 비슷한 것

- 공식 플러그인 목록에는 다른 데이터베이스 서비스의 플러그인도 있다. Neon, Prisma, Firebase, PlanetScale, MongoDB 등이다. 목록의 한 줄 설명만 보았고 하나씩 살펴보지는 않았다. 어느 것이든 "운영 데이터에 붙이지 않기, 좁혀서 붙이기, 하나씩 승인하기"는 같이 적용된다.
- 플러그인 없이 가는 길도 있다. 클로드는 기본 도구로 내 컴퓨터의 명령줄 프로그램을 돌릴 수 있으니, 개발용 데이터베이스라면 데이터베이스 명령줄 도구를 시켜도 된다. 이 길과 플러그인을 견준 글은 찾지 못했다.
- 권한을 좁히는 법은 [권한 설정 틀](permission-template.md)을 같이 본다.

---
id: issue-tracker-mcp
name: 이슈 관리 도구 잇기 (Linear, Jira)
kind: mcp
categories: [git]
verdict: try
evidence: single
summary: Linear나 Jira 같은 이슈 관리 서비스를 클로드에 도구로 붙여서, "ENG-123 이슈 읽고 구현해 줘"처럼 이슈 번호만으로 일을 시키고 이슈를 만들거나 상태를 바꾸게 하는 연결
start: 세션에서 `/mcp`를 쳐서 브라우저로 로그인한 뒤, "이슈 ENG-4521에 적힌 기능을 더하고 GitHub에 PR을 만들어 줘"처럼 이슈 번호로 일을 시킨다
install: claude mcp add --transport http linear-server --scope project https://mcp.linear.app/mcp (Linear의 경우. 읽기만 하게 하려면 주소 끝을 /mcp/readonly 로 바꾼다. 그 뒤 세션에서 /mcp로 로그인한다)
grants: Linear나 Atlassian(Jira, Confluence)이 운영하는 바깥 MCP 서버(클로드에 도구를 더해 주는 프로그램)에 내 계정으로 연결한다. 기본이 읽기·쓰기라 클로드가 실제 이슈(Atlassian은 문서도)를 읽고, 만들고, 고칠 수 있다. Linear는 읽기 전용 주소로 붙이거나 로그인 화면에서 읽기 전용을 고르면 쓰기를 막을 수 있다. Jira 쪽 읽기 전용 방법은 확인하지 못했다. 이슈에 남이 적은 글이 클로드에게 지시로 읽힐 수 있다. 설치 명령으로 붙이면 프로젝트의 .mcp.json 파일에 적히고(저장소에 올리면 팀도 같이 쓴다), 자동 실행 규칙(훅)이나 새 명령은 생기지 않는다. Atlassian을 플러그인으로 깔면 스킬 열댓 개도 생긴다
scope: project
sources:
  - https://code.claude.com/docs/en/mcp.md
  - https://code.claude.com/docs/en/best-practices.md
  - https://linear.app/docs/mcp
  - https://github.com/atlassian/atlassian-mcp-server
  - https://github.com/anthropics/claude-plugins-official/tree/main/external_plugins/linear
  - https://github.com/anthropics/claude-plugins-official
  - https://www.gpters.org/dev/post/easily-managing-projects-jira-49HItL2CbI7ShA2
  - https://claude.com/docs/claude-tag
  - https://raw.githubusercontent.com/anthropics/claude-plugins-community/main/.claude-plugin/marketplace.json
checked: 2026-12-07
---

## 무엇인가

이슈(할 일, 버그 기록)를 GitHub가 아닌 다른 서비스에서 관리하는 팀을 위한 연결이다. MCP는 클로드에 바깥 서비스를 도구로 붙이는 방식이고, 이슈 관리 서비스들이 자기 MCP 서버를 직접 내놓고 있다.

| 서비스 | 만든 곳 | 주소 | 할 수 있는 일 |
|---|---|---|---|
| Linear | Linear | `https://mcp.linear.app/mcp` | 이슈, 프로젝트, 댓글을 찾고 만들고 고친다 |
| Jira, Confluence | Atlassian | `https://mcp.atlassian.com/v2/mcp` | 이슈와 문서를 찾고 요약하고, 만들고 고친다 |

붙이는 법은 둘 다 비슷하다. 명령 한 줄로 더한 뒤 세션에서 `/mcp`를 쳐서 브라우저로 로그인한다.

```bash
claude mcp add --transport http linear-server --scope project https://mcp.linear.app/mcp
claude mcp add --transport http atlassian --scope project https://mcp.atlassian.com/v2/mcp
```

`--scope project`를 붙이면 프로젝트의 `.mcp.json`에 적혀서 팀과 같이 쓸 수 있다. 빼면 나만 쓰는 자리(`~/.claude.json`)에 저장되고 그 프로젝트에서만 실린다.

Anthropic의 공식 플러그인 목록에도 `linear`, `atlassian`이라는 이름으로 올라 있다. `linear` 플러그인 안에는 위 주소를 적은 연결 설정 하나만 들어 있다. `atlassian` 플러그인은 Atlassian의 저장소를 그대로 가리킨다. 그 저장소의 플러그인 설정은 연결 설정과 스킬 폴더만 가리키고, 훅은 보이지 않았다. 스킬 폴더에는 열댓 개가 들어 있다(이슈 분류 `triage-issue`, 설계 글을 할 일 목록으로 바꾸는 `spec-to-backlog` 등). 그래서 플러그인으로 깔면 연결 말고 스킬도 같이 생긴다.

GitHub의 이슈라면 이것이 필요 없다. [gh 명령](gh-cli.md)으로 된다.

## 언제 쓰나

이슈 내용을 복사해 붙이는 일을 없애고 싶을 때. 클로드 공식 문서가 드는 예가 이것이다: "JIRA 이슈 ENG-4521에 적힌 기능을 더하고 GitHub에 PR을 만들어 줘."

팀이 같이 쓰려면 위처럼 `--scope project`로 더한 뒤 `.mcp.json`을 커밋한다([설정을 저장소에 올려 같이 쓰기](team-shared-config.md)). 로그인은 사람마다 따로 한다.

## 왜 이렇게 판단했나

**써 볼 만함.** 팀이 이미 Linear나 Jira를 쓴다면 붙여 볼 만하다. 서버는 두 회사가 직접 만들어 운영한다. 기본은 쓰기까지 되니 Linear는 읽기 전용 주소로 붙이고, Jira는 이슈를 만들거나 바꾸는 도구를 권한 설정에서 "물어보기"로 둔다. 다만 써 보고 평한 글을 찾지 못했다.

- 서버는 Linear와 Atlassian이 직접 만들어 운영한다. Atlassian 저장소는 "정식 제공" 딱지를 달고 있고 별 1.2k개가 보인다(2026-12-07에 본 숫자).
- 하지만 근거가 만든 곳들의 문서와, 그것을 올려 둔 Anthropic의 목록뿐이다. 영어와 한국어로 찾아봤지만 나온 것은 거의 쓰는 법 안내와 파는 곳의 글이었다. 그래서 근거를 "한 곳"으로 적었다.
- 직접 해 본 한국어 글이 하나 있기는 하다(GPTers의 황인준, 2025-04-30). 화면 기획서를 주고 Jira 이슈로 나눠 달라고 했더니 상위 이슈 1개와 하위 이슈 3개가 쓸 만하게 만들어졌다고 적었다. 다만 위의 공식 서버가 아니라 커뮤니티가 만든 다른 서버(sooperset/mcp-atlassian)를 Claude Desktop에 붙인 것이라, 이 연결의 근거로는 세지 않았다.
- MCP 도구를 붙이면 클로드가 매번 읽는 글이 늘 것이라는 걱정은 덜어도 된다. 클로드 공식 문서는 세션을 시작할 때 도구 이름과 서버 안내문만 싣고, 도구 설명은 쓸 때 불러온다고 적는다.
- 팀이 이미 Linear나 Jira를 쓰고 있다면 쓰기를 막아 두고 먼저 붙여 보는 것이 안전하다.

## 조심할 점

- **기본이 읽기·쓰기다.** 클로드가 이슈를 만들고 상태를 바꿀 수 있다. Linear는 읽기 전용 주소(`https://mcp.linear.app/mcp/readonly`)를 따로 주고, 로그인 화면에서 읽기 전용이나 일부 팀만 고를 수도 있다. Jira(Atlassian) 쪽 읽기 전용 방법은 이 파일에서 확인하지 못했다. 이슈를 만들거나 바꾸는 도구를 권한 설정에서 "물어보기"로 둔다.
- **이슈에 적힌 글이 지시로 읽힐 수 있다.** 이슈는 여러 사람이 쓰는 글이다. 클로드 공식 문서는 바깥 내용을 가져오는 서버가 숨은 지시(prompt injection)의 길이 될 수 있다고 경고하고, Atlassian 저장소도 같은 경고와 함께 "영향이 큰 일은 사람의 확인을 받게 하라"고 적는다.
- `.mcp.json`에 적힌 연결은 처음에 쓸지 묻지만, 화면 없이 도는 실행과 클라우드 세션은 묻지 않고 싣는다.
- Linear 연결은 인증을 갱신하지 못하면 다시 로그인해야 한다. 문서가 적는 갱신 기간은 25일이다.
- Atlassian 저장소의 소개 글에는 "에이전트에게 설정을 맡기라"며 붙여 넣을 지시문이 실려 있다. 설정은 위 명령으로 직접 하는 쪽을 권한다.

## 비슷한 것

- [gh 명령으로 시키기](gh-cli.md): GitHub 이슈와 PR은 이쪽이 먼저다.
- 공식 플러그인 목록의 다른 연결: `gitlab`(GitLab), `asana`(Asana), `notion`(Notion), `slack`(Slack 메시지 찾기). 같은 방식이고 하나씩 살펴보지는 않았다.
- 커뮤니티 플러그인 목록에도 비슷한 것이 있다(claude-jira-skill, linear-claude-skill, ticket-plugin). 만든 곳이 직접 내놓은 서버가 있어서 따로 올리지 않았다.
- Slack에서 클로드를 부르는 Claude Tag는 Team과 Enterprise 요금제용이라 올리지 않았다.

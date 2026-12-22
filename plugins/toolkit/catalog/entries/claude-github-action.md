---
id: claude-github-action
name: GitHub에서 @claude 부르기 (Claude Code GitHub Actions)
kind: tool
categories: [git]
verdict: watch
evidence: multiple
summary: GitHub의 변경 요청(PR)이나 이슈 댓글에 @claude라고 쓰면 GitHub 서버에서 클로드가 돌아 코드를 읽고, 고치고, 커밋을 올리게 하는 Anthropic의 공식 연결
install: 클로드 코드 세션에서 /install-github-app (저장소 관리자 권한과 gh 로그인이 필요하다)
grants: GitHub에 Claude 앱을 깔아 코드·이슈·PR 읽기·쓰기를 비롯해 이 기능에 필요한 것보다 넓은 권한을 준다. 저장소의 비밀값 칸에 인증 값(API 키나 구독 토큰)을 넣고, 자동 작업 파일(GitHub 서버에서 언제 무엇을 돌릴지 적은 파일) 둘이 든 PR을 만든다. 그 PR을 합치면 켜진다. claude.yml은 저장소 쓰기 권한이 있는 사람이 @claude를 부를 때마다 돌고, claude-code-review.yml은 PR이 열리거나 고쳐질 때마다 부르지 않아도 돈다(원하지 않으면 설치할 때 뺀다). 남이 쓴 이슈·PR 글에 숨은 지시가 클로드를 움직일 수 있어, 모르는 사람이 글을 올릴 수 있는 저장소는 위험하다. 돌 때마다 클로드 사용량과 GitHub Actions 실행 시간이 나간다
scope: project
sources:
  - https://code.claude.com/docs/en/github-actions.md
  - https://github.com/anthropics/claude-code-action
  - https://github.com/anthropics/claude-code-action/blob/main/docs/security.md
  - https://www.microsoft.com/en-us/security/blog/2026/06/05/securing-ci-cd-in-agentic-world-claude-code-github-action-case/
  - https://thenextweb.com/news/claude-code-github-action-prompt-injection-flaw
  - https://techopsguy.pages.dev/blog/learnings-from-using-claude-for-pr-reviews
  - https://daleseo.com/claude-code-action/
checked: 2026-12-07
---

## 무엇인가

내 컴퓨터가 아니라 **GitHub 안에서** 클로드를 부르는 방법이다. GitHub Actions는 GitHub가 저장소의 일(테스트, 배포 등)을 자기 서버에서 대신 돌려 주는 기능이고, 여기에 클로드 코드를 얹은 것이 `anthropics/claude-code-action`이다.

쓰는 모습은 이렇다. 이슈나 PR 댓글에 적는다.

```
@claude 이 이슈에 적힌 대로 기능을 구현해 줘
@claude 사용자 화면의 TypeError를 고쳐 줘
```

클로드가 같은 이슈나 PR에 댓글로 답하고, 일하는 동안 그 댓글을 고쳐 가며 진행 상황을 알린다. 코드를 고치면 브랜치에 커밋을 올린다.

두 가지로 돈다.

- **불러야 도는 방식**: 작업 파일에 지시를 적지 않으면 `@claude`가 나올 때만 움직인다.
- **자동으로 도는 방식**: 작업 파일에 지시(`prompt`)를 적으면 PR이 열릴 때처럼 정해 둔 때마다 돈다. 정해진 시간마다 돌리는 것은 목록의 [예약 실행](scheduled-runs.md)에 있다.

설치는 `/install-github-app`이 이끌어 준다. 브라우저에서 Claude GitHub 앱을 깔고, 넣을 작업 파일과 인증 방법(API 키 또는 구독 토큰)을 고르면, 작업 파일이 든 PR을 만들어 준다. 그 PR을 합치면 켜진다.

작업 파일은 둘이 골라진 채로 나온다. 하나는 `@claude`에 답하는 것이고, 하나는 PR이 열리거나 고쳐질 때마다 **부르지 않아도** 검토를 돌리는 것이다. 자동 검토를 원하지 않으면 설치할 때 그쪽을 뺀다.

## 언제 쓰나

여럿이 GitHub에서 일하고, 터미널을 열지 않고도 PR이나 이슈에서 바로 클로드에게 시키고 싶을 때. 예: 검토하다가 "@claude 이 함수에 테스트를 더해 줘"라고 댓글을 단다.

혼자 쓰는 저장소라면 내 컴퓨터의 클로드에게 시키는 것과 다를 것이 적다.

## 왜 이렇게 판단했나

**지켜보기.** 시험판을 지나 v1이 된 공식 도구지만, 돈이 두 군데서 나가고 보안에서 챙길 것이 많다. 팀 저장소에서 필요가 분명할 때 켠다.

- Anthropic이 직접 만들어 관리한다. 저장소에 별 10.2k개, 열린 문제 제기 498개가 보인다(2026-12-07에 본 숫자). 지금은 `@v1`이고 예전 시험판(`@beta`)에서 옮기는 안내가 공식 문서에 있다.
- 직접 써 본 글은 하나 찾았다. Tech Ops Guy 블로그(2026-03-01)는 PR 검토에 썼다. 글쓴이와 다른 세션이 검토하면 놓친 것을 잡고, 검토 기록이 PR에 남는 점을 좋게 봤다. 대신 GitHub 서버에서 준비하는 시간 때문에 내 컴퓨터에서 하는 것보다 느리다고 적었다. 고치기를 자동으로 되풀이할 때는 다섯 번에서 끊고 사람을 부르게 했다. 글에 실린 예시 작업 파일에는 PR마다 한 번에 하나만 돌게 묶는 설정이 들어 있다(글로 따로 권하지는 않았다).
- 달레 서의 글(daleseo.com, 2026-02-04)은 설치 안내다. 써 봤다는 말은 없다. "작업 파일은 만들어 주지만 그 뒤 관리는 개발자의 몫"이라는 주의를 여기서 가져왔다.
- 2026년에 약점이 두 번 보고돼 고쳐졌고, 같은 수법의 실제 사고도 한 번 있었다.
  - **약점 1** (GMO Flatt Security의 RyotaK, 1월에 Anthropic에 알림): 이슈에 숨긴 지시로 실행 환경의 값을 빼내 저장소 쓰기 권한까지 얻을 수 있었다. 이름이 `[bot]`으로 끝나는 앱을 믿어 주던 점과, 쓰기 권한 없는 사람도 부를 수 있게 한 예시 작업 파일이 길이었다. 위험도 점수(CVSS) 7.8, claude-code-action v1.0.94에서 고쳐졌다(The Next Web, 2026-06-04). 이 약점 자체가 악용됐다는 말은 글에 없다.
  - **실제 사고** (같은 글): 2월에 Cline이라는 프로젝트가 claude-code-action으로 돌리던 이슈 분류 작업이 이슈 제목에 숨긴 지시에 당했다. npm 배포 토큰을 도둑맞았고, 허락 없는 `cline@2.3.0`이 배포됐다. 내려지기까지 약 8시간 동안 개발자 컴퓨터 4,000대쯤에 다른 AI 에이전트가 깔렸다고 글이 적는다.
  - **약점 2** (Microsoft, 2026-06-05): 숨긴 지시로 클로드가 실행 환경 파일을 읽게 해 API 키를 드러낼 수 있었다. 클로드 코드 2.1.128에서 고쳐졌다.
- 약점은 고쳐졌지만, "남이 쓴 글을 읽는 AI가 비밀값을 쥐고 있다"는 구조는 그대로다. 그래서 추천이 아니라 지켜보기로 뒀다.

## 조심할 점

- **돈이 두 군데서 나간다.** GitHub Actions 실행 시간과 클로드 사용량이다. API 키로 인증하면 API 요금으로, 구독 토큰으로 인증하면 구독 사용량으로 나간다. `--max-turns`로 한 번에 도는 횟수를 막고, 작업에 시간 제한을 건다.
- **앱 권한이 넓다.** Claude GitHub 앱은 다른 클로드 기능과 같이 쓰는 앱이라, 이 기능에 필요한 것(코드·이슈·PR 읽기·쓰기)보다 많은 권한을 한꺼번에 받는다. GitHub는 일부만 고르게 해 주지 않는다. 줄이려면 권한 셋만 가진 앱을 직접 만든다.
- **모르는 사람이 이슈나 PR을 올릴 수 있는 저장소가 가장 위험하다.** 위의 실제 사고가 이 경우다. 이슈나 PR이 열릴 때 자동으로 도는 작업(이슈 분류, 자동 검토)은 남이 쓴 글을 그대로 읽는다. Microsoft는 한 작업에 "믿지 못할 입력, 비밀값, 바깥으로 내보내거나 상태를 바꾸는 힘" 셋을 함께 주지 말라고 권한다. 그런 작업에는 배포 토큰 같은 비밀값을 두지 않고, 토큰마다 권한을 가장 좁게 준다.
- **부를 수 있는 사람을 넓히지 않는다.** 기본은 저장소 쓰기 권한이 있는 사람만 부를 수 있고, 봇은 막혀 있다. 이것을 푸는 설정(`allowed_non_write_users`)을 보안 문서가 "큰 보안 위험"이라고 적는다. 위의 두 사고 모두 쓰기 권한 없는 사람이나 봇이 부를 수 있게 열어 둔 경우와 얽혀 있었다.
- **바깥 사람이 쓴 글에 숨은 지시가 있을 수 있다.** 보안 문서는 믿지 못할 내용에 클로드를 부를 때 숨겨진 글을 조심하고, 바깥 기여자의 글은 원문을 확인하라고 적는다.
- **비밀값은 GitHub의 비밀 저장소에만 둔다.** 작업 파일에 직접 적지 않는다.
- 클로드가 올린 커밋에는 기본으로 서명이 없다.
- 공식 소개는 "이슈를 PR로 바꾼다"고 하지만, 저장소의 보안 문서는 "PR을 자동으로 만들지 않고, 만드는 링크를 준다"고 적는다. 말이 엇갈린다. 보안 문서 쪽이 더 자세해서 그쪽을 따랐다.
- github.com 저장소에서만 `/install-github-app`이 된다. 저장소 관리자여야 한다.

## 비슷한 것

- 기본 명령 [`/ship`과 `/steward`](ship-command.md): 내 컴퓨터의 세션이 내 PR을 돌본다. 작업 파일도 앱도 필요 없다.
- Code Review(Claude Ship의 하나): 작업 파일 없이 PR마다 자동으로 검토한다. Team과 Enterprise 요금제용이다. 검토 쪽은 코드 품질 분야에서 다룬다.
- [예약 실행](scheduled-runs.md): 같은 도구를 정해진 시간마다 돌리는 법.
- GitLab은 따로 GitLab CI/CD 안내가 공식 문서에 있다. 읽어 보지는 않았다.

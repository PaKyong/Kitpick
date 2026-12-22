---
id: frontend-design
name: frontend-design (화면이 AI 티가 덜 나게 디자인 잡기)
kind: plugin
categories: [web]
verdict: recommended
evidence: multiple
summary: 클로드가 만드는 화면이 어디서 본 듯한 "AI가 만든 티"가 덜 나게 디자인 방향을 잡아 주는 스킬
start: 따로 할 것은 없다. 웹사이트나 앱 화면을 만들어 달라고 하면 클로드가 알아서 읽는다. 누가 볼 화면인지, 어떤 분위기인지 같이 말해 준다
install: claude plugin install frontend-design@claude-plugins-official
grants: 스킬 하나가 생긴다. 화면을 만드는 작업이면 클로드가 알아서 읽는다. 자동으로 도는 프로그램이나 바깥 연결은 없다
scope: project
sources:
  - https://github.com/anthropics/claude-plugins-official/tree/main/plugins/frontend-design
  - https://thomas-wiegold.com/blog/claude-code-frontend-design-plugin/
  - https://paddo.dev/blog/claude-code-plugins-frontend-design/
  - https://tessl.io/registry/skills/github/anthropics/claude-plugins-official/frontend-design/review
checked: 2026-12-04
---

## 무엇인가

Anthropic이 만든 디자인 안내문(스킬) 하나짜리 플러그인이다. 70줄쯤 되는 글 파일이 전부다.

AI에게 웹 화면을 만들라고 하면 비슷비슷한 결과가 나오기 쉽다. 보라색 그라데이션, 둥근 카드, 늘 같은 글꼴 같은 것이다. 이 스킬은 코드를 쓰기 전에 분위기와 방향을 먼저 정하게 하고, 글꼴, 색, 여백, 움직임을 의도를 갖고 고르게 한다.

화면을 만드는 작업이면 클로드가 알아서 이 스킬을 읽는다. 따로 부를 필요가 없다.

## 언제 쓰나

웹사이트, 소개 페이지, 앱 화면을 새로 만들 때. "빵집 홈페이지 만들어 줘"처럼 디자인을 클로드에게 맡길 때 차이가 난다.

이미 정해진 디자인 규칙(회사 디자인 시스템)을 따라야 하는 프로젝트에는 덜 맞는다.

## 왜 이렇게 판단했나

**추천.** 독립된 글 여러 곳이 실제로 나아진다고 하고, 깔아서 잃을 것이 거의 없다.

- 써 본 사람의 글 두 곳이 같은 결론이다. "마법은 아니고 글 파일 하나지만, 결과물의 바닥을 확실히 올려 준다", "실제로 나아진다".
- 스킬 품질을 자동으로 매기는 사이트의 점수는 75점이다. 사람이 아니라 프로그램이 매긴 것이라 참고만 했다.
- 해커뉴스 댓글도 대체로 좋다.
- 관리되고 있다. 스킬 글이 2026년 6월과 9월에 고쳐졌다.
- 자동으로 도는 것이 없고 바깥 연결도 없다. 화면 작업이 아니면 아무 일도 하지 않는다.

## 조심할 점

- **새로운 "뻔한 디자인"으로 모인다.** 흔한 글꼴 하나를 피하게 하면 다른 글꼴 하나로 쏠린다는 지적이 있다.
- **과감한 쪽으로 기운다.** 차분한 화면을 원하면 그렇게 말해 줘야 한다.
- **페이지끼리 맞춰 주지 않는다.** 색과 글꼴 규칙을 기억해 두는 기능이 없어서, 여러 페이지를 만들면 따로 놀 수 있다. 규칙을 프로젝트의 CLAUDE.md에 적어 두면 줄일 수 있다.
- 요청이 막연하면 결과도 막연하다. 누가 볼 화면인지, 어떤 분위기인지 말해 주는 것이 여전히 중요하다.

## 비슷한 것

- [Hallmark](hallmark.md): 같은 일을 훨씬 큰 규모로 하는 스킬이라 하나만 두는 편이 낫다. 검사 프로그램과 검토 에이전트가 붙는 대신 시간과 사용량이 더 든다.

설치 범위를 프로젝트로 권한 것은 화면을 만드는 프로젝트에서만 쓸모가 있어서다.

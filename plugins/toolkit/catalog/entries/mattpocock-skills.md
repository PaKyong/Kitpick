---
id: mattpocock-skills
name: Matt Pocock의 스킬 묶음 (grill-me 등)
kind: plugin
categories: [planning]
verdict: watch
evidence: multiple
summary: 만들기 전에 클로드가 계획의 빈틈을 끝까지 캐묻게 하는 스킬(grill-me)을 비롯해, 요구사항 문서와 작업 표 만들기까지 이어지는 개발 스킬 27개 묶음
install: claude plugin install mattpocock-skills@claude-plugins-official
grants: 스킬 27개가 생기고, 그중 11개(테스트 먼저 쓰기, 검토 등)는 부르지 않아도 클로드가 스스로 쓸 수 있다. to-spec, to-tickets, wayfinder 스킬은 이슈 저장소(GitHub 이슈 등)에 문서와 작업 표를 올려, 공개 저장소라면 남에게 보인다. grill-with-docs는 용어 풀이와 설계 기록 파일을 고친다. 설정 스킬을 돌리면 CLAUDE.md에 구역을 더하고 docs/agents/ 아래에 파일을 만든다(쓰기 전에 초안을 보여 준다고 되어 있다). 이슈 저장소에 라벨을 만들거나 git 원격 주소를 연결할 수도 있는데, 이때 따로 묻는 단계는 적혀 있지 않다. 캐묻기(grill-me)는 대화 공간을 많이 쓴다. 자동 실행 규칙(훅)과 MCP 설정은 없다
scope: user
sources:
  - https://github.com/mattpocock/skills
  - https://raw.githubusercontent.com/mattpocock/skills/main/.claude-plugin/plugin.json
  - https://raw.githubusercontent.com/mattpocock/skills/main/skills/engineering/setup-matt-pocock-skills/SKILL.md
  - https://raw.githubusercontent.com/mattpocock/skills/main/skills/productivity/grilling/SKILL.md
  - https://gabrielvrl.github.io/top-claude-code-skills
  - https://www.questionpro.com/engineering/engineering/developer%20tools/ai%20&%20machine%20learning/stop-asking-claude-to-agree-with-you/
checked: 2026-12-07
---

## 무엇인가

Matt Pocock이라는 개발자가 자기가 쓰는 스킬(작업 안내문)을 묶어 공개한 플러그인이다. Anthropic의 공식 플러그인 목록에도 올라 있다. 스킬은 27개이고, 기획과 설계에 쓰는 것은 다음과 같다.

- **grill-me**: 계획이나 설계를 말해 주고 부르면 클로드가 캐묻는다. 정할 것들을 가지치기 그림처럼 펼쳐 놓고, 앞의 결정이 끝나야 물을 수 있는 것은 다음 차례로 미룬다. 질문마다 클로드가 권하는 답을 같이 붙여서 "응"이라고만 해도 넘어갈 수 있다. 코드를 보면 알 수 있는 사실은 묻지 않고 스스로 찾는다. 서로 이해가 맞았다고 사람이 확인하기 전에는 만들지 않는다.
- **grill-with-docs**: 캐묻기를 하면서 용어 풀이 파일(`GLOSSARY.md`)과 설계 결정 기록(왜 이렇게 정했는지 남기는 짧은 문서, ADR)도 같이 고친다.
- **to-spec**: 지금까지의 대화를 요구사항 문서로 만들어 이슈 저장소(GitHub 이슈 등)에 올린다.
- **to-tickets**: 계획이나 요구사항 문서를 작업 표 여러 장으로 나누고, 무엇이 무엇을 막는지 잇는다.
- **wayfinder**: 큰 일을 "정해야 할 결정" 단위의 표로 나눠 이슈 저장소에 둔다.
- **prototype**: 설계에서 헷갈리는 점을 버릴 코드로 만들어 보고 답을 얻는다.

나머지는 테스트 먼저 쓰기, 오류 찾기, 검토, 다음 세션에 넘길 글 쓰기 같은 스킬이다.

## 언제 쓰나

할 일은 대충 정했는데 구멍이 있을 것 같을 때. 예: "작업 공간별로 요금 한도를 두려고 해"라고 계획을 말하고 `/grill-me`를 부르면, "한도를 쓰는 도중에 넘으면 어떻게 되나" 같은 것을 물어 온다.

## 왜 이렇게 판단했나

**지켜보기.** 써 본 글 둘이 모두 좋다고 하고 깔아도 자동으로 도는 것이 없지만, 이미 추천한 것과 겹치고 나쁜 점을 다룬 글을 찾지 못했다.

- 써 본 글 1(Gabriel Varela): 복잡한 기능을 만들기 전에 계획을 말하고 `/grill-me`를 부르는 것을 매일 쓰는 스킬로 꼽았다. 큰 설계 결정에는 grill-with-docs를 쓴다고 한다. 나쁜 점은 적지 않았다.
- 써 본 글 2(Akash Karyakarte, QuestionPro 개발 블로그): 요금 한도 기능을 두고 써 보니, 사용 도중 한도를 넘었을 때의 동작을 정하지 않았다는 것을 코드를 쓰기 전에 알게 됐다고 한다. 캐묻기, 요구사항 문서, 작업 표 순서로 이어 쓰는 방법을 적었다.
- 저장소에서 직접 확인한 것: 훅과 MCP 설정이 없다. 스킬은 글로 된 안내문뿐이다. 최근에도 고쳐진다(마지막 변경 2026-12-06, 최신 판 1.3.2). GitHub 별은 약 34만 개다(2026-12-07에 본 숫자).
- 추천으로 올리지 않은 이유: 캐묻기는 목록의 [superpowers](superpowers.md)가 이미 하는 일이고, 기본 기능만으로 하는 [인터뷰](spec-interview.md)도 있다. 두 글 모두 나쁜 점을 따로 다루지 않았다. 캐묻기가 얼마나 오래 걸리는지, 작은 일에 방해가 되는지를 다룬 글은 찾지 못했다.

얼마나 좋아지는지를 숫자로 잰 자료는 찾지 못했다.

## 조심할 점

- **스킬 이름이 바뀌어 왔다.** 위 블로그에는 `to-prd`, `to-issues`라는 이름이 나오는데 지금 저장소에는 `to-spec`, `to-tickets`가 있다. 옛 글의 명령을 그대로 치면 없을 수 있다.
- **바깥에 글을 올리는 스킬이 있다.** to-spec과 to-tickets는 이슈 저장소에 문서와 작업 표를 만든다. 공개 저장소라면 남에게 보인다.
- **설정 스킬은 파일을 고친다.** `/setup-matt-pocock-skills`는 이슈 저장소 종류, 라벨, 문서 위치를 묻고 나서 `CLAUDE.md`(없으면 `AGENTS.md`)에 "Agent skills" 구역을 더하고 `docs/agents/` 아래 파일을 쓴다. 쓰기 전에 초안을 보여 준다고 되어 있다. 라벨을 만들 때와 git 원격 주소를 잇는 때에는 따로 묻는 단계가 적혀 있지 않다.
- **캐묻기는 대화 공간을 많이 쓴다.** 써 본 글 2가 적은 점이다. 그래서 곁가지 일은 다른 세션으로 넘기라고 권한다.
- 27개가 한꺼번에 깔린다. 저장소 설명에 따르면 그중 11개는 클로드가 스스로 부를 수 있게 되어 있다. 캐묻기의 바탕 스킬, 용어 정리, 코드 구조 안내뿐 아니라 시험용 코드 만들기(prototype), 테스트 먼저 쓰기(tdd), 검토(code-review), 변경 요청 글 쓰기(pr), 오류 찾기, 조사 같은 것도 여기에 든다. 나머지 16개는 사람이 이름을 쳐야 돈다.
- 플러그인 정보에 적힌 홈페이지는 만든 사람의 뉴스레터 가입 페이지다.

## 비슷한 것

- [superpowers](superpowers.md): 질문부터 하고 설계 문서를 쓰는 점이 같다. superpowers는 세션을 시작할 때마다 안내문을 끼워 넣어 늘 그렇게 일하게 한다. mattpocock-skills는 끼워 넣는 글이 없고, 스킬 27개 중 11개만 클로드가 스스로 부를 수 있다. 둘 다 깔면 테스트 먼저 쓰기와 검토 스킬까지 겹친다.
- [인터뷰로 요구사항 정리하기](spec-interview.md): 깔지 않고 한 문장으로 시키는 방법. 먼저 이것으로 해 본다.
- [feature-dev](feature-dev.md): 질문에 더해 설계안 비교와 구현, 검토까지 한 번에 이어 간다.
- to-tickets가 하는 "작업으로 나누기"는 기본 명령 `/batch`와 목적이 일부 겹친다. `/batch`는 나눈 뒤 바로 일꾼들에게 맡기고, to-tickets는 이슈 저장소에 표로 남긴다.

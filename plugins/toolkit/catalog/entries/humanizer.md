---
id: humanizer
name: Humanizer (AI가 쓴 티가 나는 글 고치기)
kind: plugin
categories: [docs]
verdict: watch
evidence: single
summary: "단순한 X가 아니라 Y다", "곰곰이 생각해 볼 일이다" 같은 AI 글 버릇 26가지를 찾아, 내용은 되도록 그대로 두고 사람이 쓴 것처럼 고쳐 주는 스킬. 영어 글 기준으로 만들어졌다
install: 클로드 안에서 /plugin marketplace add blader/humanizer 다음에 /plugin install humanizer@humanizer (클로드 코드 2.1.142 이상)
grants: 스킬 하나(/humanizer)가 생긴다. 직접 부르거나, 글을 다듬어 달라고 하면 클로드가 알아서 꺼내 쓴다. 자동 실행 규칙(훅), MCP 서버, 바깥 연결은 저장소에서 보이지 않았다. 마크다운 안내문 하나뿐이다. 파일을 고치라고 하면 그 파일을 고친다. 원문에 없던 내용이 덧붙을 수 있으니, 고친 뒤 내가 원문과 비교해 봐야 한다
scope: user
sources:
  - https://github.com/blader/humanizer
  - https://raw.githubusercontent.com/blader/humanizer/main/SKILL.md
  - https://raw.githubusercontent.com/blader/humanizer/main/.claude-plugin/plugin.json
  - https://andrew.ooo/posts/humanizer-claude-code-skill-remove-ai-writing-patterns-review/
  - https://github.com/blader/humanizer/commits/main
  - https://raw.githubusercontent.com/anthropics/claude-plugins-community/main/.claude-plugin/marketplace.json
checked: 2026-12-07
---

## 무엇인가

클로드가 쓴 보고서나 소개 글이 "AI가 쓴 것 같다"는 말을 들을 때 쓰는 스킬이다. blader(Siqi Chen)라는 개발자가 만들었고, 위키백과 편집자들이 AI 글을 가려낼 때 쓰는 안내문("Signs of AI writing")을 바탕으로 했다고 저장소에 적혀 있다.

하는 일은 고쳐 쓰기다. 스킬 안내문의 순서는 이렇다.

1. 글에서 AI 글 버릇을 찾는다. 가장 강한 다섯 가지는 "X가 아니라 Y다" 식 대비, 한 줄짜리 마무리("곱씹어 볼 일이다"), 깊어 보이기만 하는 말, 뜸 들이는 도입("솔직히?"), 아무도 안 한 말에 반박하기다. 모두 26가지다.
2. 고친 초안을 쓴다. 근거 있는 주장은 모두 남긴다. 막연한 곳에는 알고 있는 구체적 사실을 더하고, 모르는 내용이 필요하면 묻거나 문장을 단순하게 쓴다.
3. 초안을 다시 보고 사실, 이름, 숫자, 날짜, 인용이 빠지거나 바뀌지 않았는지, 아직 남은 버릇이 없는지 본다.
4. 최종본을 쓴다.

붙여 넣은 글이면 첫 고친 글, 남은 버릇 목록, 최종본을 돌려준다.

## 언제 쓰나

클로드가 쓴 보고서 초안을 사람에게 보내기 전에 한 번 다듬을 때. 예: `/humanizer` 다음에 초안을 붙여 넣거나 "report.md를 humanizer로 다듬어 줘"라고 한다.

## 왜 이렇게 판단했나

**지켜보기.** 많이 쓰이고 내용 보존 규칙이 잘 짜여 있지만, 결과를 독립적으로 잰 자료가 없고 한국어 글에는 맞춰져 있지 않다. 만든 쪽 말고 찾은 글은 아래 andrew.ooo 하나뿐이고, 그것도 저장소를 읽고 쓴 글이라 근거는 한 곳(`single`)으로 셌다.

- 저장소가 활발하다. 확인한 날 기준 마지막 고침은 2026-11-19다(커밋 기록). 라이선스는 MIT다.
- 만든 쪽은 눈을 가린 시험에서 심사자들이 원래 AI 글보다 고친 글을 16번 중 16번 골랐다고 적었다(저장소의 이슈 #229). 만든 쪽 숫자다.
- andrew.ooo의 분석 글(2026-09-21, 옛 판 v3.0.0 기준. 그때는 버릇이 25가지였고 지금 판 v4.0.0은 26가지)은 사실을 지어내지 말라는 규칙을 장점으로 꼽으면서도 그것은 "약속이지 보장이 아니"라 원문과 비교해 봐야 한다고 했다. 모델에 따라 결과가 다를 수 있는데 견준 자료가 없다고도 했다. 이 글은 직접 돌린 결과를 싣지 않고 저장소와 이슈를 읽고 쓴 글이다.
- 같은 일을 하는 기본 명령은 없다. 다만 글쓰기 규칙을 `CLAUDE.md`에 적어 두는 것으로 상당 부분 대신할 수 있다(아래 "비슷한 것").

## 조심할 점

- **영어 글 기준이다.** 옛 판(v3.0.0)을 다룬 andrew.ooo 글에 따르면 스페인어 규칙이 조금 더해졌을 뿐 낱말 목록과 예시는 영어이고, 영어가 아닌 글은 문장 구조만 손보고 낱말은 거의 다루지 않는다고 했다. 지금 판(v4.0.0) 안내문에서는 스페인어 규칙을 따로 찾지 못했다. "X가 아니라 Y다" 문형은 어느 언어에나 있으니 같은 식으로 다루라는 한 줄이 있을 뿐, 낱말 목록과 예시는 여전히 영어다. 한국어 글에 얼마나 통하는지는 확인하지 못함.
- AI 글 판별기를 통과시키는 도구가 아니다. 만든 쪽도 판별기는 여전히 대부분 잡아낸다고 적었다.
- **원문에 없던 내용이 들어갈 수 있다.** 안내문 2단계에 "막연한 곳에는 알고 있는 구체적 사실을 더하라"는 말이 있어서, 클로드가 안다고 여긴 숫자나 사례가 덧붙을 수 있다. 고친 뒤 원문과 비교해서 새로 들어간 내용이 맞는지 본다.
- 사람이 쓴 글을 지나치게 고친다는 불만이 옛 판(v3.0.0)에서 이어졌다(andrew.ooo). 2026-11-19 커밋 "Stop over-editing informal human text"에서 채팅·댓글 같은 편한 글은 서로 다른 버릇이 둘 이상 보일 때만 고치고, 버릇이 없으면 그대로 돌려주도록 바꿨다. 바꾼 뒤 얼마나 나아졌는지 잰 자료는 찾지 못했다. 고친 뒤 원문과 비교한다.
- 클로드가 대화로 답하는 말투는 바뀌지 않는다. 넘겨준 글만 고친다.
- 이름이 같은 다른 사람의 스킬이 여러 저장소에 퍼져 있다. Anthropic이 운영하는 커뮤니티 플러그인 목록(claude-plugins-community)에도 다른 사람(adelaidasofia)이 만든 같은 이름의 `humanizer` 플러그인이 올라 있다. blader 저장소를 플러그인 목록으로 추가한 뒤 `humanizer@humanizer`로 깔았는지 확인한다.

## 비슷한 것

- 목록의 [CLAUDE.md 쓰는 법](claude-md-writing.md): "결론부터, 쉬운 말로, 번역투 피하기" 같은 글쓰기 규칙을 늘 지키게 하는 가장 가벼운 방법. 한국어 글이면 이쪽이 먼저다.
- 목록의 [출력 방식](output-styles.md): 클로드의 답하는 말투 자체를 세션 내내 바꾼다.
- 영어 문서용으로 같은 일을 하는 `unslop`이라는 스킬도 소개된 적이 있다(https://developertoolkit.ai/en/ecosystem/skills/document-and-writing-skills/ ). 이 페이지는 humanizer는 다루지 않는다. 확인한 내용이 적어 올리지 않았다.

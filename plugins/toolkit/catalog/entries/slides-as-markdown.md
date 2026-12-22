---
id: slides-as-markdown
name: 마크다운으로 발표 자료 쓰기 (Marp, Slidev)
kind: method
categories: [docs]
signals: ["package:@marp-team/marp-cli", "package:@slidev/cli"]
verdict: try
evidence: multiple
summary: 발표 자료를 글 파일(마크다운) 하나로 클로드에게 쓰게 하고, Marp나 Slidev 같은 무료 도구로 PDF·파워포인트·웹 페이지로 바꾸는 방법. 저장소에서 고친 내역을 볼 수 있다
start: 클로드에게 "notebooks의 결과로 10장짜리 Marp 발표 자료를 `slides/q3.md`에 써 줘"라고 하고, `marp slides/q3.md --pdf`나 `--pptx`로 바꾼다
sources:
  - https://www.freecodecamp.org/news/how-to-use-claude-code-and-marp-to-think-through-presentations/
  - https://dev.classmethod.jp/articles/slidev-claude-code/
  - https://github.com/marp-team/marp-cli
checked: 2026-12-07
---

## 무엇인가

발표 자료를 파워포인트 화면에서 만들지 않고 글 파일로 쓰는 방법이다. 클로드는 글 파일을 잘 쓰고 잘 고치니, 장마다 `---`로 나눈 마크다운 파일을 쓰게 하고 도구로 변환한다.

```markdown
---
marp: true
paginate: true
---

# 3분기 이탈 분석

---

## 핵심 결론
- 신규 가입 30일 안 이탈이 전체의 절반
```

- **Marp**: 마크다운을 슬라이드로 바꾸는 도구. 명령 한 줄로 HTML, PDF, 파워포인트(.pptx), 그림으로 바꾼다(`marp deck.md --pdf`, `marp deck.md --pptx`). PDF·파워포인트·그림으로 바꾸려면 크롬, 엣지, 파이어폭스 중 하나가 깔려 있어야 한다(Marp CLI 안내).
- **Slidev**: 마크다운에 웹 화면 요소를 섞을 수 있는 발표 도구. 꾸밀 수 있는 것이 많은 대신 HTML과 CSS를 알아야 꾸미기 쉽다.

## 언제 쓰나

분석 결과로 발표 자료를 만들고, 숫자가 바뀔 때마다 고쳐야 할 때. 예: "notebooks의 결과로 10장짜리 Marp 발표 자료를 `slides/q3.md`에 써 줘. 장마다 결론 한 줄을 제목으로". 고친 내역이 git에 남아서 지난번과 무엇이 달라졌는지 볼 수 있다.

## 왜 이렇게 판단했나

**써 볼 만함.** 서로 다른 두 사람이 직접 해 보고 쓸 만하다고 적었다. 다만 둘 다 한 번의 경험이고, 파워포인트로 넘겨야 하는 경우 약점이 분명하다.

- freeCodeCamp의 Omer Rosenbaum은 클로드 코드와 Marp로 발표 자료를 먼저 만들고 그 흐름으로 글을 썼다(2026-03-19). 클로드가 목적, 듣는 사람, 넣을 자료를 먼저 묻고 초안을 쓰게 하는 자기 스킬(`/create-marp-deck`)을 쓴다. 빈 화면에서 시작하는 것보다 초안을 고치는 편이 빨랐다고 했지만, 시간을 잰 것은 아니라고 밝혔다.
- DevelopersIO의 Yuta Ishii는 Slidev와 클로드 코드로 자기소개 발표 자료를 만들었다(2026-02-06). 클로드가 내용과 말투를 먼저 묻게 하니 처음 초안이 의도에 더 가까웠다고 했다. "자기소개 자료를 만들어 줘"처럼 막연하게만 시키면 AI가 멋대로 상상한 내용으로 한꺼번에 써 버리기 쉽다고도 했는데, 이것은 직접 겪은 일이 아니라 일반적인 경향으로 적은 말이다.
- 둘 다 만든 사람과 무관한 글이지만, Rosenbaum은 자기 스킬을 소개하는 글이기도 하다.

## 조심할 점

- **Marp의 파워포인트 파일은 그림이다.** 보통 변환하면 장마다 그림으로 들어가서 파워포인트나 구글 슬라이드에서 글자를 고칠 수 없다. 글자를 고칠 수 있게 하는 `--pptx-editable`은 시험 기능이고 LibreOffice가 더 있어야 한다(Marp CLI 안내). Rosenbaum은 이 방식으로 만든 글상자가 너무 좁아서 따로 스크립트로 넓힌다고 적었다.
- 받는 사람이 파워포인트로 고쳐야 하면 pptx 스킬이 낫다. claude.ai 계정으로 로그인해 쓰면 대개 이미 있고, 없으면 [document-skills](document-skills.md)를 본다.
- Slidev는 꾸밀수록 HTML·CSS 손질이 필요하다. 한 파일이 길어지면 지금 몇 번째 장인지 헷갈린다고 한다(Ishii).
- Marp나 Slidev를 깔아야 한다(노드 꾸러미). 회사 컴퓨터에서 설치가 막혀 있는지 먼저 본다.
- 초안은 출발점이다. 두 글 모두 직접 다듬었다고 적었다.

## 비슷한 것

- [아티팩트로 공유하기](artifacts-share.md)의 `/slides`: claude.ai에서 발표 자료를 만들고 파워포인트·PDF로 내보낸다. 유료 요금제 로그인이 필요하다. 저장소 안 글 파일로 관리하고 싶으면 이 방법이 맞다.
- [document-skills](document-skills.md)의 pptx 스킬: 글자를 고칠 수 있는 진짜 파워포인트 파일을 만든다.
- [글로 그림 그리기](text-diagrams.md): 발표 자료에 넣을 흐름도도 글로 쓰게 하는 방법.

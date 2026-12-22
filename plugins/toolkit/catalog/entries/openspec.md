---
id: openspec
name: OpenSpec (바꿀 내용마다 요구 문서를 먼저 쓰는 도구)
kind: tool
categories: [planning]
verdict: watch
evidence: multiple
summary: 바꿀 내용마다 제안, 요구사항 변화, 설계, 작업 목록을 폴더 하나에 쓰고, 끝나면 프로젝트 전체 요구사항 문서에 합쳐 두는 가벼운 무료 도구
install: npm install -g @fission-ai/openspec@latest 로 깐 뒤 프로젝트 폴더에서 openspec init
grants: 기본 설정에서는 OpenSpec 명령을 실행할 때마다 명령 이름, 버전, 익명 번호를 만든 곳 서버로 보낸다(파일 내용은 보내는 항목에 없다). openspec update를 돌리면 새 판이 있는지도 바깥에 확인한다. 둘 다 openspec config set telemetry.enabled false 로 끈다. 프로젝트에 문서가 쌓이는 openspec/ 폴더와 openspec- 으로 시작하는 스킬이 생긴다. 옛 판을 쓰던 프로젝트라면 새 판이 옛 명령 파일(사람이 고친 것은 남긴다)과 CLAUDE.md, AGENTS.md 안의 OpenSpec 구역을 지운다. AI가 문서를 많이 읽어 사용량이 늘었다는 후기가 있다(다른 AI 도구에서). 저장소 파일 목록에서 자동 실행 규칙(훅)은 찾지 못했다
scope: project
sources:
  - https://github.com/Fission-AI/OpenSpec
  - https://raw.githubusercontent.com/Fission-AI/OpenSpec/main/docs/supported-tools.md
  - https://raw.githubusercontent.com/Fission-AI/OpenSpec/main/CHANGELOG.md
  - https://raw.githubusercontent.com/Fission-AI/OpenSpec/main/src/telemetry/index.ts
  - https://raw.githubusercontent.com/Fission-AI/OpenSpec/main/src/core/legacy-cleanup.ts
  - https://www.thoughtworks.com/radar/tools/openspec
  - https://dev.to/shyamala_u/openspec-is-built-for-brownfield-i-used-it-to-build-from-nothing-18jm
  - https://asana.com/ko/inside-asana/spec-driven-development
  - https://www.glukhov.org/ko/ai-devtools/openspec/
checked: 2026-12-07
---

## 무엇인가

"고치기 전에 무엇을 바꿀지 글로 합의하고, 합의한 글을 프로젝트에 남긴다"는 방식을 가볍게 만든 도구다. Fission-AI라는 곳이 만들어 무료로 공개했다. 클로드 코드 전용이 아니고 여러 AI 코딩 도구에서 쓴다.

폴더가 둘로 나뉘는 것이 핵심이다.

- `openspec/specs/`: 지금 이 프로젝트가 어떻게 동작해야 하는지 적은 문서. 기준이 되는 글이다.
- `openspec/changes/`: 바꾸려는 내용. 변경 하나에 폴더 하나이고, 그 안에 제안, 요구사항이 어떻게 달라지는지(더함, 고침, 뺌), 설계, 작업 목록이 들어간다.

쓰는 순서는 이렇다.

```
/openspec-explore                 생각을 먼저 다듬는다 (안 해도 된다)
/openspec-propose 어두운-화면-추가   변경 폴더와 문서들을 만든다. 사람이 읽고 고친다
/openspec-apply-change            작업 목록대로 구현한다
/openspec-archive-change          변경을 보관 폴더로 옮기고 기준 문서에 합친다
```

끝난 변경은 날짜가 붙은 채 `openspec/changes/archive/`에 쌓여서, 무엇을 왜 바꿨는지가 기록으로 남는다. 순서를 꼭 지켜야 하는 것은 아니고 문서는 언제든 고칠 수 있다고 만든 곳은 설명한다.

## 언제 쓰나

이미 굴러가는 프로젝트에 기능을 계속 더해 가는데, 세션이 바뀔 때마다 "지난번에 뭘 왜 정했더라"를 다시 설명하고 있을 때. 여러 사람이 같은 저장소에서 AI로 일할 때도 맞는다. 오타 고치기나 한 번 쓰고 버릴 코드에는 맞지 않는다.

## 왜 이렇게 판단했나

**지켜보기.** 조사한 스펙 도구 중 평이 가장 좋지만, 써 본 곳들의 평이 엇갈린다(문서가 불어나고 사용량이 늘며, 팀에 자리 잡지 못했다는 곳도 있다). 클로드 코드와 오래 같이 써 본 글도 찾지 못했다.

- Thoughtworks의 기술 동향 보고서(2026년 11월)가 OpenSpec을 "써 볼 만함" 단계로 올렸다. 자기네 여러 팀이 써 보고 잘 됐다고 해서 올렸다고 한다. 이미 있는 코드에 문서를 덧붙여 가는 데 좋고, 그냥 시킬 때보다 AI가 엉뚱한 곳을 고치는 일이 줄었다고 적었다. 같은 글이 문서 파일이 불어날 수 있고 기준 문서를 관리하는 데 품이 든다고도 적었다.
- 써 본 사람의 글(dev.to, Shyamala): 배에서 쓰는 점검 앱을 OpenSpec으로 처음부터 만들었다. 결정이 문서에 남아 있어서 몇 주 쉬었다가 이어 하거나 AI 도구와 모델을 바꿔도 됐다고 한다. 회사 교육에서 써 본 Spec Kit보다 따라가기 쉬웠다고도 했다. 다만 이 사람이 쓴 도구는 클로드 코드가 아니라 OpenCode다.
- 같은 글의 나쁜 점: 문서가 있어도 오류는 났고, 테스트는 통과하는데 앱이 이상하게 도는 일이 있었다. AI가 문서와 코드를 많이 읽어서 사용량이 늘었다.
- Asana 개발팀은 일부 엔지니어가 Spec Kit과 OpenSpec을 써 봤지만 둘 다 평소 일하는 방식으로 자리 잡지 못했다고 적었다.
- 관리 상태는 좋다. GitHub 별이 약 7만 6천 개이고 최신 판 v2.3.0이 2026-12-02에 나왔다(2026-12-07에 본 숫자).

한국어로 된 정리 글(glukhov.org)은 글쓴이가 써 본 이야기가 아니라 남의 불만을 모은 것이라 무게를 낮췄다. 아래 조심할 점 일부만 참고했다.

## 조심할 점

- **쓴 명령 이름을 바깥으로 보낸다.** 코드(`src/telemetry/index.ts`)를 보면 명령을 실행할 때마다 명령 이름, 버전, 명령줄에서 썼다는 표시, 무작위로 만든 익명 번호를 `edge.openspec.dev`로 보낸다. 인자나 경로나 파일 내용은 보내는 항목에 없다. 자동 검사 환경(CI)에서는 꺼지고, 수집 안내문을 화면에 한 번 보여 주기 전에는 보내지 않는다. 끄려면 `openspec config set telemetry.enabled false`를 실행하거나 환경 변수 `DO_NOT_TRACK=1`을 둔다.
- **새 판이 있는지 바깥에 확인한다.** 변경 기록에 따르면 `openspec update`를 돌릴 때 뒤에서 새 판 확인 요청을 보낸다. 위의 통계를 꺼 두었으면 이 확인도 하지 않는다. 환경 변수 `OPENSPEC_NO_UPDATE_CHECK`로도 끈다.
- **글마다 명령 이름이 다르다.** 2.0판부터 `/openspec-propose` 꼴로 바뀌었고, 그 전에는 `/opsx:propose` 꼴이었다. 옛 글을 보고 따라 하면 명령이 없다고 나올 수 있다. 준비시킬 때 화면에 지금 맞는 꼴이 나온다고 한다. 변경 기록에 따르면 2.0판부터는 스킬만 깔고 명령 파일은 만들지 않는다. 옛 판이 만든 명령 파일은 `openspec update`가 지운다(사람이 고친 것은 남긴다). 지원 도구 문서(`docs/supported-tools.md`)에는 명령 파일 설명이 아직 남아 있어서 변경 기록을 따랐다.
- **스킬 원본이 `.agents/skills/`에 생긴다.** 여러 AI 도구가 한 벌을 같이 쓰게 하려는 것이다. `.claude/skills/`에는 바로가기 링크(symlink)가 놓이고, 링크를 만들 수 없는 환경에서는 그냥 복사본이 놓인다. 변경 기록은 윈도우에서 링크가 제대로 내려받아지려면 git 설정을 따로 켜야 한다고 적는다.
- **Node.js 22.20.0 이상이 있어야 한다.** 만든 곳은 스크립트를 받아 바로 실행하는 설치 방법을 먼저 안내하는데, 무엇이 깔리는지 볼 수 있는 npm 쪽을 `install`에 적었다.
- **`CLAUDE.md`는 새로 만들지 않는다.** 변경 기록에 따르면 1.0판부터 `CLAUDE.md`, `AGENTS.md` 같은 도구별 안내 파일을 만들지 않는다. 더 옛 판이 `CLAUDE.md`나 `AGENTS.md`에 넣어 둔 OpenSpec 구역이 있으면 새 판이 그 구역만 지운다(`src/core/legacy-cleanup.ts`). 파일 자체는 지우지 않는다.
- **문서가 저절로 불어난다.** 변경마다 쓰는 글의 길이에 제한이 없다. 줄이는 것은 사람 몫이다(Thoughtworks, glukhov.org 공통).
- 같은 요구사항을 고치는 변경 둘을 동시에 진행하면 나중에 합치는 쪽이 앞의 것을 덮어쓸 수 있다는 지적이 있다(glukhov.org가 모은 불만. 직접 확인하지 못함).

## 비슷한 것

- [Spec Kit](spec-kit.md): 같은 생각의 더 무거운 도구. 새 프로젝트를 원칙부터 세우며 시작할 때 쓴다. OpenSpec을 만든 곳은 Spec Kit을 "꼼꼼하지만 무겁다"고 견준다(만든 곳의 주장).
- [인터뷰로 요구사항 정리하기](spec-interview.md): 도구 없이 `SPEC.md` 하나로 하는 방법. 먼저 이것으로 해 보고, 문서가 여러 개로 늘어 관리가 안 될 때 이쪽을 본다.
- [superpowers](superpowers.md): 설계 문서와 계획을 파일로 남기는 점이 겹친다. superpowers는 일하는 순서를 잡아 주고, OpenSpec은 문서를 어디에 어떻게 쌓을지를 잡아 준다.
- [계획 모드](plan-mode.md): 계획이 그 세션에만 쓰이고 기준 문서로 쌓이지 않는다는 점이 다르다.

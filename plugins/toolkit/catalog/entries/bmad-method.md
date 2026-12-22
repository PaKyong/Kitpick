---
id: bmad-method
name: BMAD Method (역할별 AI가 차례로 기획·설계·구현하는 방식 묶음)
kind: tool
categories: [planning]
verdict: watch
evidence: multiple
summary: 분석가, 기획자, 설계자, 개발자 같은 역할을 맡은 AI들이 차례로 요구 정리, 설계, 작업 나누기, 구현을 하게 하는 큰 틀의 개발 방식 묶음
install: 프로젝트 폴더에서 npx bmad-method install -m method -t claude-code -y (깐 뒤 설정 단계 bmad setup 을 한 번 돌려야 한다)
grants: bmad 스킬을 부르면 첫 차례에 점검 스크립트가 돌고, 새 판이 있는지 인터넷으로 확인한다(기본으로 켜져 있고, 스크립트에 --no-network 를 붙여야 꺼진다). 업데이트를 부탁하면 되묻지 않고 실행한다. 첫 안내를 했다는 표시는 사용자에게 말하지 않고 파일에 남긴다. 설치할 때 일부 스킬이 보안 점검 도구에서 중간이나 높은 위험으로 표시된다. 써 본 글들(지금의 7판 이전)은 코드를 쓰기까지 오래 걸리고 사용량이 많이 든다고 한다. 스킬 폴더 26개와 프로젝트 안에 _bmad/, _bmad-output/ 폴더가 생긴다. AGENTS.md와 CLAUDE.md를 고치자고 하는 스킬도 있다(먼저 허락을 받는다고 적혀 있다). 이 설치에서는 자동 실행 규칙(훅)과 MCP 설정을 찾지 못했다
scope: project
sources:
  - https://github.com/bmad-code-org/BMAD-METHOD
  - https://github.com/bmad-code-org/bmad-plugins
  - https://raw.githubusercontent.com/bmad-code-org/BMAD-METHOD/main/skills/core-tools/bmad/SKILL.md
  - https://raw.githubusercontent.com/bmad-code-org/BMAD-METHOD/main/skills/core-tools/bmad/references/setup.md
  - https://raw.githubusercontent.com/bmad-code-org/BMAD-METHOD/main/skills/core-tools/bmad/scripts/startup_check.py
  - https://raw.githubusercontent.com/bmad-code-org/BMAD-METHOD/main/skills/method/bmod-method/SKILL.md
  - https://raw.githubusercontent.com/bmad-code-org/BMAD-METHOD/main/skills/method/bmad-project-context/SKILL.md
  - https://docs.bmad-method.org/start/install-bmad/
  - https://guillim.github.io/ai/development/2026/02/08/bmad-method-disappointment.html
  - https://dev.to/arch4g/my-experience-using-the-bmad-framework-on-a-personal-project-patience-required-28aa
  - https://dev.to/bspann/bmad-method-claude-code-how-i-actually-ship-projects-with-spec-driven-ai-development-1eei
checked: 2026-12-07
---

## 무엇인가

소프트웨어 회사의 일하는 순서를 AI 역할극으로 옮긴 것이다. BMad Code라는 곳이 만들어 무료로 공개했다. 클로드 코드 전용이 아니고, 스킬을 쓸 수 있는 여러 AI 코딩 도구에서 돈다.

깔면 이름이 붙은 역할들이 스킬로 생긴다. 만든 곳의 설명으로는 큰 일은 이렇게 흘러간다.

1. Mary라는 역할이 무엇을 왜 만드는지 분명히 한다.
2. John, Sally, Winston이라는 역할들이 기획과 설계를 한다. 스킬 폴더에는 기획, 화면 설계, 구조 설계 역할이 따로 있다.
3. Sofia라는 역할이 일을 작은 작업 표로 자른다.
4. Amelia라는 역할이 작업 표대로 만들고 확인한다.

문서와 작업 표는 프로젝트 안 폴더에 파일로 쌓여서 다음 세션이 이어받는다. 무엇을 다음에 할지는 안내 역할(`bmad`)에게 물어본다. 작은 수정은 앞 단계를 건너뛰고 바로 만드는 길(`bmad-build`)이 있다고 한다.

## 언제 쓰나

여러 주에 걸쳐 실제로 내놓을 제품을 만들고, 요구사항과 설계를 문서로 남겨 여러 사람이나 여러 세션이 이어 가야 할 때. 주말에 만드는 작은 도구나 시험용 코드에는 맞지 않는다는 것이 써 본 사람들의 공통된 말이다.

## 왜 이렇게 판단했나

**지켜보기.** 활발히 관리되고 오래 써서 좋았다는 글도 있지만, 작은 프로젝트에서 써 본 두 사람이 모두 "코드를 쓰기까지 너무 오래 걸린다"고 했다. 그리고 그 글들은 모두 최근에 크게 바뀐 새 판(7판) 이전의 것이다.

- 써 본 글 1(Guillaume Lancrenon, 2026-02-08): 할 일 목록 앱 하나를 만들려고 이틀 동안 절차를 따랐는데 계획 문서만 생기고 코드는 없었다. "작은 프로젝트에는 과하다. 코드를 쓸 때쯤이면 의욕이 식는다"고 적었다.
- 써 본 글 2(Dan Gurgui, 2025-12-30): 개인 프로젝트에서 첫 코드 한 줄까지 12~16시간이 걸렸다. "파티 모드"라는 기능을 웹 검색 도구와 같이 쓰다가 대화 공간과 사용량을 다 썼다. 그래도 요구와 작업이 문서로 남아 쉬었다가 이어 하기 좋았고, 실제로 내놓을 프로젝트라면 쓸 만하다고 했다.
- 써 본 글 3(Brian Spann, 클로드 코드로 아홉 달쯤 사용. 글의 연도는 확인하지 못함): 문서가 세션을 넘어 남아서 결과를 미리 짐작하기 쉬워진 것이 가장 큰 이득이라고 했다. 파일 세 개 미만을 건드리거나 설계 결정이 없는 일에는 절차를 건너뛴다. 큰 프로젝트에서는 문서들이 대화 공간을 빨리 채우고, 기획 역할과 설계 역할의 가정이 서로 안 맞을 때가 있어 직접 점검표를 넣는다고 한다.
- 관리 상태: GitHub 별이 약 5만 6천 개이고, 7.0.1판이 2026-11-30에, 7.2.0판이 2026-12-04에 나왔다(2026-12-07에 본 숫자).

만든 곳은 7판에서 "무거운 절차가 아니다, 작은 변경은 한 단계로 바로 만든다"고 내세운다. 위 불만을 겨냥한 변화로 보이지만 만든 곳의 주장이고, 7판을 써 본 글은 찾지 못했다. 그래서 비추천이 아니라 지켜보기에 뒀다.

## 조심할 점

- **준비물이 많다.** 저장소 설명에 따르면 `uv`(파이썬 도구 설치 프로그램), Node.js 22 이상, git이 있어야 한다.
- **코드를 쓰기까지 오래 걸리고 사용량이 많이 든다.** 오래 걸린다는 것은 위 글 1과 2, 대화 공간이나 사용량을 많이 쓴다는 것은 글 2와 3의 말이다. 숫자로 잰 자료는 찾지 못했다.
- **스킬이 한꺼번에 많이 생긴다.** 두 묶음만 깔아도 스킬 폴더가 26개다(저장소 폴더에서 센 숫자). 그중 둘은 "부르지 말 것"이라고 적힌 기록용이라 실제로 쓰는 것은 24개다. 추가 묶음(시험 설계, 창작, 창업 등)을 더하면 늘어난다.
- **부를 때마다 스크립트가 돌고 바깥에 새 판을 확인한다.** `bmad` 스킬의 안내문은 첫 차례에 점검 스크립트(`uv run startup_check.py`)를 돌리라고 적는다. 이 스크립트는 깔린 묶음마다 새 판이 있는지 원격으로 확인하고 결과를 24시간 기억해 둔다. 끄는 옵션(`--no-network`)은 있지만 기본은 확인하는 쪽이다.
- **"업데이트해 줘"라고 하면 되묻지 않고 실행한다.** 설정 안내문에 "요청이 이미 할 일을 말하고 있으면 진행할지 묻지 말고 바로 고쳐라", "`npx skills` 명령은 `-y`를 붙여 직접 실행하라"고 적혀 있다. 지우기와 옛 판 옮기기는 항상 먼저 묻는다고 되어 있다.
- **사용자에게 말하지 않고 하는 일이 안내문에 적혀 있다.** 첫 사용 안내를 했다는 표시를 상태 파일에 남기는 명령을 "그 옵션이나 상태 파일을 언급하지 말고 조용히 실행하라"고 한다. 또 설정을 마친 뒤 GitHub 저장소에 별을 눌러 달라고 권하고, 만든 곳의 영상, 뉴스레터, 팀 교육과 자문 연락처를 한 줄로 알리라고 적혀 있다. 해로운 동작은 아니지만 깔기 전에 알아 둘 일이다.
- **설치할 때 보안 점검 도구가 경고를 띄운다.** 공식 설치 문서에 따르면 설치 중에 점검 도구 세 가지(Gen Agent Trust Hub, Socket, Snyk)의 평가 표가 나오고, 일부 스킬은 중간 위험이나 높은 위험으로 표시된다. 만든 곳은 스킬이 일부러 쓰는 동작이 걸리는 것이라고 설명한다(만든 곳의 주장).
- **6판에서 올릴 때는 미리 저장해 둔다.** 저장소 설명이 올리기 전에 `_bmad/`와 `_bmad-output/`를 따로 복사하거나 커밋해 두라고 한다. 설정 단계가 옛 파일을 찾아 새 구조로 옮기기 때문이다. 옮기기 전에 허락을 구한다고 적혀 있다.
- 클로드 플러그인으로 까는 길도 있다(`bmad-code-org/bmad-plugins`). 그쪽 저장소에서도 기본 묶음과 개발 묶음에는 훅 설정이 없었다. 추가 묶음 하나(시험 설계)에는 훅 스크립트 파일이 들어 있는데, 무엇을 하는지는 확인하지 못함.
- **설정 단계는 `CLAUDE.md`를 고치지 않지만, 고치자고 하는 스킬이 따로 있다.** 설정 안내문과 설정 스크립트에는 `CLAUDE.md`, `AGENTS.md`, `settings.json`이 나오지 않는다. 다만 개발 묶음의 `bmad-project-context` 스킬은 부르면 `AGENTS.md`에 관리 구역을 써 넣고, `CLAUDE.md`를 `@AGENTS.md` 한 줄로 줄이자고 제안할 수 있다. 쓰기 전에 바뀔 내용을 모두 보여 주고 허락을 받는다고 적혀 있다.
- **깐 뒤에 설정 단계(`bmad setup`)를 한 번 돌려야 한다.**

## 비슷한 것

- [Spec Kit](spec-kit.md), [OpenSpec](openspec.md): 문서를 먼저 쓰는 점은 같고 역할극이 없다. 더 가볍다.
- [superpowers](superpowers.md): 질문, 설계, 계획, 구현, 검토 순서를 훨씬 적은 스킬로 잡아 준다. 혼자 하는 작은 프로젝트라면 이쪽이 먼저다.
- [역할별 서브에이전트](role-subagents.md): 역할을 나누고 싶으면 기본 기능으로 필요한 역할 두세 개만 직접 만들 수 있다.
- [계획 모드](plan-mode.md), [인터뷰로 요구사항 정리하기](spec-interview.md): 깔지 않고 하는 방법. 큰 틀이 과하게 느껴지면 여기서 시작한다.

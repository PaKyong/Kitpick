---
id: spec-kit
name: GitHub Spec Kit (요구 문서·설계·작업 목록부터 쓰는 도구)
kind: tool
categories: [planning]
verdict: watch
evidence: multiple
summary: 요구사항 문서, 설계, 작업 목록을 정해진 순서로 파일로 만들고 그 파일대로 구현하게 하는, GitHub가 만든 무료 도구 묶음
install: uv tool install specify-cli 로 깐 뒤 specify init 프로젝트이름 --integration claude
grants: 프로젝트에 speckit- 으로 시작하는 스킬 여러 개와 .specify/ 폴더(스크립트 포함)가 생긴다. 스킬 설명은 늘 클로드에게 실리고, 클로드가 스스로 부를 수도 있다(specify init 명령 뒤에 --integration-options="--no-model-invocation" 을 붙이면 사람이 부를 때만 쓴다). 기능마다 문서 파일이 여럿 생겨 대화 공간이 빨리 찼다는 후기가 있다. 여러 단계를 자동으로 잇는 워크플로 기능을 쓰면 단계마다 클로드를 새로 실행해 사용량이 따로 든다. 기본 설치는 자동 실행 규칙(훅)을 만들지 않고 CLAUDE.md도 건드리지 않지만, 확장 기능을 더 깔면 훅이 생기거나 CLAUDE.md에 글이 들어갈 수 있다. 사용 통계를 바깥으로 보내는지는 확인하지 못함
scope: project
sources:
  - https://github.com/github/spec-kit
  - https://github.github.com/spec-kit/integrations/claude.html
  - https://github.github.com/spec-kit/quickstart.html
  - https://raw.githubusercontent.com/github/spec-kit/main/docs/integrations/cli.md
  - https://raw.githubusercontent.com/github/spec-kit/main/src/specify_cli/integrations/claude/__init__.py
  - https://raw.githubusercontent.com/github/spec-kit/main/extensions/agent-context/README.md
  - https://raw.githubusercontent.com/github/spec-kit/main/pyproject.toml
  - https://www.martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html
  - https://news.hada.io/topic?id=23074
  - https://dev.to/shyamala_u/openspec-is-built-for-brownfield-i-used-it-to-build-from-nothing-18jm
  - https://asana.com/ko/inside-asana/spec-driven-development
  - https://www.thoughtworks.com/radar/techniques/spec-driven-development
checked: 2026-12-07
---

## 무엇인가

"요구사항 문서를 먼저 쓰고, 그 문서대로 만들게 한다"는 방식(스펙 주도 개발)을 틀로 만든 도구다. GitHub가 만들어 무료로 공개했다. 클로드 코드 전용이 아니고 여러 AI 코딩 도구에서 쓴다.

명령줄 도구(`specify`)를 깔고 프로젝트를 준비시키면, 클로드 안에서 쓸 스킬이 생긴다. 이 스킬을 하나씩 순서대로 부른다.

1. `/speckit-constitution`: 프로젝트가 늘 지킬 원칙을 적는다. 한 번만 한다.
2. `/speckit-specify`: 만들 기능을 말로 설명하면 요구사항 문서(`spec.md`)를 쓴다.
3. `/speckit-clarify`: 빠진 것을 질문하고 답을 문서에 넣는다.
4. `/speckit-plan`: 쓸 기술과 구조를 정해 설계 문서(`plan.md`)를 쓴다.
5. `/speckit-tasks`: 순서가 정해진 작업 목록(`tasks.md`)을 만든다.
6. `/speckit-implement`: 작업 목록대로 구현한다.
7. `/speckit-converge`: 코드가 문서와 맞는지 보고, 빠진 것을 작업 목록에 더한다.

이 밖에 점검표를 만드는 스킬과 문서끼리 어긋난 곳을 찾는 스킬이 있다. 단계마다 결과를 사람이 읽고 넘어가는 것이 전제다. 문서는 프로젝트 안에 파일로 남는다.

## 언제 쓰나

새로 시작하는 프로젝트에서, 기능 하나가 며칠짜리이고 여러 사람이나 여러 세션이 같은 문서를 보고 일해야 할 때. 작은 수정이나 시험 삼아 만들어 보는 것에는 맞지 않는다.

## 왜 이렇게 판단했나

**지켜보기.** 널리 쓰이고 활발히 고쳐지지만, 직접 써 본 사람들의 글이 대체로 "작은 일에는 무겁다"였고 그 글들이 지금 판보다 오래됐다.

- 관리 상태는 좋다. GitHub 별이 약 15만 4천 개이고, 최신 판 v1.4.8이 2026-12-04에 나왔다(2026-12-07에 본 숫자).
- Birgitta Böckeler(Thoughtworks)가 2025년 10월에 써 보고 쓴 글: 기능 하나에 문서 파일이 여럿 생기고 내용이 서로 겹쳐서 "이 문서들을 검토하느니 코드를 검토하겠다"고 했다. AI가 지시를 다 따르지 않는 일도 자주 봤고, 이미 있는 코드를 새 요구로 알고 또 만든 일도 있었다고 한다.
- 한국 개발자 커뮤니티(GeekNews) 댓글에 클로드 코드와 같이 써 본 후기가 하나 있다(2025년 9월). 문서를 많이 만들어서 대화 공간이 빨리 차고, 대화가 요약되거나 새 세션을 열면 만든 문서가 있다는 것을 잊고, 구현에 들어가면 결국 평소처럼 대화로 마무리하게 된다고 했다. 작업 목록과 실제 코드가 점점 어긋난다는 말도 있다.
- 다른 써 본 글 하나도 "파일이 많이 생겨 번거로웠다"고 짧게 적었다(dev.to, 회사 교육에서 써 본 경험). Asana 개발팀은 일부 엔지니어가 Spec Kit과 OpenSpec을 써 봤지만 둘 다 평소 일하는 방식으로 자리 잡지 못했다고 적었다.
- Thoughtworks의 기술 동향 보고서(2025년 11월)는 스펙 주도 개발을 "살펴볼 단계"에 두고, 이런 도구들의 절차가 복잡하고 자기 방식이 강하다고 적었다.

위 후기는 대부분 2025년에 쓴 것이다. 그 뒤로도 새 판이 계속 나왔고(12월 첫 주에만 세 번), 지금 문서에는 문서와 코드를 다시 맞추는 단계(`/speckit-converge`)처럼 후기들에 나오지 않는 것이 있다. 지금 판을 써 본 글은 찾지 못했다. 후기의 문제가 나아졌는지는 확인하지 못함.

## 조심할 점

- **깔 것이 많다.** 파이썬 3.11 이상과 `uv`(파이썬 도구 설치 프로그램)가 있어야 한다.
- **기본 설치에서는 훅이 생기지 않는다. 확장 기능을 깔면 생길 수 있다.** `.claude/settings.json`에 자동 실행 규칙을 넣는 기능 자체는 기본으로 켜져 있다. 하지만 클로드 연결 코드에 기본 규칙이 하나도 없고, 문서도 등록된 규칙이 없으면 아무것도 만들지 않는다고 적는다. 규칙은 확장 기능을 깔거나 프로젝트 설정 파일(`.specify/integration-events.yml`)에 직접 적었을 때 생긴다. 아예 막으려면 준비시킬 때 `--integration-options="--events false"`를 붙인다.
- **`CLAUDE.md`는 기본으로 건드리지 않는다.** 따로 깔아야 하는 확장 기능(agent-context)만 `CLAUDE.md`에 `<!-- SPECKIT START -->`로 시작하는 구역을 써 넣는다. 그 확장 기능의 설명서가 "Spec Kit 자체는 이 파일을 건드리지 않고, 처음 준비시킬 때 이 확장은 깔리지 않는다"고 적는다.
- **워크플로 기능은 클로드를 따로 띄운다.** 여러 단계를 자동으로 이어 돌리는 기능을 쓰면 단계마다 `claude -p`로 클로드를 새로 실행한다. 그만큼 사용량이 따로 든다. 문서에 따르면 권한 확인을 건너뛰는 옵션은 붙이지 않는다.
- **스킬 설명이 늘 실린다.** 기본으로는 클로드가 스스로 이 스킬들을 부를 수 있고, 그래서 설명이 매번 클로드에게 실린다. 사람이 부를 때만 쓰게 하려면 `--integration-options="--no-model-invocation"`을 붙인다.
- **검토할 글이 늘어난다.** 코드에 더해 문서까지 읽어야 한다. 위 후기들의 공통된 불만이다.
- 기능마다 git 브랜치를 만드는 것은 지금 문서에서는 따로 켜야 하는 추가 기능이다. 2025년 후기에는 자동으로 만든다고 적혀 있어서, 지금 문서를 따랐다.
- 사용 통계를 바깥으로 보내는지는 끝까지 확인하지 못함. 본 것은 두 가지다. 의존 목록(`pyproject.toml`)에 통계 수집용 라이브러리가 보이지 않았고, 저장소 파일 목록에 그런 이름의 파일이 없었다. 코드 전체를 읽은 것은 아니다.

## 비슷한 것

- [OpenSpec](openspec.md): 같은 생각의 더 가벼운 도구. 바꿀 내용 단위로 문서를 쓰고, 이미 있는 프로젝트에 맞췄다.
- [인터뷰로 요구사항 정리하기](spec-interview.md): 도구 없이 `SPEC.md` 하나로 하는 방법. 여기서 시작해 보고 부족하면 이쪽을 본다.
- [superpowers](superpowers.md): 질문, 설계 문서, 계획 순서를 클로드 플러그인으로 잡아 준다. 따로 깔 프로그램이 없다.
- [BMAD Method](bmad-method.md): 역할을 나눈 에이전트까지 붙인 더 큰 틀.

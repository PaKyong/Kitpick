---
id: tdd-guard
name: TDD Guard (테스트를 먼저 쓰게 막아 주는 훅)
kind: plugin
categories: [quality]
verdict: watch
evidence: single
summary: 클로드가 테스트를 먼저 쓰지 않고 코드부터 고치려 하면 그 수정을 막아서, 테스트 먼저 쓰는 순서를 강제하는 훅 묶음
install: /plugin marketplace add nizos/tdd-guard 다음에 /plugin install tdd-guard@tdd-guard, 그다음 /tdd-guard:setup
grants: 자동 실행 규칙(훅) 세 개가 생긴다. 클로드가 파일을 쓰거나 고치려 할 때마다 다른 클로드 모델에게 물어, 실패하는 테스트 없이 코드를 쓰거나 테스트가 요구하는 것보다 많이 만들려 하면 막는다. 그만큼 느려지고 사용량이 더 들며, ANTHROPIC_API_KEY가 있으면 그 키로 돈이 나갈 수 있다. 훅은 할 일 목록을 고치기 전, 메시지를 보낼 때, 세션을 시작할 때도 돌고, 돌 때마다 npm의 최신판을 받아 내 권한으로 실행한다. 메시지로 tdd-guard off를 치면 꺼진다(켤 때는 tdd-guard on). 프로젝트의 .claude 폴더에 규칙 파일을 만든다. 설정 명령(/tdd-guard:setup)은 패키지를 깔고 테스트 설정 파일을 고친다. 권한을 대신 허락하는 훅과 MCP 설정은 없다
scope: project
sources:
  - https://github.com/nizos/tdd-guard
  - https://github.com/nizos/tdd-guard/blob/main/plugin/hooks/hooks.json
  - https://github.com/nizos/tdd-guard/blob/main/docs/validation-model.md
  - https://github.com/nizos/probity
  - https://github.com/xtrm-dev/core/issues/35
  - https://dev.to/kenimo49/i-told-claude-code-to-do-tdd-it-wrote-the-test-after-the-code-6-out-of-10-times-31kd
checked: 2026-12-07
---

## 무엇인가

테스트를 먼저 쓰고, 그 테스트가 실패하는 것을 본 다음, 통과할 만큼만 코드를 쓰는 방식을 TDD(테스트 주도 개발)라고 한다. 클로드는 "TDD로 해"라고 적어 둬도 코드부터 쓰는 일이 있다.

TDD Guard는 이 순서를 자동 실행 규칙(훅)으로 강제하는 도구다. nizos라는 개발자가 만들었다. 클로드가 파일을 쓰거나 고치려 할 때마다 끼어들어서, 최근 테스트 결과와 할 일 목록과 바꾸려는 내용을 보고 순서를 어겼는지 판단한다. 어겼으면 수정을 막고 무엇을 먼저 해야 하는지 알려 준다. 막는 경우는 둘이다. 실패하는 테스트 없이 코드를 쓰려 할 때, 테스트가 요구하는 것보다 더 많이 만들려 할 때.

판단은 다른 클로드 모델이 한다(기본은 `claude-sonnet-4-6`). 테스트 결과를 이 도구에 넘겨주려면 테스트 도구마다 작은 패키지를 붙여야 하는데, 설정 명령이 그 일을 한다. 맞는 테스트 도구는 Vitest, Jest, Storybook, pytest, PHPUnit, Go, Rust, RSpec, Minitest이고, Node.js 22 이상이 있어야 한다.

## 언제 쓰나

테스트 먼저 쓰는 순서를 꼭 지키고 싶은데 `CLAUDE.md`에 적는 것만으로는 안 지켜질 때. 예: 클로드가 기능 코드를 먼저 쓰려 하면 "실패하는 테스트가 없다"며 막히고, 테스트를 쓰고 돌려서 실패를 본 뒤에야 코드 수정이 통과된다.

## 왜 이렇게 판단했나

**지켜보기.** 풀려는 문제는 진짜인데, 좋다는 독립된 후기를 찾지 못했고, 만든 사람이 새 프로젝트에는 다른 도구를 쓰라고 한다.

- **근거가 거의 만든 사람의 글뿐이다.** 검색을 두 번 했지만 써 보고 좋았다는 글은 찾지 못했다. 찾은 독립된 글은 다른 프로젝트의 이슈 하나다(아래 조심할 점). 그래서 근거를 `single`로 적었다.
- **만든 사람이 후속 도구로 옮겨 갔다.** 저장소 설명 맨 위에 이 도구가 Probity로 자랐고 "새 프로젝트는 거기서 시작하라"고 적혀 있다. TDD Guard도 쓰는 곳을 위해 계속 관리한다고 한다. Probity는 GitHub 별이 262개로 아직 작고, 써 본 사람의 글은 찾지 못했다.
- **관리는 되고 있다.** GitHub 별 약 2,400개, 마지막 변경이 2026년 12월 6일이다.
- **풀려는 문제는 확인된다.** Ken Imoto는 자기 프로젝트에서 `CLAUDE.md`에 "테스트 먼저"를 적어 뒀는데도 기능 10개 중 6개에서 코드가 먼저 커밋됐다고 세어 봤다. 다만 그는 이 도구가 아니라 직접 짠 짧은 훅으로 해결했다. 모델을 부르지 않고 "짝이 되는 테스트가 이미 통과 중이면 수정을 막는다"만 보는 훅이다.

테스트 먼저 방식 자체는 [검사 수단 주기](check-loop.md)에서 추천한다. 이 도구는 그것을 강제하는 여러 길 가운데 하나다.

## 조심할 점

- **판이 고정돼 있지 않다.** 훅이 `npx tdd-guard@latest`를 부른다. 그때그때 가장 새 판을 npm에서 받아 내 권한으로 돌린다는 뜻이다. 저장소 설명도 훅이 내 사용자 권한으로 돈다고 밝힌다.
- **수정할 때마다 모델을 한 번 더 부른다.** 그만큼 느려지고 사용량이 든다. 기본으로는 Claude Code 구독 사용량에서 나간다. 컴퓨터에 `ANTHROPIC_API_KEY`가 잡혀 있으면 그 키로 돈이 나갈 수 있다고 문서가 경고한다.
- **설정 명령이 프로젝트 파일을 고친다.** 테스트 도구의 설정 파일에 결과를 넘겨주는 줄을 넣는다. 깔기 전에 커밋해 둔다.
- **써 본 사람이 올린 문제 제기가 하나 있다**(xtrm-dev/core 이슈 35번, 2026년 3월). 순서 강제는 제대로 된다고 한다. 그런데 테스트 결과 파일이 없거나 오래되면 "실패하는 테스트가 없다"는 엉뚱한 이유로 막히고, 쉬운 경우 하나만 테스트해도 통과되며, 막힌 쓰기가 성공한 것처럼 보인 적이 있다고 한다. 마지막 것은 Claude Code 쪽 문제일 수도 있다고 글쓴이가 덧붙였다.
- 순서를 지키게 할 뿐 테스트가 좋은지는 보지 않는다.
- 세션을 시작할 때 프로젝트의 `.claude/tdd-guard/data/` 아래에 규칙 파일이 없으면 만든다.

## 비슷한 것

- [검사 수단 주기](check-loop.md): 직접 짧은 훅을 거는 방법. 모델을 부르지 않아서 가볍다.
- [superpowers](superpowers.md): 테스트 먼저 쓰기를 안내문(스킬)으로 시킨다. 막지는 않는다.
- Probity: 같은 사람이 만든 후속 도구. 테스트 순서 말고 다른 규칙도 걸 수 있고 Codex, GitHub Copilot CLI에서도 쓴다고 한다. 따로 조사하지는 않았다.

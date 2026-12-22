---
id: lsp-plugins
name: 언어 서버 플러그인 (pyright-lsp, typescript-lsp 등)
kind: plugin
categories: [quality]
verdict: watch
evidence: official
summary: 클로드가 파일을 고칠 때마다 타입 오류나 빠진 import를 바로 알려 주는 언어별 공식 플러그인. 편집기가 빨간 줄을 긋는 것과 같은 검사다
install: 언어 서버 프로그램을 먼저 깐 뒤(파이썬이면 pipx install pyright) claude plugin install pyright-lsp@claude-plugins-official, TypeScript면 npm install -g typescript-language-server typescript 다음에 claude plugin install typescript-lsp@claude-plugins-official
grants: 그 언어의 파일을 처음 고칠 때 언어 서버(타입 오류 등을 찾는 프로그램, 따로 깔아야 한다)가 내 컴퓨터에서 뜬다. 그 뒤로 파일을 고칠 때마다 오류 목록이 클로드에게 자동으로 들어간다. 언어 서버는 메모리를 쓰고, 큰 프로젝트에서는 많이 먹을 수 있다. 코드 위치를 찾는 읽기 전용 도구(LSP)도 하나 생긴다. 자동 실행 규칙(훅)과 MCP 설정은 없다
scope: user
sources:
  - https://code.claude.com/docs/en/plugins/code-intelligence.md
  - https://github.com/anthropics/claude-plugins-official/tree/main/plugins/pyright-lsp
  - https://scottspence.com/posts/revisiting-lsp-in-claude-code
  - https://news.ycombinator.com/item?id=48295884
  - https://circleci.com/blog/claude-code-lsp/
  - https://www.amazingcto.com/lsp-in-claude/
  - https://code.claude.com/docs/en/changelog
checked: 2026-12-07
---

## 무엇인가

언어 서버는 편집기(VS Code 같은 것)가 타입 오류에 빨간 줄을 긋고 "이 함수가 어디서 정의됐나"를 찾아 줄 때 뒤에서 도는 프로그램이다. 이 플러그인들은 그 프로그램을 클로드에 이어 준다. 언어마다 하나씩 있다.

공식 문서의 표에는 열세 가지가 있다: C/C++, C#, Go, Java, Kotlin, Liquid, Lua, PHP, 파이썬(`pyright-lsp`), Ruby, Rust, Swift, TypeScript와 JavaScript(`typescript-lsp`). Liquid용만 Shopify가 관리하고 나머지는 Anthropic이 관리한다.

깔면 두 가지가 생긴다.

1. **고친 직후 오류 알림.** 클로드가 파일을 고치거나 쓸 때마다 언어 서버가 찾은 오류와 경고가 클로드에게 들어간다. 컴파일이나 타입 검사를 따로 돌리지 않아도 자기가 낸 타입 오류, 빠진 import, 문법 오류를 본다.
2. **코드 찾기 도구.** 정의와 쓰이는 곳을 글자 검색 대신 언어 서버에 물어서 찾는 도구(`LSP`)가 생긴다. 읽기만 한다.

플러그인 자체는 "어떤 명령으로 서버를 띄우고 어떤 확장자를 맡는지"를 적은 설정이 전부다. 언어 서버 프로그램은 따로 깔아야 한다. 파이썬이면 `pyright`, TypeScript면 `npm install -g typescript-language-server typescript`.

## 언제 쓰나

타입이 있는 언어로 된 프로젝트에서, 클로드가 고친 직후에 타입 오류를 스스로 보게 하고 싶을 때. 예: 파이썬 프로젝트에 `pyright-lsp`를 깔아 두면, 클로드가 함수에 틀린 타입의 값을 넘겼을 때 고친 바로 다음에 그 오류가 클로드에게 보인다.

## 왜 이렇게 판단했나

**지켜보기.** 공식이고 깔기도 쉽지만, 오래 써 본 사람들의 결과가 좋지 않은 쪽으로 갈린다. 같은 효과는 타입 검사를 명령으로 돌리게 하는 것([검사 수단 주기](check-loop.md))으로도 대부분 얻는다.

- **Scott Spence(2026년 10월, 직접 써 본 글)**: 약 650번의 세션에서 클로드가 코드 찾기 도구를 부른 것은 32번뿐이었다. 쓰이는 곳 찾기는 글자 검색(grep)이 더 빠르고 정확했고, 새 세션 19번 중 18번에서 첫 "쓰이는 곳 찾기"가 정의 한 곳만 돌려줬다. 그래도 언어 서버 연결 자체는 계속 쓴다(공식 TypeScript 플러그인은 끄고, 설정을 고친 자기 것을 쓴다). 결론은 "고친 직후 오류 알림 때문에 둔다, 쓰이는 곳 찾기는 글자 검색이 낫다"다.
- **해커뉴스 사용자 mil22(직접 써 본 댓글)**: Rust, 파이썬, Dart용을 두 달쯤 썼는데 코드 찾기 도구가 불린 것은 한 번이었고, 서버가 메모리를 바닥냈다. 오류 알림도 세어 봤다. 파이썬용(ty)은 627번의 세션 중 186번에서 알림이 들어왔고, 지적 33개 중 실제로 고친 것은 1개였다. 전부 지웠다고 한다. 공식 표에 없는 언어(Dart)와 다른 파이썬 언어 서버를 쓴 것이라, 공식 플러그인만의 결과는 아니다.
- **CircleCI의 시험(2026년 6월)**: 큰 TypeScript 저장소에서 쓰이는 곳을 찾게 했더니, Sonnet 4.6에서는 언어 서버 쪽이 34% 빨랐고 하나도 빠뜨리지 않았다. Opus 4.8에서는 차이가 거의 없었다. 다만 `CLAUDE.md`에 "언어 서버를 먼저 써라"를 적어 준 조건이고, 몇 번 돌렸는지 밝히지 않았고, 글 끝에서 자기 제품을 판다. 그래서 무게를 낮춰 봤다.
- **Stephan Schmidt(CTO 코치, 2026년 3월)**: 켜 두라고 권하는 글이다. 그러면서도 큰 프로젝트에서는 파이썬과 Rust의 언어 서버가 메모리를 많이 먹으니 느려지면 끄라고 한다.
- 2026년 12월 1일 변경 기록(2.1.334)에도 코드 찾기 도구의 오류 수정이 세 건 있다. 아직 다듬는 중으로 보인다.

출처끼리 엇갈린다. CircleCI는 도움이 된다고 하고, 개인 두 사람은 거의 쓰이지 않았다고 한다. 긴 기간의 실제 기록을 센 개인 두 사람 쪽을 더 무겁게 봤다. "고친 직후 오류 알림"은 값이 있을 수 있어서 비추천이 아니라 지켜보기로 뒀다.

## 조심할 점

- **메모리를 먹는다.** 서버가 프로젝트를 훑는 동안 메모리 사용이 늘어난다고 공식 문서에도 적혀 있다.
- **언어 서버 프로그램이 없으면 조용히 안 돈다.** `/plugin`을 열어 Errors 탭에 "Executable not found" 줄이 있는지 본다.
- **여러 패키지를 한 저장소에 둔 프로젝트(모노레포)에서는 틀린 오류가 나올 수 있다.** 멀쩡한 import를 못 찾는다고 하는 식이다(공식 문서).
- **클라우드 세션에서는 서버가 뜨지 않는다.** 오류 알림도 코드 찾기도 없다.
- 셸 명령으로 바꾼 파일은 서버가 못 볼 수 있다(Scott Spence).
- 컴퓨터에 언어 서버가 이미 있으면 클로드 코드가 "LSP plugin recommendation"이라는 창을 띄워 깔겠냐고 물을 수 있다. 원하지 않으면 "Never for this plugin"이나 "Disable all LSP recommendations"를 고른다.

## 비슷한 것

- [검사 수단 주기](check-loop.md): 멈출 때 타입 검사를 돌리는 훅을 걸면 같은 오류를 잡는다. 메모리를 계속 쓰지 않는다.
- 클로드가 원래 쓰는 글자 검색: 쓰이는 곳 찾기는 이것으로 충분했다는 후기가 둘 있다.

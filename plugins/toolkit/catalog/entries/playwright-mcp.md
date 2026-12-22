---
id: playwright-mcp
name: Playwright MCP (브라우저를 직접 눌러 보며 확인하기)
kind: mcp
categories: [quality, web, game]
signals: ["package:playwright", "package:@playwright/*", "package:pytest-playwright"]
verdict: watch
evidence: multiple
summary: 클로드가 브라우저를 열어 버튼을 누르고 글자를 넣어 보면서 웹 화면이 제대로 동작하는지 직접 확인하게 해 주는 Microsoft의 MCP 도구
install: claude plugin install playwright@claude-plugins-official
grants: 클로드가 브라우저를 열고, 누르고, 입력하고, 화면 구조를 읽게 하는 MCP 서버(클로드에 도구를 더해 주는 프로그램)가 생긴다. 띄울 때 npm에서 그때의 최신판을 받아 내 컴퓨터에서 돌리므로, 어제와 오늘 도는 프로그램이 다를 수 있다. 기본 도구에는 내 컴퓨터에서 임의의 코드를 실행할 수 있는 것(browser_run_code_unsafe), 페이지 안에서 자바스크립트를 돌리는 것, 내 컴퓨터의 파일을 올리는 것도 있다. 연 페이지 안의 글이 클로드에게 엉뚱한 일을 시킬 수 있다. 로그인한 상태가 평소 브라우저와 따로인 전용 프로필에 계속 남는다(--isolated 옵션으로 띄우면 매번 빈 프로필로 시작한다). 자동 실행 규칙(훅)은 없다
scope: project
sources:
  - https://github.com/microsoft/playwright-mcp
  - https://github.com/anthropics/claude-plugins-official/tree/main/external_plugins/playwright
  - https://code.claude.com/docs/en/chrome.md
  - https://code.claude.com/docs/en/skills.md
  - https://www.checklyhq.com/blog/mcp-vs-cli-token-efficiency/
  - https://dev.to/aswani25/playwright-cli-vs-playwright-mcp-which-should-you-use-with-claude-code-1olh
  - https://www.vincentschmalbach.com/how-to-let-a-coding-agent-test-your-web-app-in-a-browser-with-playwright-mcp/
checked: 2026-12-07
---

## 무엇인가

Playwright는 Microsoft가 만든 브라우저 자동 조작 도구다. Playwright MCP는 그것을 클로드가 쓸 수 있는 도구 묶음(MCP 도구)으로 내놓은 것이다. 깔면 클로드가 페이지를 열고, 버튼을 누르고, 입력 칸을 채우고, 결과를 읽을 수 있다.

기본으로는 화면을 그림으로 보지 않고, 페이지에 어떤 버튼과 입력 칸이 있는지를 글로 정리한 목록(접근성 트리)을 읽는다. 화면을 그림 파일로 찍는 도구도 따로 있다. 기본으로는 브라우저 창이 눈에 보이게 뜨고, 옵션을 주면 창 없이 돈다. 로그인한 상태는 전용 프로필에 남는다. `--isolated` 옵션을 주면 매번 빈 프로필로 시작한다.

Anthropic의 공식 플러그인 목록에 `playwright`라는 이름으로 올라 있다. 내용물은 "Microsoft의 이 MCP 도구를 띄워라"는 설정 파일 하나다.

## 언제 쓰나

웹 화면을 고친 뒤 직접 눌러서 확인하게 하고 싶을 때. 예: "localhost:3000을 열고 로그인 폼에 틀린 값을 넣어서 오류 문구가 나오는지 봐 줘."

기본 기능인 크롬 연결을 못 쓰는 경우에 특히 맞는다. 크롬 연결은 Anthropic 유료 요금제로 로그인해야 하고(API 키로는 안 된다), 윈도우 안의 리눅스(WSL)에서는 안 되고, 내가 평소 쓰는 브라우저의 로그인 상태를 그대로 쓴다. 내 브라우저와 섞이지 않는 따로 뜬 브라우저가 필요하면 이쪽이다.

## 왜 이렇게 판단했나

**지켜보기.** 도구 자체는 Microsoft가 만들었고 공식 목록에도 있다. 그런데 기본 기능(크롬 연결, `/verify`)과 겹치고, 만든 곳도 코딩 에이전트에는 다른 방식을 권하며, 써 본 후기도 충분히 찾지 못했다.

- **기본 기능과 겹친다.** 클로드에는 크롬 연결(`claude --chrome`)이 들어 있어서 페이지를 열고, 폼을 채우고, 콘솔 오류를 읽을 수 있다. 앱을 실제로 띄워 보고 확인하는 기본 명령 `/verify`도 있다.
- **만든 곳이 코딩 에이전트에는 다른 방식을 권한다.** 저장소 설명에 코딩 에이전트를 쓴다면 명령줄 도구와 스킬 조합(Playwright CLI)이 나을 수 있다고 적혀 있다.
- **Claude Code에서 써 본 독립된 후기를 충분히 찾지 못했다.** 찾은 글은 토큰(AI 사용량) 비교가 대부분이고, 그 숫자도 엇갈린다.
  - Aswani Kumar(테스트 엔지니어)의 글은 처음에 MCP 쪽이 약 114,000토큰, 명령줄 쪽이 약 26,000토큰에서 27,000토큰이라는 숫자를 실었다. 이 숫자는 어디서 쟀는지가 글에 없다. 2026년 7월에 본인이 새 판으로 다시 재 보니 차이가 1%쯤이었다고 고쳐 적었다. 다만 다시 잰 것은 토큰이 아니라 글자 수(약 3,580자와 3,620자)이고, 어떤 에이전트로 쟀는지는 글에 없다.
  - Checkly의 Stefan Judis(2026년 7월)도 Claude Code에서 같은 일을 시켜 보고 MCP 쪽 48,000토큰에서 50,000토큰, 명령줄 쪽 45,000토큰에서 48,000토큰으로 "큰 차이 없다"고 했다. Checkly는 관련 제품을 파는 회사다.
  - 최근에 직접 잰 두 글이 모두 "차이가 거의 없다"고 해서 그쪽을 따랐다. Claude Code에서 토큰으로 잰 것은 Checkly 글 하나다. "MCP는 토큰을 많이 먹는다"는 말은 옛 판 이야기로 보인다.
- Vincent Schmalbach의 글은 쓰는 법을 설명한 글이다(직접 Claude Code에서 써 봤다는 내용은 없다). 짚은 점은 쓸 만하다. 한 번 눌러 본 것만으로는 다음에 또 돌릴 수 있는 테스트가 안 되니, 확인된 흐름은 Playwright 테스트 파일로 남기라는 것이다. 구조만 읽으므로 "보기에 괜찮은지"는 알 수 없다는 점도 적었다.

웹 프로젝트를 한다면 먼저 기본 기능(`/verify`, 크롬 연결)을 써 보고, 부족할 때 이것을 본다.

## 조심할 점

- **판이 고정돼 있지 않다.** 공식 목록의 설정은 `@latest`, 곧 그때그때 가장 새 판을 npm에서 받아 돌린다. 어제와 오늘 도는 프로그램이 다를 수 있다. Schmalbach도 판을 고정하라고 권한다.
- **기본 도구에 위험한 것이 섞여 있다.** 따로 켜지 않아도 들어 있는 도구 가운데 `browser_run_code_unsafe`는 저장소 설명이 스스로 "원격 코드 실행과 같다(RCE-equivalent)"고 적은 도구다. Playwright를 돌리는 프로그램 안에서, 곧 내 컴퓨터에서 임의의 자바스크립트를 실행한다. 페이지 안에서 자바스크립트를 돌리는 도구(`browser_evaluate`)와 내 컴퓨터의 파일을 올리는 도구(`browser_file_upload`)도 기본이다. 권한 확인 창에서 이 도구들을 "항상 허용"으로 두지 않는다.
- **보안 울타리가 아니다.** 저장소 설명에 "Playwright MCP is not a security boundary"라고 적혀 있다. 클로드가 연 페이지 안의 글이 클로드에게 엉뚱한 일을 시킬 수 있으니, 내 개발 서버와 테스트용 계정으로만 쓰는 편이 안전하다.
- **로그인 상태가 남는다.** 기본 프로필은 로그인 정보를 계속 갖고 있다. 원하지 않으면 `--isolated`로 띄운다.
- 도구 설명이 대화에 실린다. Checkly 글은 2025년에 약 5,900토큰이었고, 지금은 필요할 때만 싣는 방식이 생겨 줄었다고 한다. 웹 프로젝트에서만 쓰려면 프로젝트 범위로 깐다.

## 비슷한 것

- 기본 기능 크롬 연결(`claude --chrome`, 상태는 `/chrome`): 내 크롬에 깐 확장 프로그램을 통해 브라우저를 다룬다. 콘솔 오류 읽기, 폼 채우기, 조작 과정을 움직이는 그림(GIF)으로 남기기가 된다.
- 기본 명령 `/verify`, `/run`: 프로젝트의 앱을 빌드하고 띄워서 바뀐 것이 실제로 되는지 본다. 웹만이 아니라 명령줄 프로그램과 서버에도 쓴다.
- [검사 수단 주기](check-loop.md): 브라우저로 한 번 확인한 흐름을 테스트로 남겨 두면 다음부터는 클로드가 그 테스트를 돌려서 확인한다.

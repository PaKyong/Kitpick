---
id: chrome-devtools-mcp
name: Chrome DevTools MCP (크롬 개발자 도구로 재서 찾기)
kind: plugin
categories: [web]
verdict: recommended
evidence: multiple
summary: 페이지가 왜 느린지, 어떤 요청이 실패했는지, 콘솔에 무슨 오류가 났는지를 클로드가 크롬 개발자 도구로 직접 재서 찾게 해 주는 구글 크롬 쪽 도구
start: 느린 페이지를 두고 "localhost:3000 첫 화면을 성능 기록으로 재 보고, 가장 큰 그림이 늦게 뜨는 이유를 찾아서 고쳐 줘"처럼 말한다
install: claude plugin install chrome-devtools-mcp@claude-plugins-official
grants: 크롬을 띄워 다루는 MCP 서버(클로드에 도구를 더해 주는 프로그램)와 스킬 묶음이 생긴다. 서버는 npm에서 받고, 새 판이 있는지도 주기적으로 묻는다. 사용 통계가 기본으로 구글에 간다(환경 변수 CHROME_DEVTOOLS_MCP_NO_USAGE_STATISTICS 로 끈다). 성능을 재면 페이지 주소도 구글에 갈 수 있다(--no-performance-crux 옵션으로 끄는데, 플러그인에서는 어디에 적는지 확인하지 못함). 클로드가 페이지에서 아무 자바스크립트나 돌리고, 내 컴퓨터의 파일을 브라우저에 열거나 웹 페이지에 올릴 수 있다. 띄운 크롬에 로그인해 두면 그 상태가 다음에도 남을 수 있다. 도구 설명이 대화 공간을 꽤 차지한다. 자동 실행 규칙(훅)은 없다
scope: project
sources:
  - https://github.com/ChromeDevTools/chrome-devtools-mcp
  - https://raw.githubusercontent.com/ChromeDevTools/chrome-devtools-mcp/main/.claude-plugin/plugin.json
  - https://raw.githubusercontent.com/ChromeDevTools/chrome-devtools-mcp/main/docs/tool-reference.md
  - https://raw.githubusercontent.com/ChromeDevTools/chrome-devtools-mcp/main/docs/configuration.md
  - https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/.claude-plugin/marketplace.json
  - https://raw.githubusercontent.com/ChromeDevTools/chrome-devtools-mcp/a878bcad39584337e055778353246820deafa7c0/.claude-plugin/plugin.json
  - https://github.com/ChromeDevTools/chrome-devtools-mcp/tree/main/skills
  - https://stevekinney.com/writing/driving-vs-debugging-the-browser
  - https://dev.to/ayyazzafar/i-tested-all-3-browser-tools-for-claude-code-heres-the-best-one-1cn5
  - https://code.claude.com/docs/en/chrome.md
checked: 2026-12-07
---

## 무엇인가

크롬에는 개발자 도구(F12를 누르면 뜨는 창)가 들어 있다. 페이지가 뜨는 데 걸린 시간, 오간 네트워크 요청, 콘솔 오류, 메모리 사용을 볼 수 있다. Chrome DevTools MCP는 그 개발자 도구를 클로드가 직접 쓸 수 있게 내놓은 도구 묶음이다. GitHub의 ChromeDevTools 조직이 만들고, Anthropic의 공식 플러그인 목록에 올라 있다.

깔면 클로드가 크롬을 따로 띄워서 이런 일을 한다.

- **성능 재기**: 페이지를 여는 과정을 기록하고, 무엇이 늦게 그려졌는지 분석한다.
- **네트워크 보기**: 어떤 요청이 나갔고 무엇이 돌아왔는지 본다.
- **콘솔과 화면**: 콘솔 메시지를 읽고, 화면을 찍고, 품질 점검(Lighthouse)을 돌린다.
- **메모리**: 메모리 상태를 찍어서 새는 곳을 찾는다.
- **조작**: 누르기, 입력하기, 페이지 옮기기, 화면 크기와 느린 통신망 흉내 내기.

확인한 날 저장소의 도구 목록 문서에는 도구가 63개 실려 있다(메모리 분석이 14개, 입력 조작이 10개). 플러그인으로 깔면 스킬(작업 안내문)도 같이 온다. 저장소 최신 판의 스킬 폴더에는 8개가 있다. 저장소 설명의 표에는 7개만 실려 있고, 빠진 하나는 개발자 도구에서 요소를 짚어 보여 주는 스킬(`inspect-in-devtools`)이다. 공식 목록이 고정해 둔 판의 스킬 폴더에는 이것이 없이 7개다. 이름으로 보면 접근성 점검, 쿠키 문제, 가장 큰 그림이 늦게 뜨는 문제(LCP), 메모리 새는 곳 찾기, 문제 해결 등을 다룬다. 스킬 내용까지 읽어 보지는 못했다.

## 언제 쓰나

"되긴 되는데 느리다", "어떤 요청이 실패하는지 모르겠다" 같은 문제를 파고들 때. 예: "localhost:3000 첫 화면을 성능 기록으로 재 보고, 가장 큰 그림이 늦게 뜨는 이유를 찾아서 고쳐 줘."

화면이 뜨는지 눌러 보는 정도의 확인이라면 먼저 [기본 기능](browser-check.md)을 쓴다. 이 도구는 기본 기능에 없는 "재서 찾기"가 필요할 때 더한다.

## 왜 이렇게 판단했나

**추천.** 다만 쓰임새를 좁혀서 권한다. 성능, 네트워크, 메모리 문제를 찾을 때다.

- **기본 기능에 없는 일을 한다.** 클로드의 크롬 연결 문서에 적힌 기능은 콘솔 읽기, 폼 채우기, 화면 저장 같은 것이고 성능 기록이나 메모리 분석은 없다. Ayyaz Zafar의 비교 글도 크롬 연결의 약점으로 "성능 분석이 없다"를 꼽는다.
- **만든 곳이 확실하고 활발하다.** 확인한 날 GitHub 별은 약 61,300개, 커밋은 1,760개다. 라이선스는 Apache-2.0이다.
- **독립된 글 두 곳이 같은 쓰임새로 권한다.**
  - Steve Kinney(2026년 4월)는 실제 코드에 이 도구들을 붙여 써 본 사람이다. "Playwright는 브라우저를 모는 도구이고 Chrome DevTools MCP는 브라우저를 진단하는 도구"라고 나눈다. 테스트처럼 되풀이할 조작은 Playwright, 성능·네트워크·콘솔·메모리 조사는 이쪽을 권한다.
  - Ayyaz Zafar는 Claude Code에서 브라우저 도구 셋을 견주고 이 도구를 "가장 좋은 진단 도구"라며 먼저 깔라고 했다. 다만 어떻게 시험했는지는 글에 없어서 무게를 낮췄다.
- 두 글 모두 약점도 적었다(아래). 얼마나 빨리 문제를 찾는지 숫자로 잰 자료는 찾지 못했다.
- 아래 "조심할 점"처럼 기본 설정이 꽤 넓게 열려 있다. 그래도 추천을 유지한 것은, 위험한 쪽 대부분이 "내 개발 서버와 시험용 계정에만 쓰고, 평소 쓰는 크롬에 붙이지 않는다"로 피할 수 있어서다. 그렇게 쓸 자신이 없으면 [기본 기능](browser-check.md)에 머문다.

## 조심할 점

- **사용 통계를 구글로 보내는 것이 기본으로 켜져 있다.** 저장소 설명에 따르면 도구 성공률, 걸린 시간, 환경 정보를 모은다. 끄려면 환경 변수 `CHROME_DEVTOOLS_MCP_NO_USAGE_STATISTICS`를 정해 두거나 서버를 `--no-usage-statistics` 옵션으로 띄운다. 자동 작업 환경에서 흔히 쓰는 환경 변수 `CI`가 있어도 꺼진다.
- **성능 도구는 잰 페이지의 주소를 구글 서비스(CrUX)에 보낼 수 있다.** 실제 사용자 통계를 받아 오기 위해서다. `--no-performance-crux` 옵션으로 끈다. 플러그인으로 깔았을 때 이 옵션을 어디에 적는지는 확인하지 못함.
- **도구 설명이 무겁다.** Kinney는 "도구 설명이 무겁고 에이전트가 매번 그 값을 치른다"고 썼다. 도구를 3개로 줄여 띄우는 `--slim` 옵션이 있다. Zafar는 도구 설명이 대화 공간의 약 9%를 차지한다고 적었는데, 도구 수가 지금보다 적던 때(26개)의 숫자다. 늘 켜 두지 말고 필요한 프로젝트에만 깐다.
- **띄운 크롬의 로그인이 남는다.** 문서에 따르면 기본으로 `~/.cache/chrome-devtools-mcp/chrome-profile` 폴더를 프로필로 계속 쓴다. 한 번 어느 사이트에 로그인해 두면 다음 세션에서도 그 상태가 남아 있을 수 있다는 뜻이다(문서가 "로그인이 남는다"고 직접 적지는 않았다). 매번 깨끗하게 쓰려면 `--isolated` 옵션을 준다. 크롬을 닫을 때 지워지는 임시 프로필을 쓴다.
- **평소 쓰는 크롬에 붙일 수도 있다.** `--autoConnect` 옵션을 주고 크롬에서 원격 디버깅을 켜 두면, 따로 띄우지 않고 내가 쓰고 있는 크롬에 연결한다. 그러면 내 모든 로그인과 열린 탭이 클로드 손에 들어간다. 기본값은 꺼짐이다. 켜지 않는다.
- **페이지 안에서 아무 자바스크립트나 돌린다.** 스크립트 실행 도구(`evaluate_script`)는 클로드가 쓴 코드를 페이지에서 돌리고, 내 컴퓨터에 있는 자바스크립트 파일을 읽어서 돌릴 수도 있다. 문서는 "자바스크립트를 가둬 두는 장치가 아니다"라고 적는다. `--javascriptEvaluation=false`로 끌 수 있다.
- **내 파일이 브라우저로 나갈 수 있다.** `file:` 주소로 내 컴퓨터의 파일을 여는 것이 기본으로 허용돼 있고(`--fileNavigations=false`로 막는다), 파일 올리기 도구(`upload_file`)는 내 파일을 웹 페이지의 파일 입력 칸에 올린다. 문서에는 클라이언트가 허락한 폴더가 없으면 파일을 읽고 쓰는 도구를 임시 폴더로 묶는다는 말도 있다. Claude Code에서 실제로 어디까지 열리는지는 확인하지 못함. 위 옵션들은 저장소 최신 문서 기준이고, 공식 목록이 고정한 1.11.0에도 다 있는지는 확인하지 못함.
- **새 판 확인으로 npm에 주기적으로 연결한다.** 새 판이 있으면 알림을 남긴다. 환경 변수 `CHROME_DEVTOOLS_MCP_NO_UPDATE_CHECKS`로 끈다.
- **크롬에서만 된다.** 공식으로 지원하는 것은 구글 크롬과 시험용 크롬(Chrome for Testing)뿐이다. 파이어폭스나 사파리 계열 확인은 [Playwright MCP](playwright-mcp.md) 쪽이다.
- **브라우저 안의 내용이 클로드에게 그대로 보인다.** 저장소 설명도 민감한 정보를 띄워 두지 말라고 한다. 내 개발 서버와 시험용 계정으로 쓴다.
- 서버가 뜰 때 npm에서 꾸러미를 받는다. Anthropic 공식 목록은 이 저장소의 특정 커밋(a878bca)을 가리키고, 그 커밋의 플러그인 설정은 1.11.0판을 받는다. 저장소의 최신 설정은 1.15.0을 받지만, 공식 목록으로 깔면 1.11.0이 온다.
- 저장소 설명에는 스킬이 특정 판의 도구에 맞춰 쓰여 있으니 서버를 올리면 스킬도 같이 올리라고 적혀 있다.

## 비슷한 것

- [브라우저로 직접 확인하게 하기](browser-check.md): 클로드 기본 기능. 페이지 열기, 누르기, 콘솔 읽기는 여기서 된다. 먼저 이것부터 쓴다.
- [Playwright MCP](playwright-mcp.md): 여러 브라우저에서 눌러 보고 테스트 파일로 남길 때. Kinney는 "모는 일은 Playwright, 진단은 이쪽"으로 나누고, Zafar는 Playwright를 여러 브라우저 확인이 필요할 때만 쓰라고 한다. Kinney의 글은 둘을 Claude Code에 함께 등록하는 명령도 싣고 있다.
- 같은 저장소가 명령줄 도구(`chrome-devtools`)와 그것을 쓰는 스킬도 내놓는다. MCP 대신 쓸 수 있는 길인데, 어느 쪽이 나은지 견준 글은 찾지 못했다.

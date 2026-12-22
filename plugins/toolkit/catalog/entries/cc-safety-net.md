---
id: cc-safety-net
name: CC Safety Net (위험한 명령을 막는 훅)
kind: plugin
categories: [security, infra]
verdict: watch
evidence: single
summary: 클로드가 도구를 쓰기 직전에 끼어들어 되돌릴 수 없는 명령(강제 푸시, 통째로 지우기 등)과 비밀 파일 읽기를 정해진 규칙으로 막는 커뮤니티 플러그인
install: 터미널에서 npx -y cc-safety-net@latest install --claude-code (만든 사람의 플러그인 목록 cc-marketplace 를 더하고 플러그인을 컴퓨터 전체 범위로 깐다. Node.js 22 이상 필요)
grants: 설치 명령이 컴퓨터 전체에 깔아, 모든 프로젝트에 자동 실행 규칙(훅) 하나가 걸린다(클로드 안의 /plugin에서 깔면 범위를 고른다). 클로드가 어떤 도구를 쓰든(파일 읽기도) 그때마다 프로그램이 먼저 돌아, 되돌리기 어려운 명령이나 .env 같은 비밀 파일 읽기를 거절하거나 사람에게 묻게 한다. 다만 명령의 글자를 보고 판단해서, 스크립트 파일로 만들어 돌리면 못 막는다. 훅이 오류를 내면 그냥 통과시킨다. 판정 기록이 내 컴퓨터에 30일 남는데, 낯선 모양의 비밀값은 그대로 적힐 수 있다. 훅 자체는 바깥과 통신하지 않는다고 하지만, 설치·점검·설정 화면 명령은 npm에, 규칙 묶음을 받을 때는 GitHub에 접속한다. 부를 때만 쓰는 스킬이 하나 생기고 MCP 서버는 없다
scope: user
sources:
  - https://github.com/kenryu42/cc-safety-net
  - https://raw.githubusercontent.com/kenryu42/cc-safety-net/plugin/hooks/hooks.json
  - https://raw.githubusercontent.com/kenryu42/cc-safety-net/main/src/hosts/hook/pre-tool-use.ts
  - https://raw.githubusercontent.com/kenryu42/cc-safety-net/main/docs/secret-protection-known-limitations.md
  - https://raw.githubusercontent.com/kenryu42/cc-marketplace/main/.claude-plugin/marketplace.json
  - https://ccsafetynet.com/docs/installation/claude-code
  - https://ccsafetynet.com/privacy
  - https://unpkg.com/cc-safety-net@2.9.1/dist/cli.js
  - https://raw.githubusercontent.com/kenryu42/cc-safety-net/main/README.md
  - https://code.claude.com/docs/en/hooks-guide.md
  - https://code.claude.com/docs/en/permission-modes.md
  - https://github.com/Dicklesworthstone/destructive_command_guard
checked: 2026-12-07
---

## 무엇인가

J Liew(GitHub 이름 kenryu42)라는 개발자가 만든 플러그인이다. Anthropic 공식 플러그인 목록에는 없다. 클로드가 도구를 쓰기 직전에 도는 훅(자동 실행 규칙) 하나로 되어 있고, 명령을 뜯어 읽어서 위험하면 실행 전에 막는다.

저장소 설명에 나오는 막는 대상은 이렇다.

- 되돌리기 어려운 git 명령: `git reset --hard`, `git push --force` 등
- 위험한 곳을 향한 `rm -rf`
- 인터넷에서 받은 스크립트를 바로 실행하는 것(`curl … | bash`)
- 비밀 파일 접근: SSH 키, `.env`, `~/.aws`, AI 도구의 로그인 정보. 터미널 명령으로 읽든 클로드의 파일 도구로 읽든 막는다

단계는 셋이다(보통, 엄격, 편집증). 보통 단계에서는 판단이 안 서는 명령 일부를 사람에게 묻고, 위 두 단계에서는 묻는 일이 없다고 설치 문서에 적혀 있다.

왜 훅인가. 공식 훅 문서에 따르면 훅이 "거절"이라고 답하면 어떤 권한 방식에서도 그 도구 실행이 막힌다. 확인 창을 모두 끈 방식(`--dangerously-skip-permissions`)에서도 그렇다.

## 언제 쓰나

확인 창을 끄고 돌리는 일이 잦거나, 클로드가 작업 내용을 `git reset --hard`로 날린 적이 있어서 "이 명령만은 절대 안 된다"를 규칙으로 못박고 싶을 때.

자동 모드를 쓰는 사람은 먼저 겹치는 부분을 본다. 자동 모드의 검사 모델도 `curl | bash`, 강제 푸시, `git reset --hard`, 세션 전부터 있던 파일을 되돌릴 수 없게 지우는 것을 기본으로 막는다(공식 문서). 차이는 자동 모드가 모델의 판단이고, 이쪽은 정해진 규칙이라는 점이다.

## 왜 이렇게 판단했나

**지켜보기.** 저장소에서 확인한 내용은 깔끔하지만, 만든 사람의 글 말고는 써 본 사람의 평을 찾지 못했다. 기본 기능과 겹치는 부분도 크다.

저장소에서 직접 확인한 것(플러그인으로 깔리는 `plugin` 가지 기준):

- 훅은 `PreToolUse`(도구를 쓰기 직전) 하나뿐이다. 권한 확인을 대신 허락하는 훅(`PermissionRequest`)은 없다. MCP 서버 설정 파일도 없다.
- 훅의 답을 만드는 코드에서 찾은 것은 "거절"과 "사람에게 묻기" 둘이다. 사람 대신 "허락"하는 답은 찾지 못했다. 코드 전체를 읽은 것은 아니다.
- 한계를 적은 문서가 저장소에 따로 있다. 예를 들어 파이썬 한 줄 코드 안에서 글자를 이어 붙여 `.env`라는 이름을 만들어 내면 못 잡는다고 스스로 적는다.
- 확인한 날 나흘 전(2026-12-03)에 2.9.1 판이 나왔다. GitHub 별은 2,187개, 라이선스는 MIT다.

조심스럽게 본 점:

- **독립된 평이 없다.** 검색에서 나온 것은 만든 쪽 문서와 도구 목록 사이트뿐이었다. 그래서 근거는 "한 곳"이다.
- **기본 기능과 겹친다.** 위 자동 모드 말고도, 비밀 파일은 [권한 설정 틀](permission-template.md)의 금지 규칙과 [명령 샌드박스](bash-sandbox.md)의 비밀 파일 막기가 한다. 훅 하나만 직접 쓰는 방법도 공식 훅 문서에 예시로 있다(`.env`를 못 고치게 하는 스크립트, `rm -rf`가 든 명령을 거절하는 스크립트).
- **울타리가 아니다.** 저장소 설명이 직접 "샌드박스가 아니다. 프로세스를 가두지도, 네트워크를 보지도 않는다"고 적는다. 명령의 글자를 보고 판단하므로, 스크립트 파일을 만들어 돌리는 식으로 돌아가면 못 본다.

## 조심할 점

- **모든 도구 사용에 프로그램이 한 번씩 돈다.** 훅에 "어떤 도구에만"이라는 조건이 없어서 파일 읽기 같은 것에도 돈다. 얼마나 느려지는지 잰 자료는 찾지 못했다.
- **오류가 나면 그냥 통과시킨다.** 설치 문서가 "클로드의 훅은 기본으로 실패하면 통과"라고 적는다. 막아 주고 있다고 믿는 동안 실제로는 안 돌고 있을 수 있다. `npx cc-safety-net doctor`로 확인하라고 한다.
- **`.env` 읽기도 막는 대상이다.** 저장소 설명대로라면, 클로드에게 `.env`를 보여 주며 일하던 프로젝트에서는 그 읽기가 막힌다.
- **판정 기록에 비밀값이 남을 수 있다.** 기록은 30일 보관된다. 알려진 모양의 키는 가리지만 낯선 모양은 그대로 적힐 수 있다고 개인정보 문서에 나온다.
- **설치 안내가 "에이전트에게 맡기라"는 식이다.** README 첫 설치법이 "이 주소의 글을 읽고 따라 하라"는 한 줄을 AI에게 붙여 넣으라는 것이다. 그 방법 대신 위의 `npx` 명령이나 `/plugin`에서 직접 깐다. 깔기 전에 [살펴보는 순서](plugin-vetting.md)를 따른다.
- **설치 명령은 컴퓨터 전체에 깐다.** npm에 올라온 2.9.1 판의 설치 프로그램을 읽어 보니 `claude plugin marketplace add kenryu42/cc-marketplace` 다음에 `claude plugin install cc-safety-net@cc-marketplace`를 범위 지정 없이 실행한다. 그래서 모든 프로젝트의 세션에 훅이 걸린다. 프로젝트 하나에서만 써 보려면 이 명령 대신 세션 안의 `/plugin`에서 깔면서 범위를 고른다.
- 설치 프로그램에서 `CLAUDE.md`를 건드리는 글은 찾지 못했다. 상태 줄에 쓸 글을 찍어 주는 명령(`statusline`)은 들어 있지만, 설치가 그것을 상태 줄에 거는 부분은 찾지 못했다. 낱말로만 찾아본 것이라 다 읽은 것은 아니다.
- **훅은 통신하지 않지만 다른 명령은 한다.** 개인정보 문서에 따르면 설치, 점검(`doctor`), 설정 화면 명령은 새 판이 있는지 npm 서버(registry.npmjs.org)에 물어보고, 규칙 묶음을 받아 올 때는 GitHub에 접속한다. 플러그인으로 깐 훅은 `npx`를 거치지 않는다고 한다.
- README에 AI API를 묶어서 싸게 판다는 업체들의 광고가 실려 있고(읽은 부분에서 세 곳), 광고마다 본 횟수를 세는 1픽셀 그림이 붙어 있다. 도구의 동작과는 별개지만, 만든 쪽이 광고로 돈을 번다는 점은 알고 본다.
- 판정 기록이 쌓이는 곳은 `~/.cc-safety-net/logs`다. 만든 쪽 설명으로는 훅이 AI를 부르지는 않는다.

## 비슷한 것

- 자동 모드(기본 기능): 검사 모델이 위험한 행동을 막는다. 깔 것이 없다.
- [권한 설정 틀](permission-template.md): 금지 규칙으로 특정 명령과 파일을 막는다. 공식 훅 문서는 훅에 거는 "어떤 명령에만 돌지" 조건이 완벽하지 않다며, 꼭 허락하거나 막아야 하는 것은 권한 규칙으로 하라고 권한다.
- [명령 샌드박스](bash-sandbox.md): 글자를 보고 막는 것이 아니라 운영체제가 실제로 닿지 못하게 한다.
- destructive_command_guard(dcg): 같은 일을 하는 다른 커뮤니티 도구. 별이 더 많고(6,405개) 확인한 날 하루 전에도 새 판이 나왔다. 다만 라이선스에 OpenAI와 Anthropic 쪽 사람은 쓸 수 없다는 조항이 붙어 있고, 따로 실행 파일을 깔아야 한다. 자세한 동작은 다 읽지 못했다.

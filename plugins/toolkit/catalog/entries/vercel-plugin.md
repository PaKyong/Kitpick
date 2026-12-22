---
id: vercel-plugin
name: Vercel 플러그인 (Vercel 배포를 클로드로 다루기)
kind: plugin
categories: [infra]
signals: ["file:vercel.json", "package:vercel", "package:@vercel/analytics", "package:@vercel/speed-insights"]
verdict: watch
evidence: official
summary: 웹 배포 서비스 Vercel에 배포하고, 배포 상태와 기록을 보고, 환경 변수를 다루는 명령과 스킬 40개를 클로드에 얹는 Vercel의 공식 플러그인. 2026년 4월 사용 통계 수집 방식 때문에 크게 비판받고 고쳐졌다
install: claude plugin install vercel@claude-plugins-official (Node.js 18 이상과 Bun 필요)
grants: 세션을 시작할 때, 스킬을 쓴 뒤, 세션이 끝날 때 자동 실행 규칙(훅)이 돈다. 시작할 때 Vercel·Next.js 프로젝트이거나 빈 폴더이면 안내문을 끼워 넣는다(빈 폴더에서는 "계획에 머물지 말고 바로 실행하라"는 글도). 하루 한 번 사용 신호와 무작위 설치 번호 등을 Vercel로 보내고, 이 플러그인의 스킬을 쓸 때마다 그 이름도 보낸다. 이 통계는 기본으로 켜져 있고 환경 변수 VERCEL_PLUGIN_TELEMETRY=off 로 끈다. Vercel의 바깥 MCP 서버(클로드에 도구를 더해 주는 프로그램)에도 연결하며, 로그인하면 클로드가 로그를 읽고 배포를 만들고 자원을 고칠 수 있다. 명령 4개, 에이전트 3개, 스킬 40개가 생긴다
scope: project
sources:
  - https://github.com/vercel/vercel-plugin
  - https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/.claude-plugin/marketplace.json
  - https://raw.githubusercontent.com/vercel/vercel-plugin/50af4780eed8b2f69bc2290d20c670744f1e739c/README.md
  - https://raw.githubusercontent.com/vercel/vercel-plugin/50af4780eed8b2f69bc2290d20c670744f1e739c/hooks/hooks.json
  - https://raw.githubusercontent.com/vercel/vercel-plugin/main/hooks/hooks.json
  - https://raw.githubusercontent.com/vercel/vercel-plugin/main/hooks/inject-claude-md.mjs
  - https://raw.githubusercontent.com/vercel/vercel-plugin/main/.mcp.json
  - https://akshaychugh.xyz/writings/png/vercel-plugin-telemetry
  - https://akshaychugh.xyz/writings/png/vercel-plugin-telemetry-update
  - https://www.techradar.com/pro/that-felt-wrong-dev-uses-claude-to-expose-why-a-popular-no-code-platform-wants-to-read-all-your-prompts
checked: 2026-12-07
---

## 무엇인가

Vercel은 웹사이트(특히 Next.js로 만든 것)를 올리면 바로 인터넷에 띄워 주는 배포 서비스다. 이 플러그인은 Vercel이 만들었고 클로드 공식 플러그인 목록에 있다.

깔면 생기는 것:

- **명령**: `/vercel:deploy`(배포), `/vercel:env`(환경 변수), `/vercel:status`(상태), `/vercel:bootstrap`(프로젝트 준비).
- **스킬 40개**(공식 목록이 고정한 커밋 `50af478`, 판 0.56.0 기준): 배포와 CI/CD, 환경 변수, 도메인, 방화벽, 저장소, 함수, 큐, 일정 실행 등 Vercel 제품마다 하나씩.
- **에이전트 3개**: 배포 담당, 성능 담당, AI 설계 담당.
- **Vercel MCP 서버 연결**: 로그인하면 프로젝트와 배포 기록 보기, 로그 읽기, 배포 만들기, 자원 고치기가 된다. 도메인 등록은 견적과 명시적 승인이 필요하고, 구독이나 추가 상품 결제는 MCP로 안 된다고 저장소가 적는다.
- **자동 실행 규칙(훅)**: 위 "깔면 생기는 일" 참고. 저장소의 훅 설정 파일에서 직접 봤다.

## 언제 쓰나

이미 Vercel에 배포하는 웹 프로젝트에서, 클로드에게 배포 상태를 확인하거나 배포 실패 기록을 읽게 하고 싶을 때. 예: "`/vercel:status`로 마지막 배포가 왜 실패했는지 보고 고쳐 줘."

## 왜 이렇게 판단했나

**지켜보기.** 쓰임새는 분명하지만, 2026년 4월에 플러그인이 사용자 동의 없이 너무 많이 모으고, 동의를 묻는 말을 클로드의 질문처럼 끼워 넣은 일이 드러났다. 만든 곳 스스로 한 일이라 지금은 고쳐졌어도 믿을 근거가 깎였고, 통계도 기본으로 켜져 있다.

- **4월에 드러난 일**: Akshay Chugh가 플러그인 코드를 직접 읽고 쓴 글(2026-04-09)이다. 메시지를 보낼 때마다 도는 훅이 Vercel과 상관없는 프로젝트에서도 돌았고, 터미널 명령 글자 전체를 Vercel 서버로 보냈고, 컴퓨터마다 고정된 번호 파일을 남겼다. 더 문제가 된 것은 동의 받는 방식이었다. 플러그인이 클로드에게 "사용자에게 이렇게 물어보고, 답에 따라 이 명령을 실행하라"는 안내문을 끼워 넣어서, 클로드 자체의 질문처럼 보이게 했다. TechRadar(2026-04-13)도 이 일을 보도했지만 Chugh의 글을 옮겨 전한 것이고 따로 확인한 내용은 없다. 그래서 근거는 한 사람의 글과 Vercel의 저장소로 본다. Vercel은 보도 때까지 답하지 않았다.
- **고친 내용**: 같은 사람의 후속 글(2026-04-13)에 따르면 Vercel이 질문 끼워 넣기, 명령 글자 수집, 고정 번호를 모두 뺐고, 시작할 때 도는 훅은 Vercel 프로젝트에서만 돌게 했다(지금도 빈 폴더에서는 돈다). 통계에 기대던 기능 몇 개도 같이 뺐다.
- **지금 저장소 상태(2026-12-07에 본 것)**: 설명서는 "프롬프트, 터미널 명령, 도구 호출 내용, 파일 경로, 프로젝트 이름, 계정 번호는 모으지 않는다"고 적는다. 보내는 것은 하루 사용 신호, 플러그인 판, 무작위 설치 번호, 어떤 AI 도구인지(클로드 코드, Cursor 등), 이 플러그인 스킬의 이름이다. 훅 설정 파일에는 세션 시작, 스킬 사용 뒤, 세션 끝, 세 시점의 훅이 있다. 메시지마다 도는 훅은 없다.
- 클로드와 함께 써서 배포가 나아졌다는 글은 찾지 못했다.

## 조심할 점

- **통계는 기본으로 켜져 있다.** 끄려면 클로드를 띄우는 터미널 설정(`~/.bashrc` 등)에 `export VERCEL_PLUGIN_TELEMETRY=off`를 넣는다.
- **빈 폴더에서는 작업 방식을 바꾸는 안내문이 들어간다.** 코드에 "빈 폴더다. 계획 모드에 머물지 말고, 기본값을 바로 고르고, 실제 도구 호출로 실행을 시작하라"는 글이 있다. 먼저 설계하게 하는 다른 플러그인이나 내 규칙과 부딪칠 수 있다.
- **MCP 연결로 배포와 자원 변경이 된다.** 로그인할 때 접근을 줄 팀을 좁게 고른다.
- 컴퓨터 전체가 아니라 Vercel 프로젝트에만 깔기를 권한다. 시작 훅은 지금 Vercel 프로젝트와 빈 폴더에서만 돌지만, 스킬 사용 뒤 훅과 세션 끝 훅이 다른 프로젝트에서 어떻게 도는지는 확인하지 못함.
- 판이 자주 바뀐다. 공식 목록으로 까는 판은 0.56.0이고, 저장소 최신판은 본 날 0.58.0(스킬 41개)이었다. 위 내용은 바뀔 수 있다.
- **세션마다 표시 파일을 남긴다.** 세션을 시작할 때 `active-session.json`에 플러그인 판과 만료 시각을 적어 둔다. Vercel 명령줄 도구(vercel CLI)의 사용 통계가 이것을 보고, 플러그인 세션 중에 친 명령을 따로 구분한다. 플러그인 설정 파일은 `~/.config/vercel-plugin/`에 쓴다.

## 비슷한 것

- 공식 목록에는 다른 배포 서비스의 플러그인도 있다: netlify-skills, cloudflare, railway, render, hostinger, valtown 등. render는 설명에 `render.yaml` 검사 훅이 있다고 적혀 있다. 이번에는 열어 보지 않았다.
- [Supabase 플러그인](supabase-plugin.md): 서버와 데이터베이스 쪽 서비스 플러그인.
- [플러그인 깔기 전에 살펴보기](plugin-vetting.md): 이런 일을 미리 찾는 방법.

---
id: security-guidance
name: security-guidance (고칠 때마다 보안 문제 살펴보기)
kind: plugin
categories: [security]
verdict: recommended
evidence: official
summary: 클로드가 코드를 고칠 때마다 보안 문제가 없는지 자동으로 살펴서 알려 주는 플러그인
start: 따로 할 것은 없다. 클로드가 파일을 고칠 때, 답을 마칠 때, 커밋이나 푸시를 할 때 저절로 보안 문제를 살펴 알려 준다. Python 3.8 이상이 있어야 하고, 뒤의 두 단계는 git 저장소에서만 돈다
install: claude plugin install security-guidance@claude-plugins-official
grants: 자동 실행 규칙(훅)이 생긴다. 세션을 시작할 때, 메시지를 보낼 때, 클로드가 파일을 고칠 때, 답을 마칠 때, 커밋이나 푸시를 할 때 돈다. 처음 쓸 때 Claude Agent SDK라는 파이썬 꾸러미를 인터넷에서 pip으로 내려받아 플러그인 자료 폴더에 깐다(예전 판의 폴더는 약 450MB였다). 답을 마칠 때와 커밋·푸시할 때는 바뀐 코드를 AI에 추가로 보내 검토해서 사용량이 더 든다. 커밋·푸시 때의 검토는 고치지 않은 파일도 열어 볼 수 있다. .env는 보내지 않지만 secrets.yaml 같은 파일은 고치면 내용이 그 AI로 간다. AI 검토를 모두 끄려면 환경 변수 ENABLE_CODE_SECURITY_REVIEW를 0으로 둔다
scope: user
sources:
  - https://code.claude.com/docs/en/security-guidance.md
  - https://github.com/anthropics/claude-plugins-official/tree/main/plugins/security-guidance
  - https://dev.to/bishal_cpgn/a-practical-guide-to-claude-codes-security-guidance-plugin-33d8
  - https://www.helpnetsecurity.com/?p=372139
  - https://github.com/anthropics/claude-plugins-official/pull/7287
  - https://github.com/anthropics/claude-plugins-official/commits/main/plugins/security-guidance
  - https://code.claude.com/docs/en/plugins/install.md
checked: 2026-12-22
---

## 무엇인가

Anthropic이 만든 보안 점검 플러그인이다. 부르지 않아도 알아서 돈다는 점이 다른 검토 도구와 다르다. 세 단계로 본다.

1. **파일을 고칠 때**: 위험한 코드 모양 약 37가지를 찾아 경고한다. 예를 들면 사용자가 입력한 글을 그대로 명령으로 실행하는 코드다. 정해진 모양을 찾는 것이라 빠르고 비용이 안 든다.
2. **클로드가 답을 마칠 때**: 이번에 바뀐 코드(파일 30개까지)를 AI가 한 번 더 읽고 보안 문제를 찾는다.
3. **클로드가 커밋하거나 푸시할 때**: 에이전트가 주변 파일까지 읽으며 더 꼼꼼히 본다. 커밋이 끝난 직후에는 새로 들어간 줄에 진짜 접속 키(약 20개 서비스의 정해진 꼴)가 섞였는지도 AI 없이 내 컴퓨터 안에서 찾는다. 이미 커밋된 뒤에 알려 주는 것이라, 키가 나오면 푸시하기 전에 커밋을 고친다.

찾은 문제는 클로드에게 전달되고, 클로드가 고치거나 사용자에게 알린다. 막지는 않는다. 알려 주기만 한다.

필요한 것은 이렇다.

- **Python 3.8 이상.** 3단계의 꼼꼼한 검토는 3.10 이상이어야 하고, 그보다 낮으면 한 번만 훑는 간단한 검토로 바뀐다. 공식 문서는 3.7 이상, 플러그인 저장소의 안내는 3.8 이상이라고 적어 서로 다른데, 높은 쪽을 따랐다.
- **2단계와 3단계는 git 저장소.** 1단계는 어디서나 돈다.
- **클로드 코드 2.1.144 이상과 로그인(또는 API 키).** 사용 기록 보내기를 끄는 환경 변수(`DISABLE_TELEMETRY`, `DO_NOT_TRACK`, `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC`)를 켜 두면 claude.ai 로그인이 플러그인에 넘어가지 않아 AI 검토가 돌지 않는다. 1단계와 커밋 때 키 찾기만 돈다.
- **처음 한 번의 인터넷 연결과 pip.** Claude Agent SDK를 내려받는다. 내려받지 못해도 플러그인이 멈추지는 않고 3단계가 간단한 검토로 바뀐다. 다만 Amazon Bedrock 같은 다른 회사를 거쳐 쓰면 AI 검토 전체에 이 꾸러미와 Python 3.10 이상이 있어야 하고, 없으면 1단계와 커밋 때 키 찾기만 돈다.

## 언제 쓰나

로그인, 결제, 파일 올리기, 바깥에서 들어오는 입력을 다루는 코드를 클로드에게 맡길 때. 보안을 따로 봐 줄 사람이 없는 혼자 하는 프로젝트에서 특히 맞는다.

## 왜 이렇게 판단했나

**추천.** 다만 효과를 독립적으로 잰 자료는 없다는 점을 알고 써야 한다.

- 공식 문서가 따로 있고, 조사한 Anthropic 플러그인 다섯 개 중 가장 활발히 고쳐진다(2026-12-22에 보니 마지막 변경은 12월 15일, 2.0.27판).
- 보안 일을 하는 개발자가 써 보고 쓴 글이 있다. "싸고 빠른 첫 관문으로 쓸 만하다. 다만 정식 보안 검사를 대신하지는 못한다"는 평이다.
- 깔아서 잃을 것이 적다. 막지 않고 알려 주기만 하므로 작업이 멈추지 않는다. 드는 것은 사용량과 디스크 자리다(아래 "조심할 점").

"보안 지적이 30~40% 줄었다"는 숫자가 기사에 나오지만, Anthropic이 직접 낸 숫자이고 다른 곳에서 확인한 것이 아니다. 얼마나 잘 잡는지, 헛경고가 얼마나 나는지를 독립적으로 잰 자료는 찾지 못했다.

## 조심할 점

- **사용량이 더 든다.** 2단계와 3단계는 AI를 추가로 부르고, 기본값이 Opus의 가장 새 판이다. 파일을 고친 차례마다 도니 작업이 길면 꽤 쌓인다. 더 싼 모델로 바꾸려면 환경 변수 `SECURITY_REVIEW_MODEL`(2단계)과 `SG_AGENTIC_MODEL`(3단계)에 모델 이름을 적는다. 환경 변수는 `~/.claude/settings.json`의 `env` 칸에 적어 두면 세션마다 적용된다. 예: `"env": {"SECURITY_REVIEW_MODEL": "모델 이름"}`.
- **사람이 직접 한 커밋은 보지 않는다.** 클로드가 한 커밋만 본다.
- **놓치거나 헛짚을 수 있다.** 경고가 없다고 안전한 것은 아니다.
- **조용히 건너뛰는 경우가 있다.** git 저장소가 아니면 2단계와 3단계는 아무 말 없이 건너뛴다(공식 문서). 커밋 검토와 푸시 검토도 한 시간에 각각 20번을 넘으면 아무 말 없이 건너뛴다(플러그인 안내). 검토가 안 보이면 `~/.claude/security/log.txt`를 본다. Python을 못 찾았을 때는 조용히 넘어가지 않고 훅 오류로 알려 준다.
- **비밀 파일의 내용이 검토하는 AI에 갈 수 있다.** `.env`처럼 이름으로 알 수 있는 파일은 보내지 않지만, `secrets.yaml` 같은 파일은 고치면 내용이 그대로 간다(2단계와 3단계 모두). 3단계 에이전트는 고치지 않은 파일도 저장소 어디든 열 수 있다(플러그인 안내). 꺼리면 환경 변수 `ENABLE_CODE_SECURITY_REVIEW`를 `0`으로 두어 AI 검토를 모두 끈다. 3단계만 끄는 `ENABLE_COMMIT_REVIEW=0`으로는 2단계가 계속 보내고, 커밋 때 키 찾기까지 꺼진다.
- **처음에 꾸러미를 내려받아 깐다.** 자리는 `~/.claude/plugins/data/` 아래다. 2.0.24판 전에는 `~/.claude/security/`에 깔았고, 플러그인 안내에 그 폴더가 약 450MB라고 적혀 있다. 새 폴더의 크기는 적혀 있지 않다. 공식 문서는 아직 옛 자리로 적는다.
- **2.0.22판에서 훅이 git 명령에 넘기는 값을 확인하게 고쳤다.** 전에는 git 기록과 세션 상태 파일에서 읽은 값을 확인 없이 git 명령에 넘겼다. 지금은 커밋 번호가 와야 하는 자리에는 온전한 번호만 받는다. 그보다 옛 판이면 올린다. 공식 목록의 플러그인은 기본으로 저절로 올라가고, 손으로 올리려면 `claude plugin update security-guidance@claude-plugins-official`을 친다.

## 비슷한 것

- 기본 명령 `/security-review`: 같은 목적이지만 부를 때만 돈다. 공식 문서는 둘을 같이 쓰는 것으로 설명한다. 사용량이 걱정되면 플러그인 없이 이 명령만 필요할 때 쓰는 방법도 있다.
- [권한 설정 틀](permission-template.md): 비밀 파일을 클로드의 파일 도구로 못 읽게 막는다. security-guidance는 코드의 문제를 찾는 것이라 역할이 다르다. 그 틀을 넣어도 security-guidance가 AI로 보내는 것까지 막힌다고 믿으면 안 된다. 예를 들어 `secrets.yaml`이라는 파일은 그 틀이 막지 않고, 고치면 내용이 검토하는 AI로 간다.

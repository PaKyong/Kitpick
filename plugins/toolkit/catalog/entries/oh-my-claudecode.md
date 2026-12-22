---
id: oh-my-claudecode
name: oh-my-claudecode (역할별 에이전트와 팀 절차를 한꺼번에 얹는 묶음)
kind: plugin
categories: [teams]
verdict: watch
evidence: multiple
summary: 역할별 에이전트 19개와 "계획, 요구 정리, 실행, 검증, 고치기" 순서의 팀 절차를 한꺼번에 얹어 주는 커뮤니티 플러그인
install: 클로드 안에서 /plugin marketplace add https://github.com/Yeachan-Heo/oh-my-claudecode 다음에 /plugin install oh-my-claudecode, 그다음 /omc-setup
grants: 자동 실행 규칙(훅)이 11가지 시점에 30개 걸린다. 메시지를 보낼 때마다 낱말을 살펴 스킬을 끼워 넣고, 도구를 쓸 때마다 앞뒤로 돌고, 답을 마칠 때 계속할지 판단한다. 플러그인이 "읽기만 하는 명령"(ls, git status, 저장소 안 파일 cat, gh pr view 등)이라고 판단하면 묻지 않고 대신 허락한다. MCP 서버(클로드에 도구를 더해 주는 프로그램) 하나가 뜬다. 에이전트 19개와 스킬 85개가 생긴다. /omc-setup 을 실행하면 CLAUDE.md를 고치고 상태 줄을 건다. 이때 컴퓨터 전체를 고르면 ~/.claude/CLAUDE.md를 덮어쓰는 것이 기본값이다(백업은 남긴다). 병렬 일꾼과, 골라서 켜는 다른 AI 도구(Codex 등) 연결은 사용량과 비용이 따로 든다
scope: project
sources:
  - https://github.com/Yeachan-Heo/oh-my-claudecode
  - https://raw.githubusercontent.com/Yeachan-Heo/oh-my-claudecode/main/hooks/hooks.json
  - https://raw.githubusercontent.com/Yeachan-Heo/oh-my-claudecode/main/src/hooks/permission-handler/index.ts
  - https://raw.githubusercontent.com/Yeachan-Heo/oh-my-claudecode/main/skills/omc-setup/SKILL.md
  - https://vibecodinghub.org/blog/oh-my-claudecode-review
  - https://dev.to/yuki-furuta/oh-my-claudecode-is-a-game-changer-experiencing-local-ai-swarm-orchestration-2o1j
  - https://ice-ice-bear.github.io/posts/2026-03-20-oh-my-claudecode/
  - https://code.claude.com/docs/en/agent-teams.md
checked: 2026-12-04
---

## 무엇인가

Yeachan Heo라는 개발자가 만든 플러그인이다. 클로드에 "팀으로 일하는 절차"를 통째로 얹는다. Anthropic 공식 플러그인 목록에는 없다.

대표 기능은 `/team`이다. 일을 맡기면 다섯 단계로 나눠 돌린다: 계획 세우기, 요구 사항 정리, 실행, 검증, 고치기. 단계마다 맞는 역할의 에이전트가 맡는다.

동작 방식은 [superpowers](superpowers.md)보다 훨씬 무겁다. 글로 된 안내문만 넣는 것이 아니라, 클로드가 움직이는 거의 모든 시점에 프로그램이 끼어든다(위 "깔면 생기는 일" 참고). 저장소의 훅 설정 파일에서 직접 센 숫자다.

글로 된 안내문과 훅 말고도 세 가지가 더 얹힌다. 모두 저장소 파일에서 확인했다.

- **권한 확인을 대신 허락한다.** 클로드가 명령을 실행해도 되는지 묻는 창이 뜰 때, 플러그인의 규칙이 먼저 보고 "읽기 전용이라 안전한 명령"이면 사람 대신 허락한다. 대상은 `ls`, `git status`, 저장소 안 파일의 `cat`·`head`·`tail`, `gh pr view` 같은 것이다. 파일을 쓰거나 지우는 명령은 들어 있지 않다. 설정에 "항상 묻기"로 적어 둔 명령은 건드리지 않는다.
- **MCP 서버가 같이 뜬다.** 플러그인 안의 프로그램 하나가 클로드에 도구를 더한다.
- **설치 명령(`/omc-setup`)이 CLAUDE.md를 고친다.** 프로젝트의 것이나 컴퓨터 전체의 것(`~/.claude/CLAUDE.md`) 중에서 고르는데, 컴퓨터 전체를 고르면 기본값이 덮어쓰기다. 백업은 남긴다. 상태 줄(화면 아래 정보 줄)도 건다.

## 언제 쓰나

지금은 먼저 깔 것으로 권하지 않는다. 기본 기능([역할별 서브에이전트](role-subagents.md), [/goal](goal-command.md), [동적 워크플로](dynamic-workflows.md))을 먼저 써 보고, 정해진 절차가 통째로 필요하다고 느낄 때 프로젝트 하나에만 깔아서 시험해 본다.

## 왜 이렇게 판단했나

**지켜보기.** 많이 쓰이고 활발히 고쳐지지만, 효과를 확인한 글을 찾지 못했고 얹히는 것이 많다. 권한 확인과 CLAUDE.md까지 건드리는 플러그인이라 처음 쓰는 사람에게 먼저 권하기는 어렵다.

좋게 본 근거:

- GitHub 별이 약 41,000개이고(저장소는 2026년 1월에 만들어졌다), 확인한 날 하루 전(2026-12-03)에도 고쳐졌다. 라이선스는 MIT다.
- 사용자가 바라는 "팀을 나눠 자동으로 돌리기"를 가장 직접 겨냥한 도구다.

조심스럽게 본 근거:

- **팀 기능이 실험 기능에 기대고 있다.** `/team`은 클로드의 [에이전트 팀](agent-teams.md)을 켜야 제대로 돈다. 꺼져 있으면 경고하고 다른 방식으로 돌린다. 에이전트 팀의 한계(이어 하기 안 됨, 사용량 큼)를 그대로 물려받는다.
- **써 본 평이 얕다.** 글 세 곳을 읽었는데 직접 돌려 본 것은 하나다(Yuki Furuta). 시험용 앱을 팀 기능으로 만들어 보고 "터무니없이 빠르다"고 했지만, 무슨 앱인지와 비용은 적지 않았다. 나머지 둘은 문서를 보고 쓴 글이다. VibecodingHub는 약점으로 "기능이 넓고 설정, 훅, 상태 파일 등 움직이는 부분이 많다"를 꼽고 처음 쓰는 사람에게는 권하지 않았다. 한국어 분석 글(ICE-ICE-BEAR)은 "사용량을 30~50% 아낀다"는 만든 쪽 주장에 잰 조건이 없다고 짚었다.
- **훅이 얼마나 사용량을 늘리는지 잰 자료가 없다.**
- **기본 기능과 겹친다.** 끝날 때까지 계속하기는 `/goal`, 일꾼 여럿 돌리기는 동적 워크플로, 역할 나누기는 서브에이전트가 이미 한다.

출처는 여러 곳이지만 숫자로 확인된 것이 없다. 추천으로 올리려면 써 본 결과가 필요하다.

## 조심할 점

- **`/omc-setup`에서 컴퓨터 전체(global)를 고르면 `~/.claude/CLAUDE.md`가 덮어써진다.** 직접 써 둔 규칙이 있으면 프로젝트 쪽(local)을 고르거나, 원래 파일을 남기는 방식을 고른다. 덮어쓰기 전에 다시 묻는지는 확인하지 못함.
- **권한 확인을 플러그인이 대신 허락하는 규칙이 있다.** 지금은 읽기 전용 명령뿐이지만, 무엇을 허락할지를 플러그인이 정한다는 점은 알고 깔아야 한다. 판이 바뀌면 대상도 바뀔 수 있다.
- 깔면 모든 메시지와 모든 도구 사용에 훅이 돈다. 다른 플러그인(예: superpowers)의 안내문과 섞였을 때 어떻게 되는지는 확인하지 못했다.
- 이름이 헷갈린다. 저장소는 oh-my-claudecode인데 npm 꾸러미 이름은 `oh-my-claude-sisyphus`다. 비슷한 이름의 다른 꾸러미를 깔지 않게 조심한다.
- 병렬로 도는 일꾼과 다른 AI 도구 연결은 사용량과 비용이 따로 든다.
- 판이 자주 바뀐다. 명령 이름이나 동작이 글마다 다를 수 있다.
- 컴퓨터 전체가 아니라 프로젝트 하나에만 깔아서 시험하기를 권한다.

## 비슷한 것

- [superpowers](superpowers.md): 일하는 순서를 잡아 주는 점은 같고 훨씬 가볍다(세션 시작 때 안내문 하나).
- [에이전트 팀](agent-teams.md): 이 플러그인의 팀 기능이 올라타는 기본 기능.
- 살펴본 다른 커뮤니티 도구: ruflo(옛 claude-flow), wshobson/agents, Gas Town, claude-squad. 설명 파일로는 올리지 않았다.

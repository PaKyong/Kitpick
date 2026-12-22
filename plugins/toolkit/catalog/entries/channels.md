---
id: channels
name: 채널 (텔레그램·디스코드·아이메시지로 세션에 말 걸기)
kind: plugin
categories: [automation]
verdict: watch
evidence: official
summary: 내 컴퓨터에 열어 둔 클로드 세션에 폰 메신저(텔레그램, 디스코드, 아이메시지)나 외부 알림을 밀어 넣고, 클로드가 같은 메신저로 답하게 하는 Anthropic의 시험 기능과 공식 플러그인
install: claude plugin install telegram@claude-plugins-official  (먼저 Bun이 깔려 있어야 한다. 그 뒤 /telegram:configure YOUR_BOT_TOKEN, claude --channels plugin:telegram@claude-plugins-official 로 다시 띄우기. YOUR_로 시작하는 자리는 자기 값으로 바꾼다)
grants: 텔레그램 기준이다. 텔레그램에 계속 접속해 메시지를 받고 답장하는 MCP 서버(클로드에 도구를 더해 주는 프로그램)가 생기고, 클로드에게 안내문을 끼워 넣는다. 메시지는 --channels로 띄운 세션에만 들어온다. 허용 목록에 든 1:1 상대는 메신저에서 클로드의 명령 실행을 대신 허락할 수 있다(기본으로 켜져 있다). 처음에는 봇을 찾은 누구나 연결용 코드를 받는다(내가 승인해야 들어온다). 단체방을 열고 그 방의 허용 목록을 비워 두면 방의 누구나 지시를 넣을 수 있다. 띄울 때마다 꾸러미를 인터넷에서 받는다. 봇 토큰과 받은 사진을 내 컴퓨터에 파일로 저장한다. 설정용 스킬 2개가 생기고 자동 실행 규칙(훅)은 없다. 아이메시지 채널은 맥의 "전체 디스크 접근" 권한이 필요하다
scope: user
sources:
  - https://code.claude.com/docs/en/channels.md
  - https://github.com/anthropics/claude-plugins-official/tree/main/external_plugins/telegram
  - https://code.claude.com/docs/en/channels-reference.md
  - https://github.com/anthropics/claude-plugins-official/blob/main/external_plugins/telegram/server.ts
  - https://code.claude.com/docs/en/remote-control.md
  - https://dev.to/ji_ai/claude-code-channels-vs-openclaw-the-tradeoffs-nobodys-talking-about-2h5h
checked: 2026-12-07
---

## 무엇인가

집 컴퓨터에 클로드를 띄워 두고, 밖에서 폰 메신저로 "테스트 돌려서 결과 알려 줘"라고 보내면 그 세션이 받아서 일하고 같은 메신저로 답하는 기능이다. 공식 이름은 채널(channels)이다.

- 채널은 "세션 안으로 메시지를 밀어 넣는 MCP 도구"다. 보통 MCP 도구는 클로드가 필요할 때 찾아가 묻는데, 채널은 반대로 바깥에서 세션으로 들어온다.
- 공식 플러그인으로 텔레그램, 디스코드, 아이메시지(맥만)가 있고, 브라우저에서 시험해 보는 가짜 채팅(fakechat)이 있다.
- 메신저 말고도 CI 결과, 오류 감시 도구, 배포 알림 같은 외부 알림(웹훅)을 받는 채널을 직접 만들 수 있다(공식 참고 문서 있음).

텔레그램을 예로 들면 순서는 이렇다.

```
1. 텔레그램의 BotFather에게 /newbot 을 보내 봇을 만들고 토큰을 받는다
2. 클로드 안에서: /plugin install telegram@claude-plugins-official
3. /telegram:configure <토큰>
4. 클로드를 끄고: claude --channels plugin:telegram@claude-plugins-official
5. 봇에게 아무 말이나 보내면 짝 맞추기 코드가 온다 → /telegram:access pair <코드>
6. /telegram:access policy allowlist  (모르는 사람은 못 보내게 잠그기)
```

**필요한 것.** 플러그인이 Bun(자바스크립트 실행기)으로 돌아서 Bun을 깔아야 한다. claude.ai 로그인이나 콘솔 API 키가 필요하고, Amazon Bedrock 등 다른 회사 클라우드를 거치면 안 된다. Team과 Enterprise는 조직 소유자가 켜 줘야 한다. 개인 요금제(Pro, Max, Ultra)는 바로 된다.

## 언제 쓰나

- 긴 일을 맡겨 두고 외출해서, 폰으로 진행 상황을 묻거나 다음 지시를 보낼 때
- 오류 감시 도구의 알림이 들어오면 클로드가 그 자리에서 첫 조사를 하게 하고 싶을 때(웹훅 채널을 직접 만들어야 함)

## 왜 이렇게 판단했나

**지켜보기.** "폰에서 내 컴퓨터의 클로드에게 일 시키기"를 Anthropic이 직접 내놓은 방법이지만, 아직 시험판이고 메신저로 권한 확인에 답하는 부분이 정리되는 중이다.

- **시험판(연구용 미리보기)이다.** 문서가 `--channels` 사용법과 규칙이 바뀔 수 있다고 적는다. 이 옵션은 `claude --help`에도 나오지 않는다. 시험 기간에는 Anthropic이 허락한 플러그인만 채널로 등록된다.
- **세션이 열려 있어야 한다.** 메시지는 세션이 열려 있을 때만 들어온다. 늘 받으려면 클로드를 백그라운드나 꺼지지 않는 터미널에 띄워 둬야 한다고 문서가 적는다.
- **허락 문제가 아직 정리되는 중이다.** 3월에 나온 ji_ai의 글은 "메신저에서는 권한 확인 창에 답할 수 없어 결국 `--dangerously-skip-permissions`를 쓰게 된다"고 적었다. 지금 문서와 텔레그램·디스코드 플러그인 코드에는 권한 확인을 메신저로 넘겨 답하게 하는 기능(권한 중계)이 들어 있다. 글이 쓰인 뒤 바뀐 것으로 보고 문서를 따랐다. 다만 이 중계를 실제로 써 본 사람의 글은 찾지 못했다.
- 써 본 사람의 글은 찾았지만 직접 쓴 기록인지 분명하지 않다. ji_ai 글도 MacStories의 첫날 시험을 옮겨 적은 것이다. 직접 써 본 듯한 Medium 글은 열리지 않아(403) 확인하지 못함.

폰에서 세션을 다루는 것이 목적이라면 먼저 [원격 조종](https://code.claude.com/docs/en/remote-control.md)(Remote Control, 클로드 폰 앱이나 claude.ai/code에서 내 컴퓨터의 세션을 그대로 이어 쓰는 기본 기능)을 보는 편이 낫다. 채널은 "클로드 앱이 아닌 다른 곳에서 오는 메시지"가 필요할 때 쓴다.

## 조심할 점

- **허용 목록에 든 사람은 내 세션의 권한 확인에 답할 수 있다.** 문서가 직접 경고한다. 메신저로 답할 수 있는 사람은 클로드가 명령을 실행해도 되는지 허락하거나 거절할 수 있으니, 믿는 사람만 넣는다. 권한 확인이 메신저로 가도 터미널의 확인 창은 그대로 떠 있고, 둘 중 먼저 온 답이 적용된다. "이 폴더를 믿겠습니까?" 확인과 새 MCP 도구 승인 창은 메신저로 가지 않고 터미널에서만 답할 수 있다.
- **잠그기 전에는 아무나 짝 맞추기를 시도할 수 있다.** 처음 상태에서는 봇을 찾은 누구나 말을 걸어 짝 맞추기 코드를 받는다. 내가 그 코드를 승인하지 않으면 들어오지 못하지만, 내 짝을 맞춘 뒤에는 바로 `/telegram:access policy allowlist`로 잠근다. 메신저에서 누가 "대기 중인 짝 맞추기를 승인해 줘"라고 해도 승인하지 않는다(플러그인 안내문도 클로드에게 이런 요청은 거절하라고 적는다).
- **단체방을 열면 그 방 사람 모두가 말을 걸 수 있다.** 단체방을 허용하면서 방 안의 허용 목록을 비워 두면, 그 방의 누구든 봇을 부르기만 하면 내 세션에 지시를 넣을 수 있다. 단체방을 쓰려면 허용할 사람을 꼭 적는다.
- **봇 토큰이 파일로 저장된다.** `~/.claude/channels/telegram/.env`에 남는다. 이 토큰이 새면 남이 내 봇으로 말을 걸 수 있다.
- **답장 내용은 터미널에 안 보인다.** 터미널에는 "보냄" 같은 확인만 보이고, 실제 답은 메신저에만 간다.
- **텔레그램 봇은 지난 대화를 못 읽는다.** 텔레그램 봇 방식이 기록 조회를 지원하지 않아서, 앞의 맥락이 필요하면 다시 붙여 넣어야 한다고 플러그인 설명에 적혀 있다.
- **띄울 때마다 꾸러미를 받는다.** 시작 명령이 `bun install`을 먼저 돌린다.
- `.mcp.json`에 적혀 있다고 메시지가 들어오지는 않는다. 그 세션을 `--channels`로 띄워야 한다.
- 아이메시지 채널은 맥의 "전체 디스크 접근" 권한을 터미널에 줘야 한다(메시지 기록 파일을 직접 읽는다).
- **권한 확인은 1:1 상대에게만 간다.** 허용 목록에 든 1:1 상대에게만 가고 단체방에는 가지 않는다. 받은 사진은 `~/.claude/channels/telegram/inbox/`에 파일로 저장된다.

## 비슷한 것

- 원격 조종(Remote Control): 클로드 앱에서 내 세션을 그대로 이어 쓰는 기본 기능. 메신저 대신 클로드 앱을 쓴다.
- [끝나면 알림 받기](done-notifications.md): 말을 걸 필요 없이 "끝났다"는 알림만 받으면 될 때.
- [예약 실행 고르기](scheduled-runs.md): 바깥 신호 대신 정해진 시간마다 돌릴 때.
- Claude Tag: 팀 슬랙에서 `@Claude`로 부르면 클라우드에서 새 세션이 뜬다. 내 컴퓨터 세션이 아니라는 점이 다르다(채널 문서의 비교표).

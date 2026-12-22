---
id: aws-core-plugin
name: aws-core (AWS 공식 플러그인, Agent Toolkit for AWS)
kind: plugin
categories: [infra]
signals: ["package:@aws-sdk/*", "package:aws-sdk", "package:boto3", "package:aws-cdk-lib", "file:cdk.json"]
verdict: watch
evidence: official
summary: AWS 설명서 검색, AWS 작업 안내 스킬 25개, 그리고 내 AWS 계정에 명령을 보내는 원격 MCP 서버를 한 번에 붙여 주는 AWS의 공식 플러그인
install: 클로드 안에서 /plugin install aws-core@claude-plugins-official 다음에 /reload-plugins (uv 필요)
grants: 터미널 명령이나 AWS 도구를 쓰기 직전마다 자동 실행 규칙(훅)이 돌아, AWS에 보관한 비밀값을 직접 꺼내는 명령을 막는다. AWS가 운영하는 바깥 서버에 잇는 MCP 서버(클로드에 도구를 더해 주는 프로그램)와 스킬 25개가 생긴다. 내 컴퓨터에 AWS 자격 증명(로그인 열쇠)이 있으면 따로 켜지 않아도 그 권한 그대로 내 AWS 계정에 명령을 보낼 수 있다. 서버에 이어 주는 중계 프로그램은 띄울 때 인터넷에서 받고, 사용 통계가 켜진 채 돈다(무엇을 보내는지는 확인하지 못함). 통계를 끄려면 MCP 설정에 --disable-telemetry 를 직접 넣는다. 플러그인이 자동으로 바뀌어 하는 일이 예고 없이 늘 수 있다. 끼워 넣는 안내문은 찾지 못했다
scope: project
sources:
  - https://github.com/aws/agent-toolkit-for-aws
  - https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/.claude-plugin/marketplace.json
  - https://raw.githubusercontent.com/aws/agent-toolkit-for-aws/34b3eccfd8b619ea0cb4ba04a9be9dfefebd94e7/plugins/aws-core/.mcp.json
  - https://raw.githubusercontent.com/aws/agent-toolkit-for-aws/34b3eccfd8b619ea0cb4ba04a9be9dfefebd94e7/plugins/aws-core/.claude-plugin/plugin.json
  - https://raw.githubusercontent.com/aws/agent-toolkit-for-aws/34b3eccfd8b619ea0cb4ba04a9be9dfefebd94e7/plugins/aws-core/com.anthropic.claude-code/hooks/hooks.json
  - https://raw.githubusercontent.com/aws/agent-toolkit-for-aws/34b3eccfd8b619ea0cb4ba04a9be9dfefebd94e7/plugins/aws-core/com.anthropic.claude-code/hooks/secret-safety.py
  - https://github.com/aws/agent-toolkit-for-aws/tree/34b3eccfd8b619ea0cb4ba04a9be9dfefebd94e7/plugins/aws-core/skills
  - https://raw.githubusercontent.com/aws/agent-toolkit-for-aws/34b3eccfd8b619ea0cb4ba04a9be9dfefebd94e7/plugins/aws-core/README.md
  - https://pypi.org/project/mcp-proxy-for-aws-cli/1.7.0/
  - https://docs.aws.amazon.com/agent-toolkit/latest/userguide/plugins.md
  - https://docs.aws.amazon.com/agent-toolkit/latest/userguide/getting-started-aws-mcp-server.md
  - https://docs.aws.amazon.com/agent-toolkit/latest/userguide/understanding-mcp-server-tools.html
checked: 2026-12-07
---

## 무엇인가

AWS(아마존의 클라우드)가 직접 만든 "Agent Toolkit for AWS"의 중심 플러그인이다. 클로드 공식 플러그인 목록에 있다. AWS 설명서는 "모든 AWS 개발자에게 권한다"고 적는다.

깔면 세 가지가 붙는다. 아래는 공식 목록이 고정해 둔 커밋(`34b3ecc`, 플러그인 판 1.1.0) 기준이다. 사람들이 실제로 까는 판이 이것이다.

- **AWS MCP 서버 연결**: AWS가 운영하는 원격 서버다. 설명서 검색과 읽기, 지역별로 어떤 서비스가 되는지 확인, AWS 스킬 찾기는 로그인 없이 된다. 내 AWS 자격 증명이 있으면 격리된 환경에서 파이썬 스크립트를 돌려 자원 목록을 보거나 여러 서비스를 한꺼번에 확인하는 도구, S3 파일 올리기·내려받기 주소 만들기 도구도 쓴다.
- **자동 실행 규칙(훅) 하나**: 클로드가 터미널 명령을 치거나 AWS MCP 도구를 부르기 직전마다 파이썬 스크립트(`secret-safety.py`)가 5초 안에 명령을 살펴본다. AWS의 비밀값 보관 서비스(Secrets Manager)에서 비밀번호 같은 값을 직접 꺼내는 명령(`aws secretsmanager get-secret-value`, SDK의 같은 호출 등)이면 막고, 값을 직접 보지 않고 쓰는 방법을 안내한다. 막기만 하는 훅이고, 권한 확인 창을 대신 허락하는 훅(`PermissionRequest`)은 아니다.
- **스킬 25개**: CDK와 CloudFormation(AWS의 인프라를 코드로 적는 도구), 서버리스, 컨테이너, 저장소, 데이터베이스, 감시(CloudWatch), 비용 분석, 비밀값 관리, 로그인, AWS 설계 원칙(Well-Architected) 검토 등. 고정 커밋의 `skills/` 폴더에서 센 숫자다. 같은 커밋의 README 표에는 14개만 적혀 있고, 저장소 최신판(main)에는 29개가 있다(2026-12-07에 본 숫자).

같은 저장소에 다른 플러그인(aws-agents, aws-data-analytics, aws-agents-for-devsecops 등)도 있다. 저장소는 예전 AWS Labs의 MCP 서버와 플러그인을 잇는 후속작이라고 적는다.

## 언제 쓰나

AWS에 서비스를 올리거나 운영할 때. 예: "이 앱을 Lambda와 API Gateway로 올리는 CDK 코드를 써 줘"라고 하면 클로드가 AWS 설명서와 스킬을 찾아보고 쓴다. "이 계정에서 이번 달 비용이 왜 늘었는지 봐 줘" 같은 조사도 스킬이 있다.

## 왜 이렇게 판단했나

**지켜보기.** AWS가 직접 만들고 활발해 보이지만, 독립된 사용 후기를 찾지 못했다. 그리고 내 AWS 계정에 직접 명령을 보낼 수 있는 도구라서, 열쇠를 어떻게 줄지 먼저 정해야 한다.

- AWS 공식 저장소다. 별 약 3.8k개, 열린 문제 제기 94개, 라이선스 Apache-2.0(2026-12-07에 본 숫자). 저장소 표시에는 정식판(GA)이라고 되어 있다.
- 찾은 글은 모두 AWS의 설명서와 제품 소개다. 써 본 사람의 글은 찾지 못했다.
- 좋은 점: 저장소는 "에이전트가 한 일과 사람이 한 일을 구분하는 권한 조건"을 내세운다. 사람 역할이 쓰기가 되더라도 MCP 서버를 거친 요청은 읽기만 되게 막을 수 있다는 예를 든다. 모든 요청이 AWS의 감사 기록(CloudTrail)에 남는다고도 적는다. [인프라는 읽기 전용 열쇠와 "계획 먼저"로 다루기](infra-guardrails.md)와 잘 맞는 기능이다.

## 조심할 점

- **내 컴퓨터의 AWS 자격 증명을 그대로 쓴다.** 기본 프로필이 운영 계정 관리자 권한이면 클로드도 그 권한으로 움직인다. 클로드용으로 읽기 전용 프로필을 따로 만든다.
- **MCP 서버를 띄울 때 파이썬 패키지 저장소(PyPI)에서 프로그램을 받아 실행한다.** 고정 커밋의 MCP 설정은 `uvx`로 `mcp-proxy-for-aws-cli==1.7.0`을 받아 실행한다(저장소 최신판은 GitHub의 정해진 커밋에서 받도록 바뀌었다). uv가 깔려 있어야 한다. AWS 설치 안내서도 이 방식에는 uv를 먼저 깔라고 적는다.
- **설정에 `--skip-auth`가 붙어 있다.** 중계 프로그램 설명서(1.7.0)에 따르면 자격 증명을 찾지 못할 때만 서명 없이 보내고, 자격 증명이 있으면 평소처럼 서명한다. 그러니 내 컴퓨터에 AWS 자격 증명이 있으면 따로 켜지 않아도 그 자격으로 돈다. AWS 설치 안내서도 같은 내용이다: 자격 증명이 없으면 설명서 검색과 스킬처럼 로그인이 필요 없는 기능만 되고, 내 계정의 AWS API를 부르는 도구는 자격 증명이 있어야 한다.
- **중계 프로그램의 사용 통계가 켜진 채 돈다.** 중계 프로그램 설명서에 통계 수집을 끄는 `--disable-telemetry` 옵션이 있고, 이 옵션을 넣지 않으면 통계가 켜져 있다(기본값 False). 플러그인 설정에는 이 옵션이 없다. 무엇을 보내는지는 확인하지 못함. 또 설정의 `--metadata INSTALL_SOURCE=agent-toolkit-core`가 모든 요청에 "이 플러그인으로 깔았다"는 꼬리표를 붙인다. 끄려면 MCP 설정을 직접 고쳐야 한다.
- **문서끼리 도구 이름이 엇갈린다.** 플러그인 설명서는 AWS 서비스를 직접 부르는 `call_aws` 도구가 있다고 적고, AWS 사용자 안내서의 도구 목록에는 `call_aws`가 없고 `run_script`만 있다. 더 최근에 고쳐진 쪽이 어느 것인지는 확인하지 못함.
- 플러그인과 스킬은 공식 목록이 새로 고쳐질 때 자동으로 바뀐다(AWS 설명서). 하는 일이 예고 없이 늘 수 있다.

## 비슷한 것

- 공식 목록의 다른 AWS 플러그인: deploy-on-aws(설계 추천, 비용 견적, 배포), aws-serverless, aws-amplify 등은 AWS Labs 쪽 저장소에서 온다. 열어 보지 않았다.
- 다른 클라우드: azure(Microsoft, Azure MCP 서버와 스킬), cloudflare(Cloudflare 스킬), google-cloud-storage 등이 공식 목록에 있다. 열어 보지 않았다.
- [Terraform MCP 서버](terraform-mcp.md): 클라우드 회사와 상관없이 테라폼 코드를 쓸 때.

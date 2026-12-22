---
id: terraform-mcp
name: Terraform MCP 서버 (HashiCorp 공식)
kind: mcp
categories: [infra]
signals: ["file:*.tf"]
verdict: watch
evidence: official
summary: 테라폼 코드를 쓸 때 클로드가 기억에 기대지 않고 테라폼 공식 목록(레지스트리)의 최신 설명서와 모듈을 찾아보게 해 주는, 테라폼을 만든 HashiCorp의 MCP 도구
install: claude plugin install terraform@claude-plugins-official (도커가 켜져 있어야 한다)
grants: MCP 서버(클로드에 도구를 더해 주는 프로그램) 하나가 생기고, 클로드가 도구를 부를 때만 동작한다. 도커 이미지를 내려받아 띄우는데, 설명서가 운영 환경에 쓰지 말라고 적은 옛 베타 판이 뜬다. 테라폼 공식 목록(레지스트리)에 접속한다. 환경 변수 TFE_TOKEN(접속 열쇠)이 있으면 HCP Terraform(HashiCorp의 테라폼 클라우드)에도 접속해 작업 공간을 만들거나 고치고, 변수를 고치거나 지우고, 실행(run)을 만들 수 있다. 설명서에 따르면 실행 적용 같은 일부 위험한 도구만 기본으로 막혀 있다(깔리는 판도 똑같은지는 확인하지 못함). 테라폼 데이터가 AI에 드러날 수 있다는 경고가 있다. 자동 실행 규칙(훅)이나 끼워 넣는 안내문은 없다
scope: project
sources:
  - https://github.com/hashicorp/terraform-mcp-server
  - https://www.hashicorp.com/en/blog/terraform-mcp-server-is-now-generally-available
  - https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/external_plugins/terraform/.mcp.json
  - https://developer.hashicorp.com/terraform/mcp-server/reference
  - https://developer.hashicorp.com/terraform/mcp-server/v0.4.x
  - https://developer.hashicorp.com/terraform/mcp-server/v0.4.x/reference
  - https://dev.to/sanjeevkkansal/hashicorp-built-an-mcp-server-for-writing-terraform-i-built-one-for-reviewing-it-9mn
checked: 2026-12-07
---

## 무엇인가

테라폼(Terraform)은 서버, 네트워크, 데이터베이스 같은 클라우드 자원을 코드로 적어 두면 그대로 만들어 주는 도구다. 자원마다 쓰는 설정 이름이 클라우드 회사의 "공급자(provider)" 판에 따라 자주 바뀌어서, AI가 옛 이름이나 없는 설정을 지어내기 쉽다.

이 MCP 도구는 클로드에게 테라폼 공식 목록(레지스트리)을 직접 찾아보는 도구를 준다. 공급자 설명서 찾기, 모듈(남이 만든 자원 묶음) 찾기, 정책 찾기 같은 것이다. HCP Terraform이나 Terraform Enterprise를 쓰는 회사라면 열쇠(`TFE_TOKEN`)를 넣어 작업 공간 목록 보기, 변수와 실행(run) 관리, 회사 안 비공개 모듈 찾기도 된다.

클로드 공식 플러그인 목록에 `terraform`으로 올라 있다. 플러그인 안에는 MCP 설정 하나뿐이고, 그 설정은 이렇다.

```json
{
  "terraform": {
    "command": "docker",
    "args": ["run", "-i", "--rm", "-e", "TFE_TOKEN=${TFE_TOKEN}",
             "hashicorp/terraform-mcp-server:0.4.0"]
  }
}
```

## 언제 쓰나

테라폼 코드를 새로 쓰거나 공급자 판을 올릴 때. 예: "AWS 공급자 최신 판 기준으로 S3 버킷 설정을 고쳐 줘"라고 시키면 클로드가 설명서를 먼저 찾아보고 쓴다.

HCP Terraform을 쓰는 팀은 "90일 넘게 안 고친 작업 공간이 뭐야" 같은 질문에도 쓴다(HashiCorp 발표 글의 예).

## 왜 이렇게 판단했나

**지켜보기.** 만든 곳이 확실하고 1.0 정식판이 나왔지만, 공식 플러그인 목록으로 깔면 "운영에 쓰지 말라"는 옛 베타 판(0.4.0)이 뜬다. 직접 써 본 사람의 글도 찾지 못했다.

- HashiCorp가 직접 만든다. 저장소 별 약 1.6k개, 라이선스 MPL-2.0(2026-12-07에 본 숫자).
- HashiCorp는 2026-06-11에 1.0 정식판을 발표했고, 지원하는 AI 도구로 클로드 코드를 이름으로 든다.
- 다른 개발자의 글(Sanjeev Kumar, DEV Community)은 "정말 쓸모 있는 도구"라고 하면서도, 쓰는 일을 돕는 도구이지 남의 계획(plan)을 검토하는 일은 돕지 않는다고 적었다. 직접 써 봤다는 말은 글에 없다.
- 공식 플러그인 목록의 설정은 `0.4.0` 이미지에 고정돼 있다. 저장소 설명서의 설치 예시는 `1.5.0`을 쓴다. 플러그인으로 깔면 옛 판이 뜬다는 뜻이다. HashiCorp의 0.4 판 설명서(v0.4.x)는 첫 쪽에 "베타 기능이니 운영 환경에 쓰지 말라"고 적는다. 1.0 정식판 발표는 플러그인으로 까는 판에는 해당되지 않는다.

## 조심할 점

- **도커가 필요하다.** 플러그인은 도커로 서버를 띄운다. 도커가 꺼져 있으면 도구가 뜨지 않는다.
- **`TFE_TOKEN`을 넣으면 작업 공간을 바꾸는 도구도 생긴다.** 작업 공간 만들기·고치기, 변수 고치기·지우기, 실행(run) 만들기 같은 도구다. 위험한 도구는 `ENABLE_TF_OPERATIONS` 설정(기본 꺼짐)을 켜야 열리는데, **막는 도구가 판마다 다르다.**
  - 1.x 설명서(최신): 실행 적용·취소(`action_run`), 작업 공간·프로젝트·팀 지우기, 작업 공간 잠금 강제로 풀기, 그리고 `create_run`의 자동 승인(`auto_approve`)과 지우기 계획(`is_destroy`) 옵션을 막는다.
  - 0.4.x 설명서(플러그인이 까는 판): 막는 것은 `action_run`, 관리하는 자원이 없는 작업 공간 지우기(`delete_workspace_safely`), `create_run`의 자동 승인과 지우기 계획 옵션뿐이다. 프로젝트·팀 지우기와 잠금 풀기 도구는 이 판 목록에 아예 없다. 반면 작업 공간 고치기와 변수 묶음 안의 변수 지우기는 이 설정 없이도 쓸 수 있게 적혀 있다.
  - 설명서는 판 단위로 적혀 있어서, 0.4.0 이미지가 0.4.x 설명서와 똑같이 동작하는지는 확인하지 못함. 어느 판이든 열쇠는 읽기 전용 권한으로 만든다.
- **이 도구를 읽기 전용으로 써도 터미널은 따로다.** 터미널에 쓰기 열쇠가 있으면 클로드는 `terraform apply`를 칠 수 있다. [인프라는 읽기 전용 열쇠와 "계획 먼저"로 다루기](infra-guardrails.md)를 같이 본다.
- 저장소 설명서의 경고: 믿지 못할 MCP 클라이언트나 AI와 같이 쓰지 말라. 테라폼 데이터가 클라이언트와 AI에 드러날 수 있다고 적는다.
- 사용 통계도 판마다 다르다. 1.x 설명서와 저장소 설명서의 원격 측정(사용 통계)은 기본으로 꺼져 있고, 원격(HTTP) 방식으로 띄울 때만 해당된다. 0.4.x 설명서에는 사용 통계 이야기가 없다. 플러그인은 내 컴퓨터에서 띄우는 방식이다.

## 비슷한 것

- [Context7](context7.md): 여러 라이브러리의 최신 설명서를 찾아 주는 도구. 테라폼 공급자 설명서까지 잘 다루는지는 확인하지 못함.
- 같은 공식 목록에 클라우드별 플러그인(aws-core, azure, cloudflare, google-cloud-storage 등)이 따로 있다. AWS 쪽은 [aws-core](aws-core-plugin.md) 참고.

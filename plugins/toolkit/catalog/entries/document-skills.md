---
id: document-skills
name: document-skills (Anthropic의 워드·파워포인트·엑셀·PDF 스킬)
kind: plugin
categories: [docs]
verdict: try
evidence: official
summary: 클로드가 워드, 파워포인트, 엑셀, PDF 파일을 만들고 고칠 때 따르는 Anthropic의 작업 안내문 묶음. claude.ai 계정으로 로그인해 쓰면 같은 일을 하는 스킬이 대개 이미 있어, API 키 등으로 쓸 때 깐다
start: 따로 부를 것은 없다. "이 분석 결과로 표 3개와 그림 2개가 들어간 워드 보고서를 만들어 줘"처럼 파일 형식을 말하면 클로드가 알아서 꺼내 쓴다
install: 먼저 클로드 안에서 /skills를 쳐서 claude.ai sync 아래에 필요한 스킬(docx, pptx, xlsx, pdf)이 있으면 깔지 않는다. claude.ai 계정으로 로그인했는데 안 보이면 클로드를 최신 판으로 올려 다시 켜고, claude.ai의 스킬 설정에서 켜져 있는지 본다. API 키 등으로 써서 들어오지 않으면 클로드 안에서 /plugin marketplace add anthropics/skills 다음에 /plugin install document-skills@anthropic-agent-skills
grants: 스킬 4개(docx, pptx, xlsx, pdf)가 생기고, 대화에 "워드 문서", "발표 자료", ".pdf" 같은 말이 나오면 부르지 않아도 클로드가 꺼내 써서 문서 파일을 만들고 고친다. 이때 스킬 안의 파이썬·노드 스크립트를 내 컴퓨터에서 실행하고, 필요한 꾸러미가 없으면 npm install이나 pip install로 내려받아 설치하려 한다. 자동 실행 규칙(훅)과 MCP 서버 설정은 저장소에서 보이지 않았다. claude.ai 계정의 문서 스킬이 이미 들어와 있으면 같은 일을 하는 스킬이 둘씩 생겨 대화 자리를 더 차지한다
scope: user
sources:
  - https://github.com/anthropics/skills
  - https://github.com/anthropics/skills/commits/main
  - https://code.claude.com/docs/en/skills.md
  - https://code.claude.com/docs/en/commands.md
  - https://github.com/anthropics/skills/commits/main/skills/pptx
  - https://raw.githubusercontent.com/anthropics/skills/main/.claude-plugin/marketplace.json
  - https://raw.githubusercontent.com/anthropics/skills/main/skills/pptx/SKILL.md
  - https://raw.githubusercontent.com/anthropics/skills/main/skills/docx/SKILL.md
  - https://raw.githubusercontent.com/anthropics/skills/main/skills/xlsx/SKILL.md
  - https://www.gpters.org/nocode/post/claudes-official-skills-different-A1t9JojYrw7FAHT
  - https://www.gpters.org/nocode/post/complete-ppt-just-one-H83HYcxAu5L7za8
  - https://www.gpters.org/news/post/claude-ppt-error-install-fix-LYLSAmdSczbgwgo
checked: 2026-12-22
---

## 무엇인가

"분석 결과를 워드 보고서로", "발표 자료를 .pptx로" 처럼 **파일**로 내야 할 때 쓰는 공식 스킬 묶음이다. Anthropic이 만들었고, 저장소 설명에 따르면 claude.ai가 문서 파일을 만들 때 실제로 쓰는 스킬을 공개한 것이다.

스킬은 클로드가 따르는 작업 안내문이다. 이 묶음에는 네 개가 들어 있다.

- **docx(워드)**: 새 문서는 `docx`라는 노드 꾸러미로 만들고, 있는 문서는 압축을 풀어 안의 XML을 고친 뒤 다시 묶는다. 변경 내용 추적(고친 자리 표시)과 메모도 다룬다. 만든 뒤에는 LibreOffice로 PDF로 바꿔 그림으로 보고 확인하라고 적혀 있다.
- **pptx(파워포인트)**: 새 발표 자료는 `pptxgenjs` 꾸러미로 만들고, 회사 틀이 있으면 그 틀을 고쳐 쓴다. 파일 검사 스크립트(`validate.py`)와 슬라이드를 한눈에 보는 그림 만들기 스크립트가 들어 있다. 만든 뒤 눈으로 확인하는 단계가 "필수"로 적혀 있다.
- **xlsx(엑셀)**: `openpyxl`과 `pandas`를 쓴다. 숫자를 계산해서 박아 넣지 말고 엑셀 수식으로 넣으라고 하고, LibreOffice로 수식을 다시 계산해서 오류가 없는지 보는 스크립트(`recalc.py`)가 있다.
- **pdf**: PDF 읽기, 합치기, 나누기, 양식 채우기, 글자 인식(OCR) 등을 파이썬 도구로 하는 법.

## 언제 쓰나

**깔기 전에 이미 있는지부터 본다.** claude.ai 계정으로 로그인해서 터미널에서 클로드 코드를 쓰면, 계정의 스킬이 저절로 내려온다(2.1.273판부터). 클로드 안에서 `/skills`를 치면 `claude.ai sync` 아래에 나온다. 공식 문서에 따르면 pdf와 xlsx 같은 일부 Anthropic 스킬은 언제나 들어오고, 나머지는 claude.ai의 스킬 설정에서 켜고 끈다. 필요한 것이 거기 있으면 이 묶음은 깔지 않아도 된다. 막 로그인했다면 클로드를 다시 켜야 내려오기 시작한다.

저절로 들어오지 않는 경우가 이 묶음이 필요한 때다. 대표적으로 API 키만으로 쓰거나, Amazon Bedrock 같은 다른 회사를 거쳐 쓰거나, 로그인 토큰을 환경 변수(`CLAUDE_CODE_OAUTH_TOKEN` 등)로 넣어 쓰거나, 회사가 막아 둔 때다. 내가 꺼 둔 것이라면 이 묶음을 깔기보다 그 설정을 지우는 것이 먼저다. `~/.claude/settings.json`에 `syncClaudeAiSkills`가 `false`로 적혀 있거나, 꼭 필요하지 않은 접속을 끄는 환경 변수(`CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC`)를 켜 두면 내려오지 않는다.

쓰는 일은 데이터 분석 프로젝트에서 결과를 사람에게 넘길 때 같은 것이다. 예: "이 분석 결과로 표 3개와 그림 2개가 들어간 워드 보고서를 만들어 줘", "이 엑셀에 월별 합계 열을 수식으로 넣어 줘". 회사 발표 틀(.pptx)이 있으면 그 파일을 주고 "이 틀로 만들어 줘"라고 해야 틀을 따른다(gpters 문제 해결 글).

받는 사람이 링크로 봐도 되면 [아티팩트로 공유하기](artifacts-share.md)가 더 간단하다. 파일을 꼭 보내야 할 때 이런 스킬을 쓴다.

## 왜 이렇게 판단했나

**써 볼 만함.** API 키나 Amazon Bedrock 등으로 클로드 코드를 써서 claude.ai의 스킬이 들어오지 않는다면 깔 만하다. 출처가 확실하고, 옛 판으로 파일을 실제로 만들어 본 사람의 글이 있다. claude.ai 계정으로 로그인해 쓴다면 대개 필요 없다.

- **많은 사람에게는 기본 기능과 겹친다.** 위 "언제 쓰나"에 적은 대로 같은 일을 하는 Anthropic 스킬이 저절로 들어온다. 전에는 "같은 일을 하는 기본 기능이 없다"고 보고 추천했는데, 그 말이 틀려서 2026-12-22에 한 단계 내렸다. 기본 기능과 겹치면 대개 비추천이지만, API 키 등으로 쓰는 사람에게는 그 기본 기능이 아예 없어서 써 볼 만함으로 둔다.
- Anthropic 저장소에 있다. 네 스킬이 마지막으로 고쳐진 날은 docx·pptx·xlsx가 2026-11-16, pdf가 2026-11-14다(폴더별 커밋 기록). 저장소 전체로는 2026-12-04에도 고쳐졌지만 그것은 다른 스킬(claude-api) 고침이다. 저장소 별은 약 21만 개다(2026-12-22). 네 스킬 모두 폴더 안 라이선스 파일이 Apache 2.0이다.
- 직접 써 본 글이 있다. gpters의 아루나(비개발자)는 공식 pptx 스킬로 실제 .pptx 파일이 나왔다고 했지만, 처음에는 2장뿐이고 디자인 지시가 없으니 "촌스럽다"고 했다(2026-02-03). 엿새 뒤 글에서는 스킬 여러 개를 섞어 15장을 만들고 스스로 "80점"이라고 했다. 이 둘째 글은 어느 pptx 스킬인지 밝히지 않았다. 두 글 모두 웹 페이지(HTML)를 파워포인트로 바꾸던 옛 방식을 쓴 것으로 보인다. 그 방식은 2026-02-04에 빠졌고, 지금 판을 써 본 글은 찾지 못했다.
- 내 컴퓨터의 워드·엑셀·파워포인트 파일을 바로 만들고 고치는 기본 명령은 없다. `/slides`는 claude.ai 페이지로 발표 자료를 만들고 거기서 파워포인트·PDF로 내보내는 방식이다([아티팩트로 공유하기](artifacts-share.md) 참고). Amazon Bedrock 등에서는 쓸 수 없다.

## 조심할 점

- **두 벌이 될 수 있다.** claude.ai에서 들어온 스킬이 있는데 이것까지 깔면 같은 일을 하는 스킬이 둘씩 생긴다. 공식 문서에 따르면 스킬 목록은 대화마다 자리를 차지하니, 한쪽만 둔다.
- **내 컴퓨터에 프로그램이 더 있어야 한다.** 스킬 글에는 꾸러미가 "미리 깔려 있다"고 적혀 있는데, 이것은 claude.ai의 작업 환경 이야기다. Node.js 꾸러미(`docx`, `pptxgenjs`)와 파이썬 꾸러미(`openpyxl`, `pandas` 등)는 없으면 클로드가 설치하려 하니, 설치 명령이 뜨면 무엇을 까는지 보고 허락한다. LibreOffice, pandoc, Poppler(`pdftoppm`)는 없을 때 어떻게 하는지 스킬 글에 없다. 만든 파일을 그림으로 확인하거나 엑셀 수식을 다시 계산하는 데 쓰이니 미리 깔아 두는 편이 낫다.
- 저장소 안내에 "보여 주고 배우기 위한 것"이라 적혀 있다. 중요한 일에 쓰기 전에 직접 시험해 보라고 한다.
- 디자인 지시가 없으면 결과가 밋밋하다는 후기가 있다. 색, 글꼴, 장 수를 처음에 정해 준다.
- 써 본 사람이 윈도우에서 폴더 이름의 한글 때문에 경로가 꼬이고, 아이콘 넣기에 실패했다고 적었다(gpters 15장 글). 위의 옛 방식에서 겪은 일로 보여 지금도 그런지는 모른다. 걱정되면 한글 폴더 이름은 피한다.
- 라이선스가 중간에 바뀌었다. 2026년 8월 gpters 글은 pptx 스킬이 독점 라이선스라고 했는데, 그때는 맞는 말이었다. 2026-11-06 커밋 "Move Office skills to the Apache 2.0 license"로 네 스킬이 Apache 2.0이 됐다. 옛 글의 라이선스 이야기는 지금과 다르다.
- 설치 명령을 `pptx@anthropic-skills`처럼 적은 글이 돌아다니는데 동작하지 않는다고 한다(gpters). 넷이 한 묶음이라 하나만 따로 깔 수 없다.

## 비슷한 것

- claude.ai에서 저절로 들어오는 스킬(기본 기능): 같은 일을 한다. `/skills`에서 `claude.ai sync` 아래에 있는지 먼저 본다. 저장소 안내에는 claude.ai에서 실제로 받는 것과 이 저장소의 내용이 다를 수 있다고 적혀 있다.
- [아티팩트로 공유하기](artifacts-share.md): 파일 대신 링크. Docs 틀은 워드·PDF로, Slides 틀은 파워포인트·PDF로 내보낼 수 있다.
- [마크다운으로 발표 자료 쓰기](slides-as-markdown.md): 발표 자료를 글 파일로 쓰고 변환하는 방법. 고치기 쉽지만 파워포인트에서 글자를 고치려면 따로 손이 간다.
- 같은 저장소의 `example-skills` 묶음에는 문서를 함께 쓰는 스킬(`doc-coauthoring`)이 들어 있다. 맥락 모으기, 한 칸씩 다듬기, 아무 맥락 없는 새 클로드에게 읽혀서 막히는 곳 찾기의 세 단계로 진행한다. 이 묶음은 다른 스킬 11개도 같이 깔린다. 써 본 사람의 글은 찾지 못했다.
- 목록의 [anthropic-data-plugin](anthropic-data-plugin.md): 분석 단계를 맡는 Anthropic의 다른 스킬 묶음.

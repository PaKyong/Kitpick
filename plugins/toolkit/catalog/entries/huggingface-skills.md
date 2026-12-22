---
id: huggingface-skills
name: Hugging Face 스킬 (huggingface-skills)
kind: plugin
categories: [data-ml]
signals: ["package:huggingface-hub", "package:transformers", "package:@huggingface/*"]
verdict: watch
evidence: single
summary: 공개 AI 모델과 데이터셋이 모여 있는 Hugging Face 사이트에서 모델·데이터셋을 찾고 내려받고, 그곳의 유료 클라우드 GPU로 모델을 학습시키는 일을 클로드가 하게 하는 Hugging Face 공식 스킬 묶음
install: claude plugin install huggingface-skills@claude-plugins-official
grants: 바깥의 Hugging Face MCP 서버(클로드에 도구를 더해 주는 프로그램)에 연결하고, 로그인해야 쓴다. 검색뿐 아니라 저장소를 만들고 파일을 쓰고 클라우드 작업을 돌리는 도구도 있다(켤 도구는 그쪽 설정 페이지에서 고른다고 한다). 학습 스킬은 Hugging Face 클라우드에 작업을 올리는데, 유료 요금제가 있어야 하고 쓰는 만큼 돈이 든다. 이때 내 계정에 올리고 고칠 수 있는 쓰기 권한 접속 암호(토큰)도 넣어야 한다. 학습 점수를 보는 Trackio 대시보드는 자동으로 생기고 기본이 공개다(비공개로 하려면 따로 시킨다). 스킬 안내문이 hf 프로그램을 내려받아 깔라고 해서 클로드가 실행하려 할 수 있다. 스킬이 여럿 생긴다. 자동 실행 규칙(훅) 폴더는 저장소 맨 위에 없었다
scope: project
sources:
  - https://github.com/huggingface/skills
  - https://raw.githubusercontent.com/huggingface/skills/main/.mcp.json
  - https://huggingface.co/docs/hub/agents-skills
  - https://huggingface.co/docs/hub/agents-mcp
  - https://huggingface.co/blog/hf-skills-training
  - https://raw.githubusercontent.com/huggingface/skills/main/skills/huggingface-trackio/SKILL.md
  - https://raw.githubusercontent.com/huggingface/skills/main/skills/hf-cli/SKILL.md
  - https://github.com/anthropics/claude-plugins-official
  - https://github.com/huggingface/skills/commits/main
  - https://raw.githubusercontent.com/huggingface/skills/main/.claude-plugin/marketplace.json
  - https://code.claude.com/docs/en/plugins-reference.md
checked: 2026-12-07
---

## 무엇인가

Hugging Face는 공개 AI 모델과 데이터셋을 올리고 내려받는 사이트다. 이 플러그인은 그 회사가 직접 만든 스킬(작업 안내문) 묶음이고, Anthropic의 공식 플러그인 목록에 올라 있다.

확인한 날 저장소에 있던 스킬 중 이 분야와 관련 있는 것은 이렇다.

- `hf-cli`: Hugging Face 명령줄 프로그램(`hf`)으로 모델·데이터셋을 찾고, 내려받고, 올리고, 클라우드 작업을 돌린다. 만든 쪽이 먼저 깔라고 권하는 스킬이다.
- `huggingface-datasets`: 데이터셋을 내려받지 않고 구조와 행을 들여다본다.
- `trl-training`, `huggingface-vision-trainer`, `train-sentence-transformers`: 언어 모델 미세 조정, 이미지 모델 학습, 문장 임베딩 모델 학습. Hugging Face의 클라우드 GPU에 작업을 올리는 방식이다.
- `huggingface-trackio`: 학습 중 점수를 기록하고 그래프로 보는 Trackio라는 도구를 쓴다.
- `hf-mem`: 모델을 내려받지 않고 GPU 메모리가 얼마나 필요한지 어림한다.
- `huggingface-papers`: 논문 페이지를 읽는다.

만든 쪽 글(2025년 12월)이 보여 준 흐름은 이렇다. "이 모델을 이 데이터셋으로 미세 조정해 줘"라고 하면 클로드가 데이터 형식을 확인하고, GPU 종류를 고르고, 학습 스크립트를 써서 클라우드에 올리고, 진행 상황을 볼 주소를 알려 준다. 작업은 클라우드에서 따로 돌기 때문에 터미널을 닫아도 된다.

같이 들어오는 MCP 서버는 Hugging Face 사이트에 연결하는 것이다. 모델·데이터셋·논문 검색, 문서 검색, 클라우드 작업 실행 같은 도구를 준다고 문서에 적혀 있다.

## 언제 쓰나

- 언어 모델이나 이미지 모델을 미세 조정하는데, 쓸 GPU가 없어서 Hugging Face의 클라우드를 빌릴 때.
- 공개 모델이나 데이터셋을 찾아 내려받는 일이 잦을 때.

확인한 날의 스킬 목록에 표로 된 데이터용 학습(scikit-learn, 부스팅 모델 등) 스킬은 보이지 않았다.

## 왜 이렇게 판단했나

**지켜보기.** 출처는 확실하지만 근거가 만든 곳의 글뿐이고, 돈이 드는 작업을 클로드가 올리게 되는 플러그인이다.

좋게 본 근거:

- Hugging Face가 직접 만들고 관리한다. GitHub 별이 약 11,500개이고 2026-12-02에도 고쳐졌다. 라이선스는 Apache-2.0이다.
- 만든 쪽 글에 비용 어림이 구체적으로 있다. 아주 작은 모델(0.6B)을 20분쯤 돌린 예가 약 0.30달러였고, 1B 미만 모델은 한 번에 1~2달러, 3~7B 모델은 15~40달러를 잡으라고 한다. 스스로 밝힌 어림이다.

조심스럽게 본 근거:

- **써 본 사람의 글을 확인하지 못했다.** 같은 제목의 Medium 글이 하나 있었지만 열리지 않았다. 만든 쪽 글을 옮긴 것인지도 알 수 없다.
- **스킬 이름과 구성이 자주 바뀐다.** 확인하기 직전 두 주 사이에도 스킬을 지우는 커밋이 세 번 있었다(11-25 `hf-mcp` 삭제, 11-26 낡은 스킬 정리, 12-02 `huggingface-best` 삭제). 저장소의 스킬 목록과 Hugging Face 문서의 스킬 목록이 서로 다르다. 만든 쪽 글의 댓글에도 "글에 적힌 스킬 이름과 문서 주소가 바뀌었다"는 지적이 있다.
- 만든 쪽 글 안에서도 말이 엇갈린다. 머리말은 "0.5B부터 70B까지 학습"이라고 하는데 본문은 7B가 넘는 큰 모델에는 맞지 않는다고 한다. 본문 쪽(작은 모델용)을 따랐다.

## 조심할 점

- **클라우드 학습은 유료 요금제가 있어야 하고, 쓰는 만큼 돈이 든다.** 클로드가 작업을 올리기 전에 GPU 종류와 예상 시간을 꼭 확인한다. 만든 쪽도 "0.5달러짜리 시험 실행으로 형식 오류를 잡으면 30달러짜리 실패를 막는다"며 작게 먼저 돌리라고 한다.
- **쓰기 권한이 있는 접속 암호(토큰)를 넣어야 한다.** 학습한 모델을 저장할 곳을 만들기 때문이다. 이 토큰으로는 내 계정에 올리고 고치는 일도 할 수 있다.
- **Trackio가 자동으로 만드는 대시보드 공간은 기본이 공개다.** 스킬 안내문에 그렇게 적혀 있다. 남이 보면 안 되는 실험이면 비공개로 만들라고 해야 한다.
- `hf-cli` 스킬 안내문 첫 줄이 "이 주소의 스크립트를 내려받아 실행해서 `hf`를 깔라"는 명령이다. 클로드가 이것을 실행하려 할 수 있다. 직접 깔아 두는 편이 낫다.
- **공식 목록으로 깔았을 때 스킬이 모두 실리는지는 깔아 보지 않아 확인하지 못함.** 공식 목록은 저장소 전체를 플러그인 하나로 가리킨다. 그런데 저장소가 따로 둔 자체 목록에는 `hf-cli` 하나만 플러그인으로 적혀 있다. 공식 문서의 규칙(플러그인 맨 위의 `skills/` 폴더는 언제나 훑는다)대로라면 공식 목록으로 깔 때는 `skills/` 아래가 모두 실리고, Hugging Face의 자체 목록으로 깔 때는 `hf-cli`만 실릴 것으로 보인다. 다만 문서를 읽고 짐작한 것이다.
- MCP 서버가 주는 도구 중에는 저장소를 만들고 파일을 쓰는 것, 클라우드 작업을 돌리는 것도 있다. 어떤 도구를 켤지는 Hugging Face의 설정 페이지에서 고른다고 한다.
- 확인한 날 저장소에는 스킬이 19개 있었다. 위에 적은 여덟 개 말고도 더 들어올 수 있고, 공식 목록은 특정 시점의 판을 가져오므로 실제 수는 다를 수 있다.

## 비슷한 것

- [오래 걸리는 학습·실험 맡기기](long-training-runs.md): 내 컴퓨터나 내 서버의 GPU로 학습할 때는 이쪽이다. 플러그인이 필요 없다.
- 공식 플러그인 목록에는 다른 회사의 학습·모델 서비스용 플러그인도 있다: `nvidia-skills`(NVIDIA), `togetherai-skills`(Together AI), `datarobot-agent-skills`(DataRobot), `dominodatalab`(Domino). 그 서비스를 쓰는 사람에게만 뜻이 있어서 살펴보지 않았다.
- 실험 기록 도구로는 Trackio 말고 Weights & Biases와 MLflow가 있다. [오래 걸리는 학습·실험 맡기기](long-training-runs.md)의 "비슷한 것"에 적었다.

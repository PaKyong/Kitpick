# 권한 설정

## 한 줄 요약

푸시는 묻게 하고, 비밀 파일은 클로드의 파일 도구와 흔한 명령으로는 못 읽게 막고, 자주 쓰고 되돌리기 쉬운 명령은 미리 허용해 둔다. 푸시 묻기는 클로드가 스스로 진행하는 자동 모드에서 특히 필요하다. 다만 이 규칙은 클로드가 보통 쓰는 명령 꼴에 맞춘 것이라 완전한 벽은 아니다. 빈틈은 샌드박스로 줄인다(아래 "알아 둘 규칙").

## 하는 법

프로젝트 하나에만 적용하는 설정이다. 그 프로젝트의 `.claude/settings.json`에 둔다. **클로드를 켠 폴더의 것만 읽으므로** 프로젝트 맨 위에 넣었다면 거기서 클로드를 켠다. 하위 폴더에서 켜면 이 규칙이 하나도 적용되지 않는다.

틀은 두 파일로 나뉘어 있다.

- [permissions-guard.json](../plugins/toolkit/templates/project/permissions-guard.json): 묻기(`ask`)와 금지(`deny`). 거의 막기만 하므로 클로드에게 맡겨도 된다. 여는 것은 `.env.example` 예외 하나다. 이 파일까지 일부러 막아 두었다면 그 줄은 뺀다.
- [permissions-allow.json](../plugins/toolkit/templates/project/permissions-allow.json): 허용(`allow`). 클로드의 권한이 넓어지므로 사람이 직접 넣는다.

넣을 때는 합치기 스크립트를 쓴다. 이미 있는 설정은 그대로 두고 없는 규칙만 더한다. 틀을 그대로 복사해 덮어쓰면 이미 있던 설정이 지워진다. 설정 파일이 아직 없어도 같은 명령을 쓴다. 이 저장소에서 실행할 때의 꼴:

```bash
python3 plugins/toolkit/scripts/merge_settings.py plugins/toolkit/templates/project/permissions-guard.json .claude/settings.json
```

```bash
python3 plugins/toolkit/scripts/merge_settings.py plugins/toolkit/templates/project/permissions-allow.json .claude/settings.json
```

스크립트는 더할 규칙을 먼저 보여 주고 `y`를 쳐야 쓴다. 둘째 명령(허용 목록)은 터미널에서 사람이 직접 실행할 때만 쓴다. 다만 이 검사는 실수를 막는 장치일 뿐 벽은 아니다. 클로드가 허용 목록을 넣지 못하게 막는 것은 세팅 명령의 규칙과 클로드 코드의 권한 확인이다. 권한 확인은 모드에 따라 다르다. 수동 모드에서는 설정 파일(`.claude/` 아래)을 고칠 때 확인 창이 뜨고, 자동 모드에서는 확인 창 대신 자동 검토가 판단한다. 확인을 모두 건너뛰는 모드(`bypassPermissions`)에서는 세팅 명령의 규칙만 남는다. 설정 파일을 고칠 수 있는 명령이 이미 허용 목록에 있을 때(예: `Bash(python3 *)`)도 확인 창 없이 지나갈 수 있다. 다른 프로젝트에서 플러그인으로 쓸 때는 `/toolkit:setup`이 실제 경로를 넣은 명령을 보여 준다.

두 틀을 합치면 목록 세 개가 된다.

```json
{
  "permissions": {
    "allow": ["Bash(git add *)", "Bash(git commit *)", "Bash(git switch -c *)", "Bash(git checkout -b *)"],
    "ask":   ["Bash(git push *)"],
    "deny":  ["Read(**/.env)", "Read(**/.env.*)", "Read(!**/.env.example)", "Read(**/secrets/**)"]
  }
}
```

| 목록 | 뜻 | 여기 넣은 것 | 이유 |
|---|---|---|---|
| `allow` | 묻지 않고 실행 | 커밋, 새 브랜치 만들기 | 내 컴퓨터 안에서만 바뀌고 되돌리기 쉽다 |
| `ask` | 물어봄 | 푸시 | 저장소 밖(GitHub)으로 나간다 (보통 쓰는 꼴만 잡는다. 아래 규칙 참고) |
| `deny` | 못 하게 막음 | 클로드를 켠 폴더 아래의 `.env`, `.env.*`, `secrets/` 읽기(얼마나 깊이 있든). `.env.example`은 예외 | 비밀번호나 키가 들어 있는 파일 (빈틈은 아래 규칙 참고) |

`git merge`, `git branch -d`도 확인 창이 뜨는 명령이지만 드물게 쓰므로 허용 목록에 넣지 않았다. 원래대로 물어본다.

알아 둘 규칙:

- **겹치면 막는 쪽이 이긴다.** 순서는 `deny` → `ask` → `allow`다. 예를 들어 `allow`에 `Bash(git *)`가 있어도 `ask`에 `Bash(git push *)`가 있으면 푸시는 물어본다.
- **`*` 앞의 빈칸에 뜻이 있다.** `Bash(ls *)`는 `ls`, `ls -la`에만 맞고, `Bash(ls*)`는 `lsof`에도 맞는다.
- **이어 붙인 명령은 조각마다 따로 본다.** `git add . && git push`는 `git add`가 허용돼 있어도 `git push` 때문에 물어본다.
- **읽기만 하는 명령은 넣을 필요가 없다.** `ls`, `cat`, `grep`, `find`, `git status` 같은 것은 규칙이 없어도 원래 묻지 않는다.
- **여러 설정 파일의 목록은 합쳐진다.** `~/.claude/settings.json`에 적은 허용 목록과 프로젝트의 허용 목록이 둘 다 적용된다.
- **읽기 금지(`deny`의 `Read(...)`)는 완전한 벽이 아니다.** 클로드의 파일 읽기 도구와 `cat`, `head`, `tail`, `sed`처럼 클로드가 알아보는 명령은 막는다. 하지만 그 폴더에서 `grep -r`을 돌리거나 파일을 직접 여는 스크립트를 실행하면 읽힐 수 있다. 빈틈을 줄이려면 [샌드박스](../plugins/toolkit/catalog/entries/bash-sandbox.md)(`/sandbox`)를 켜고, 울타리 안에서 실패한 명령을 밖에서 다시 돌리는 것도 끈다(`sandbox.allowUnsandboxedCommands`를 `false`로). 그래도 완전한 벽은 아니다.
- **명령 규칙은 보통 쓰는 꼴만 잡는다.** 공식 문서의 예로, `Bash(git push *)`는 `git push origin main`은 잡지만 `git -C . push origin main`이나 `git -c push.default=current push origin main`은 잡지 못한다. 공식 문서도 이런 규칙은 "보안 경계가 아니다"라고 적는다. 푸시를 꼭 막아야 한다면 GitHub 쪽 보호 규칙(브랜치 보호)을 같이 쓴다.
- **`./`를 붙이면 지금 폴더에만 맞는다.** `Read(./.env)`는 지금 폴더의 `.env`만 막는다. `Read(.env)`와 `Read(**/.env)`는 뜻이 같고 `packages/api/.env`처럼 깊이 있는 파일까지 막는다. 틀은 뜻이 눈에 보이게 `**/`를 붙여 적었다. 클로드를 켠 폴더보다 위에 있거나 다른 프로젝트에 있는 `.env`는 막지 않는다.
- **읽기를 금지하면 클로드의 고치기·만들기 도구도 막힌다**(만들기는 2.1.228판부터). 그래서 `.env.*`만 적으면 클로드가 `.env.example`을 만들지도 못한다. 노트북 고치는 도구(NotebookEdit)와 `echo A=1 > .env.local` 같은 터미널 명령의 쓰기는 막지 못한다. 그것까지 막으려면 `Edit(**/.env)`, `Edit(**/.env.*)`, `Edit(!**/.env.example)`을 차례로 더한다. 그래도 `>`나 `tee`처럼 클로드가 알아보는 꼴만 잡고, 스크립트가 직접 쓰는 것은 못 막는다.
- **`!`로 시작하는 금지 규칙은 예외다.** 틀은 `Read(**/.env.*)` 바로 뒤에 `Read(!**/.env.example)`을 두어 예시 파일만 연다. 앞에 적힌 규칙에만 듣기 때문에 순서가 중요하고, 같은 설정 파일 안에서만 듣는다. 틀의 규칙만이 아니라 앞에 적힌 금지 모두에 들으므로, 직접 적어 둔 금지가 `.env.example`을 막고 있었다면 그것도 풀린다. 예시 파일을 읽히려고 `.env.*`를 `.env.local`로 좁히지 않는다. 그러면 `.env.production` 같은 진짜 비밀 파일이 열린다.
- **모드에 따라 도움이 되는 규칙이 다르다.** 허용 목록은 수동 모드(명령마다 묻는 방식)에서 확인 창을 줄여 준다. 자동 모드(클로드가 스스로 판단해 진행하는 방식)만 쓴다면 허용 목록은 넣지 않는 편이 낫다. 원래 확인 창이 거의 뜨지 않아 얻는 것이 작고, 허용한 명령은 자동 검토를 거치지 않는다(예: 이미 푸시한 커밋을 `git commit --amend`로 고치기).
- **자동 모드에서는 묻기 규칙이 중요하다.** 작업 중인 저장소로 하는 보통 푸시는 묻지 않고 지나가기 때문이다. 풀 리퀘스트 만들기도 마찬가지라, 확인하고 싶으면 `ask`에 `Bash(gh pr create *)`를 더한다. 모드를 따로 정하지 않았다면 터미널과 VS Code의 새 세션은 자동 모드로 시작한다(2.1.283판부터 모든 요금제, Pro·Max·Ultra·Team은 그 전부터).
- **설정 파일은 엄격한 JSON이다.** 주석(`//`)이나 마지막 쉼표가 있으면 문법 오류가 나서 그 파일의 설정이 적용되지 않는다.

확인 창에서 "다시 묻지 않기"를 고르면 그 규칙은 `.claude/settings.local.json`에 저장된다. 이 파일은 나만 쓰는 것이다. 클로드가 만들면 git에서 빠지도록 알아서 처리하고, 손으로 만들었다면 `.gitignore`에 넣는다.

지금 적용된 규칙은 터미널에서 `claude`를 띄우고 `/permissions`를 치면 볼 수 있다. 규칙마다 어느 파일에서 왔는지도 나온다.

## 근거

- [권한 설정 공식 문서](https://code.claude.com/docs/en/permissions): 규칙 쓰는 법, 적용 순서, 원래 묻지 않는 읽기 전용 명령 목록, 읽기 금지가 고치기까지 막는 것, `!` 예외(2026-12-22 확인)
- [설정 파일 공식 문서](https://code.claude.com/docs/en/settings): 설정 파일 위치와 우선순위, 목록이 합쳐지는 방식, 클로드를 켠 폴더의 설정만 읽는 것(2026-12-22 확인)
- [권한 모드 공식 문서](https://code.claude.com/docs/en/permission-modes): 수동, 자동 등 모드별 차이. 설정 파일(`.claude/` 아래) 같은 보호하는 경로에 쓸 때 모드마다 묻는지, 자동 검토에 맡기는지, 그냥 허락하는지(2026-12-08 확인). 새 세션이 자동 모드로 시작하는 것과 자동 모드의 푸시(2026-12-22 확인)
- [자동 모드 설정 공식 문서](https://code.claude.com/docs/en/auto-mode-config): 푸시와 풀 리퀘스트를 묻게 하는 규칙, 허용한 명령이 자동 검토를 건너뛰는 것(2026-12-22 확인)

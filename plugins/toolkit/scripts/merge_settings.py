#!/usr/bin/env python3
"""설정 틀(권한 규칙)을 기존 설정 파일에 합친다. 없는 규칙만 더하고, 나머지는 그대로 둔다.

쓰는 법: merge_settings.py <틀> <대상 설정 파일> [--dry-run] [--yes]

허용 목록(allow)이 든 틀은 사람이 터미널에서 직접 실행해 y를 칠 때만 쓴다.
이 검사는 벽이 아니라 실수 막기다. 클로드의 명령 실행은 보통 터미널이 아니라서 여기서 막히지만,
다른 방법으로 감싸면 지나갈 수 있다. 그다음으로 막는 것은 세팅 명령의 규칙과 클로드 코드의 권한 확인인데,
권한 확인은 모드에 따라 확인 창, 자동 검토, 그냥 허락으로 갈린다(README의 같은 문단 참고).

파이썬 기본 기능만 쓴다.
"""
from __future__ import annotations

import argparse
import contextlib
import copy
import errno
import json
import os
import secrets
import stat
import sys
from pathlib import Path

RULE_LISTS = ("allow", "ask", "deny")


class MergeError(Exception):
    """합칠 수 없는 틀이나 대상. 문구는 사람에게 그대로 보여 준다."""


def _rules(data: dict, where: str) -> dict:
    permissions = data.get("permissions", {})
    if not isinstance(permissions, dict):
        raise MergeError(f"{where}의 permissions가 {{}} 꼴이 아니다")
    for key in RULE_LISTS:
        if key in permissions and not isinstance(permissions[key], list):
            raise MergeError(f"{where}의 permissions.{key}가 목록이 아니다")
    return permissions


def merge_permissions(existing: dict, template: dict) -> tuple[dict, list[str]]:
    """(합친 새 설정, 더한 규칙 목록). 원본은 바꾸지 않는다. 더한 규칙은 "deny: Read(...)" 꼴."""
    extra = [key for key in template if key != "permissions"]
    if extra:
        raise MergeError(f"틀에는 permissions만 둔다 (다른 키: {', '.join(extra)})")
    wanted = _rules(template, "틀")
    merged = copy.deepcopy(existing)
    have = _rules(merged, "대상 설정")
    added: list[str] = []
    for key in RULE_LISTS:
        for rule in wanted.get(key, []):
            current = have.setdefault(key, [])
            if rule not in current:
                current.append(rule)
                added.append(f"{key}: {rule}")
    if added:
        merged["permissions"] = have
    return merged, added


def read_json(path: Path, what: str) -> dict:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        raise MergeError(f"{what}({path})의 JSON 문법이 깨졌다: {error}. 고치지 않았다") from None
    except UnicodeDecodeError:
        raise MergeError(f"{what}({path})가 UTF-8 글이 아니다. 고치지 않았다") from None
    if not isinstance(data, dict):
        raise MergeError(f"{what}({path})가 {{}} 꼴이 아니다. 고치지 않았다")
    return data


def write_text(path: Path, text: str, follow_link: bool = False) -> None:
    """옆에 임시 파일로 다 쓴 뒤 바꿔 끼운다. 중간에 실패해도 있던 파일은 그대로 남는다.

    있던 파일의 주인과 읽기·쓰기 권한은 옮기고, 쓸 수 없는 파일이면 바꾸지 않고 멈춘다.
    그 자리가 바로가기 링크(symlink)면 링크를 없애고 새 파일을 둔다. 받아 온 저장소에 든 링크를 따라가
    엉뚱한 파일을 덮지 않으려는 것이다. follow_link면 링크는 두고 가리키는 파일을 바꾼다.
    """
    path = Path(os.path.realpath(path)) if follow_link else Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    old = os.lstat(path) if path.is_file() and not path.is_symlink() else None
    if old and not os.access(path, os.W_OK):
        raise PermissionError(errno.EACCES, os.strerror(errno.EACCES), str(path))
    tmp = path.with_name(f"{path.name}.{secrets.token_hex(4)}.tmp")
    # x는 없는 이름일 때만 새로 만든다. 그 자리에 있던 파일이나 링크에는 쓰지 않는다
    with open(tmp, "x", encoding="utf-8") as handle:
        try:
            if old:
                new = os.lstat(tmp)
                if (old.st_uid, old.st_gid) != (new.st_uid, new.st_gid):
                    with contextlib.suppress(OSError):  # 주인을 바꾸는 것은 관리자만 된다
                        os.chown(tmp, old.st_uid, old.st_gid)
                os.chmod(tmp, stat.S_IMODE(old.st_mode))
            handle.write(text)
            handle.close()
            os.replace(tmp, path)
        except BaseException:
            with contextlib.suppress(OSError):
                handle.close()
            with contextlib.suppress(OSError):
                tmp.unlink()
            raise


def main(argv: list[str] | None = None, stdin_isatty=sys.stdin.isatty, ask=input) -> int:
    parser = argparse.ArgumentParser(description="설정 틀의 권한 규칙을 기존 설정 파일에 합친다(없는 것만 더함)")
    parser.add_argument("template", type=Path, help="틀 파일")
    parser.add_argument("target", type=Path, help="대상 설정 파일 (예: .claude/settings.json)")
    parser.add_argument("--dry-run", action="store_true", help="더할 규칙만 보여 주고 쓰지 않는다")
    parser.add_argument("--yes", action="store_true", help="묻지 않고 쓴다 (허용 목록이 든 틀에는 못 쓴다)")
    args = parser.parse_args(argv)

    try:
        template = read_json(args.template, "틀")
        existing = read_json(args.target, "대상 설정") if args.target.exists() else {}
        merged, added = merge_permissions(existing, template)
    except (MergeError, OSError) as error:
        print(error)
        return 1

    if not added:
        print(f"더할 것이 없다: {args.target}")
        return 0
    print(f"{args.target}에 더할 규칙:")
    for line in added:
        print(f"  {line}")
    if args.dry_run:
        return 0

    has_allow = bool(template.get("permissions", {}).get("allow"))
    if has_allow and (args.yes or not stdin_isatty()):
        print("허용 목록은 터미널에서 직접 실행해 y를 쳐야 한다. 쓰지 않았다")
        return 1
    if not args.yes:
        if not stdin_isatty():
            print("--yes를 주거나 터미널에서 실행한다. 쓰지 않았다")
            return 1
        if ask("이대로 더할까요? [y/N] ").strip().lower() != "y":
            print("쓰지 않았다")
            return 0
        # 답을 기다리는 동안 다른 곳에서 설정을 고쳤으면, 처음 읽은 내용으로 덮어 그것을 잃지 않게 멈춘다
        try:
            latest = read_json(args.target, "대상 설정") if args.target.exists() else {}
        except (MergeError, OSError) as error:
            print(error)
            return 1
        if latest != existing:
            print(f"기다리는 동안 {args.target}이 바뀌었다. 쓰지 않았다. 다시 실행한다")
            return 1

    try:
        write_text(args.target, json.dumps(merged, indent=2, ensure_ascii=False) + "\n", follow_link=True)
    except (OSError, UnicodeEncodeError) as error:
        print(f"{args.target}에 쓰지 못했다. 바꾼 것은 없다: {error}")
        return 1
    print(f"규칙 {len(added)}개를 더했다: {args.target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

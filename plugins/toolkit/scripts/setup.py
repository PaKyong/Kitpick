#!/usr/bin/env python3
"""세팅 명령(/toolkit:setup)이 부르는 스크립트. 판단이 필요 없는 일만 한다.

- scan:      프로젝트를 훑어 분야 근거, 이 프로젝트가 쓰는 것, 요약을 JSON으로 찍는다(읽기만 함)
- recommend: 고른 분야와 공통 분야의 깔 것 목록 글과 번호표를 JSON으로 찍는다(읽기만 함). 목록 글은 render가 그린다.
             스스로 훑어보고, 단서가 맞은 항목은 맨 위 "이 프로젝트가 쓰는 것"에 모은다.
             방법(깔 것 없이 따라 하는 것)은 목록에 넣지 않고, 끝날 때 쓰는 안내 문서로 보낸다(guide_methods)
- details:   고른 항목의 까는 법과 깔면 생기는 일, 고른 것끼리(또는 이미 깔린 것과) 겹친다고 설명 파일에 적힌 짝을 JSON으로 찍는다(읽기만 함)
- record:    고른 것과 고르지 않은 것을 <프로젝트>/.claude/toolkit-setup.json에 적고,
             고른 도구와 방법 쓰는 법을 모은 안내 문서 <프로젝트>/.claude/toolkit-guide.md를 새로 쓴다

파이썬 기본 기능만 쓴다.
"""
from __future__ import annotations

import argparse
import datetime
import json
import re
import subprocess
import sys
from pathlib import Path

import catalog
import merge_settings
import scan

STATE_FILE = Path(".claude/toolkit-setup.json")
CATALOG_DIR = Path(__file__).resolve().parent.parent / "catalog"
SETTINGS_FILE = Path(".claude/settings.json")
TEMPLATES_DIR = Path(__file__).resolve().parent.parent / "templates" / "project"
# 설정 틀인 항목이 이 프로젝트에 이미 들어갔는지 볼 때 견주는 틀. 허용 목록 틀은 쓰는 사람에 따라 넣지 않기도 해서 보지 않는다
TEMPLATE_RULES = {"permission-template": "permissions-guard.json"}
# claude.ai 계정에서 내려온 플러그인의 id는 `<이름>@synced`다. 같은 이름이 둘이면 클로드 코드가 하나만 돌린다
SYNCED = "synced"
# 플러그인 id는 `<이름>@<곳>`. 이름과 곳은 영문·숫자로 시작하고 끝나며, 가운데에만 점·밑줄·붙임표를 받는다.
# 이 스크립트가 만드는 설치 명령(install_command)에 셸 기호(; | $ ` 등)나 옵션처럼 보이는 글(-로 시작)이
# 실리지 않게 하려는 것이다. 설치 명령을 만들 수 없어 install 글을 그대로 보여 주는 길은
# catalog.py check가 install의 셸 기호를 막는다.
NAME = r"[A-Za-z0-9](?:[A-Za-z0-9._-]*[A-Za-z0-9])?"
PLUGIN_ID = re.compile(rf"{NAME}@{NAME}")
INSTALL_PATTERN = re.compile(r"(?:claude plugin install|/plugin install)\s+(\S+)")
# 명령 한 줄뿐인 install 글(끝에 마침표나 쉼표 하나는 받는다). 앞의 "클로드 안에서 "는 어디서 치는지만
# 알려 주므로 받아 준다. 글 전체가 맞아야 하므로(fullmatch) 뒤에 다른 줄이나 글이 붙으면 맞지 않는다.
SINGLE_COMMAND = re.compile(
    rf"(?:클로드 안에서 )?(?:claude plugin install|/plugin install) (?P<id>{NAME}@{NAME})[.,]?"
)
# 글로 적힌 까는 법 속의 터미널 설치 명령. 이 프로젝트에만 깔 것을 권하는 항목이면 뒤에 --scope project를 붙인다
TERMINAL_INSTALL = re.compile(rf"(claude plugin install {NAME}@{NAME})")
CHECK_FAILED = "플러그인이 깔렸는지 확인하지 못했다. 이미 깔린 플러그인도 목록에 나올 수 있다"
# 목록 글이 이 길이를 넘으면 차례로 줄인다(SHRINK_STEPS). 분야가 다 찬 목록으로 모든 분야를 고르고
# 모든 항목에 단서가 맞거나 지난 기록이 붙어도 출력(목록 글 + 번호표)이 한도(3만 자) 안에 들게 하려는 것이다
TEXT_LIMIT = 18000
# 줄이는 차례: 1 깔 것 칸의 써 볼 만함을 이름만, 2 "이 프로젝트가 쓰는 것"의 지켜보기를 이름만,
# 3 "이 프로젝트가 쓰는 것"의 써 볼 만함을 이름만, 4 "이 프로젝트가 쓰는 것"의 추천에서 근거(쓰는 것)를 뺀다,
# 5 이름만 남은 줄에서 붙는 말("(지난번에 고름)" 등)을 뺀다.
# 4와 5는 이름만 남은 줄도 한 줄에 하나씩 쓰느라 생긴 몫이고, 한도를 꽉 채운 가짜 목록에서나 닿는다.
# 마지막 단계에서도 글이 TEXT_LIMIT보다 길 수 있다. 3만 자 안에 드는지는 테스트가 경우마다 잰다.
# 추천은 늘 한 줄 설명까지 둔다
SHRINK_STEPS = 5
# 근거(쓰는 것)는 항목마다 두 개, 하나에 40자까지
CLUE_COUNT = 2
CLUE_LIMIT = 40
# scan 출력에 싣는 "이 프로젝트가 쓰는 것"의 수. 넘는 것은 match_count로만 알린다
MATCH_LIMIT = 30
MATCHED_TITLE = "### 이 프로젝트가 쓰는 것"
TOOLS_TITLE = "### 깔 것 (플러그인·스킬·MCP 도구)"
OFF_TITLE = "깔려 있지만 꺼짐 (다시 쓰려면 적힌 명령을 터미널에서 실행한다):"
GRADES = ("recommended", "try", "watch")
# 겹침은 설명 파일의 이 칸에 적힌 링크로 찾는다. 링크는 모두 같은 폴더의 `<id>.md` 꼴이다
SIMILAR_HEADING = "## 비슷한 것"
ENTRY_LINK = re.compile(r"\[([^\]]*)\]\(([a-z0-9-]+)\.md\)")
# 세팅이 끝날 때 쓰는 안내 문서. 고른 도구와 방법 쓰는 법을 모은다
GUIDE_FILE = Path(".claude/toolkit-guide.md")
GUIDE_LINE = "깔 것 없이 쓰는 법 {n}개는 끝날 때 `.claude/toolkit-guide.md`에 모아 드려요."
# 안내 문서에 넣는 방법의 등급
GUIDE_GRADES = ("recommended", "try")
# 설정 틀의 install 글에는 이 저장소 안의 경로가 있어 사용자 프로젝트에서는 맞지 않는다. 안내 문서에는 이것을 쓴다
TEMPLATE_INSTALL = (
    "`/toolkit:setup`에서 고르면 묻기·금지 규칙은 확인받고 넣는다. "
    "허용 목록은 넣는 명령만 보여 주니, 원하면 터미널에서 직접 실행한다"
)
NOTES = {
    "upgraded": " (새로 올라감)",
    "partial": " (규칙 일부가 아직 안 들어 있음)",
    "pending": " (지난번에 골랐는데 아직 안 깔림)",
    "accepted": " (지난번에 고름)",
    "declined": " (지난번에 거절함)",
}


class SetupError(Exception):
    """세팅을 이어갈 수 없는 입력. 문구는 사람에게 그대로 보여 준다."""


def empty_state() -> dict:
    # matched_shown: "이 프로젝트가 쓰는 것" 칸에서 보여 준 적 있는 id. 깔 것 칸에서 거절한 것을 이 칸에서 한 번 더 묻는 데 쓴다
    return {"categories": [], "decisions": {}, "seen": {}, "matched_shown": []}


def plugin_ids(install: str) -> list[str]:
    """install 글의 설치 명령에 나오는 `<이름>@<곳>`. 까는 길을 여럿 적은 글이면 여럿이다."""
    tokens = (match.group(1).rstrip(",.") for match in INSTALL_PATTERN.finditer(install or ""))
    return [token for token in tokens if PLUGIN_ID.fullmatch(token)]


def plugin_id(install: str) -> str | None:
    """install 글에서 처음 나오는 `<이름>@<곳>`. 없으면 None."""
    return next(iter(plugin_ids(install)), None)


def install_command(entry: dict) -> str | None:
    """install 글이 플러그인 설치 명령 한 줄뿐일 때만 터미널 명령을 만든다. 아니면 None."""
    match = SINGLE_COMMAND.fullmatch((entry.get("install") or "").strip())
    if not match:
        return None
    command = f"claude plugin install {match.group('id')}"
    if entry.get("scope") == "project":
        command += " --scope project"
    return command


def _repo(folder: Path) -> Path | None:
    """이 폴더가 든 git 저장소의 본체 폴더. 하위 폴더와 작업 폴더(worktree)끼리는 같다. git 저장소가 아니면 None."""
    try:
        done = subprocess.run(
            ["git", "-C", str(folder), "rev-parse", "--git-common-dir"],
            capture_output=True,
            text=True,
            errors="replace",
            timeout=10,
        )
    except (OSError, subprocess.TimeoutExpired):
        return None
    return (Path(folder) / done.stdout.strip()).resolve() if done.returncode == 0 else None


def _named_in_settings(project: Path, pid: str) -> bool:
    """이 프로젝트의 설정 파일에 이 플러그인을 켜거나 끄라고 적혀 있는가."""
    try:
        plugins = merge_settings.read_json(Path(project) / SETTINGS_FILE, "설정").get("enabledPlugins")
    except (merge_settings.MergeError, OSError):
        return False
    return isinstance(plugins, dict) and pid in plugins


def _reaches(item: dict, here: Path, enabled: bool) -> bool:
    """`claude plugin list`의 한 줄이 이 프로젝트에 깔린 것인가.

    프로젝트 하나에만 까는 범위(project, local)가 아니면 어디서나 깔린 것이다.
    그 범위면 적힌 폴더가 여기이거나 같은 git 저장소일 때 친다. 클로드 코드도 그렇게 불러온다.
    enabled만 믿지 않는 까닭: 다른 저장소에 깔린 것도 여기 설정에 켜라고 적혀 있으면 참으로 나온다.
    project 범위로 깔린 것이 여기서 거짓이면, 꺼 둔 것인지 이 폴더에서 켠 적이 없는 것인지 설정을 봐야 안다
    (local 범위의 설정은 저장소 전체가 같이 쓴다).
    """
    scope, path = item.get("scope"), item.get("projectPath")
    if scope not in ("project", "local"):
        return True
    if not isinstance(path, str) or not path:
        return False
    if Path(path).resolve() == here:
        return True
    if not (enabled or scope == "local" or _named_in_settings(here, item["id"])):
        return False
    repo = _repo(here)
    return repo is not None and repo == _repo(Path(path))


def installed_plugins(project: Path, runner=subprocess.run) -> tuple[set[str], set[str]] | None:
    """(이 프로젝트에서 켜져 있는 플러그인 id, 깔렸지만 꺼져 있는 id). 확인하지 못하면 None."""
    try:
        done = runner(
            ["claude", "plugin", "list", "--json"],
            cwd=str(project),
            capture_output=True,
            text=True,
            timeout=30,
        )
    except (OSError, subprocess.TimeoutExpired):
        return None
    if done.returncode != 0:
        return None
    try:
        listing = json.loads(done.stdout)
    except (json.JSONDecodeError, TypeError):
        return None
    if not isinstance(listing, list):
        return None
    here = Path(project).resolve()
    on: set[str] = set()
    off: set[str] = set()
    for item in listing:
        if not isinstance(item, dict) or not isinstance(item.get("id"), str):
            continue
        enabled = item.get("enabled") is not False
        if _reaches(item, here, enabled):
            (on if enabled else off).add(item["id"])
    return on, off - on


def template_states(project: Path) -> dict[str, str]:
    """설정 틀 id → 이 프로젝트의 설정 파일에 규칙이 다 있으면 on, 일부만 있으면 partial, 하나도 없으면 missing.

    설정 파일이 깨졌으면 모르는 것이라 뺀다.
    """
    states = {}
    for entry_id, name in TEMPLATE_RULES.items():
        try:
            template = merge_settings.read_json(TEMPLATES_DIR / name, "틀")
            target = Path(project) / SETTINGS_FILE
            existing = merge_settings.read_json(target, "설정") if target.exists() else {}
            _, added = merge_settings.merge_permissions(existing, template)
        except (merge_settings.MergeError, OSError):
            continue
        total = sum(len(rules) for rules in template["permissions"].values())
        states[entry_id] = "on" if not added else "partial" if len(added) < total else "missing"
    return states


def _by_id(entries: list[dict]) -> dict[str, dict]:
    return {e["id"]: e for e in entries}


def is_method(e: dict) -> bool:
    """깔 것 없이 따라 하는 방법인가. 방법은 세팅 목록에 나오지 않고 안내 문서로 간다."""
    return e.get("kind") == "method"


def _grade_then_name(e: dict) -> tuple:
    return (-catalog.VERDICT_RANK.get(e.get("verdict"), -1), str(e.get("name", "")).lower())


def details(entries: list[dict], ids: list[str]) -> list[dict]:
    """고른 항목을 처리하는 데 필요한 것만."""
    known = _by_id(entries)
    unknown = [i for i in ids if i not in known]
    if unknown:
        raise SetupError(f"목록에 없는 id: {', '.join(unknown)}")
    rows = []
    for i in ids:
        e = known[i]
        rows.append(
            {
                "id": e["id"],
                "name": e.get("name"),
                "kind": e.get("kind"),
                "scope": e.get("scope"),
                "grants": e.get("grants"),
                "install": e.get("install"),
                "install_command": install_command(e),
                "plugin_id": plugin_id(e.get("install", "")),
                "path": str(e["_path"]) if e.get("_path") else None,
            }
        )
    return rows


def _similar_lines(e: dict) -> list[tuple[str, set[str]]]:
    """설명 파일 "비슷한 것" 칸의 줄마다 (링크를 이름 글자만 남긴 글, 링크한 id들)."""
    rows = []
    inside = False
    for line in e.get("_body", "").splitlines():
        if line.startswith("## "):
            inside = line.strip() == SIMILAR_HEADING
            continue
        if inside and line.startswith("- "):
            links = {m.group(2) for m in ENTRY_LINK.finditer(line)}
            if links:
                rows.append((ENTRY_LINK.sub(r"\1", line[2:]).strip(), links))
    return rows


def overlaps(entries: list[dict], ids: list[str], installed: list[str] = ()) -> list[dict]:
    """고른 것끼리, 또는 고른 것과 이미 깔린 것 사이에서 한쪽의 "비슷한 것" 칸이 다른 쪽을 가리키는 짝.

    짝마다 두 항목(id, 이름, 이미 깔렸는지)과 그 칸의 줄(notes: 어느 쪽 설명 파일의 글인지와 글)을 준다.
    "비슷한 것" 칸에서 맨 앞이 "- "인 줄만 본다(안쪽 목록과 문단은 보지 않는다).
    id가 ids와 installed에 다 있으면 고른 것으로 친다.
    "비슷한 것"에는 같이 쓰면 좋은 것도 적혀 있으므로 겹친다고 단정하지 않는다. 글을 보여 주고 사람이 정한다.
    목록에 없는 installed id는 건너뛴다(id 검사는 details가 한다).
    """
    known = _by_id(entries)
    chosen = [i for i in dict.fromkeys(ids) if i in known]
    have = [i for i in dict.fromkeys(installed) if i in known and i not in chosen]
    pool = chosen + have
    pairs: dict[frozenset, dict] = {}
    for a in pool:
        for text, links in _similar_lines(known[a]):
            for b in sorted(links, key=lambda i: pool.index(i) if i in pool else len(pool)):
                if b == a or b not in pool or (a in have and b in have):
                    continue
                key = frozenset((a, b))
                if key not in pairs:
                    first, second = sorted((a, b), key=pool.index)
                    pairs[key] = {
                        "pair": [
                            {"id": i, "name": known[i].get("name"), "installed": i in have}
                            for i in (first, second)
                        ],
                        "notes": [],
                    }
                note = {"from": a, "text": text}
                if note not in pairs[key]["notes"]:
                    pairs[key]["notes"].append(note)
    return sorted(pairs.values(), key=lambda p: [pool.index(i["id"]) for i in p["pair"]])


def _valid_state(data) -> bool:
    return (
        isinstance(data, dict)
        and isinstance(data.get("categories", []), list)
        and isinstance(data.get("decisions", {}), dict)
        and isinstance(data.get("seen", {}), dict)
        and isinstance(data.get("matched_shown", []), list)
    )


def load_state(project: Path) -> tuple[dict, str | None]:
    """(지난 선택, 경고). 파일이 없으면 빈 상태, 깨졌으면 빈 상태와 경고."""
    path = Path(project) / STATE_FILE
    if not path.exists():
        return empty_state(), None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError, UnicodeDecodeError):
        data = None
    if not _valid_state(data):
        return empty_state(), (
            f"지난 선택 파일({path})을 읽지 못해 처음 실행처럼 보여 준다. "
            "이 파일이 그대로면 이번 선택을 기록하지 못한다. 지우거나 옮긴 뒤 다시 실행한다"
        )
    state = empty_state()
    state.update({k: data[k] for k in ("categories", "decisions", "seen", "matched_shown") if k in data})
    return state, None


def _ordered_categories(categories: list[dict], chosen: list[str]) -> list[dict]:
    """고른 프로젝트 종류(categories.json 순서) 다음 공통 분야 전부."""
    project_ids = [c["id"] for c in categories if c["group"] == "project"]
    wrong = [c for c in chosen if c not in project_ids]
    if wrong:
        raise SetupError(f"고를 수 없는 분야: {', '.join(wrong)}. 고를 수 있는 것: {', '.join(project_ids)}")
    picked = [c for c in categories if c["group"] == "project" and c["id"] in chosen]
    return picked + [c for c in categories if c["group"] == "common"]


def _placed(entries: list[dict], order: list[dict]) -> dict[str, list[dict]]:
    """분야 id → 그 분야에 놓을 설명 파일(비추천 빼고, 처음 걸리는 분야 하나에만)."""
    placed: dict[str, list[dict]] = {c["id"]: [] for c in order}
    for e in entries:
        if e.get("verdict") == "rejected":
            continue
        tags = e.get("categories") or []
        for c in order:
            if c["id"] in tags:
                placed[c["id"]].append(e)
                break
    return placed


def _clues(hits: list[str]) -> list[str]:
    """화면과 scan 출력에 옮길 근거. 백틱은 지운다(화면에서 백틱으로 감싸므로). 길면 뒤쪽(파일 이름)을 남긴다."""
    clues = []
    for hit in hits:
        text = scan.clean(str(hit).replace("`", ""), CLUE_LIMIT, tail=True)
        if text:
            clues.append(text)
        if len(clues) == CLUE_COUNT:
            break
    return clues


def matched_entries(entries: list[dict], found: dict) -> dict[str, list[str]]:
    """단서가 맞은 항목 id → 근거(비추천 빼고)."""
    matched = {}
    for e in entries:
        if e.get("verdict") == "rejected":
            continue
        hits = scan.match(e.get("signals") or [], found)
        if hits:
            matched[e["id"]] = hits
    return matched


def category_clues(categories: list[dict], found: dict) -> list[dict]:
    """단서가 맞은 프로젝트 종류 분야와 근거(categories.json 순서)."""
    rows = []
    for c in categories:
        if c.get("group") != "project":
            continue
        hits = scan.match(c.get("signals") or [], found)
        if hits:
            rows.append({"id": c["id"], "name": c["name"], "clues": _clues(hits)})
    return rows


def _home(e: dict) -> str | None:
    """설명 파일의 첫째 출처(본거지). 없으면 None."""
    sources = e.get("sources")
    return sources[0] if isinstance(sources, list) and sources else None


def _guide_item(e: dict, state: dict) -> dict:
    seen = state.get("seen") or {}
    return {
        "id": e["id"],
        "name": e.get("name"),
        "verdict": e.get("verdict"),
        "summary": e.get("summary"),
        "start": e.get("start"),
        "home": _home(e),
        # 지난 기록이 있을 때만 "새로 들어옴"을 가린다. 처음 세팅이면 모두 처음 보는 것이라 붙이지 않는다
        "new": bool(seen) and e["id"] not in seen,
    }


def guide_methods(
    entries: list[dict],
    categories: list[dict],
    chosen: list[str],
    state: dict,
    matched: dict[str, list[str]] | None,
) -> dict:
    """안내 문서에 넣을 방법. 추천·써 볼 만함만.

    matched: 단서가 맞은 방법(분야 상관없이). 여기 든 것은 분야 칸에 다시 넣지 않는다.
    categories: 고른 분야와 공통 분야 차례로, 넣을 방법이 있는 분야만. 한 방법은 처음 걸리는 분야 하나에만.
    watch: 그 분야들에 놓인 지켜보기 방법의 이름(넣지 않았다고 알리는 데 쓴다).
    """
    order = _ordered_categories(categories, chosen)
    methods = [e for e in entries if is_method(e)]
    known = _by_id(methods)
    hit = [known[i] for i in (matched or {}) if i in known and known[i].get("verdict") in GUIDE_GRADES]
    hit.sort(key=_grade_then_name)
    hit_ids = {e["id"] for e in hit}
    placed = _placed([e for e in methods if e["id"] not in hit_ids], order)
    shown, watch = [], []
    for c in order:
        rows = placed[c["id"]]
        good = sorted((e for e in rows if e.get("verdict") in GUIDE_GRADES), key=_grade_then_name)
        if good:
            shown.append({"id": c["id"], "name": c["name"], "items": [_guide_item(e, state) for e in good]})
        names = sorted((e for e in rows if e.get("verdict") == "watch"), key=lambda e: str(e.get("name", "")).lower())
        watch += [e.get("name") for e in names]
    return {
        "matched": [{**_guide_item(e, state), "clues": _clues(matched[e["id"]])} for e in hit],
        "categories": shown,
        "watch": watch,
    }


def _install_line(e: dict) -> str:
    command = install_command(e)
    if command:
        return f"`{command}`"
    if e.get("kind") == "template":
        return TEMPLATE_INSTALL
    text = str(e.get("install") or "")
    # 세팅 마무리(SKILL.md 7단계)가 같은 글을 옮길 때와 같게 한다
    if e.get("scope") == "project" and "--scope" not in text:
        scoped = TERMINAL_INSTALL.sub(r"\1 --scope project", text)
        if scoped != text:
            return scoped
        if "/plugin install" in text:
            return text + " (이 프로젝트에만 까는 것을 권한다)"
    return text


def guide_tools(entries: list[dict], state: dict, accepted: list[str], declined: list[str] = ()) -> list[dict]:
    """안내 문서의 "고른 도구". 이번에 고른 것과 지난 기록에 고름으로 적힌 것(방법과 비추천은 빼고).

    지난번에 골랐어도 이번에 거절한 것(declined)은 뺀다. 깔렸는지는 컴퓨터마다 다르므로 적지 않는다.
    """
    known = _by_id(entries)
    dropped = set(declined)
    before = [i for i, d in (state.get("decisions") or {}).items() if d == "accepted" and i not in dropped]
    picked: dict[str, dict] = {}
    for i in list(accepted) + before:
        e = known.get(i)
        if e is None or is_method(e) or e.get("verdict") == "rejected":
            continue
        picked.setdefault(i, e)
    return [
        {
            "id": e["id"],
            "name": e.get("name"),
            "kind": e.get("kind"),
            "verdict": e.get("verdict"),
            "summary": e.get("summary"),
            "start": e.get("start"),
            "grants": e.get("grants"),
            "install": _install_line(e),
            "home": _home(e),
        }
        for e in sorted(picked.values(), key=_grade_then_name)
    ]


def _guide_method_lines(item: dict) -> list[str]:
    clues = item.get("clues")
    used = f" (쓰는 것: {', '.join(f'`{c}`' for c in clues)})" if clues else ""
    new = " (새로 들어옴)" if item.get("new") else ""
    lines = [f"- **{item['name']}** · {catalog.VERDICTS[item['verdict']]} — {item['summary']}{used}{new}"]
    if item.get("start"):
        lines.append(f"  - 시작: {item['start']}")
    if item.get("home"):
        lines.append(f"  - 본거지: {item['home']}")
    return lines


def guide(
    entries: list[dict],
    categories: list[dict],
    chosen: list[str],
    state: dict,
    accepted: list[str],
    matched: dict[str, list[str]] | None,
    today: str,
    declined: list[str] = (),
) -> dict:
    """안내 문서 글(마크다운)과 담은 수. {"text", "tools", "methods"}.

    state는 이번 기록 전의 것이다("새로 들어옴"을 가리려고). 그래서 이번 고름(accepted)과 거절(declined)을 따로 받는다.
    """
    order = _ordered_categories(categories, chosen)
    tools = guide_tools(entries, state, accepted, declined)
    methods = guide_methods(entries, categories, chosen, state, matched)
    picked = ", ".join(c["name"] for c in order if c["group"] == "project") or "없음"
    common = ", ".join(c["name"] for c in order if c["group"] == "common")
    lines = [
        "# 이 프로젝트의 클로드 코드 안내",
        "",
        f"`/toolkit:setup`이 {today}에 썼다. 세팅을 다시 실행하면 통째로 새로 쓰므로, 고쳐 쓴 내용은 사라진다.",
        "",
        f"고른 분야: {picked}. 늘 같이 보는 분야: {common}.",
        "",
        "항목마다 더 알고 싶으면 `/toolkit:ask 이름`으로 물어본다.",
        "",
        f"## 고른 도구 ({len(tools)}개)",
        "",
    ]
    if tools:
        lines += ["이미 깔았으면 까는 법은 건너뛴다.", ""]
    else:
        lines += ["고른 도구가 없다.", ""]
    for t in tools:
        lines += [f"### {t['name']} · {catalog.KINDS.get(t['kind'], t['kind'])} · {catalog.VERDICTS[t['verdict']]}", "",
                  str(t["summary"]), ""]
        if t["start"]:
            lines.append(f"- 시작: {t['start']}")
        if t["grants"]:
            lines.append(f"- 깔면 생기는 일: {t['grants']}")
        lines.append(f"- 까는 법: {t['install']}")
        if t["home"]:
            lines.append(f"- 본거지: {t['home']}")
        lines.append("")
    count = len(methods["matched"]) + sum(len(c["items"]) for c in methods["categories"])
    lines += [f"## 깔 것 없이 쓰는 법 ({count}개)", ""]
    if not count:
        lines += ["넣을 방법이 없다.", ""]
    sections = [("이 프로젝트에 맞는 것", methods["matched"])] if methods["matched"] else []
    sections += [(c["name"], c["items"]) for c in methods["categories"]]
    for title, items in sections:
        lines += [f"### {title}", ""]
        for item in items:
            lines += _guide_method_lines(item)
        lines.append("")
    if methods["watch"]:
        lines += [f"지켜보기인 방법 {len(methods['watch'])}개는 넣지 않았다: {', '.join(map(str, methods['watch']))}", ""]
    return {"text": "\n".join(lines).rstrip("\n") + "\n", "tools": len(tools), "methods": count}


def write_guide(project: Path, text: str) -> Path:
    path = Path(project) / GUIDE_FILE
    merge_settings.write_text(path, text)
    return path


def _presence(
    e: dict, installed: set[str] | None, off: set[str], templates: dict[str, str]
) -> tuple[str | None, str | None]:
    """(지금 상태, 실제로 깔린 플러그인 id). 상태는 on, off, partial, missing이고 모르면 None.

    까는 길을 여럿 적은 항목은 어느 것으로 깔았든 깔린 것이다. 계정에서 내려온 것(`<이름>@synced`)은 이름으로 맞춘다.
    켜진 것을 먼저 본다.
    """
    if e["id"] in templates:
        return templates[e["id"]], None
    pids = plugin_ids(e.get("install", ""))
    if not pids or installed is None:
        return None, None
    names = pids + [f"{pid.split('@', 1)[0]}@{SYNCED}" for pid in pids]
    for presence, ids in (("on", installed), ("off", off)):
        for name in names:
            if name in ids:
                return presence, name
    return "missing", None


def _status(e: dict, state: dict, presence: str | None, show_all: bool, matched: bool = False) -> tuple[str, bool]:
    """(상태, 물을지). presence는 _presence의 상태, matched는 "이 프로젝트가 쓰는 것" 칸의 항목이다.

    그 칸에서는 봤던 것도 묻고, 깔 것 칸에서 거절한 것도 그 칸에서 아직 보여 준 적 없으면 한 번 더 묻는다.
    """
    decision = state["decisions"].get(e["id"])
    before = state["seen"].get(e["id"])
    if presence == "on":
        return "installed", False
    if presence == "off":
        return "off", False
    if presence == "partial" and decision != "declined":
        return "partial", True
    if decision == "accepted" and presence is not None:
        return "pending", True
    if decision == "accepted":
        return "accepted", show_all
    rank = catalog.VERDICT_RANK
    if isinstance(before, str) and before in rank and rank[before] < rank.get(e.get("verdict"), -1):
        return "upgraded", True
    if decision == "declined":
        return "declined", show_all or (matched and e["id"] not in state.get("matched_shown", []))
    if before is None:
        return "new", True
    return "seen", show_all or matched


def _item(e: dict, state: dict, presence: tuple[str | None, str | None], show_all: bool, matched: bool = False) -> dict:
    status, ask = _status(e, state, presence[0], show_all, matched)
    return {
        "id": e["id"],
        "name": e.get("name"),
        "kind": e.get("kind"),
        "verdict": e.get("verdict"),
        "summary": e.get("summary"),
        "installed": None if presence[0] is None else presence[0] == "on",
        "plugin_id": presence[1],
        "status": status,
        "ask": ask,
    }


def build_recommendations(
    entries: list[dict],
    categories: list[dict],
    chosen: list[str],
    state: dict,
    installed: set[str] | None,
    show_all: bool,
    matched: dict[str, list[str]] | None = None,
    off: set[str] = frozenset(),
    templates: dict[str, str] | None = None,
) -> dict:
    """분야마다 깔 것의 추천, 써 볼 만함, 지켜보기. 사람에게 보일 글은 render가 만든다.

    installed와 off는 installed_plugins가 준 켜진 것과 꺼진 것, templates는 template_states가 준 것이다.
    matched(단서가 맞은 id → 근거)의 항목은 깔 것 칸에서 빼고 "matched"에 모은다. 고른 분야 밖의 것도 들어간다.
    방법은 넣지 않고, 안내 문서에 갈 방법의 수만 method_count로 센다.
    """
    def item(e: dict, matched: bool = False) -> dict:
        return _item(e, state, _presence(e, installed, off, templates or {}), show_all, matched)

    order = _ordered_categories(categories, chosen)
    methods = guide_methods(entries, categories, chosen, state, matched)
    entries = [e for e in entries if not is_method(e)]
    known = _by_id(entries)
    rank = catalog.VERDICT_RANK
    hit = [known[i] for i in (matched or {}) if i in known and known[i].get("verdict") != "rejected"]
    hit.sort(key=lambda e: (-rank.get(e.get("verdict"), -1), str(e.get("name", "")).lower()))
    hit_items = [{**item(e, matched=True), "clues": _clues(matched[e["id"]])} for e in hit]
    hit_ids = {e["id"] for e in hit}
    placed = _placed([e for e in entries if e["id"] not in hit_ids], order)
    shown = []
    for c in order:
        rows = sorted(placed[c["id"]], key=lambda e: str(e.get("name", "")).lower())
        grades = {
            grade: [item(e) for e in rows if e.get("verdict") == grade]
            for grade in GRADES
        }
        shown.append({"id": c["id"], "name": c["name"], "group": c["group"], **grades})
    return {
        "previous_categories": list(state.get("categories", [])),
        "chosen": [c["id"] for c in order if c["group"] == "project"],
        "warnings": [],
        "matched": hit_items,
        "categories": shown,
        "method_count": len(methods["matched"]) + sum(len(c["items"]) for c in methods["categories"]),
    }


def _line(n: int, item: dict, head: str, full: bool, clues: bool = True, notes: bool = True) -> str:
    """번호 한 줄. head는 맨 위 칸이면 "등급 · ", 깔 것 칸이면 "[분야] ".

    full이 아니면 한 줄 설명과 근거를 빼고, notes도 아니면 붙는 말까지 뺀다.
    """
    note = NOTES.get(item["status"], "")
    if not full:
        return f"- **{n}** {head}{item['name']}{note if notes else ''}"
    clues = item.get("clues") if clues else None
    used = f" (쓰는 것: {', '.join(f'`{c}`' for c in clues)})" if clues else ""
    return f"- **{n}** {head}{item['name']} — {item['summary']}{used}{note}"


def _draw(result: dict, level: int) -> dict:
    """level은 줄인 단계(0~SHRINK_STEPS). 번호는 글에 나오는 차례대로 붙는다.

    맨 위 "이 프로젝트가 쓰는 것"은 등급이 섞여 줄 앞에 등급을 적는다.
    깔 것은 추천, 써 볼 만함, 지켜보기 묶음으로 나누고 줄 앞에 [분야]를 붙인다. 한 묶음 안에서는 분야 차례다.
    이름만 보일 때도 한 줄에 하나씩 쓴다.
    """
    lines: list[str] = []
    numbers: list[str] = []
    declinable: list[str] = []
    installed: list[str] = []
    installed_ids: dict[str, str] = {}
    off_ids: dict[str, str] = {}

    def number(item: dict, matched: bool) -> int:
        numbers.append(item["id"])
        # "이 프로젝트가 쓰는 것"은 등급과 상관없이, 깔 것 칸은 추천·써 볼 만함과 안 깔린 것만 안 고르면 거절로 적는다
        wanted = matched or item["verdict"] in ("recommended", "try") or item["status"] == "pending"
        if wanted and item["status"] != "accepted":
            declinable.append(item["id"])
        return len(numbers)

    def present_lines(rows: list[dict]) -> list[str]:
        """"설치됨" 한 줄과 "깔려 있지만 꺼짐" 목록. 저마다 앞에 빈 줄이 온다. 번호는 없다."""
        done = [i for i in rows if i["status"] == "installed"]
        stopped = [i for i in rows if i["status"] == "off"]
        found = []
        if done:
            installed.extend(i["id"] for i in done)
            installed_ids.update((i["id"], i["plugin_id"]) for i in done if i["plugin_id"])
            found += ["", "설치됨: " + ", ".join(str(i["name"]) for i in done)]
        if stopped:
            off_ids.update((i["id"], i["plugin_id"]) for i in stopped)
            found += ["", OFF_TITLE, ""]
            found += [f"- {i['name']} — `claude plugin enable {i['plugin_id']}`" for i in stopped]
        return found

    hits = result.get("matched", [])
    names_only = {"watch"} if level >= 2 else set()
    if level >= 3:
        names_only.add("try")
    block = []
    for grade in GRADES:
        head = f"{catalog.VERDICTS[grade]} · "
        block += [
            _line(number(i, True), i, head, grade not in names_only, clues=level < 4, notes=level < 5)
            for i in hits if i["verdict"] == grade and i["ask"]
        ]
    block += present_lines(hits)
    if block:
        # 물을 것 없이 설치됨이나 꺼짐만 있으면 block이 빈 줄로 시작한다
        lines += [MATCHED_TITLE] + (block if block[0] == "" else [""] + block) + [""]

    names_only = {"watch", "try"} if level >= 1 else {"watch"}
    block = []
    for grade in GRADES:
        rows = [(c["name"], i) for c in result["categories"] for i in c[grade] if i["ask"]]
        if rows:
            block += ["", f"**{catalog.VERDICTS[grade]}**"]
            block += [
                _line(number(i, False), i, f"[{name}] ", grade not in names_only, notes=level < 5) for name, i in rows
            ]
    block += present_lines([i for c in result["categories"] for grade in GRADES for i in c[grade]])
    if block:
        lines += [TOOLS_TITLE] + block + [""]
    text = "\n".join(lines).strip() if numbers else ""
    return {
        "text": text,
        "numbers": numbers,
        "declinable": declinable,
        "installed": installed,
        "installed_ids": installed_ids,
        "off_ids": off_ids,
    }


def render(result: dict) -> dict:
    """build_recommendations의 결과로 사람에게 보일 목록 글(마크다운)과 번호표를 만든다.

    번호 n은 numbers[n-1]. declinable은 보여 줬는데 안 고르면 거절로 적을 것, installed는 "설치됨"에 쓴 것,
    installed_ids는 그 가운데 플러그인의 실제 id(계정에서 온 것은 `<이름>@synced`)고, off_ids는 꺼 둔 것의 실제 id다.
    "이 프로젝트가 쓰는 것"이 맨 위에 오고 번호도 먼저 받는다.
    글이 TEXT_LIMIT를 넘으면 SHRINK_STEPS의 차례로 줄인다(번호는 같다).
    물을 것이 있고 안내 문서에 갈 방법이 있으면 맨 끝에 GUIDE_LINE을 붙인다.
    """
    for level in range(SHRINK_STEPS + 1):
        view = _draw(result, level)
        if len(view["text"]) <= TEXT_LIMIT:
            break
    count = result.get("method_count", 0)
    if view["text"] and count:
        view["text"] += "\n\n" + GUIDE_LINE.format(n=count)
    return view


def next_state(
    project: Path,
    entries: list[dict],
    categories: list[dict],
    chosen: list[str],
    accepted: list[str],
    declined: list[str],
    today: str,
    matched: dict[str, list[str]] | None = None,
) -> tuple[Path, dict]:
    """이번 고름을 더한 새 기록과 그 파일 자리. 아무것도 쓰지 않는다.

    입력이 틀렸거나 지난 선택 파일이 깨졌으면 SetupError로 멈춘다(깨진 파일은 덮어쓰지 않는다).
    matched(단서가 맞은 항목)는 고른 분야 밖의 것이라도 "봤음"과 matched_shown에 적는다.
    """
    order = _ordered_categories(categories, chosen)
    known = _by_id(entries)
    unknown = [i for i in list(accepted) + list(declined) if i not in known]
    if unknown:
        raise SetupError(f"목록에 없는 id: {', '.join(unknown)}")
    both = sorted(set(accepted) & set(declined))
    if both:
        raise SetupError(f"고른 것과 고르지 않은 것에 둘 다 있다: {', '.join(both)}")

    path = Path(project) / STATE_FILE
    if path.exists():
        state, warning = load_state(project)
        if warning:
            raise SetupError(f"지난 선택 파일({path})이 깨져 있어 쓰지 않았다. 파일을 지우거나 옮긴 뒤 다시 실행한다")
    else:
        state = empty_state()

    state["categories"] = [c["id"] for c in order if c["group"] == "project"]
    # 방법은 고르거나 거절하는 대상이 아니므로 적지 않는다
    for i in accepted:
        if not is_method(known[i]):
            state["decisions"][i] = "accepted"
    for i in declined:
        if not is_method(known[i]):
            state["decisions"][i] = "declined"
    for rows in _placed(entries, order).values():
        for e in rows:
            state["seen"][e["id"]] = e.get("verdict")
    for i in matched or {}:
        if i in known and known[i].get("verdict") != "rejected":
            state["seen"][i] = known[i].get("verdict")
            if not is_method(known[i]) and i not in state["matched_shown"]:
                state["matched_shown"].append(i)
    state["updated"] = today
    return path, state


def write_state(path: Path, state: dict) -> None:
    merge_settings.write_text(path, json.dumps(state, indent=2, ensure_ascii=False) + "\n")


def record(
    project: Path,
    entries: list[dict],
    categories: list[dict],
    chosen: list[str],
    accepted: list[str],
    declined: list[str],
    today: str,
    matched: dict[str, list[str]] | None = None,
) -> Path:
    """고른 것과 고르지 않은 것을 지난 선택 파일에 더한다. 깨진 파일은 덮어쓰지 않는다."""
    path, state = next_state(project, entries, categories, chosen, accepted, declined, today, matched)
    write_state(path, state)
    return path


def _ids(text: str | None) -> list[str]:
    return [part.strip() for part in (text or "").split(",") if part.strip()]


def _print(data) -> None:
    print(json.dumps(data, ensure_ascii=False, separators=(",", ":")))


def main(argv: list[str] | None = None, runner=subprocess.run) -> int:
    parser = argparse.ArgumentParser(description="세팅 명령의 추천 목록, 까는 법, 지난 선택 기록")
    parser.add_argument("--catalog", type=Path, default=CATALOG_DIR, help="목록 폴더")
    commands = parser.add_subparsers(dest="command", required=True)

    look = commands.add_parser("scan", help="프로젝트 훑어보기 (읽기만 함)")
    look.add_argument("--project", type=Path, required=True)
    look.add_argument("--all", action="store_true", help="지난번에 거절했거나 본 것도 다시 묻는 것으로 센다")

    recommend = commands.add_parser("recommend", help="추천 목록 (읽기만 함)")
    recommend.add_argument("--project", type=Path, required=True)
    recommend.add_argument("--categories", help="고른 프로젝트 종류 (쉼표로). 안 주면 지난 선택, 빈 값이면 공통 분야만")
    recommend.add_argument("--all", action="store_true", help="지난번에 거절했거나 본 것도 다시 묻는다")
    recommend.add_argument("--no-installed-check", action="store_true", help="설치 여부를 확인하지 않는다")

    detail = commands.add_parser("details", help="고른 항목의 까는 법, 깔면 생기는 일, 겹치는 짝 (읽기만 함)")
    detail.add_argument("--ids", default="")
    detail.add_argument("--installed", default="", help="이미 깔린 id들 (recommend의 installed). 겹침을 볼 때만 쓴다")

    write = commands.add_parser("record", help="고른 것과 고르지 않은 것을 적는다")
    write.add_argument("--project", type=Path, required=True)
    write.add_argument("--categories", default="")
    write.add_argument("--accepted", default="")
    write.add_argument("--declined", default="")

    args = parser.parse_args(argv)

    categories, entries, errors = catalog._load(args.catalog)
    if errors:
        for line in errors:
            print(line)
        print(f"목록에 문제 {len(errors)}개. 세팅을 멈췄다")
        return 1

    try:
        if args.command == "details":
            ids = _ids(args.ids)
            _print({"items": details(entries, ids), "overlaps": overlaps(entries, ids, _ids(args.installed))})
            return 0

        found = scan.scan_project(args.project)
        matched = matched_entries(entries, found)

        if args.command == "record":
            today = datetime.date.today().isoformat()
            chosen, accepted, declined = _ids(args.categories), _ids(args.accepted), _ids(args.declined)
            # 입력이 틀렸거나 상태 파일이 깨졌으면 여기서 멈추고 아무것도 쓰지 않는다
            path, state = next_state(args.project, entries, categories, chosen, accepted, declined, today, matched)
            # 안내 문서는 이번 기록 전의 상태로 그린다("새로 들어옴")
            before, _ = load_state(args.project)
            made = guide(entries, categories, chosen, before, accepted, matched, today, declined)
            # 문서를 먼저 쓴다. 문서에서 실패하면 기록도 남지 않아 그대로 다시 실행하면 되고,
            # 기록에서 실패해도 다시 실행하면 같은 문서가 다시 써진다
            guide_path = Path(args.project) / GUIDE_FILE
            try:
                written = write_guide(args.project, made["text"])
            except OSError as error:
                raise SetupError(
                    f"안내 문서({guide_path})를 쓰지 못해 고른 것도 적지 않았다: {error}. "
                    "그 자리에 쓸 수 있게 고친 뒤 기록 단계를 다시 실행한다"
                )
            try:
                write_state(path, state)
            except OSError as error:
                raise SetupError(
                    f"안내 문서는 썼지만 고른 것을 {path}에 적지 못했다: {error}. "
                    "그 자리에 쓸 수 있게 고친 뒤 기록 단계를 다시 실행한다"
                )
            _print({"written": str(path), "guide": str(written), "tools": made["tools"], "methods": made["methods"]})
            return 0

        warnings: list[str] = []
        state, warning = load_state(args.project)
        if warning:
            warnings.append(warning)

        if args.command == "scan":
            # 설치 여부는 확인하지 않는다(recommend에서만). 그래서 깔린 것도 matches에 들 수 있다
            hits = build_recommendations(entries, categories, [], state, None, args.all, matched)["matched"]
            asked = [i for i in hits if i["ask"]]
            _print({
                "previous_categories": list(state.get("categories", [])),
                "warnings": warnings + found["warnings"],
                "existing": found["existing"],
                "truncated": found["truncated"],
                "categories": category_clues(categories, found),
                "matches": [{k: i[k] for k in ("id", "name", "verdict", "kind", "clues")} for i in asked[:MATCH_LIMIT]],
                "match_count": len(asked),
                "summary": found["summary"],
            })
            return 0
        if args.categories is None:
            project_ids = [c["id"] for c in categories if c["group"] == "project"]
            chosen = [c for c in state["categories"] if c in project_ids]
            gone = [c for c in state["categories"] if c not in project_ids]
            if gone:
                warnings.append(f"지난 선택의 분야 중 지금 없는 것은 뺐다: {', '.join(map(str, gone))}")
        else:
            chosen = _ids(args.categories)
        installed, off, templates = None, set(), {}
        if not args.no_installed_check:
            templates = template_states(args.project)
            plugins = installed_plugins(args.project, runner)
            if plugins is None:
                warnings.append(CHECK_FAILED)
            else:
                installed, off = plugins
        # 훑으면서 생긴 경고는 scan에서 이미 보였으므로 다시 내지 않는다
        result = build_recommendations(
            entries, categories, chosen, state, installed, args.all, matched, off=off, templates=templates
        )
        _print({
            "previous_categories": result["previous_categories"],
            "chosen": result["chosen"],
            "warnings": warnings,
            **render(result),
            "method_count": result["method_count"],
        })
        return 0
    except SetupError as error:
        print(error)
        return 1


if __name__ == "__main__":
    sys.exit(main())

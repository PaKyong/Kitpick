#!/usr/bin/env python3
"""세팅 명령이 프로젝트를 훑어볼 때 쓰는 것. 판단이 필요 없는 일만 한다.

- 단서(signals) 꼴 검사: 설명 파일과 categories.json의 `종류:패턴` 글
- 훑어보기: 파일·폴더 이름과 꾸러미 목록 파일만 읽어 단서를 모은다(코드나 글의 내용은 열지 않는다)
- 단서 맞추기: 모은 것에서 단서가 맞는지 보고 근거를 돌려준다

파이썬 기본 기능만 쓴다. catalog.py가 이 파일을 불러 쓰므로 여기서는 catalog를 부르지 않는다.
"""
from __future__ import annotations

import json
import os
import re
import unicodedata
from collections import Counter, deque
from fnmatch import fnmatchcase
from pathlib import Path

try:
    import tomllib
except ModuleNotFoundError:  # 파이썬 3.10 이하
    tomllib = None

SIGNAL_KINDS = ("file", "package")
# 걷지 않는 폴더. 내려받은 꾸러미, 만들어진 결과물, 도구가 쓰는 폴더라 프로젝트를 설명하지 않고 크기만 크다.
# 점으로 시작하는 폴더도 걷지 않는다(KEEP_DOT_DIRS만 본다).
SKIP_DIRS = frozenset({
    ".git", ".claude", "node_modules", ".venv", "venv", "env", "__pycache__", "site-packages",
    "dist", "build", "target", "out", ".next", ".nuxt", "Pods", ".gradle", "vendor", "obj",
    "Library", "Temp", "Logs", "DerivedData", ".terraform", ".dart_tool", ".tox",
    ".mypy_cache", ".pytest_cache", "coverage", ".idea", ".vscode",
})
KEEP_DOT_DIRS = frozenset({".github"})
# 이름만 보고 안으로 들어가지 않는 폴더. 시험·예제용 꾸러미 목록 파일과 엔진 파일이 프로젝트 것으로 잡히지 않게 한다.
SAMPLE_DIRS = frozenset({"test", "tests", "__tests__", "fixtures", "__fixtures__", "testdata", "examples", "example", "samples"})
# 꾸러미 단서의 *는 회사 범위가 확실한 `@범위/*` 꼴로만 받는다. 이름만 비슷한 남의 꾸러미가 걸리지 않게 하려는 것이다.
SCOPED_ANY = re.compile(r"@[A-Za-z0-9][A-Za-z0-9._-]*/\*")
# 꾸러미 이름의 꼴. 이 꼴이 아닌 것(빈칸 든 문장 등)은 버린다. npm 이름은 214자까지다.
PACKAGE_NAME = re.compile(r"(?:@[A-Za-z0-9][A-Za-z0-9._-]*/)?[A-Za-z0-9][A-Za-z0-9._-]*")
MAX_PACKAGE_NAME = 214

# 상한. 홈 폴더처럼 큰 곳에서 돌려도 금방 끝나고, 클로드가 받는 요약이 길어지지 않게 한다.
MAX_PATHS = 20000
MAX_MANIFEST_BYTES = 1_000_000
MAX_WARNINGS = 10
NAME_LIMIT = 80
SUMMARY_EXTENSIONS = 12
SUMMARY_TOP_LEVEL = 30
SUMMARY_MANIFESTS = 20
SUMMARY_PACKAGES = 80

PACKAGE_JSON_KEYS = ("dependencies", "devDependencies", "peerDependencies", "optionalDependencies")
PUBSPEC_SECTIONS = ("dependencies", "dev_dependencies")
# 꾸러미 요구 글(`foo[bar]>=1; 조건`, `baz @ https://…`) 맨 앞의 이름. 이름 뒤에 `:`가 오면(`https://…`) 이름이 아니다.
REQUIREMENT_NAME = re.compile(r"([A-Za-z0-9][A-Za-z0-9._-]*)\s*(?:\[[^\]]*\])?\s*(?=[<>=!~;@,#\\(]|$)")
YAML_KEY = re.compile(r"([A-Za-z_][A-Za-z0-9_-]*)\s*:")


def _skipped_dir(name: str) -> bool:
    return name in SKIP_DIRS or (name.startswith(".") and name not in KEEP_DOT_DIRS)


def _signal_problem(value) -> str | None:
    if not isinstance(value, str):
        return "글이 아니다"
    kind, sep, pattern = value.partition(":")
    if not sep:
        return "`종류:패턴` 꼴이 아니다"
    if kind not in SIGNAL_KINDS:
        return f"종류는 {', '.join(SIGNAL_KINDS)} 중 하나다"
    if not pattern:
        return "패턴이 비었다"
    if any(ch.isspace() for ch in pattern):
        return "패턴에 빈칸을 쓰지 않는다"
    if kind == "package":
        if "*" in pattern and not SCOPED_ANY.fullmatch(pattern):
            return "꾸러미의 *는 `@범위/*` 꼴로 끝에만 쓴다"
        return None
    parts = pattern.split("/")
    if any(part in ("", ".", "..") for part in parts):
        return "경로 칸이 비었거나 . 또는 ..이다"
    if any(_skipped_dir(part) or part in SAMPLE_DIRS for part in parts[:-1]):
        return "훑어보기가 걷지 않는 폴더(점 폴더, node_modules, tests·examples 등) 안을 가리킨다"
    return None


def signal_problems(values) -> list[str]:
    """단서 글들의 문제를 한국어 문구로 돌려준다. 문제가 없으면 빈 목록."""
    problems = []
    for value in values:
        problem = _signal_problem(value)
        if problem:
            problems.append(f"단서 꼴이 틀렸다: {value} ({problem})")
    return problems


class _Skip(Exception):
    """꾸러미 목록 파일 하나를 건너뛰는 까닭."""


def normalize(name: str) -> str:
    """꾸러미 이름을 맞춰 보기 좋게 바꾼다: 소문자로, 이어진 `-`, `_`, `.`은 `-` 하나로."""
    return re.sub(r"[-_.]+", "-", name.lower())


def clean(text: str, limit: int = NAME_LIMIT, tail: bool = False) -> str:
    """남이 지은 이름을 화면이나 요약에 옮길 때 쓴다. 줄바꿈과 보이지 않는 제어 글자를 지우고 자른다.

    UTF-8이 아닌 파일 이름에서 온 깨진 글자(Cs)는 찍거나 파일에 쓸 수 없어 ?로 바꾼다.
    tail이면 뒤쪽을 남긴다(긴 경로에서 파일 이름이 보이게).
    """
    kept = "".join(
        "?" if unicodedata.category(ch) == "Cs" else ch
        for ch in str(text) if unicodedata.category(ch) not in ("Cc", "Cf", "Zl", "Zp")
    )
    if len(kept) > limit:
        kept = "…" + kept[len(kept) - limit + 1:] if tail else kept[: limit - 1] + "…"
    return kept


def _package_name(value) -> bool:
    return isinstance(value, str) and len(value) <= MAX_PACKAGE_NAME and bool(PACKAGE_NAME.fullmatch(value))


def _requirement_name(text: str) -> str | None:
    found = REQUIREMENT_NAME.match(text.strip())
    return found.group(1) if found else None


def _requirements_names(text: str) -> list[str]:
    names = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith(("#", "-")):
            continue
        name = _requirement_name(line)
        if name:
            names.append(name)
    return names


def _table(value) -> dict:
    return value if isinstance(value, dict) else {}


def _strings(value) -> list[str]:
    return [item for item in value if isinstance(item, str)] if isinstance(value, list) else []


def _pyproject_names(text: str) -> list[str]:
    if tomllib is None:
        raise _Skip("이 파이썬에는 tomllib이 없어 읽지 못함(3.11부터 있음)")
    data = tomllib.loads(text)
    project = _table(data.get("project"))
    groups = [project.get("dependencies")]
    groups += list(_table(project.get("optional-dependencies")).values())
    groups += list(_table(data.get("dependency-groups")).values())  # {include-group = …}은 글이 아니라 빠진다
    names = [name for group in groups for name in map(_requirement_name, _strings(group)) if name]
    poetry = _table(_table(data.get("tool")).get("poetry"))
    tables = [poetry.get("dependencies"), poetry.get("dev-dependencies")]
    tables += [_table(group).get("dependencies") for group in _table(poetry.get("group")).values()]
    for table in tables:
        names += [key for key in _table(table) if key.lower() != "python"]
    return names


def _package_json_names(text: str) -> list[str]:
    data = json.loads(text)
    if not isinstance(data, dict):
        raise _Skip("맨 바깥이 객체가 아님")
    return [name for key in PACKAGE_JSON_KEYS for name in _table(data.get(key))]


def _pubspec_names(text: str) -> list[str]:
    """맨 위 dependencies, dev_dependencies 아래 첫 들여쓰기의 키만 이름으로 읽는다."""
    names, section, indent = [], None, None
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        width = len(line) - len(line.lstrip(" "))
        if width == 0:
            found = YAML_KEY.match(line)
            section, indent = (found.group(1) if found else None), None
            continue
        if section not in PUBSPEC_SECTIONS:
            continue
        if indent is None:
            indent = width
        found = YAML_KEY.match(stripped)
        if width == indent and found:
            names.append(found.group(1))
    return names


def _manifest_reader(name: str):
    if name == "package.json":
        return _package_json_names
    if name == "pyproject.toml":
        return _pyproject_names
    if name == "pubspec.yaml":
        return _pubspec_names
    if fnmatchcase(name, "requirements*.txt"):
        return _requirements_names
    return None


def _read_manifest(path: str, reader) -> list[str]:
    try:
        with open(path, "rb") as handle:
            data = handle.read(MAX_MANIFEST_BYTES + 1)
    except OSError as err:
        raise _Skip(f"열지 못함: {err.strerror or err}") from err
    if len(data) > MAX_MANIFEST_BYTES:
        raise _Skip("1MB가 넘음")
    try:
        text = data.decode("utf-8-sig")
    except UnicodeDecodeError as err:
        raise _Skip("UTF-8 글이 아님") from err
    try:
        return reader(text)
    except _Skip:
        raise
    except (ValueError, RecursionError) as err:  # JSON·TOML이 깨졌거나 괄호가 너무 깊게 겹쳤을 때
        raise _Skip("꼴이 깨짐") from err


def _plain_extra(rel_dir: str, name: str) -> bool:
    """맨 위의 설명·허가 파일과 점 파일. 이것만 있으면 아직 빈 프로젝트로 본다."""
    if rel_dir:
        return False
    return name == "CLAUDE.md" or name.startswith(".") or name.upper().startswith(("README", "LICENSE", "LICENCE"))


def _cap_warnings(warnings: list[str]) -> list[str]:
    if len(warnings) <= MAX_WARNINGS:
        return warnings
    return warnings[:MAX_WARNINGS] + [f"외 {len(warnings) - MAX_WARNINGS}개 더"]


def scan_project(root, limit: int = MAX_PATHS) -> dict:
    """프로젝트 폴더를 맨 위부터 한 층씩 걷는다. 이름만 보고, 꾸러미 목록 파일만 연다.

    paths는 프로젝트 안 상대 경로(파일과 폴더, `/`로 이음), packages는 정리한 이름 → 처음 본 원래 이름이다.
    """
    root = Path(root)
    paths: list[str] = []
    packages: dict[str, str] = {}
    manifests: list[str] = []
    warnings: list[str] = []
    top_level: list[str] = []
    extensions: Counter = Counter()
    files = 0
    existing = False
    truncated = False
    queue = deque([""])
    while queue and not truncated:
        rel_dir = queue.popleft()
        try:
            with os.scandir(root / rel_dir) as listing:
                entries = sorted(listing, key=lambda entry: entry.name)
        except OSError as err:
            warnings.append(f"폴더를 열지 못해 건너뜀: {clean(rel_dir or '.')} ({err.strerror or err})")
            continue
        for entry in entries:
            name = entry.name
            try:
                is_link = entry.is_symlink()
                is_dir = not is_link and entry.is_dir(follow_symlinks=False)
                is_file = not is_link and not is_dir and entry.is_file(follow_symlinks=False)
            except OSError:
                continue
            if (is_dir and _skipped_dir(name)) or (is_link and name in SKIP_DIRS):
                continue
            if len(paths) >= limit:
                truncated = True
                break
            rel = f"{rel_dir}/{name}" if rel_dir else name
            paths.append(rel)
            if not rel_dir:
                top_level.append(name + "/" if is_dir else name)
            if is_dir:
                if name not in SAMPLE_DIRS:
                    queue.append(rel)
                continue
            if not is_file:  # 바로가기 링크와 특수 파일(파이프 등)은 이름만 본다. 따라가지도, 열지도 않는다.
                continue
            files += 1
            suffix = os.path.splitext(name)[1].lower()
            if suffix:
                extensions[suffix] += 1
            existing = existing or not _plain_extra(rel_dir, name)
            reader = _manifest_reader(name)
            if reader is None:
                continue
            manifests.append(rel)
            try:
                for found in _read_manifest(entry.path, reader):
                    if _package_name(found):
                        packages.setdefault(normalize(found), found)
            except _Skip as why:
                warnings.append(f"꾸러미 목록 파일을 건너뜀: {clean(rel)} ({why})")
    ranked = sorted(extensions.items(), key=lambda item: (-item[1], item[0]))[:SUMMARY_EXTENSIONS]
    summary = {
        "files": files,
        "truncated": truncated,
        "extensions": [[clean(suffix, 20), count] for suffix, count in ranked],
        "top_level": [clean(name) for name in sorted(top_level)[:SUMMARY_TOP_LEVEL]],
        "manifests": [clean(rel) for rel in manifests[:SUMMARY_MANIFESTS]],
        "manifest_count": len(manifests),
        "packages": [clean(packages[key]) for key in sorted(packages)[:SUMMARY_PACKAGES]],
        "package_count": len(packages),
    }
    return {
        "existing": existing,
        "truncated": truncated,
        "paths": paths,
        "packages": packages,
        "manifests": manifests,
        "warnings": _cap_warnings(warnings),
        "summary": summary,
    }


def _file_match(pattern: str, paths: list[str]) -> list[str]:
    """폴더 한 칸씩 맞춘다. `/`가 있으면 폴더 경계에서 시작하는 끝부분과 맞춘다. 대소문자를 가린다."""
    wanted = pattern.split("/")
    hits = []
    for path in paths:
        parts = path.split("/")
        if len(parts) >= len(wanted) and all(map(fnmatchcase, parts[-len(wanted):], wanted)):
            hits.append(path)
    return hits


def _package_match(pattern: str, packages: dict[str, str]) -> list[str]:
    if pattern.endswith("/*"):
        prefix = normalize(pattern[:-1])
        return [packages[key] for key in sorted(packages) if key.startswith(prefix)]
    key = normalize(pattern)
    return [packages[key]] if key in packages else []


def match(signals: list[str], found: dict) -> list[str]:
    """맞은 근거를 단서 차례대로, 겹치지 않게 돌려준다. 꾸러미는 원래 이름, 파일은 프로젝트 안 경로."""
    hits: list[str] = []
    seen: set[str] = set()
    for signal in signals:
        kind, _, pattern = signal.partition(":")
        if kind == "file":
            new = _file_match(pattern, found.get("paths", []))
        elif kind == "package":
            new = _package_match(pattern, found.get("packages", {}))
        else:
            new = []
        for hit in new:
            if hit not in seen:
                seen.add(hit)
                hits.append(hit)
    return hits

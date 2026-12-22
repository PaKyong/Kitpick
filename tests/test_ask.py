import contextlib
import io
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "plugins" / "toolkit" / "catalog"
sys.path.insert(0, str(ROOT / "plugins" / "toolkit" / "scripts"))

import ask  # noqa: E402
import catalog  # noqa: E402
from ask import (  # noqa: E402
    AskError,
    find,
    github_repo,
    is_home_repo,
    link_query,
    list_entries,
    normalize_link,
)

CATEGORIES = catalog.load_categories(CATALOG / "categories.json")
BODY = "## 무엇인가\n\n설명.\n\n## 왜 이렇게 판단했나\n\n이유.\n"


def entry(id, **changes):
    """문제 없는 설명 파일 dict. 바꿀 항목만 넘긴다."""
    e = {
        "id": id,
        "name": id,
        "kind": "plugin",
        "categories": ["planning"],
        "verdict": "watch",
        "evidence": "multiple",
        "summary": "요약",
        "start": "시작하는 법",
        "install": f"claude plugin install {id}@claude-plugins-official",
        "grants": "없음",
        "scope": "user",
        "sources": [f"https://example.com/{id}"],
        "checked": "2026-12-07",
        "_body": BODY,
        "_path": Path(f"{id}.md"),
    }
    e.update(changes)
    return e


def entry_text(e):
    """설명 파일 dict를 파일 내용으로 바꾼다."""
    lines = ["---"]
    for key, value in e.items():
        if key.startswith("_"):
            continue
        if key == "sources" and isinstance(value, list):
            lines.append("sources:")
            lines.extend(f"  - {v}" for v in value)
        elif isinstance(value, list):
            lines.append(f"{key}: [{', '.join(value)}]")
        else:
            lines.append(f"{key}: {value}")
    lines.append("---")
    return "\n".join(lines) + "\n\n" + e.get("_body", BODY)


def matches(result, part="entries"):
    return [(item["id"], item["match"]) for item in result[part]]


def run_main(argv):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = ask.main(argv)
    return code, out.getvalue()


class TempDirTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.dir = Path(self._tmp.name)

    def make_home_repo(self, folder=None, name="usefulclaude"):
        """이 저장소 꼴을 흉내 낸 폴더. 설명 파일은 비어 있다."""
        folder = folder or self.dir / "home"
        (folder / ".claude-plugin").mkdir(parents=True)
        (folder / ".claude-plugin" / "marketplace.json").write_text(json.dumps({"name": name}), encoding="utf-8")
        catalog_dir = folder / "plugins" / "toolkit" / "catalog"
        (catalog_dir / "entries").mkdir(parents=True)
        shutil.copy(CATALOG / "categories.json", catalog_dir / "categories.json")
        return folder

    def add_entry(self, folder, e):
        path = folder / "plugins" / "toolkit" / "catalog" / "entries" / f"{e['id']}.md"
        path.write_text(entry_text(e), encoding="utf-8")
        return path


class NormalizeLinkTest(unittest.TestCase):
    def test_normalize_link(self):
        self.assertEqual(normalize_link("https://GitHub.com/Owner/Repo.git"), "github.com/owner/repo")
        self.assertEqual(normalize_link("http://www.github.com/owner/repo/"), "github.com/owner/repo")
        self.assertEqual(
            normalize_link("https://github.com/Owner/Repo/tree/main/X"), "github.com/owner/repo/tree/main/x"
        )
        self.assertEqual(
            normalize_link("https://news.ycombinator.com/item?id=123#c4"), "news.ycombinator.com/item?id=123"
        )
        self.assertEqual(normalize_link("https://www.youtube.com/watch?v=AbC&utm_source=x"), "youtube.com/watch?v=AbC")

    def test_official_docs_page_is_one_link_in_any_form(self):
        """설명 파일의 출처는 `.md`가 붙은 영어 주소다. 브라우저에는 `.md`가 없고, 언어에 따라 `ko` 등이 들어간다."""
        page = normalize_link("https://code.claude.com/docs/en/sandboxing.md")
        for link in (
            "https://code.claude.com/docs/en/sandboxing",
            "https://code.claude.com/docs/ko/sandboxing",
            "https://code.claude.com/docs/zh-CN/sandboxing#configure",
            "code.claude.com/docs/en/sandboxing/",
            "https://code.claude.com/docs/en/sandboxing?ref=x",
            "https://code.claude.com/docs/ko/sandboxing?gclid=1#top",
        ):
            self.assertEqual(normalize_link(link), page, link)
        self.assertEqual(
            normalize_link("https://code.claude.com/docs/ko/plugins/install"),
            normalize_link("https://code.claude.com/docs/en/plugins/install.md"),
        )
        # 다른 곳의 .md는 파일 이름이라 떼지 않는다
        self.assertEqual(normalize_link("https://github.com/a/b/blob/main/x.md"), "github.com/a/b/blob/main/x.md")
        self.assertEqual(normalize_link("https://example.com/docs/ko/x.md"), "example.com/docs/ko/x.md")

    def test_link_query(self):
        self.assertEqual(link_query("https://x.com/a"), "x.com/a")
        self.assertEqual(link_query("docs.anthropic.com/en/x"), "docs.anthropic.com/en/x")
        self.assertEqual(link_query("blader/humanizer"), "github.com/blader/humanizer")
        self.assertIsNone(link_query("superpowers"))
        self.assertIsNone(link_query("humanizer 쓸 만해?"))
        self.assertEqual(github_repo("github.com/a/b/tree/main/c"), "github.com/a/b")
        self.assertIsNone(github_repo("docs.example.com/a/b"))


class FindTest(unittest.TestCase):
    def test_find_link_exact_and_inside(self):
        sp = entry("superpowers", sources=["https://github.com/obra/superpowers"])
        tool = entry("tool", sources=["https://docs.example.com/tool"])
        entries = [sp, tool]
        self.assertEqual(matches(find(entries, [], "https://github.com/obra/superpowers")), [("superpowers", "link")])
        self.assertEqual(
            matches(find(entries, [], "github.com/obra/superpowers/blob/main/README.md")), [("superpowers", "repo")]
        )
        self.assertEqual(matches(find(entries, [], "https://docs.example.com/tool/setup")), [("tool", "link")])

    def test_every_official_docs_source_is_found_by_browser_address(self):
        """진짜 목록에서 첫째 출처가 공식 문서인 것은 브라우저 주소로 물어도 본거지(link)로 나와야 한다."""
        _, entries, _ = catalog._load(CATALOG)
        homes = [(e, e["sources"][0]) for e in entries if e["sources"][0].startswith("https://code.claude.com/docs/en/")]
        self.assertTrue(homes)
        for e, source in homes:
            page = source.split("#")[0].removesuffix(".md")
            for link in (page, page.replace("/docs/en/", "/docs/ko/")):
                self.assertEqual(ask._link_match(e, ask.link_query(link)), "link", (e["id"], link))

    def test_find_cited_source_is_weaker_than_link(self):
        guard = entry("guard", sources=[
            "https://github.com/kenryu42/guard", "https://github.com/other/thing", "https://docs.example.com/guide",
        ])
        thing = entry("thing-entry", sources=["https://github.com/other/thing"])
        self.assertEqual(
            matches(find([guard, thing], [], "https://github.com/other/thing")),
            [("thing-entry", "link"), ("guard", "cited")],
        )
        self.assertEqual(matches(find([guard], [], "https://docs.example.com/guide/part")), [("guard", "cited")])
        self.assertEqual(matches(find([guard], [], "https://github.com/kenryu42/guard")), [("guard", "link")])

    def test_find_site_address_matches_only_from_source_side(self):
        site = entry("sentry", sources=["https://mcp.example.dev/"])
        docs = entry("docs-tool", sources=["https://code.example.com/docs/en/tool"])
        self.assertEqual(matches(find([site, docs], [], "https://mcp.example.dev/sse")), [("sentry", "link")])
        self.assertEqual(matches(find([site, docs], [], "https://code.example.com")), [])

    def test_find_monorepo_folder_is_only_repo_match(self):
        base = "https://github.com/anthropics/claude-plugins-official/tree/main/plugins/"
        entries = [entry("a", sources=[base + "a"]), entry("b", sources=[base + "b"])]
        self.assertEqual(matches(find(entries, [], base + "c")), [("a", "repo"), ("b", "repo")])
        self.assertEqual(matches(find(entries, [], base + "a")), [("a", "link"), ("b", "repo")])

    def test_find_query_string_links_do_not_collide(self):
        entries = [
            entry("first", sources=["https://news.ycombinator.com/item?id=1"]),
            entry("second", sources=["https://news.ycombinator.com/item?id=2"]),
        ]
        self.assertEqual(matches(find(entries, [], "https://news.ycombinator.com/item?id=2")), [("second", "link")])

    def test_find_install_mentions_repo(self):
        e = entry(
            "humanizer",
            sources=["https://example.com/humanizer-review"],
            install="claude plugin marketplace add blader/humanizer 후 claude plugin install humanizer@humanizer",
        )
        self.assertEqual(matches(find([e], [], "https://github.com/blader/humanizer")), [("humanizer", "link")])
        self.assertEqual(matches(find([e], [], "blader/humanizer")), [("humanizer", "link")])
        self.assertEqual(
            matches(find([e], [], "https://github.com/blader/humanizer/blob/main/SKILL.md")), [("humanizer", "repo")]
        )
        self.assertEqual(matches(find([e], [], "https://github.com/blader/humanize")), [])

    def test_find_by_name_orders_exact_first(self):
        entries = [entry("superpowers-lab"), entry("superpowers", name="superpowers (계획부터 세우기)")]
        self.assertEqual(
            matches(find(entries, [], "Superpowers")), [("superpowers", "exact"), ("superpowers-lab", "partial")]
        )

    def test_find_name_inside_question(self):
        entries = [entry("humanizer"), entry("data-tool", name="data (자료 정리)"), entry("ab")]
        self.assertEqual(matches(find(entries, [], "humanizer 플러그인 쓸 만해?")), [("humanizer", "partial")])
        self.assertEqual(matches(find(entries, [], "data 써 봤어?")), [("data-tool", "partial")])
        self.assertEqual(matches(find(entries, [], "metadata 정리 도구")), [])
        self.assertEqual(matches(find(entries, [], "ab 써 봤어?")), [])

    def test_find_treats_query_as_plain_text(self):
        entries = [entry("superpowers"), entry("humanizer")]
        for query in (".*", "$(rm -rf ~)", "[x"):
            self.assertEqual(matches(find(entries, [], query)), [], query)

    def test_find_includes_rejected_and_drafts(self):
        result = find([entry("old-tool", verdict="rejected")], [entry("old-tool")], "old-tool")
        self.assertEqual(matches(result), [("old-tool", "exact")])
        self.assertEqual(result["entries"][0]["verdict"], "rejected")
        self.assertEqual(matches(result, "drafts"), [("old-tool", "exact")])

    def test_find_survives_invalid_drafts(self):
        drafts = [
            entry("x-tool", name=["a", "b"]),
            entry("y-tool", sources="https://y.example.com"),
            {"id": "z-tool", "_path": Path("z-tool.md")},
        ]
        self.assertEqual(matches(find([], drafts, "z-tool"), "drafts"), [("z-tool", "exact")])
        self.assertEqual(matches(find([], drafts, "x-tool"), "drafts"), [("x-tool", "exact")])
        self.assertEqual(matches(find([], drafts, "https://y.example.com/a"), "drafts"), [])
        json.dumps(find([], drafts, "tool"), ensure_ascii=False)


class ListTest(unittest.TestCase):
    def test_list_filters_and_excludes_rejected(self):
        entries = [
            entry("a", categories=["docs"], verdict="recommended"),
            entry("b", categories=["planning"]),
            entry("c", categories=["docs"], verdict="rejected"),
        ]
        self.assertEqual({e["id"] for e in list_entries(entries, CATEGORIES, ["docs", "planning"])}, {"a", "b"})
        self.assertEqual([e["id"] for e in list_entries(entries, CATEGORIES, ["docs"])], ["a"])
        with self.assertRaises(AskError):
            list_entries(entries, CATEGORIES, ["nope"])
        item = list_entries(entries, CATEGORIES, ["docs"])[0]
        self.assertNotIn("install", item)
        self.assertNotIn("path", item)

    def test_list_puts_try_between_recommended_and_watch(self):
        entries = [
            entry("w", categories=["docs"]),
            entry("t", categories=["docs"], verdict="try"),
            entry("r", categories=["docs"], verdict="recommended"),
        ]
        self.assertEqual([e["id"] for e in list_entries(entries, CATEGORIES, ["docs"])], ["r", "t", "w"])

    def test_list_needs_one_to_three_categories(self):
        for wanted in ("", "docs,planning,web,git"):
            with self.subTest(wanted=wanted):
                code, out = run_main(["list", "--categories", wanted])
                self.assertEqual(code, 1)
                self.assertIn("1~3개", out)
        code, out = run_main(["list"])
        self.assertEqual(code, 1)


class ListFullCatalogTest(TempDirTest):
    def test_list_three_categories_fit_at_full_caps(self):
        home = self.make_home_repo()
        for c in CATEGORIES:
            for i in range(12):
                self.add_entry(home, entry(
                    f"{c['id']}-entry-{i:02d}", categories=[c["id"]], name="가" * 60, summary="나" * 160,
                    verdict="recommended" if i < 3 else "watch",
                ))
        code, out = run_main(["list", "--project", str(home), "--categories", "web,docs,planning"])
        self.assertEqual(code, 0, out)
        self.assertLess(len(out), 30000)
        self.assertEqual(len(json.loads(out)["entries"]), 36)


class HomeRepoTest(TempDirTest):
    def test_is_home_repo(self):
        self.assertTrue(is_home_repo(ROOT))
        self.assertFalse(is_home_repo(self.dir))
        other = self.make_home_repo(self.dir / "other", name="other")
        self.assertFalse(is_home_repo(other))
        broken = self.make_home_repo(self.dir / "broken")
        (broken / ".claude-plugin" / "marketplace.json").write_text("{", encoding="utf-8")
        self.assertFalse(is_home_repo(broken))

    def test_home_repo_copy_reads_its_own_catalog(self):
        home = self.make_home_repo()
        self.add_entry(home, entry("only-here"))
        code, out = run_main(["find", "--query", "only-here", "--project", str(home)])
        self.assertEqual(code, 0)
        result = json.loads(out)
        self.assertTrue(result["home_repo"])
        self.assertEqual(matches(result), [("only-here", "exact")])

    def test_other_project_reads_plugin_catalog(self):
        code, out = run_main(["find", "--query", "superpowers", "--project", str(self.dir)])
        self.assertEqual(code, 0)
        result = json.loads(out)
        self.assertFalse(result["home_repo"])
        self.assertEqual(result["entries"][0]["id"], "superpowers")

    def test_cli_query_starting_with_dash(self):
        code, out = run_main(["find", "--query=-x"])
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out)["query"], "-x")



IDS = {c["id"] for c in CATEGORIES}


def many(prefix, count, categories, verdict="watch"):
    return [entry(f"{prefix}{i}", categories=categories, verdict=verdict) for i in range(count)]


class DraftTest(TempDirTest):
    def draft(self, e, folder=None, text=None):
        folder = folder or self.dir / "drafts"
        folder.mkdir(exist_ok=True)
        path = folder / f"{e['id']}.md"
        path.write_text(text if text is not None else entry_text(e), encoding="utf-8")
        return path

    def test_load_drafts_missing_dir_and_broken_file(self):
        self.assertEqual(ask.load_drafts(self.dir / "none", IDS), [])
        self.draft({"id": "no-front"}, text="## 무엇인가\n")
        self.draft({"id": "wrong-id"}, text=entry_text(entry("other-id")))
        drafts = {d["id"]: d for d in ask.load_drafts(self.dir / "drafts", IDS)}
        self.assertEqual(set(drafts), {"no-front", "other-id"})
        self.assertIsNone(drafts["no-front"]["entry"])
        self.assertTrue(drafts["no-front"]["errors"])
        self.assertTrue(drafts["other-id"]["errors"])

    def test_check_draft_reports_problems(self):
        dup = self.draft(entry("dup"))
        report = ask.check_draft([entry("dup")], CATEGORIES, dup)
        self.assertTrue(any("이미 목록에 있다" in e for e in report["errors"]), report)

        rec = self.draft(entry("new-rec", categories=["docs"], verdict="recommended"))
        report = ask.check_draft(many("r", 3, ["docs"], "recommended"), CATEGORIES, rec)
        self.assertEqual(report["errors"], [])
        self.assertEqual(len(report["cap_problems"]), 1)

        broken = self.draft({"id": "broken"}, text="앞 구역 없음\n")
        report = ask.check_draft([], CATEGORIES, broken)
        self.assertEqual(report["id"], "broken")
        self.assertEqual(len(report["errors"]), 1)
        self.assertEqual(report["cap_problems"], [])

    def test_adopt_moves_draft_into_entries(self):
        home = self.make_home_repo()
        draft = self.draft(entry("fresh", categories=["data-ml"], kind="method"))
        text = draft.read_text(encoding="utf-8")
        target = ask.adopt(home, [], CATEGORIES, draft)
        self.assertEqual(target, home / "plugins" / "toolkit" / "catalog" / "entries" / "fresh.md")
        self.assertEqual(target.read_text(encoding="utf-8"), text)
        self.assertFalse(draft.exists())

    def test_adopt_refuses_and_keeps_draft(self):
        home = self.make_home_repo()
        plain = self.dir / "plain"
        plain.mkdir()
        self.add_entry(home, entry("exists"))
        cases = [
            ("다른 곳", plain, [], entry("fine"), None),
            ("검사 오류", home, [], entry("bad", kind="nope"), None),
            ("추천 한도", home, many("r", 3, ["docs"], "recommended"),
             entry("rec", categories=["docs"], verdict="recommended"), "써 볼 만함(try)"),
            ("설명 파일 한도", home, many("w", 12, ["docs"]), entry("more", categories=["docs"]), "분야를 바꾸거나"),
            ("이미 있는 파일", home, [], entry("exists"), None),
        ]
        for label, project, entries, e, words in cases:
            with self.subTest(label):
                draft = self.draft(e)
                with self.assertRaises(AskError) as caught:
                    ask.adopt(project, entries, CATEGORIES, draft)
                self.assertTrue(draft.exists())
                if words:
                    self.assertIn(words, str(caught.exception))

    def test_cli_adopt_returns_1_outside_home_repo(self):
        draft = self.draft(entry("fine"))
        code, out = run_main(["adopt", "--draft", str(draft), "--project", str(self.dir)])
        self.assertEqual(code, 1)
        self.assertTrue(out.strip())
        self.assertTrue(draft.exists())

    def test_cli_find_reads_drafts_folder(self):
        self.draft({"id": "broken-draft"}, text="앞 구역 없음\n")
        self.draft(entry("draft-one"))
        folder = str(self.dir / "drafts")
        code, out = run_main(["find", "--query", "draft", "--drafts", folder])
        self.assertEqual(code, 0)
        self.assertEqual(matches(json.loads(out), "drafts"), [("draft-one", "partial")])

    def test_cli_drafts_lists_each_draft_with_problems(self):
        self.draft({"id": "broken-draft"}, text="앞 구역 없음\n")
        self.draft(entry("draft-one"))
        code, out = run_main(["drafts", "--dir", str(self.dir / "drafts")])
        self.assertEqual(code, 0)
        drafts = {d["id"]: d for d in json.loads(out)["drafts"]}
        self.assertEqual(set(drafts), {"broken-draft", "draft-one"})
        self.assertTrue(drafts["broken-draft"]["errors"])
        self.assertEqual(drafts["draft-one"]["errors"], [])
        self.assertIn("cap_problems", drafts["draft-one"])
        self.assertNotIn("entry", drafts["draft-one"])

if __name__ == "__main__":
    unittest.main()

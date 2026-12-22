import contextlib
import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = ROOT / "plugins" / "toolkit" / "templates" / "project"
sys.path.insert(0, str(ROOT / "plugins" / "toolkit" / "scripts"))

import merge_settings  # noqa: E402
from merge_settings import merge_permissions  # noqa: E402

GUARD = TEMPLATES / "permissions-guard.json"
ALLOW = TEMPLATES / "permissions-allow.json"
GUARD_RULES = {
    "ask": ["Bash(git push *)"],
    "deny": ["Read(**/.env)", "Read(**/.env.*)", "Read(!**/.env.example)", "Read(**/secrets/**)"],
}
ALLOW_RULES = {
    "allow": ["Bash(git add *)", "Bash(git commit *)", "Bash(git switch -c *)", "Bash(git checkout -b *)"],
}


def no_ask(_prompt):
    raise AssertionError("묻지 않아야 한다")


class MergeTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.dir = Path(self._tmp.name)
        self.target = self.dir / ".claude" / "settings.json"

    def write_target(self, text):
        self.target.parent.mkdir(parents=True, exist_ok=True)
        self.target.write_text(text, encoding="utf-8")

    def write_template(self, data):
        path = self.dir / "template.json"
        path.write_text(json.dumps(data), encoding="utf-8")
        return path

    def run_main(self, *args, isatty=True, ask=no_ask):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = merge_settings.main([str(a) for a in args], stdin_isatty=lambda: isatty, ask=ask)
        return code, out.getvalue()

    def test_adds_only_missing_rules_and_keeps_other_keys(self):
        existing = {"model": "opus", "permissions": {"deny": ["Read(**/.env)"], "allow": ["Bash(npm test)"]}}
        merged, added = merge_permissions(existing, {"permissions": GUARD_RULES})
        self.assertEqual(merged["model"], "opus")
        self.assertEqual(merged["permissions"]["allow"], ["Bash(npm test)"])
        self.assertEqual(merged["permissions"]["deny"], GUARD_RULES["deny"])
        self.assertEqual(merged["permissions"]["ask"], ["Bash(git push *)"])
        self.assertEqual(len(added), 4)
        self.assertEqual(existing["permissions"]["deny"], ["Read(**/.env)"])  # 원본은 그대로

    def test_example_exception_lands_after_the_rule_it_opens(self):
        """`!` 규칙은 앞에 적힌 금지에만 듣는다. 새로 넣든, 예외가 없던 옛 틀 위에 합치든 `.env.*` 뒤에 와야 한다."""
        guard = json.loads(GUARD.read_text(encoding="utf-8"))
        old = {"permissions": {"deny": ["Read(**/.env)", "Read(**/.env.*)", "Read(**/secrets/**)"]}}
        for existing in ({}, old):
            merged, _ = merge_permissions(existing, guard)
            deny = merged["permissions"]["deny"]
            self.assertGreater(deny.index("Read(!**/.env.example)"), deny.index("Read(**/.env.*)"))

    def test_running_twice_adds_nothing(self):
        merged, _ = merge_permissions({}, {"permissions": GUARD_RULES})
        _, added = merge_permissions(merged, {"permissions": GUARD_RULES})
        self.assertEqual(added, [])
        self.assertEqual(self.run_main(GUARD, self.target, "--yes")[0], 0)
        os.utime(self.target, (1000000000, 1000000000))
        code, out = self.run_main(GUARD, self.target, "--yes")
        self.assertEqual(code, 0)
        self.assertIn("더할 것이 없다", out)
        self.assertEqual(self.target.stat().st_mtime, 1000000000)

    def test_creates_file_and_folder_when_missing(self):
        code, _ = self.run_main(GUARD, self.target, "--yes")
        self.assertEqual(code, 0)
        data = json.loads(self.target.read_text(encoding="utf-8"))
        self.assertEqual(data["permissions"]["deny"], GUARD_RULES["deny"])

    def test_broken_json_target_is_refused_and_untouched(self):
        self.write_target('{"permissions": ')
        code, _ = self.run_main(GUARD, self.target, "--yes")
        self.assertEqual(code, 1)
        self.assertEqual(self.target.read_text(encoding="utf-8"), '{"permissions": ')

    def test_template_with_other_keys_is_refused(self):
        template = self.write_template({"model": "opus", "permissions": GUARD_RULES})
        code, _ = self.run_main(template, self.target, "--yes")
        self.assertEqual(code, 1)
        self.assertFalse(self.target.exists())

    def test_allow_template_refused_without_terminal(self):
        self.write_target("{}")
        code, out = self.run_main(ALLOW, self.target, isatty=False)
        self.assertEqual(code, 1)
        self.assertIn("터미널", out)
        self.assertEqual(self.target.read_text(encoding="utf-8"), "{}")

    def test_allow_template_refused_with_yes(self):
        self.write_target("{}")
        code, _ = self.run_main(ALLOW, self.target, "--yes")
        self.assertEqual(code, 1)
        self.assertEqual(self.target.read_text(encoding="utf-8"), "{}")

    def test_allow_template_written_after_y(self):
        code, _ = self.run_main(ALLOW, self.target, ask=lambda _: "y")
        self.assertEqual(code, 0)
        data = json.loads(self.target.read_text(encoding="utf-8"))
        self.assertEqual(len(data["permissions"]["allow"]), 4)

    def test_answer_other_than_y_writes_nothing(self):
        self.write_target("{}")
        code, _ = self.run_main(GUARD, self.target, ask=lambda _: "")
        self.assertEqual(code, 0)
        self.assertEqual(self.target.read_text(encoding="utf-8"), "{}")

    def test_guard_template_without_yes_and_no_terminal_writes_nothing(self):
        self.write_target("{}")
        code, _ = self.run_main(GUARD, self.target, isatty=False)
        self.assertEqual(code, 1)
        self.assertEqual(self.target.read_text(encoding="utf-8"), "{}")

    def test_dry_run_prints_and_does_not_write(self):
        self.write_target("{}")
        code, out = self.run_main(GUARD, self.target, "--dry-run")
        self.assertEqual(code, 0)
        self.assertIn("deny: Read(**/secrets/**)", out)
        self.assertEqual(self.target.read_text(encoding="utf-8"), "{}")

    def test_shipped_templates_cover_old_rules(self):
        guard = json.loads(GUARD.read_text(encoding="utf-8"))
        allow = json.loads(ALLOW.read_text(encoding="utf-8"))
        self.assertEqual(guard, {"permissions": GUARD_RULES})
        self.assertEqual(allow, {"permissions": ALLOW_RULES})


if __name__ == "__main__":
    unittest.main()

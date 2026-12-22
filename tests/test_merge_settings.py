import contextlib
import io
import json
import os
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

try:
    import resource
except ModuleNotFoundError:  # 윈도우
    resource = None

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

    def test_non_utf8_target_is_refused_and_untouched(self):
        self.target.parent.mkdir(parents=True)
        self.target.write_bytes(b'{"note": "\xb0\xa1"}')
        code, out = self.run_main(GUARD, self.target, "--yes")
        self.assertEqual(code, 1)
        self.assertIn("UTF-8", out)
        self.assertEqual(self.target.read_bytes(), b'{"note": "\xb0\xa1"}')

    @unittest.skipIf(resource is None, "파일 크기 한도를 걸 수 없는 운영체제")
    def test_failed_write_keeps_old_settings(self):
        """디스크가 꽉 찬 것처럼 한 글자도 못 쓰게 하고 실제로 돌려 본다. 있던 설정이 남아야 한다."""
        self.write_target('{"model": "opus"}')
        done = subprocess.run(
            [sys.executable, merge_settings.__file__, str(GUARD), str(self.target), "--yes"],
            capture_output=True, text=True, timeout=60,
            preexec_fn=lambda: resource.setrlimit(resource.RLIMIT_FSIZE, (0, 0)),
        )
        self.assertEqual(self.target.read_text(encoding="utf-8"), '{"model": "opus"}')
        self.assertEqual(done.returncode, 1)
        self.assertIn("쓰지 못했다", done.stdout)
        self.assertNotIn("Traceback", done.stderr)
        self.assertEqual(os.listdir(self.target.parent), ["settings.json"])

    def test_symlinked_settings_stay_a_link(self):
        real = self.dir / "dotfiles" / "settings.json"
        real.parent.mkdir()
        real.write_text('{"model": "opus"}', encoding="utf-8")
        self.target.parent.mkdir(parents=True)
        self.target.symlink_to(real)
        self.assertEqual(self.run_main(GUARD, self.target, "--yes")[0], 0)
        self.assertTrue(self.target.is_symlink())
        self.assertEqual(json.loads(real.read_text(encoding="utf-8"))["permissions"]["deny"], GUARD_RULES["deny"])

    def test_file_mode_is_kept(self):
        self.write_target("{}")
        self.target.chmod(0o600)
        self.assertEqual(self.run_main(GUARD, self.target, "--yes")[0], 0)
        self.assertEqual(stat.S_IMODE(self.target.stat().st_mode), 0o600)

    @unittest.skipIf(hasattr(os, "geteuid") and os.geteuid() == 0, "관리자 계정은 읽기 전용 파일에도 쓴다")
    def test_read_only_settings_are_not_replaced(self):
        self.write_target("{}")
        self.target.chmod(0o444)
        code, out = self.run_main(GUARD, self.target, "--yes")
        self.assertEqual(code, 1)
        self.assertIn("쓰지 못했다", out)
        self.assertEqual(self.target.read_text(encoding="utf-8"), "{}")
        self.assertEqual(os.listdir(self.target.parent), ["settings.json"])

    def test_leftover_temp_names_are_not_touched(self):
        """임시 파일 자리에 있던 링크나 파일을 따라가거나 지우지 않는다."""
        self.write_target("{}")
        other = Path(self._tmp.name) / "other"
        other.write_text("precious", encoding="utf-8")
        spot = self.target.with_name("settings.json.tmp")
        spot.symlink_to(other)
        self.assertEqual(self.run_main(GUARD, self.target, "--yes")[0], 0)
        self.assertEqual(other.read_text(encoding="utf-8"), "precious")
        self.assertTrue(spot.is_symlink())
        self.assertFalse(self.target.is_symlink())

    def test_owner_is_kept_when_someone_else_runs_it(self):
        """root로 도는 컨테이너에서 실행해도 설정 파일의 주인이 바뀌지 않는다."""
        self.write_target("{}")
        real = os.lstat(self.target)
        owned = os.stat_result((real.st_mode, real.st_ino, real.st_dev, 1, 4321, 4322, real.st_size, 0, 0, 0))
        lstat = os.lstat
        with mock.patch.object(merge_settings.os, "chown", create=True) as chown, mock.patch.object(
            merge_settings.os, "lstat", side_effect=lambda p: owned if Path(p).name == "settings.json" else lstat(p)
        ):
            merge_settings.write_text(self.target, "{}")
        self.assertEqual(chown.call_args.args[1:], (4321, 4322))

    def test_settings_changed_while_waiting_are_not_lost(self):
        self.write_target("{}")

        def answer(_):
            self.target.write_text('{"env": {"NEW": "1"}}', encoding="utf-8")
            return "y"

        code, out = self.run_main(GUARD, self.target, ask=answer)
        self.assertEqual(code, 1)
        self.assertIn("바뀌었다", out)
        self.assertEqual(json.loads(self.target.read_text(encoding="utf-8")), {"env": {"NEW": "1"}})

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

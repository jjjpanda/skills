import contextlib
import io
import unittest
from pathlib import Path
from unittest.mock import patch

import update


class BumpTests(unittest.TestCase):
    def check_bump(self, changed):
        def git_result(folder, *args):
            if args[0] == "diff":
                return "skills" if changed else ""
            if args[0] == "rev-parse":
                return "abc1234"
            return ""

        with patch.object(update, "git", side_effect=git_result) as git:
            result = update.bump(Path("example"))
        commands = [call.args[1] for call in git.call_args_list]
        self.assertEqual(commands.count("commit"), int(changed))
        self.assertEqual(commands.count("push"), int(changed))
        if changed:
            self.assertLess(commands.index("commit"), commands.index("push"))
        self.assertIn("pushed" if changed else "unchanged", result)

    def test_unchanged_pointer_does_not_push(self):
        self.check_bump(False)

    def test_changed_pointer_commits_and_pushes(self):
        self.check_bump(True)


class ConfigTests(unittest.TestCase):
    def check_invalid(self, message, content=None, error=None):
        stderr = io.StringIO()
        with patch.object(update, "LIST") as config, patch.object(update, "git") as git:
            config.read_text.return_value = content
            config.read_text.side_effect = error
            with contextlib.redirect_stderr(stderr):
                self.assertEqual(update.main(), 1)
            git.assert_not_called()
        self.assertIn(message, stderr.getvalue())

    def test_missing_file(self):
        self.check_invalid("Missing ~/.agents/tools.toml", error=FileNotFoundError())

    def test_missing_keys(self):
        for content, key in (("skills_inside = []", "pull"), ("pull = []", "skills_inside")):
            with self.subTest(key=key):
                self.check_invalid(f"missing the '{key}' key", content=content)

    def test_malformed_config(self):
        self.check_invalid("TOML syntax", content="pull = [")

    def test_invalid_list(self):
        self.check_invalid("list of folder strings", content='pull = "example"\nskills_inside = []')

    def test_empty_lists_are_valid(self):
        with patch.object(update, "LIST") as config, patch.object(update, "git") as git:
            config.read_text.return_value = "pull = []\nskills_inside = []"
            self.assertEqual(update.main(), 0)
            git.assert_not_called()


if __name__ == "__main__":
    unittest.main()

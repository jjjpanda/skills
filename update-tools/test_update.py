import contextlib
import io
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import update


class BumpTests(unittest.TestCase):
    def check_bump(self, changed, unpushed=False):
        def git_result(folder, *args):
            if args[0] == "diff":
                differs = unpushed if "@{u}" in args else changed
                return "skills" if differs else ""
            if args[0] == "rev-parse":
                return "abc1234"
            return ""

        with patch.object(update, "git", side_effect=git_result) as git:
            result = update.bump(Path("example"))
        commands = [call.args[1] for call in git.call_args_list]
        self.assertEqual(commands.count("commit"), int(changed))
        self.assertEqual(commands.count("push"), int(changed or unpushed))
        if changed:
            self.assertLess(commands.index("commit"), commands.index("push"))
        self.assertIn("pushed" if changed or unpushed else "unchanged", result)

    def test_unchanged_pointer_does_not_push(self):
        self.check_bump(False)

    def test_changed_pointer_commits_and_pushes(self):
        self.check_bump(True)

    def test_unpushed_pointer_is_pushed_again(self):
        self.check_bump(False, unpushed=True)


class RetryTests(unittest.TestCase):
    """Real repos, to check what counts as a skills change waiting to be pushed."""

    def setUp(self):
        temp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        env = {
            "GIT_CONFIG_GLOBAL": os.devnull,
            "GIT_CONFIG_NOSYSTEM": "1",
            "GIT_CONFIG_COUNT": "1",
            "GIT_CONFIG_KEY_0": "protocol.file.allow",
            "GIT_CONFIG_VALUE_0": "always",
            "GIT_AUTHOR_NAME": "Test",
            "GIT_AUTHOR_EMAIL": "test@example.com",
            "GIT_COMMITTER_NAME": "Test",
            "GIT_COMMITTER_EMAIL": "test@example.com",
        }
        patcher = patch.dict(os.environ, env)
        patcher.start()
        self.addCleanup(patcher.stop)

        self.source = root / "source"
        self.remote = root / "remote.git"
        self.clone = root / "clone"
        for repo in (self.source, root / "seed"):
            update.git(root, "init", "--quiet", "--initial-branch=master", str(repo))
            update.git(repo, "commit", "--quiet", "--allow-empty", "-m", "first")
        update.git(root / "seed", "submodule", "--quiet", "add", str(self.source), "skills")
        update.git(root / "seed", "commit", "--quiet", "-m", "add skills")
        update.git(root, "clone", "--quiet", "--bare", str(root / "seed"), str(self.remote))
        update.git(root, "clone", "--quiet", str(self.remote), str(self.clone))

    def head(self, repo):
        return update.git(repo, "rev-parse", "HEAD")

    def test_failed_push_is_retried(self):
        update.git(self.source, "commit", "--quiet", "--allow-empty", "-m", "second")
        update.git(self.clone, "config", "remote.origin.pushurl", str(self.remote) + "-missing")
        with self.assertRaises(RuntimeError):
            update.bump(self.clone)
        self.assertNotEqual(self.head(self.remote), self.head(self.clone))
        update.git(self.clone, "config", "--unset", "remote.origin.pushurl")
        self.assertIn("pushed", update.bump(self.clone))
        self.assertEqual(self.head(self.remote), self.head(self.clone))

    def test_unrelated_commit_is_not_pushed(self):
        update.git(self.clone, "commit", "--quiet", "--allow-empty", "-m", "unrelated")
        before = self.head(self.remote)
        self.assertIn("unchanged", update.bump(self.clone))
        self.assertEqual(self.head(self.remote), before)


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

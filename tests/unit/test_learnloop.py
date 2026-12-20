"""Unit tests for scripts/learnloop.py. Run: python3 -m unittest discover tests/unit"""

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[2] / "scripts" / "learnloop.py"


class LearnloopTestCase(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.base = Path(self.tmp.name)
        self.env = {
            **os.environ,
            "LEARNLOOP_CONFIG_DIR": str(self.base / "config"),
            "LEARNLOOP_TODAY": "2026-01-01",
            "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t",
            "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@t",
        }
        self.env.pop("LEARN_HOME", None)

    def tearDown(self):
        self.tmp.cleanup()

    def run_cli(self, *args, today=None, ok=True):
        env = dict(self.env)
        if today:
            env["LEARNLOOP_TODAY"] = today
        result = subprocess.run([sys.executable, str(SCRIPT), *args], env=env, capture_output=True, text=True)
        data = json.loads(result.stdout)
        if ok:
            self.assertEqual(result.returncode, 0, data)
        else:
            self.assertEqual(result.returncode, 1, data)
        return data

    def init_single(self, git="false"):
        root = self.base / "ws"
        self.run_cli("config", "init", "--layout", "single", "--root", str(root), "--git", git, "--auto-push", "false")
        return root


class ConfigTests(LearnloopTestCase):
    def test_show_before_init(self):
        self.assertFalse(self.run_cli("config", "show")["configured"])

    def test_init_single_creates_root(self):
        root = self.init_single()
        self.assertTrue(root.is_dir())
        cfg = self.run_cli("config", "show")["config"]
        self.assertEqual(cfg["layout"], "single")
        self.assertFalse(cfg["git"])

    def test_init_twice_needs_force(self):
        self.init_single()
        err = self.run_cli("config", "init", "--layout", "single", "--root", "x", ok=False)
        self.assertIn("already exists", err["error"])

    def test_single_requires_root(self):
        self.run_cli("config", "init", "--layout", "single", ok=False)

    def test_set_rejects_unknown_key(self):
        self.init_single()
        self.run_cli("config", "set", "topics", "x", ok=False)
        cfg = self.run_cli("config", "set", "autoPush", "on")["config"]
        self.assertTrue(cfg["autoPush"])

    def test_learn_home_overrides_root(self):
        self.init_single()
        self.env["LEARN_HOME"] = str(self.base / "elsewhere")
        self.assertEqual(self.run_cli("config", "show")["config"]["root"], str(self.base / "elsewhere"))

    def test_init_on_cloned_workspace_restores_topics_and_learner(self):
        root = self.base / "ws"
        (root / "oop").mkdir(parents=True)
        (root / "oop" / "MISSION.md").write_text("# OOP")
        (root / "learner.md").write_text("# me")
        cfg = self.run_cli("config", "init", "--layout", "single", "--root", str(root), "--git", "false")["config"]
        self.assertIn("oop", cfg["topics"])
        self.assertTrue((self.base / "config" / "learner.md").exists())


class TopicTests(LearnloopTestCase):
    def test_add_scaffolds_topic(self):
        root = self.init_single()
        self.run_cli("topic", "add", "oop", "--title", "OOP")
        topic = root / "oop"
        for name in ("MISSION.md", "log.md", "glossary.md", "sources.md", "NOTES.md", "deck.json",
                     "assets/lesson.css", "assets/quiz.js", "sources/.gitkeep"):
            self.assertTrue((topic / name).exists(), name)
        self.assertIn("# OOP", (topic / "MISSION.md").read_text())

    def test_add_duplicate_fails(self):
        self.init_single()
        self.run_cli("topic", "add", "oop", "--title", "OOP")
        self.run_cli("topic", "add", "oop", "--title", "OOP", ok=False)

    def test_add_refuses_non_empty_without_adopt(self):
        root = self.init_single()
        (root / "go").mkdir()
        (root / "go" / "main.go").write_text("package main")
        self.run_cli("topic", "add", "go", "--title", "Go", ok=False)
        self.run_cli("topic", "add", "go", "--title", "Go", "--adopt")
        self.assertTrue((root / "go" / "main.go").exists())

    def test_per_topic_layout_needs_path_and_inits_git(self):
        self.run_cli("config", "init", "--layout", "per-topic", "--git", "true", "--auto-push", "false")
        self.run_cli("topic", "add", "oop", "--title", "OOP", ok=False)
        path = self.base / "elsewhere" / "oop"
        self.run_cli("topic", "add", "oop", "--title", "OOP", "--path", str(path))
        self.assertTrue((path / ".git").exists())
        self.assertIn("**/sources/*", (path / ".gitignore").read_text())

    def test_list_and_remove_keeps_files(self):
        root = self.init_single()
        self.run_cli("topic", "add", "oop", "--title", "OOP")
        topics = self.run_cli("topic", "list")["topics"]
        self.assertEqual([t["slug"] for t in topics], ["oop"])
        self.run_cli("topic", "remove", "oop")
        self.assertEqual(self.run_cli("topic", "list")["topics"], [])
        self.assertTrue((root / "oop" / "MISSION.md").exists())


class DeckTests(LearnloopTestCase):
    def setUp(self):
        super().setUp()
        self.init_single()
        self.run_cli("topic", "add", "oop", "--title", "OOP")
        self.run_cli("topic", "add", "go", "--title", "Go")

    def add(self, slug, n):
        cards = [{"q": f"{slug} q{i}", "a": f"a{i}"} for i in range(n)]
        return self.run_cli("deck", "add", slug, "--json", json.dumps(cards))

    def test_new_cards_due_tomorrow(self):
        self.add("oop", 2)
        self.assertEqual(self.run_cli("deck", "due")["cards"], [])
        self.assertEqual(len(self.run_cli("deck", "due", today="2026-01-02")["cards"]), 2)

    def test_card_requires_q_and_a(self):
        self.run_cli("deck", "add", "oop", "--json", '{"q": "x"}', ok=False)

    def test_pass_climbs_boxes_fail_resets(self):
        self.add("oop", 1)
        card = self.run_cli("deck", "grade", "oop", "1", "pass")["card"]
        self.assertEqual((card["box"], card["next"]), (2, "2026-01-04"))
        for _ in range(10):
            card = self.run_cli("deck", "grade", "oop", "1", "pass")["card"]
        self.assertEqual(card["box"], 5)
        card = self.run_cli("deck", "grade", "oop", "1", "fail")["card"]
        self.assertEqual((card["box"], card["streak"], card["lapses"], card["next"]), (1, 0, 1, "2026-01-02"))

    def test_due_interleaves_topics_and_limits(self):
        self.add("oop", 5)
        self.add("go", 5)
        due = self.run_cli("deck", "due", "--limit", "4", today="2026-01-05")
        self.assertEqual([c["topic"] for c in due["cards"]], ["go", "oop", "go", "oop"])
        self.assertEqual(due["remaining"], 6)

    def test_due_single_topic(self):
        self.add("oop", 2)
        self.add("go", 2)
        due = self.run_cli("deck", "due", "go", today="2026-01-05")
        self.assertEqual({c["topic"] for c in due["cards"]}, {"go"})

    def test_stats_flags_leeches(self):
        self.add("oop", 1)
        for _ in range(4):
            self.run_cli("deck", "grade", "oop", "1", "fail")
        stats = self.run_cli("deck", "stats", "oop")["stats"]["oop"]
        self.assertEqual(stats["leeches"], [1])
        self.assertEqual(stats["boxes"]["1"], 1)


class SyncTests(LearnloopTestCase):
    def test_git_disabled_skips(self):
        self.init_single(git="false")
        self.run_cli("topic", "add", "oop", "--title", "OOP")
        self.assertEqual(self.run_cli("sync", "push", "oop", "--message", "m")["skipped"], "git disabled")

    def test_push_commits_without_remote(self):
        root = self.init_single(git="true")
        self.run_cli("topic", "add", "oop", "--title", "OOP")
        (root / "oop" / "sources" / "book.pdf").write_text("secret")
        result = self.run_cli("sync", "push", "oop", "--message", "learnloop: oop session 1")
        self.assertTrue(result["committed"])
        files = subprocess.run(["git", "ls-files"], cwd=root, capture_output=True, text=True).stdout
        self.assertIn("oop/MISSION.md", files)
        self.assertNotIn("book.pdf", files)
        self.assertIn("oop/sources/.gitkeep", files)
        self.assertFalse(self.run_cli("sync", "push", "oop", "--message", "again")["committed"])

    def test_push_recreates_missing_repo(self):
        root = self.init_single(git="true")
        self.run_cli("topic", "add", "oop", "--title", "OOP")
        subprocess.run(["rm", "-rf", str(root / ".git")], check=True)
        self.assertTrue(self.run_cli("sync", "push", "oop", "--message", "m")["committed"])
        self.assertTrue((root / ".git").exists())

    def test_push_and_pull_with_remote(self):
        remote = self.base / "remote.git"
        subprocess.run(["git", "init", "-q", "--bare", str(remote)], check=True)
        root = self.init_single(git="true")
        self.run_cli("config", "set", "autoPush", "true")
        subprocess.run(["git", "remote", "add", "origin", str(remote)], cwd=root, check=True)
        self.run_cli("topic", "add", "oop", "--title", "OOP")
        subprocess.run(["git", "commit", "-q", "--allow-empty", "-m", "init"], cwd=root, env=self.env, check=True)
        subprocess.run(["git", "push", "-q", "-u", "origin", "HEAD"], cwd=root, env=self.env, check=True)
        self.assertTrue(self.run_cli("sync", "push", "oop", "--message", "s1")["pushed"])
        self.assertTrue(self.run_cli("sync", "pull", "oop")["ok"])


if __name__ == "__main__":
    unittest.main()

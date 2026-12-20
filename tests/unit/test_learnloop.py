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


class LangTests(LearnloopTestCase):
    def setUp(self):
        super().setUp()
        self.init_single()
        self.run_cli("topic", "add", "lang-english", "--title", "English", "--kind", "lang")

    def test_kind_is_registered(self):
        topics = self.run_cli("topic", "list")["topics"]
        self.assertEqual(topics[0]["kind"], "lang")

    def test_log_counts_same_pattern_and_keeps_three_examples(self):
        for i in range(4):
            self.run_cli("lang", "log", "lang-english", "--pattern", "Missing article", "--category", "grammar",
                         "--example", f"have meeting {i} → have a meeting {i}")
        entry = self.run_cli("lang", "log", "lang-english", "--pattern", "missing article", "--category", "grammar")["entry"]
        self.assertEqual(entry["count"], 5)
        self.assertEqual(len(entry["examples"]), 3)

    def test_mistakes_sorted_by_count(self):
        self.run_cli("lang", "log", "lang-english", "--pattern", "a", "--category", "grammar")
        for _ in range(2):
            self.run_cli("lang", "log", "lang-english", "--pattern", "b", "--category", "spelling")
        patterns = [m["pattern"] for m in self.run_cli("lang", "mistakes", "lang-english")["mistakes"]]
        self.assertEqual(patterns, ["b", "a"])

    def test_coach_on_off(self):
        coach = self.run_cli("coach", "on", "en", "--slug", "lang-english")["coach"]
        self.assertTrue(coach["enabled"])
        self.assertEqual(coach["languages"], [{"code": "en", "slug": "lang-english"}])
        self.run_cli("coach", "on", "fr", ok=True)
        coach = self.run_cli("coach", "off", "en")["coach"]
        self.assertEqual([l["code"] for l in coach["languages"]], ["fr"])
        self.assertFalse(self.run_cli("coach", "off")["coach"]["enabled"])
        self.run_cli("coach", "on", "en", "--slug", "nope", ok=False)


HOOK = Path(__file__).resolve().parents[2] / "scripts" / "coach_hook.py"


class CoachHookTests(LearnloopTestCase):
    def hook(self, prompt):
        result = subprocess.run([sys.executable, str(HOOK)], input=json.dumps({"prompt": prompt}),
                                env=self.env, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0)
        return json.loads(result.stdout)["hookSpecificOutput"]["additionalContext"] if result.stdout else None

    def setUp(self):
        super().setUp()
        self.init_single()
        self.run_cli("topic", "add", "lang-english", "--title", "English", "--kind", "lang")

    def test_silent_when_off_or_unconfigured(self):
        self.assertIsNone(self.hook("Can you explain how the cache works in this project?"))

    def test_fires_on_english_prose(self):
        self.run_cli("coach", "on", "en", "--slug", "lang-english")
        context = self.hook("Can you explain me why the build is fail when I run it?")
        self.assertIn("English", context)
        self.assertIn("lang log lang-english", context)

    def test_silent_on_finglish_code_and_commands(self):
        self.run_cli("coach", "on", "en", "--slug", "lang-english")
        self.assertIsNone(self.hook("ok shode hala berim phase badi ro ejra konim"))
        self.assertIsNone(self.hook("/learnloop:learn oop"))
        self.assertIsNone(self.hook("```\nthe is are to and of it that this\n```"))

    def test_never_fails_on_bad_input(self):
        result = subprocess.run([sys.executable, str(HOOK)], input="not json", env=self.env, capture_output=True, text=True)
        self.assertEqual((result.returncode, result.stdout), (0, ""))


class BookTests(LearnloopTestCase):
    def test_extract_epub_in_spine_order(self):
        import zipfile
        epub = self.base / "b.epub"
        with zipfile.ZipFile(epub, "w") as z:
            z.writestr("META-INF/container.xml", '<container><rootfiles><rootfile full-path="OEBPS/c.opf"/></rootfiles></container>')
            z.writestr("OEBPS/c.opf", '<package><manifest><item id="a" href="one.xhtml"/><item id="b" href="two.xhtml"/></manifest>'
                                      '<spine><itemref idref="b"/><itemref idref="a"/></spine></package>')
            z.writestr("OEBPS/one.xhtml", "<html><body><h1>Chapter One</h1><p>First.</p><script>x()</script></body></html>")
            z.writestr("OEBPS/two.xhtml", "<html><body><h1>Preface</h1><p>Hello</p></body></html>")
        files = self.run_cli("book", "extract", str(epub), "--out", str(self.base / "text"))["files"]
        self.assertEqual([f["firstLine"] for f in files], ["Preface", "Chapter One"])
        self.assertNotIn("x()", (self.base / "text" / "002.txt").read_text())

    def test_extract_rejects_non_epub(self):
        bad = self.base / "x.epub"
        bad.write_text("nope")
        self.run_cli("book", "extract", str(bad), "--out", str(self.base / "t"), ok=False)


GUARD = Path(__file__).resolve().parents[2] / "scripts" / "script_guard.py"


class ScriptGuardTests(LearnloopTestCase):
    def setUp(self):
        super().setUp()
        (self.base / "config").mkdir(parents=True)
        (self.base / "config" / "learner.md").write_text("# Learner\n\n- Script: writes Persian in Latin letters (Finglish)\n")

    def guard(self, user, assistant, active=False):
        transcript = self.base / "t.jsonl"
        lines = [{"type": "user", "message": {"role": "user", "content": user}},
                 {"type": "assistant", "message": {"role": "assistant", "content": [{"type": "text", "text": assistant}]}}]
        transcript.write_text("\n".join(json.dumps(l, ensure_ascii=False) for l in lines))
        event = {"transcript_path": str(transcript), "stop_hook_active": active}
        result = subprocess.run([sys.executable, str(GUARD)], input=json.dumps(event), env=self.env, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0)
        return json.loads(result.stdout) if result.stdout else None

    def test_blocks_arabic_script_in_learnloop_session(self):
        out = self.guard("/learnloop:lang english", "Khoob bood, \u0686\u0647 problem-i bood?")
        self.assertEqual(out["decision"], "block")
        self.assertIn("\u0686\u0647", out["reason"])

    def test_ignores_code_other_sessions_and_second_pass(self):
        self.assertIsNone(self.guard("/learnloop:learn oop", "Ok. `\u0686\u0647` dar code"))
        self.assertIsNone(self.guard("fix my build", "\u0686\u0647"))
        self.assertIsNone(self.guard("/learnloop:learn oop", "\u0686\u0647", active=True))

    def test_silent_when_learner_uses_persian_script(self):
        (self.base / "config" / "learner.md").write_text("# Learner\n\n- Script: Persian script\n")
        self.assertIsNone(self.guard("/learnloop:learn oop", "\u0686\u0647"))


class ExportTests(LearnloopTestCase):
    def setUp(self):
        super().setUp()
        self.init_single()
        self.run_cli("topic", "add", "oop", "--title", "OOP")
        self.run_cli("deck", "add", "oop", "--json", json.dumps([
            {"q": "Why\tcomposition?", "a": "Swap behaviour\nat runtime", "tag": "composition over inheritance", "depth": "explain"}]))

    def test_anki_tsv_has_headers_and_clean_fields(self):
        out = self.base / "anki.txt"
        result = self.run_cli("export", "anki", "--out", str(out))
        self.assertEqual(result["cards"], 1)
        lines = out.read_text().splitlines()
        self.assertIn("#separator:tab", lines)
        self.assertIn("#guid column:1", lines)
        self.assertIn("#deck column:4", lines)
        row = lines[-1].split("\t")
        self.assertEqual(row[:4], ["learnloop-oop-1", "Why composition?", "Swap behaviour at runtime", "learnloop::oop"])
        self.assertIn("composition-over-inheritance", row[4])

    def test_apkg_needs_genanki(self):
        try:
            import genanki  # noqa: F401
            self.skipTest("genanki installed")
        except ImportError:
            pass
        err = self.run_cli("export", "anki", "--out", str(self.base / "x.apkg"), ok=False)
        self.assertIn("genanki", err["error"])


PODCAST = """---
language: en
hosts: A=Sara, B=Omid
---
# Episode 1

**A:** Why would anyone prefer composition?
**B (Omid):** Because behaviour can change at runtime,
and you avoid deep hierarchies.
A: Got it.
"""


class PodcastTests(LearnloopTestCase):
    def write_script(self):
        script = self.base / "ep.md"
        script.write_text(PODCAST)
        return script

    def test_parse_turns_and_continuations(self):
        sys.path.insert(0, str(SCRIPT.parent))
        import learnloop
        meta, turns = learnloop.parse_podcast(PODCAST)
        self.assertEqual(meta["language"], "en")
        self.assertEqual([h for h, _ in turns], ["A", "B", "A"])
        self.assertTrue(turns[1][1].endswith("deep hierarchies."))

    def test_render_with_fake_engine_writes_wav(self):
        self.env["LEARNLOOP_TTS_FAKE"] = "1"
        out = self.base / "ep.wav"
        result = self.run_cli("podcast", "render", str(self.write_script()), "--out", str(out))
        self.assertEqual((result["engine"], result["turns"]), ("fake", 3))
        import wave
        with wave.open(str(out)) as w:
            self.assertGreater(w.getnframes(), 0)

    def test_no_engine_explains_fallback(self):
        script = self.base / "fa.md"
        script.write_text(PODCAST.replace("language: en", "language: zz"))
        env = {k: v for k, v in self.env.items() if k not in ("OPENAI_API_KEY", "ELEVENLABS_API_KEY", "LEARNLOOP_TTS_FAKE")}
        result = subprocess.run([sys.executable, str(SCRIPT), "podcast", "render", str(script), "--out", str(self.base / "x.wav")],
                                env=env, capture_output=True, text=True)
        self.assertEqual(result.returncode, 1)
        self.assertIn("script itself is ready", json.loads(result.stdout)["error"])

    @unittest.skipUnless(__import__("shutil").which("say") and __import__("shutil").which("afconvert"), "macOS only")
    def test_render_with_say_to_m4a(self):
        out = self.base / "ep.m4a"
        result = self.run_cli("podcast", "render", str(self.write_script()), "--out", str(out), "--engine", "say")
        self.assertEqual(result["engine"], "say")
        self.assertNotEqual(result["voices"]["A"], "")
        self.assertGreater(out.stat().st_size, 1000)

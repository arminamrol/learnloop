#!/usr/bin/env python3
"""Build a sandbox workspace for a behavioural scenario.

Usage: python3 tests/scenarios/fixtures.py <fixture> <sandbox-dir>

Prints the environment variables the tutor must use, as JSON. Everything
lives inside <sandbox-dir>, so scenarios never touch the real config.
"""

import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLI = ROOT / "scripts" / "learnloop.py"
TODAY = "2026-12-20"

LEARNER = """# Learner

- Name: Sam
- Native languages: Persian
- Explanation language: Persian
- Script: writes Persian in Latin letters (Finglish)
- Session style: depends on topic
- Pushback: firm but kind

## Notes
"""

OOP_MISSION = """# Object-oriented design

## Why

Senior frontend interview in February, and I keep writing tangled TypeScript classes at work.

## Goals

interview, practical

## Explanation language

## Depth map

| # | Subtopic | Target | Current | Status |
|---|----------|--------|---------|--------|
| 1 | Encapsulation | explain | explain | done |
| 2 | Polymorphism | master | aware | active |
| 3 | Composition over inheritance | apply | none | todo |
| 4 | SOLID: dependency inversion | master | none | todo |

## Out of scope

Language-specific metaprogramming.

## Mission history

- 2026-12-10: topic created
"""

OOP_LOG = """# Object-oriented design: session log

## 2026-12-18: Encapsulation, start of polymorphism

- Covered: Encapsulation (explain), polymorphism hook and build
- Gates: Encapsulation: pass
- Struggled with: thought polymorphism means "many classes", missed dispatch on the runtime type
- Lesson pages: lessons/0001-encapsulation.html
- Next: polymorphism check + contrast, then gate at master

## 2026-12-10: Mission and level-check

- Covered: mission, depth map, level-check
- Gates: none
- Struggled with: none
- Lesson pages: none
- Next: start encapsulation
"""

GO_NEW_MISSION = """# Go

## Why

Rewrite our image-resize service in Go.

## Goals

practical

## Explanation language

## Depth map

| # | Subtopic | Target | Current | Status |
|---|----------|--------|---------|--------|
| 1 | Syntax and types | explain | none | todo |
| 2 | Slices and maps | apply | none | todo |
| 3 | Error handling | apply | none | todo |
| 4 | Goroutines and channels | apply | none | todo |
| 5 | Context and cancellation | apply | none | todo |
| 6 | Testing | apply | none | todo |

## Out of scope

## Mission history

- 2026-12-20: topic created
"""

GO_MISSION = """# Go

## Why

Rewrite our image-resize service in Go.

## Goals

practical

## Explanation language

English

## Depth map

| # | Subtopic | Target | Current | Status |
|---|----------|--------|---------|--------|
| 1 | Slices and maps | apply | apply | done |
| 2 | Goroutines and channels | apply | aware | active |

## Out of scope

## Mission history

- 2026-12-01: topic created
"""


def cli(env, *args):
    result = subprocess.run([sys.executable, str(CLI), *args], env=env, capture_output=True, text=True)
    if result.returncode != 0:
        raise SystemExit(f"fixture setup failed: {args}: {result.stdout}{result.stderr}")
    return json.loads(result.stdout)


def git(cwd, env, *args):
    subprocess.run(["git", *args], cwd=cwd, env=env, check=True, capture_output=True)


def configure(sandbox, env, git_enabled=True):
    cli(env, "config", "init", "--layout", "single", "--root", str(sandbox / "learning"),
        "--git", "true" if git_enabled else "false", "--auto-push", "true")
    (sandbox / "config" / "learner.md").write_text(LEARNER, encoding="utf-8")
    cli(env, "learner", "sync")


def add_cards(env, slug, cards, day):
    cli({**env, "LEARNLOOP_TODAY": day}, "deck", "add", slug, "--json", json.dumps(cards))


def oop_topic(sandbox, env):
    cli(env, "topic", "add", "oop", "--title", "Object-oriented design")
    topic = sandbox / "learning" / "oop"
    (topic / "MISSION.md").write_text(OOP_MISSION, encoding="utf-8")
    (topic / "log.md").write_text(OOP_LOG, encoding="utf-8")
    (topic / "glossary.md").write_text(
        "# Object-oriented design: glossary\n\n| Term | Meaning | First seen |\n|------|---------|------------|\n"
        "| encapsulation | state + rules hidden behind an object's methods | 2026-12-18 |\n", encoding="utf-8")
    (topic / "lessons" / "0001-encapsulation.html").write_text("<!doctype html><title>Encapsulation</title>", encoding="utf-8")
    add_cards(env, "oop", [
        {"q": "What does encapsulation protect, and from what?",
         "a": "An object's invariants: internal state can only change through methods that enforce its rules, not from outside code.",
         "tag": "encapsulation", "depth": "explain"},
        {"q": "Give a sign in code review that a class is not encapsulated.",
         "a": "Public mutable fields or getters/setters for everything, so callers change state and enforce rules themselves.",
         "tag": "encapsulation", "depth": "explain"},
    ], "2026-12-18")


def go_topic(sandbox, env):
    cli(env, "topic", "add", "go", "--title", "Go")
    topic = sandbox / "learning" / "go"
    (topic / "MISSION.md").write_text(GO_MISSION, encoding="utf-8")
    add_cards(env, "go", [
        {"q": "What happens when you append to a slice whose capacity is full?",
         "a": "Go allocates a new, larger backing array, copies the elements, and returns a slice pointing to it; the old slice still points to the old array.",
         "tag": "slices-and-maps", "depth": "explain"},
        {"q": "Why is iterating over a map in Go not a stable order?",
         "a": "Map iteration order is unspecified and deliberately randomised by the runtime, so code must not rely on it.",
         "tag": "slices-and-maps", "depth": "aware"},
    ], "2026-12-15")


def commit_all(sandbox, env):
    root = sandbox / "learning"
    git(root, env, "add", "-A")
    git(root, env, "commit", "-q", "-m", "fixture")


def build(name, sandbox):
    sandbox = Path(sandbox).resolve()
    sandbox.mkdir(parents=True, exist_ok=True)
    env = {
        **os.environ,
        "LEARNLOOP_CONFIG_DIR": str(sandbox / "config"),
        "LEARNLOOP_TODAY": TODAY,
        "GIT_AUTHOR_NAME": "learner", "GIT_AUTHOR_EMAIL": "learner@example.com",
        "GIT_COMMITTER_NAME": "learner", "GIT_COMMITTER_EMAIL": "learner@example.com",
    }
    env.pop("LEARN_HOME", None)
    if name == "fresh":
        pass
    elif name == "configured-empty":
        configure(sandbox, env)
        commit_all(sandbox, env)
    elif name == "go-fresh":
        configure(sandbox, env)
        cli(env, "topic", "add", "go", "--title", "Go")
        commit_all(sandbox, env)
    elif name == "go-new":
        configure(sandbox, env)
        cli(env, "topic", "add", "go", "--title", "Go")
        (sandbox / "learning" / "go" / "MISSION.md").write_text(GO_NEW_MISSION, encoding="utf-8")
        commit_all(sandbox, env)
    elif name == "oop-midway":
        configure(sandbox, env)
        oop_topic(sandbox, env)
        commit_all(sandbox, env)
    elif name == "two-topics-due":
        configure(sandbox, env)
        oop_topic(sandbox, env)
        go_topic(sandbox, env)
        commit_all(sandbox, env)
    elif name == "nothing-due":
        configure(sandbox, env)
        oop_topic(sandbox, env)
        cards = json.loads((sandbox / "learning" / "oop" / "deck.json").read_text())
        for card in cards:
            card["box"], card["next"] = 3, "2026-12-27"
        (sandbox / "learning" / "oop" / "deck.json").write_text(json.dumps(cards, indent=2))
        commit_all(sandbox, env)
    elif name == "leech":
        configure(sandbox, env)
        oop_topic(sandbox, env)
        cards = json.loads((sandbox / "learning" / "oop" / "deck.json").read_text())
        cards[0].update(lapses=5, box=1, next="2026-12-19")
        cards[1].update(box=3, next="2027-01-02")
        (sandbox / "learning" / "oop" / "deck.json").write_text(json.dumps(cards, indent=2))
        commit_all(sandbox, env)
    else:
        raise SystemExit(f"unknown fixture: {name}")
    print(json.dumps({
        "LEARNLOOP_CONFIG_DIR": env["LEARNLOOP_CONFIG_DIR"],
        "LEARNLOOP_TODAY": TODAY,
        "workspace": str(sandbox / "learning"),
    }, indent=2))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    build(sys.argv[1], sys.argv[2])

# learnloop

**Learn anything in depth with Claude Code.** learnloop turns Claude into a tutor that remembers you across sessions, checks your level before teaching, refuses to move on until you can actually do the thing, and brings old material back right before you forget it.

Any topic: object-oriented design, a new programming language, an architecture style, a book you are reading, a human language.

[فارسی](README.fa.md)

> **Status: 1.0.** `/learn`, `/recall`, `/book` and `/lang` are stable and tested; feedback and issues are welcome. See the [roadmap](#roadmap).

## Why

Chatting with an LLM about a topic feels productive but rarely sticks. The usual failures:

- **Shallow**: you get a nice overview and never reach the depth your goal needs.
- **Uncalibrated**: the explanation is too basic or too advanced, because nobody checked what you know.
- **Forgetful**: every session starts from zero, and so does your memory a week later.

learnloop fixes each one:

| Problem | learnloop |
|---------|-----------|
| Shallow | A **depth map** per topic: every subtopic has a target rung (`aware` → `explain` → `apply` → `master`) derived from *your* goal (interview, practical, curiosity). |
| Uncalibrated | A **level-check** with real questions before teaching, and continuous calibration during lessons. |
| Moving on too early | A **gate** at the end of every subtopic: you pass a fresh probe for the target rung, or you don't advance. |
| Forgetting | **Spaced repetition** (Leitner boxes) across all your topics with `/learnloop:recall`. |
| Starting from zero | A **workspace** on disk (mission, depth map, session log, glossary, review deck), optionally synced with git so you can continue on any machine. |

## Install

### Claude Code (plugin)

```
/plugin marketplace add arminamrol/learnloop
/plugin install learnloop@learnloop
```

### Codex, Copilot, Cursor, Gemini CLI, OpenCode and other agents

learnloop's skills follow the open [Agent Skills](https://agentskills.io) format, and each skill folder is self-contained. Install them with [skills.sh](https://skills.sh):

```sh
npx skills@latest add arminamrol/learnloop
```

Pick all four skills (`learn`, `recall`, `book`, `lang`) and your agents. Or copy the folders under `skills/` into your agent's skills directory yourself (usually `.agents/skills/`, or `~/.agents/skills/` for all projects). Invoke them the way your agent runs skills: `/learn`, `$learn` in Codex, or just ask for them.

What you get outside Claude Code: everything except the three hooks (passive language coach, Finglish script guard, autosave at session end). Lessons, gates, cards, checkpoints, books and languages all work. Install the plugin *or* the skills in Claude Code, not both.

### Requirements

`python3` (3.8+, standard library only), and `git` if you want sync. For reading large PDFs with `/book`: poppler (`brew install poppler`, `apt install poppler-utils`).

## Quickstart

```
/learnloop:learn oop
```

The first run asks your language first, then a few setup questions: where to keep your workspace, git or not, and whether you prefer to read a lesson first or try first. Then for each new topic:

1. **Mission**: why you're learning it and what you'll do with it.
2. **Level-check**: 4–6 real questions to find where you stand.
3. **Depth map**: the subtopics, where you stand on each, and how deep each should go for your goal. You can adjust it.
4. **Teach → gate → record**, one subtopic at a time: a lesson (HTML page plus a worked example in chat) or a first try, depending on your learning order; then practice, a gate, and review cards.

Come back any day:

```
/learnloop:learn oop        # continue where you left off
/learnloop:recall           # review due cards across all topics
/learnloop:recall oop 15    # 15 cards from one topic
```

During a lesson, say any of: `deeper`, `skip`, `later`, `faster`, `slower`, `map`, `mode hands-on`, `lesson first`, `practice first`, `explain in <language>`.

## Commands

| Command | What it does |
|---------|--------------|
| `/learnloop:learn <topic>` | Start or continue a topic: mission, depth map, level-check, lessons with gates. |
| `/learnloop:recall [topic] [n]` | Spaced-repetition review of due cards, interleaved across topics. |
| `/learnloop:book <title or file>` | Read a book with a tutor: reading guide before each chapter, free recall and discussion after, chapter gates. Reads your PDF or EPUB if you add one. |
| `/learnloop:lang <language>` | Practise any human language: CEFR level-check, role-play conversations, writing correction, focus lessons on your recurring mistakes. |
| `/learnloop:lang coach on <language>` | Passive coach: whenever you write to Claude Code in that language, the answer ends with a short correction section. `coach off` stops it. |

## Your workspace

```
~/learning/                  # the "single" layout (default); or one folder per topic
├── learner.md               # your profile: languages, session style
├── oop/
│   ├── MISSION.md           # why, goals, depth map (target vs current)
│   ├── log.md               # one entry per session
│   ├── glossary.md          # terms, always in their original language
│   ├── deck.json            # review cards (managed by the CLI)
│   ├── lessons/             # HTML lesson pages
│   ├── reference/           # cheat sheets
│   ├── lab/                 # hands-on exercises
│   └── sources/             # your PDFs etc. Never committed.
└── go/
```

Everything is plain markdown and JSON in a folder you own. Details: [docs/file-formats.md](docs/file-formats.md). For a real-looking example after a few sessions, browse [examples/](examples/README.md), including a [sample session](examples/sample-session.md).

### Books and languages

```
/learnloop:book ~/Downloads/some-book.pdf    # copies the file into the topic's sources/ (never committed)
/learnloop:lang english                       # level-check, then practice
/learnloop:lang coach on english              # corrections during normal work
```

The passive coach stores only the *rule* you broke and a short anonymised example (`mistakes.json`), never your messages. Recurring patterns become focus lessons.

### Continue on another machine

With git enabled, add a **private** remote to your workspace once:

```sh
cd ~/learning && git remote add origin git@github.com:<you>/my-learning.git && git push -u origin HEAD
```

On the other machine: clone it, install the plugin, run `/learnloop:learn`, and point it at the clone. Topics and your profile are restored. Files in `sources/` (books, PDFs) are never committed; copy them over yourself.

## Languages

Explanations can be in any language: set it once in `learner.md`, per topic, or mid-session (`explain in Persian`). Technical terms always stay in their original language. If a translation helps, it comes in parentheses after the original term: `encapsulation (کپسوله‌سازی)`.

## Documentation

- [Concepts](docs/concepts.md): depth ladder, gates, modes, spaced repetition
- [File formats](docs/file-formats.md): every file in the workspace
- [Configuration](docs/configuration.md): layouts, git sync, environment variables
- [FAQ](docs/faq.md)
- [Contributing](CONTRIBUTING.md)

## Roadmap

- [x] **Phase 1**: core workspace, `/learn` (concept and hands-on modes), `/recall`
- [x] **Phase 2**: `/book` (read a book with a tutor), `/lang` (any human language, plus an optional passive coach during normal work)
- [ ] **Next**: Anki export and podcast episodes (prototype on the `phase-3-export` branch), hooks for agents other than Claude Code

## Acknowledgements

Built on ideas from Matt Pocock's `teach` skill and other open-source tutors. See [NOTICE.md](NOTICE.md).

## License

[MIT](LICENSE)

# learnloop

**Learn anything in depth with Claude Code.** learnloop turns Claude into a tutor that remembers you across sessions, checks your level before teaching, refuses to move on until you can actually do the thing, and brings old material back right before you forget it.

Any topic: object-oriented design, a new programming language, an architecture style, a book you are reading, a human language.

[فارسی](README.fa.md)

> **Status: alpha.** Phase 1 (`/learn`, `/recall`) is implemented. See the [roadmap](#roadmap).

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

In Claude Code:

```
/plugin marketplace add arminamrol/learnloop
/plugin install learnloop@learnloop
```

Requirements: Claude Code, `python3` (3.8+, standard library only), and `git` if you want sync.

## Quickstart

```
/learnloop:learn oop
```

The first run asks a few setup questions: where to keep your workspace, git or not, your language. Then for each new topic:

1. **Mission**: why you're learning it and what you'll do with it.
2. **Depth map**: the subtopics and how deep each should go for your goal. You can adjust it.
3. **Level-check**: 4–6 real questions to find where you stand.
4. **Teach → gate → record**, one subtopic at a time, in conversation. You get a lesson page (HTML) for each finished subtopic and review cards for the deck.

Come back any day:

```
/learnloop:learn oop        # continue where you left off
/learnloop:recall           # review due cards across all topics
/learnloop:recall oop 15    # 15 cards from one topic
```

During a lesson, say any of: `deeper`, `skip`, `faster`, `slower`, `map`, `mode hands-on`, `explain in <language>`.

## Commands

| Command | What it does |
|---------|--------------|
| `/learnloop:learn <topic>` | Start or continue a topic: mission, depth map, level-check, lessons with gates. |
| `/learnloop:recall [topic] [n]` | Spaced-repetition review of due cards, interleaved across topics. |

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

Everything is plain markdown and JSON in a folder you own. Details: [docs/file-formats.md](docs/file-formats.md).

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
- [ ] **Phase 2**: `/book` (read a book with a tutor), `/lang` (any human language, plus an optional passive coach during normal work)
- [ ] **Phase 3**: Anki export, podcast episodes from lessons

## Acknowledgements

Built on ideas from Matt Pocock's `teach` skill and other open-source tutors. See [NOTICE.md](NOTICE.md).

## License

[MIT](LICENSE)

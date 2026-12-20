# Changelog

All notable changes to this project are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses [Semantic Versioning](https://semver.org/).

## [1.0.1] - 2026-12-21

### Fixed

- Script guard fired in sessions that only mentioned learnloop, and against learners who deliberately wrote in Persian script. It now runs only after a learnloop skill was invoked, and follows the learner's own script in their latest message.

## [1.0.0] - 2026-12-21

First public release.

### Added

- Works beyond Claude Code: every skill folder is self-contained (references, CLI and templates copied in by `scripts/build_skills.py`), so `npx skills add` and other Agent Skills installers can install it for Codex, Copilot, Cursor, Gemini CLI, OpenCode and more. Codex policy files keep the skills user-invoked.
- `examples/`: a fictional sample workspace (a general topic, a book, a language) and an illustrative session transcript.

## [0.2.1] - 2026-12-21

Fixes from a real workspace review (three topics, several sessions).

### Fixed

- Sessions that ended without an explicit close lost their log and never synced. The tutor now saves each milestone as it happens (lesson page, cards, depth map, glossary, an in-progress log entry with `Next`), and a `SessionEnd` hook commits the workspace.
- Review decks stayed empty when subtopics were skipped before a gate. Taught-and-checked lessons now get 1–2 basic cards right away; gates add deeper ones.
- "No time" was recorded as `skip`. A new `later` control marks a subtopic `paused`, and it is offered first next session.
- Profiles created by older versions now get their missing fields (like `Learning order`) asked once at session open.
- Hooks no longer print errors when `python3` is missing.

## [0.2.0] - 2026-12-21

### Added

- `/learnloop:book`: read a book with a tutor. Reading guide before each chapter, free recall first after it, gaps checked against the actual text with page numbers, chapter gates, book reference page. Reads PDFs (poppler for large files) and EPUBs (`LL book extract`).
- `/learnloop:lang`: practise any human language. CEFR level-check in the target language, role-play conversations, writing correction, focus lessons on recurring mistakes, production-style review cards.
- Passive language coach (`/learnloop:lang coach on|off`): a `UserPromptSubmit` hook that adds short corrections when you write to Claude Code in a coached language. Stores only rule patterns and anonymised examples.
- CLI: topic kinds (`--kind book|lang`), `lang log`, `lang mistakes`, `coach on|off|status`, `book extract`.
- Script guard: a `Stop` hook that has Claude resend a learnloop reply in Latin letters when Arabic-script words slip into a Finglish reply.

### Changed

- `/book` reads PDFs as text with `pdftotext` when poppler is installed, rendering pages only for figures.

## [0.1.3] - 2026-12-20

### Fixed

- The level-check now runs right after the mission interview, before the depth map, so the map is built from evidence.
- Sources are suggested and added only with the learner's agreement.
- `sync push` and `topic add` create the workspace git repo if it is missing.

## [0.1.2] - 2026-12-20

### Added

- Learner-chosen learning order: `lesson first` or `practice first`, asked in onboarding, settable per topic in `MISSION.md`, and switchable mid-session.

## [0.1.1] - 2026-12-20

### Fixed

- Onboarding now asks the teaching language first, in English, and takes nothing about the learner from other context.
- New material is taught before it is questioned: learners at `none`/`aware` get a lesson with a worked example first (expertise reversal); Socratic questioning starts once a model exists.
- Lesson pages are written and opened when a subtopic starts, then updated after the gate.
- Hands-on demos are skipped only after a passed gate; the first task on a subtopic is scaffolded.

## [0.1.0] - 2026-12-20

### Added

- `/learnloop:learn`: mission interview, depth map, level-check, concept and hands-on modes, depth gates, lesson and reference pages.
- `/learnloop:recall`: Leitner spaced repetition interleaved across topics, with leech detection.
- `scripts/learnloop.py`: config and topic registry, topic scaffolding, review deck, git sync.
- Workspace layouts (`single`, `per-topic`), optional git with auto-push, learner profile mirrored for restore on a new machine.
- Documentation (English and Persian README), CI with unit tests and repository checks.

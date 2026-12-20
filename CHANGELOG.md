# Changelog

All notable changes to this project are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses [Semantic Versioning](https://semver.org/).

## [0.3.0] - 2026-12-21

### Added

- `/learnloop:export anki [topic]`: review cards as a tab-separated Anki file with deck and tag headers, or `.apkg` when genanki is installed. Stable note IDs, so re-imports update cards.
- `/learnloop:export podcast <topic> [subtopic]`: a 6–10 minute two-host episode written for the ear (cold open, worked example, your own misconception, trade-off, recap, recall questions), rendered with macOS `say`, OpenAI or ElevenLabs, or script-only.
- CLI: `export anki`, `podcast render`.
- Exports and podcast audio are git-ignored.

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

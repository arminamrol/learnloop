# Changelog

All notable changes to this project are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses [Semantic Versioning](https://semver.org/).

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

# File formats

Everything learnloop knows about you lives in plain files. Markdown files are yours to read and edit; JSON files are managed by the CLI (`scripts/learnloop.py`).

## Global

| File | Purpose |
|------|---------|
| `~/.config/learnloop/config.json` | Layout, git settings, topic registry. Managed by the CLI. |
| `~/.config/learnloop/learner.md` | Your profile. Mirrored into synced workspaces as `learner.md` so a new machine can restore it. |

### `config.json`

```json
{
  "version": 1,
  "layout": "single",
  "root": "/path/to/learning",
  "git": true,
  "autoPush": true,
  "topics": {
    "oop": { "path": "/path/to/learning/oop", "title": "Object-oriented design", "kind": "general", "created": "2026-12-20" },
    "lang-english": { "path": "/path/to/learning/lang-english", "title": "English", "kind": "lang", "created": "2026-12-21" }
  },
  "coach": { "enabled": true, "languages": [{ "code": "en", "slug": "lang-english" }] }
}
```

### `learner.md`

```markdown
# Learner

- Name:
- Native languages:
- Explanation language:
- Script:
- Session style:
- Pushback:

## Notes
```

## Per topic

| Path | Purpose |
|------|---------|
| `MISSION.md` | Why, goals, explanation-language override, depth map, out of scope, mission history. |
| `log.md` | One entry per session, newest first: covered, gates, struggles, next step. |
| `glossary.md` | Terms in their original language with a short meaning. |
| `sources.md` | Books, docs and courses, with trust notes. |
| `NOTES.md` | The tutor's working notes: your preferences for this topic, recurring misconceptions. |
| `deck.json` | Review cards. Managed by the CLI. |
| `lessons/NNNN-name.html` | One lesson page per finished subtopic. |
| `reference/name.html` | Cheat sheets, updated in place. |
| `lab/NNNN-name/` | Hands-on exercises: README, starter files, tests. |
| `sources/` | Your local files (PDFs, EPUBs). Git-ignored. |
| `assets/` | `lesson.css`, `quiz.js` and any reusable widgets. |
| `mistakes.json` | Language topics only: recurring mistake patterns with counts. Managed by the CLI. |
| `podcast/NNN-name.md` | Podcast episode scripts (front matter + `**A:**`/`**B:**` turns). Audio next to them is git-ignored. |
| `exports/` | Anki exports. Git-ignored. |
| `sources/text/` | Book topics only: text extracted from an EPUB (`LL book extract`). Git-ignored. |

### Depth map (in `MISSION.md`)

```markdown
| # | Subtopic | Target | Current | Status |
|---|----------|--------|---------|--------|
| 1 | Encapsulation | explain | explain | done |
| 2 | Polymorphism | master | aware | active |
| 3 | Composition over inheritance | apply | none | todo |
```

Rungs: `none`, `aware`, `explain`, `apply`, `master`. Status: `todo`, `active`, `done`, `skipped`.

### Review card (in `deck.json`)

```json
{
  "id": 3,
  "q": "Why prefer composition over inheritance when behaviour varies at runtime?",
  "a": "Composition lets you swap the behaviour object at runtime; inheritance fixes behaviour at compile time and couples to the parent's internals.",
  "tag": "composition-over-inheritance",
  "depth": "explain",
  "box": 2,
  "next": "2026-12-23",
  "streak": 1,
  "lapses": 0,
  "created": "2026-12-20",
  "lastReviewed": "2026-12-20"
}
```

### Mistake pattern (in `mistakes.json`)

```json
{
  "pattern": "missing article before singular countable noun",
  "category": "grammar",
  "count": 6,
  "examples": ["I have meeting → I have a meeting"],
  "first": "2026-12-15",
  "last": "2026-12-21"
}
```

Examples are short and anonymised: no names, companies, projects or code.

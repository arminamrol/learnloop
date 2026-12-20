<!-- Generated from core/CLI.md by scripts/build_skills.py. Edit the source, then rebuild. -->

# The learnloop CLI

## Naming the skills to the learner

learnloop's skills are `learn`, `recall`, `book` and `lang`. When you point the learner to one, use how their agent invokes skills: `/learnloop:learn` in Claude Code (installed as a plugin), `/learn` in most other agents, `$learn` in Codex. If unsure, say "the `learn` skill".

All state changes go through `scripts/learnloop.py`. It owns the config, the topic registry, the review deck and git sync. Hand-editing `config.json` or `deck.json` risks corrupting them; the markdown files (`MISSION.md`, `log.md`, `glossary.md`, `NOTES.md`, `sources.md`) are yours to edit directly.

## Calling it

Each skill carries its own copy of the script. With the skill's base directory (the folder holding its `SKILL.md`) as `<base>`:

```sh
python3 <base>/scripts/learnloop.py <group> <command> [args]
```

On Windows the interpreter may be `py` or `python` instead of `python3`; use whichever `--version` answers with 3.8+.

Below, `LL` stands for that whole prefix. Every command prints JSON. A failure prints `{"error": "..."}` and exits 1; read the message, fix the cause, don't retry blindly.

## Commands

| Command | Use |
|---------|-----|
| `LL config show` | Is learnloop configured? Paths to config and `learner.md`. Always the first call of a session. |
| `LL config init --layout single --root <dir> --git true\|false --auto-push true\|false` | First-run setup, one workspace for all topics. Re-registers topics already in `<dir>` (a cloned workspace). |
| `LL config init --layout per-topic --git … --auto-push …` | First-run setup, each topic in its own folder/repo. |
| `LL config set <git\|autoPush\|root\|prefs.<name>> <value>` | Change a setting. |
| `LL learner sync` | Mirror `learner.md` from the config dir into synced workspaces, after editing it. |
| `LL topic list` | All topics with card and due counts. |
| `LL topic add <slug> --title "<Title>" [--kind general\|book\|lang] [--path <dir>] [--adopt]` | Create and register a topic. `--kind` marks books and languages. `--path` is required for `per-topic`. `--adopt` uses a non-empty folder without touching its files. |
| `LL topic path <slug>` | Where a topic lives. |
| `LL topic remove <slug>` | Unregister a topic. Files are kept. |
| `LL deck add <slug> --json '<card or list>'` | Add review cards: `{"q": …, "a": …, "tag": <subtopic>, "depth": <rung>}`. |
| `LL deck due [slug] [--limit N]` | Due cards, interleaved across topics. Default limit 8. |
| `LL deck grade <slug> <id> pass\|fail` | Record a review result. Leitner boxes: 1, 3, 7, 16, 35 days. A fail returns the card to box 1. |
| `LL deck stats [slug]` | Box distribution and leeches (cards failed 4+ times). |
| `LL lang log <slug> --pattern "<rule>" --category <cat> [--example "<short, anonymised>"]` | Count one language mistake pattern in a `lang` topic (`mistakes.json`). The same pattern wording adds up. |
| `LL lang mistakes <slug> [--top N]` | Recurring patterns, most frequent first. |
| `LL book extract <file.epub> --out <dir>` | Turn an EPUB into numbered text files in reading order. Keep `<dir>` inside the topic's `sources/` (never committed). |
| `LL coach on <code> --slug <slug>` / `LL coach off [code]` / `LL coach status` | Turn the passive language coach on or off for a language (ISO 639-1 code). |
| `LL sync pull <slug>` | Fetch the latest workspace before a session. A no-op without git or remote. |
| `LL sync push <slug> --message "<msg>"` | Commit (and push if `autoPush`) after a session. A failed push leaves the work committed and returns a `warning`. |

Slugs are lowercase-kebab: `oop`, `system-design-interview`, `lang-german`.

Pass `--json` arguments with single quotes on the outside. Escape any single quote inside the text as `'\''`, or write the JSON to a temp file and pass `--json "$(cat file)"`.

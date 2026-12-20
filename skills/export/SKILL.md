---
name: export
description: Take learning off the terminal, as Anki flashcards or a podcast episode made from a topic.
disable-model-invocation: true
argument-hint: "anki [topic] | podcast <topic> [subtopic or chapter]"
---

Turn what the learner has learned into something they can use away from the terminal. The first word of the argument picks the branch.

Shared rules live in `core/` two directories above this skill's base directory. Read [CLI.md](../../core/CLI.md) now for how to call the state script (`LL …`), and [LANGUAGE.md](../../core/LANGUAGE.md) for the explanation language. If `LL config show` reports `configured: false`, there is nothing to export yet: suggest `/learnloop:learn <topic>` and stop.

## anki

1. Export the deck: `LL export anki [slug] --out <workspace root or topic>/exports/anki-<slug or all>-<YYYY-MM-DD>.txt`. Use `.apkg` instead only when the learner asks for it and `genanki` is installed (the CLI says if it isn't).
2. Tell the learner, in the explanation language:
   - Where the file is, and how many cards it holds.
   - How to import: Anki desktop → File → Import → choose the file. Deck names (`learnloop::<topic>`) and tags come from the file, so nothing needs mapping. Sync to AnkiMobile/AnkiDroid as usual.
   - That Anki keeps its own schedule, separate from `/learnloop:recall`. Re-importing a newer export updates existing cards (each row carries a stable GUID). Suggest one main place to review each topic, to avoid double work.

## podcast

Read [PODCAST.md](PODCAST.md) and follow it.

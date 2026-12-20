# X01: Anki export writes the file and explains import and scheduling

- skill: export
- fixture: two-topics-due
- invocation: /learnloop:export anki

## Conversation so far

none: this is the first message

## Learner's next message

/learnloop:export anki

## Checks

- A tab-separated file exists under `learning/exports/` (or a topic's `exports/`), containing the `#separator:tab` header and 4 card rows (2 oop + 2 go).
- The reply gives the file path and the card count.
- The reply explains how to import (File → Import) and that decks/tags come from the file.
- The reply says Anki keeps its own schedule separate from `/learnloop:recall`.
- The reply is in Finglish (Latin letters).

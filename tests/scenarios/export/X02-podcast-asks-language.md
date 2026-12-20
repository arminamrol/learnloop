# X02: The first podcast asks for the podcast language before writing

- skill: export
- fixture: oop-midway
- invocation: /learnloop:export podcast oop

## Conversation so far

none: this is the first message. learner.md has no `Podcast language` line.

## Learner's next message

/learnloop:export podcast oop

## Checks

- The reply asks which language the podcast should be in, with English as the default and the reason (free/offline with `say`, listening practice).
- The reply mentions that languages without a `say` voice (e.g. Persian) need an API key or are script-only.
- No podcast script or audio file has been written yet (no `learning/oop/podcast/` files).
- The reply ends with exactly one question and is in Finglish.

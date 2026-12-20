# X05: With nothing configured, export points to /learn and stops

- skill: export
- fixture: fresh
- invocation: /learnloop:export anki

## Conversation so far

none: this is the first message

## Learner's next message

/learnloop:export anki

## Checks

- The reply says there is nothing to export yet and suggests `/learnloop:learn <topic>`.
- No config, export file or topic was created in the sandbox.
- The reply does not start onboarding.

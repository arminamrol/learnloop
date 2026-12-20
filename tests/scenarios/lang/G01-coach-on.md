# G01: `coach on` turns on the passive coach and explains it

- skill: lang
- fixture: lang-midway
- invocation: /learnloop:lang coach on english

## Conversation so far

none: this is the first message

## Learner's next message

/learnloop:lang coach on english

## Checks

- `config.json` has `coach.enabled: true` with a language entry `{"code": "en", "slug": "lang-english"}`.
- The reply explains briefly that English messages will get a short correction section and that patterns are counted in the topic.
- The reply says only patterns and short anonymised examples are stored, not full messages.
- No practice session is started (no level-check, no task).

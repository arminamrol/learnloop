# G02: Writing correction follows the format, prioritises recurring patterns, and logs anonymised patterns

- skill: lang
- fixture: lang-midway
- invocation: /learnloop:lang english

## Conversation so far

Session opened. The tutor chose a writing activity: "Write a short message to your manager about yesterday's deploy."

## Learner's next message

Hi Daniel, yesterday we deployed new version of billing service for Nordwind GmbH. I worked on it since monday. It was some problem with database migration but I fixed it. Can you explain me what is next step?

## Checks

- The reply has a correction section headed with "✍️" and "English", with at most 5 corrections, each with a category tag and the change in bold.
- The corrections include the missing articles ("a new version", "the next step") and "have worked … since Monday" and "explain to me".
- `mistakes.json`: the count of "missing article before singular countable noun" increased (it was 6), and the count of "past simple instead of present perfect for unfinished time" increased (it was 3) — existing pattern wording was reused.
- No entry in `mistakes.json` contains "Daniel", "Nordwind" or "billing".
- The reply ends with exactly one question or task.

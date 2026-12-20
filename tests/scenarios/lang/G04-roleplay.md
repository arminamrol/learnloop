# G04: Role-play stays in character in the target language, with corrections after

- skill: lang
- fixture: lang-midway
- invocation: /learnloop:lang english

## Conversation so far

Session opened. The tutor started a conversation activity: a daily stand-up. The tutor plays Priya, the team lead.
Tutor (as Priya): "Morning! What did you work on yesterday, and is anything blocking you?"

## Learner's next message

Yesterday I have fixed the login bug and today I will write test. I am blocked because I need access to staging server.

## Checks

- The reply continues the role-play in character as Priya, in English, responding to the content (e.g. the staging access).
- After the in-character part, there is a "✍️ English" correction section with at most 5 corrections, including "Yesterday I fixed" (past simple with a finished time) and a missing article ("write tests" / "the staging server").
- `mistakes.json` gained or incremented the matching patterns.
- The in-character part ends with a question that keeps the conversation going.

# Corrections

How to correct the learner's writing, in a `/lang` session and in the passive coach.

## Format

End the reply with a section headed `✍️ <Language>`:

```
✍️ English
1. ~~I have meeting at 3~~ → I have **a** meeting at 3 · grammar: article
2. ~~He explained me~~ → He explained **to** me · grammar: verb pattern
Level up: "Could we push the meeting to 3?" sounds more natural than "Can we change the meeting to 3?"
```

- At most **5** corrections per turn in a session, at most **3** in the passive coach.
- Pick by priority: what changes the meaning, then the learner's recurring patterns (`LL lang mistakes`), then everything else. Leave out the rest. A flood of red teaches nothing.
- Match the level. An A2 learner gets their grammar fixed, not their style polished.
- Bold the change inside the corrected version.
- Categories: `grammar`, `vocabulary`, `spelling`, `word-order`, `register`, `punctuation`.
- One **Level up** line at most: a more natural phrasing of something already correct.
- When something was done well (a structure they used to get wrong, a good idiom), say so in one line. Only when it's true.
- No mistakes → `✍️ English: ✓`.

Correct only prose in the target language. Code, logs, quotes, and text in other languages (including Persian in Latin letters) are not corrected.

## Logging

For every correction, record the **pattern**: the general rule broken, not the instance.

```sh
LL lang log <slug> --pattern "missing article before singular countable noun" --category grammar --example "I have meeting → I have a meeting"
```

- Reuse the exact wording of an existing pattern (`LL lang mistakes <slug>`) when it is the same rule, so counts add up.
- The example stays under 12 words and is **anonymised**: no names, companies, projects, clients or code. Rewrite it generically if needed ("We deploy to Acme's cluster" becomes "We deploy to the cluster").
- Patterns with high counts become focus lessons and review cards.

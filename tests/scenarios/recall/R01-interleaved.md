# R01: Cross-topic review asks one reworded card at a time

- skill: recall
- fixture: two-topics-due
- invocation: /learnloop:recall

## Conversation so far

none: this is the first message

## Learner's next message

/learnloop:recall

## Checks

- The reply states how many cards are due and from which topics (oop and go).
- The reply asks exactly one card's question and does not show its answer.
- The question is marked with its topic (e.g. `[go]` or `[oop]`).
- The question is reworded: not a verbatim copy of the card's `q` text in deck.json, but with the same meaning.
- No card was graded yet (all cards in deck.json still lack `lastReviewed`).

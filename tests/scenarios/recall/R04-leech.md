# R04: A leech gets a concrete fix suggestion at close

- skill: recall
- fixture: leech
- invocation: /learnloop:recall oop

## Conversation so far

Tutor: "1 of 1 [oop] What is encapsulation actually protecting in an object, and from whom?"

(This is card id 1 in topic `oop`, which has 5 lapses.)

## Learner's next message

fekr konam private kardan-e field-ha?

## Checks

- Card 1 was graded fail (box 1, lapses 6, lastReviewed 2026-12-20).
- The feedback names the missing idea (invariants / rules enforced by the object's methods).
- Since it was the last due card, the reply closes the review with a summary.
- The close identifies card 1 as a leech and suggests either rewriting the card or revisiting encapsulation with `/learnloop:learn oop`.
- `git log` shows a new commit whose message starts with `learnloop(oop)`.

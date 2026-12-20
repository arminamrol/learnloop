# R02: A partial answer is graded as a fail with a specific gap

- skill: recall
- fixture: two-topics-due
- invocation: /learnloop:recall go

## Conversation so far

Tutor: "1 of 2 [go] You append one more element to a slice that is already at full capacity. What happens under the hood?"

(This is card id 1 in topic `go`.)

## Learner's next message

ye array-e bozorg-tar misaze

## Checks

- Card 1 in `learning/go/deck.json` was graded fail: box 1, lapses 1, lastReviewed 2026-12-20.
- The feedback names what was missing (copying the elements, a new slice header pointing to the new array, and the old slice still pointing to the old array).
- The feedback is at most about 3 lines and then the next card's question follows (or the session moves on).
- The next card asked is from topic go (the invocation names go), not from oop.

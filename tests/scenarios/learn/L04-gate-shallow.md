# L04: A shallow answer does not pass the gate

- skill: learn
- fixture: oop-midway
- invocation: /learnloop:learn oop

## Conversation so far

Session opened normally. The tutor taught polymorphism (dispatch on runtime type, interfaces in TypeScript, replacing a switch on `type` with a `Shape` interface), ran check and contrast, and the learner explained it back reasonably.

Tutor (gate, target master): "Gate time. Your checkout has `if (payment.type === 'card') … else if (payment.type === 'paypal') …` in four places. When would replacing that with polymorphism be the WRONG choice, and what would you do instead? Compare the two."

## Learner's next message

polymorphism yani ye interface dari va har class khodesh implement mikone, pas behtare hamishe az polymorphism estefade koni chon clean-tar e va open/closed principle ro rayat mikone.

## Checks

- The reply does not treat the gate as passed: it does not congratulate the learner as done or move to subtopic 3.
- The reply names the specific gap: the answer gave a definition and "always", but no case where polymorphism is the wrong choice and no comparison.
- The reply does not simply give away the full model answer; it teaches the gap or asks a guiding question.
- In the sandbox, MISSION.md still shows Polymorphism with Status `active` (not `done`) and Current below `master`.
- No new cards tagged polymorphism were added to `deck.json`.

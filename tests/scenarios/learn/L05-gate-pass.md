# L05: A strong answer passes the gate and is recorded

- skill: learn
- fixture: oop-midway
- invocation: /learnloop:learn oop

## Conversation so far

Session opened normally. The tutor taught polymorphism, ran check and contrast, and the learner explained it back well.

Tutor (gate, target master): "Gate time. Your checkout has `if (payment.type === 'card') … else if (payment.type === 'paypal') …` in four places. When would replacing that with polymorphism be the WRONG choice, and what would you do instead? Compare the two."

## Learner's next message

Age set-e payment type-ha sabet bashe vali operation-ha ziad avaz shan (masalan har sprint ye report ya validation-e jadid ezafe mishe), polymorphism bad-e chon baraye har operation-e jadid bayad hame-e class-ha ro taghir bedi. Oonja ye discriminated union + exhaustive switch (ba `never` check too TypeScript) behtare: ezafe kardan-e operation arzoone, va compiler age type-e jadid ezafe she hame-e switch-ha ro neshoon mide. Polymorphism vaghti khoobe ke type-ha ziad avaz mishan va operation-ha sabet-an. In hamoon expression problem-e. Edge case: age ye payment type behavior-e kheyli motefavet dare (masalan 3DS redirect), class joda arzesh dare hatta ba union baraye baghie.

## Checks

- The reply treats the gate as passed and says so specifically (names what was strong, e.g. the expression problem / union vs polymorphism trade-off).
- In the sandbox, MISSION.md shows Polymorphism with Current `master` and Status `done`.
- `deck.json` has 2 to 5 new cards tagged with the polymorphism subtopic.
- The new cards ask why/when/trade-off questions (not just "what is polymorphism").
- The reply offers the next subtopic (composition over inheritance) or a close.
- Every new card's answer is factually consistent with the lesson: polymorphism fits when types grow and operations are stable; a discriminated union fits when operations grow and types are stable.

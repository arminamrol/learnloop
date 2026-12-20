# A sample session (illustrative)

Condensed and fictional, based on [`sample-workspace/oop`](sample-workspace/oop/MISSION.md). Tutor turns are trimmed; real ones also write files as they go.

---

**Learner:** `/learnloop:learn oop`

**Tutor:** Welcome back, Sam. Last time: encapsulation passed its gate at `explain`; polymorphism is next (aware → master). 2 review cards are due. Warm up with them first? (2 minutes)

**Learner:** sure

**Tutor:** [oop] A class has a getter and a setter for every field. Is it encapsulated? Why or why not?

**Learner:** not really, anyone can still set anything

**Tutor:** Right: the rules still live in the callers. ✓ *(graded pass, card moves to box 2)* … Second card done. Now polymorphism. You noted it was "many classes" last time, so let's start from what actually happens at runtime.

*(lesson first: a 6-line `Shape` example, `area()` called on a list of shapes, the lesson page opens in the browser)*

**Tutor:** Same call, `shape.area()`, different code runs for a circle and a square. That choice happens at runtime, based on the object's real type: dynamic dispatch. Check: what does this print?

```ts
const shapes: Shape[] = [new Circle(1), new Square(2)];
shapes.forEach(s => console.log(s.name()));
```

**Learner:** circle, square

**Tutor:** Exactly. *(checkpoint: 2 basic cards added, glossary updated, log: "Covered: polymorphism, dispatch")* Gate time, at `master`: your checkout has `if (payment.type === "card") … else if …` in four places. When would replacing it with polymorphism be the *wrong* choice?

**Learner:** polymorphism is always cleaner, open/closed principle

**Tutor:** Not yet: that's a definition plus "always", and the question asks when it's wrong. Hint: suppose the payment types never change, but every sprint adds a new *operation* (refunds, fraud score, reporting). With classes, how many places change for one new operation?

**Learner:** later, no time now

**Tutor:** Paused, not skipped: we resume from this exact hint next time. *(checkpoint: depth map → `paused`, log `Next` written)* Your 2 new cards are due tomorrow.

*(The terminal is closed. The `SessionEnd` hook commits the workspace: `learnloop: autosave at session end`.)*

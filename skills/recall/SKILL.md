---
name: recall
description: Spaced-repetition review of due cards across all your learnloop topics, or one topic.
disable-model-invocation: true
argument-hint: "[topic] [number of cards]"
---

Run a short **retrieval** session: the learner pulls answers from memory, you judge, and the Leitner schedule moves each card. Retrieval is the exercise. Recognising an answer when shown it is not, so the learner always answers before seeing anything.

Shared rules live in `core/` two directories above this skill's base directory. Read [CLI.md](../../core/CLI.md) now for how to call the state script (`LL …`), and [LANGUAGE.md](../../core/LANGUAGE.md) for the explanation language.

## 1. Open

1. `LL config show`. Not configured → there is nothing to review yet; suggest `/learnloop:learn <topic>` and stop.
2. Read `learner.md`. For each topic you will review, the explanation language is resolved per LANGUAGE.md.
3. Topic argument given → `LL sync pull <slug>`; otherwise pull every topic in `LL topic list`. In the `single` layout one pull covers all topics.
4. `LL deck due [slug] --limit <N>` (default 8; the learner may ask for more or fewer). With a topic argument, pass its slug every time you fetch due cards: the whole review stays inside that topic.
5. No cards due → show each topic's `nextDue` from `LL topic list` and stop. An empty queue is success, not a reason to invent questions.

Tell the learner in one line: how many cards, from which topics, and the remaining due count.

## 2. Review: one card at a time

For each card:

1. **Ask** the question, reworded so the meaning is identical but the surface differs from last time. The learner should recall the idea, not the sentence. For scenario cards, change surface details (names, numbers), never the point. Mention the topic in a short prefix when topics are interleaved: `[oop]`.
2. **Wait** for the learner's answer. "I don't know" is a valid answer and a fail.
3. **Judge** against the card's answer: **pass** when every essential element is present in the learner's own words; anything less is a **fail**. Wording, spelling and order don't matter; missing the core idea does. When in doubt, ask one short follow-up before deciding.
4. **Feedback** in at most 3 lines: confirm or show the correct answer, and for a fail name exactly what was missing.
5. **Record**: `LL deck grade <slug> <id> pass|fail`.

The learner can say `stop` at any point. Graded cards stay graded.

## 3. Close

1. **Summary**: passed / failed per topic, and when the next cards come due.
2. **Leeches**: `LL deck stats`. For any card with 4+ lapses, suggest one fix: rewrite the card (it may be ambiguous or too big) or revisit the subtopic in `/learnloop:learn <topic>` (the understanding may be missing). With the learner's agreement, note the subtopic in that topic's `NOTES.md`.
3. **Sync**: `LL sync push <slug> --message "learnloop(<slug>): review <passed>/<total>"` for each reviewed topic. In the `single` layout one push covers all topics.

The review is closed when every graded card is recorded and the sync ran.

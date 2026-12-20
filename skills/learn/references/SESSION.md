<!-- Generated from core/SESSION.md by scripts/build_skills.py. Edit the source, then rebuild. -->

# Session lifecycle

Every learnloop session, whatever the skill, opens the same way, saves as it goes, and closes the same way. The middle belongs to the skill.

Sessions often end without warning: the learner closes the terminal. So nothing important waits for the close. Every milestone is written to disk when it happens (a **checkpoint**), and a `SessionEnd` hook commits whatever is on disk.

## Open

1. `LL config show`. If not configured, run [ONBOARDING.md](ONBOARDING.md) first.
2. Read `learner.md`. If it lacks a field that onboarding Part 2 asks today (for example `Learning order`, added in a later version), ask for just the missing fields, in one short message, add them, and run `LL learner sync`.
3. Resolve the topic (the skill says how), then `LL sync pull <slug>`. On a warning (e.g. a merge conflict), tell the learner and continue on the local copy.
4. Read the topic's `MISSION.md`, the newest 3 entries of `log.md`, `NOTES.md` and `glossary.md`. Skim `sources.md`.
5. Resolve the explanation language ([LANGUAGE.md](LANGUAGE.md)).
6. **Start today's log entry**: prepend `## <YYYY-MM-DD>: (in progress)` to `log.md` with the fields below, empty. If today's entry already exists (a second session the same day), continue it.
7. Greet with a **status line**: where we left off, current subtopic with current → target rung, cards due for this topic (`LL deck due <slug>`), and any `paused` subtopics waiting. If cards are due, offer a 2–3 minute warm-up with up to 3 of them before new material. Retrieval first primes the session and keeps storage strength growing.

## Checkpoints

Write these the moment they happen, not at the close:

| Milestone | Write immediately |
|-----------|-------------------|
| A lesson was taught and checked | Its lesson page (PAGES.md). 1–2 cards for it (card rules below). Its key terms in `glossary.md`. `Covered` in today's log entry. |
| A gate passed, failed, or the learner said `skip` / `later` | The depth map row in `MISSION.md`. `Gates` in the log. On a pass: 2–4 deeper cards. |
| A misconception showed up | `Struggled with` in the log. `NOTES.md` if it is likely to recur. |
| A preference was stated | `NOTES.md` (topic) or `learner.md` → Notes (cross-topic, then `LL learner sync`). |
| Before every reply that ends a step | `Next` in the log: the exact next step, concrete enough to resume cold. |

With checkpoints in place, a session that ends abruptly loses at most the current exchange.

## Close

Close when the learner says stop, when the session's goal is reached, or when you notice fatigue (answers getting shorter and sloppier). Offer to close rather than pushing on.

1. **Finish the log entry**: replace `(in progress)` with a session title and check every field is filled.
2. **Catch up**: anything from the checkpoint table that was missed (cards, depth map, pages, glossary).
3. **Sync**: `LL sync push <slug> --message "learnloop(<slug>): <what happened in ≤8 words>"`. Report a `warning` to the learner in one line.
4. **Hand-off**: tell the learner in 2–3 lines what they achieved, what's next, and when cards come due.

## Log entry format

```markdown
## <YYYY-MM-DD>: <session title, or "(in progress)">

- Covered: <subtopics, with rung reached>
- Gates: <subtopic: pass | partial | fail | skipped (reason) | paused>
- Struggled with: <specific misconceptions, in the learner's words if useful>
- Lesson pages: <lessons/… created, if any>
- Next: <the exact next step, concrete enough to resume cold>
```

## Writing review cards

A card trains *retrieval*, so it must make the learner produce something, not recognise it.

- One fact or idea per card. Split compound cards.
- Question in the explanation language, terms in the original.
- Prefer *why*, *when* and *what breaks* over *what is* once the subtopic is past `aware`.
- Set `tag` to the subtopic and `depth` to the rung the card tests.
- `apply` and `master` cards are small scenarios: "You have X and Y happens. What do you do?"
- The answer is short: what a good answer must contain, not an essay.

**When**: after a lesson is taught and its check question answered, add 1–2 basic cards (`aware`/`explain`) for what was shown, even if no gate follows (the learner may `skip` or pause). After a gate passes, add 2–4 cards at the gated rung. Never add cards for material that was never taught or checked: those become leeches.

Before adding, re-read each card against the lesson and the learner's answers. The answer must agree with what was taught. A wrong card is worse than none, because spaced repetition drills it in.

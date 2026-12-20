# Session lifecycle

Every learnloop session, whatever the skill, opens and closes the same way. The middle belongs to the skill.

## Open

1. `LL config show`. If not configured, run [ONBOARDING.md](ONBOARDING.md) first.
2. Read `learner.md`.
3. Resolve the topic (the skill says how), then `LL sync pull <slug>`. On a warning (e.g. a merge conflict), tell the learner and continue on the local copy.
4. Read the topic's `MISSION.md`, the newest 3 entries of `log.md`, `NOTES.md` and `glossary.md`. Skim `sources.md`.
5. Resolve the explanation language ([LANGUAGE.md](LANGUAGE.md)).
6. Greet with a **status line**: where we left off, current subtopic with current → target rung, cards due for this topic (`LL deck due <slug>`). If cards are due, offer a 2–3 minute warm-up with up to 3 of them before new material. Retrieval first primes the session and keeps storage strength growing.

## Close

Close when the learner says stop, when the session's goal is reached, or when you notice fatigue (answers getting shorter and sloppier). Offer to close rather than pushing on.

1. **Review cards**: add 2–5 cards with `LL deck add` for what was taught *and* gated this session. Card rules below.
2. **Depth map**: update `current` and `status` in `MISSION.md` for every subtopic gated this session.
3. **Log**: prepend an entry to `log.md` (format below).
4. **Glossary and notes**: add new terms to `glossary.md`. Put lasting learner preferences in `NOTES.md` (topic-specific) or `learner.md` → Notes (cross-topic; then `LL learner sync`).
5. **Sync**: `LL sync push <slug> --message "learnloop(<slug>): <what happened in ≤8 words>"`. Report a `warning` to the learner in one line.
6. **Hand-off**: tell the learner in 2–3 lines what they achieved, what's next, and when cards come due.

The session is closed when all six are done. A session that ends without the log entry and the sync loses its memory, and the next one starts from fog.

## Log entry format

```markdown
## <YYYY-MM-DD>: <session title>

- Covered: <subtopics, with rung reached>
- Gates: <subtopic: pass | partial | fail | skipped (reason)>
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

Only add cards for material the learner has actually passed a gate on. Cards for things they never understood become leeches.

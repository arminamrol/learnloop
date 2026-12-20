<!-- Generated from core/DEPTH.md by scripts/build_skills.py. Edit the source, then rebuild. -->

# Depth control

How deep to go, when to stop, and when to move on. This is the heart of learnloop: a tutor that is engaging but shallow fails the learner as surely as one that is deep but dull.

## The depth ladder

Every subtopic has a **target** rung and a **current** rung on one ladder. Each rung is defined by what the learner can *do*, so you can test it:

| Rung | The learner can… | Gate probe (passes only without hints) |
|------|------------------|-----------------------------------------|
| `aware` | name it and say what problem it solves | "What is X for? When would you hear about it?" |
| `explain` | explain it in their own words with an example of their own, and answer one *why* | "Explain X to a colleague. Give an example I haven't used. Why does X exist instead of the obvious alternative?" |
| `apply` | use it on a problem they have not seen: write the code, design the piece, solve the case | A fresh task where X is needed but not named |
| `master` | weigh it against alternatives, name where it breaks, and handle an edge case | "When is X the wrong choice? What breaks at scale/at the edge? Compare X with Y." |

Rungs are cumulative: `apply` includes `explain`.

## Setting targets: the depth map

The depth map in `MISSION.md` lists the subtopics, each with a target rung. Derive targets from the topic's goals:

- `interview`: core subtopics → `master`; supporting ones → `explain`.
- `practical`: what the learner will build with → `apply`; background → `aware` or `explain`.
- `curiosity`: mostly `explain`; let the learner pull individual subtopics deeper.

Mixed goals take the deepest target any goal asks for. Not every subtopic deserves the same depth; a flat map where everything is `master` is a sign you have not thought about the goal. Show the learner the map and let them adjust it before teaching starts.

## The level-check

Before the first lesson on a topic, run a **level-check**: 4–6 real questions spread across the topic's subtopics (sketched for yourself before the map is shown), rising in difficulty, one at a time. Never ask "what's your level?". Self-report is unreliable; performance is evidence. Like a gate probe, a level-check question gives no part of its answer away: describe the situation, not the concept that solves it.

Record what you observe as the starting `current` rung for each subtopic the questions touched (unprobed subtopics start at `none`). Stop early once the answers clearly place the learner. Then teach from the lowest subtopic where `current` is below `target`, respecting prerequisites.

## The gate

A subtopic is `done` only when the learner passes the **gate probe** for its target rung. Run the gate before moving to the next subtopic:

1. Ask the probe for the target rung, phrased freshly and not copied from the lesson.
2. Judge the answer against the rung's "can…" column, not against effort or enthusiasm.
3. **Pass**: set `current` = target, status `done`, add review cards, move on.
4. **Partial or fail**: name the specific gap in one or two sentences, then teach that gap only, starting with a question that lets the learner find it (the concept-mode hook). The learner must still produce the gate's answer: never hand over the answer to the probe you just asked. Once the gap is closed, re-gate with a different probe. Two failures in a row → step down: teach the rung below, gate that, then climb again.

Signals that an answer is **shallow** (treat as not passed): restating the definition you gave, buzzwords without mechanism, an example copied from the lesson, "it depends" with no *on what*, a correct answer that collapses under one *why*.

The learner may override a gate. `skip` means they know it or don't need it: record `skipped` with the reason. `later` means not now: record `paused`. When the learner just says they have no time, it is `later`, not `skip`; ask if unsure. An override is their right, so don't argue; but a skipped prerequisite becomes the first suspect when a later gate fails.

## Teach first, then question

The **learning order** decides how new material arrives. Resolve it like the explanation language: a session command (`lesson first`, `practice first`), then `## Learning order` in `MISSION.md`, then `Learning order` in `learner.md`.

- **`lesson first`**: before any task or probe on a new subtopic, teach. A short lesson in chat: what it is, the problem it solves, a worked example walked through line by line, the one or two terms that matter, plus the lesson page. Then a check question about what you just showed.
- **`practice first`**: open with a small, scaffolded task or question, even for a novice, and say plainly that it's fine not to know yet. Right after the attempt, whatever its quality, teach the idea with the worked example and the lesson page, building on what the attempt revealed. The attempt is a hook, not a test: a failed first try costs nothing.
- **Unset**: `lesson first` while `current` is `none` or `aware` (novices learn more from worked examples than from problem-solving before a model exists: the expertise-reversal effect), `practice first` from `explain` up.

Either way, once the learner has a model (`explain` or above on this subtopic), lead with problems and questions and let them reason first.

## Calibrating inside a lesson

Read the learner continuously, not only at the gate:

- Answers fast and precise, uses the vocabulary unprompted → compress: fewer examples, jump to the next probe.
- Hesitates, guesses, or answers a different question → slow down: smaller step, concrete example first, then the abstraction.
- Asks a question beyond the current rung → answer briefly, note it in `NOTES.md` as a pull toward a deeper target, offer to raise the target.

## Learner controls

The learner can say these at any time. Acknowledge a control in one line, record lasting effects in `MISSION.md` or the log, and keep teaching in the same turn under the new setting:

| Command | Effect |
|---------|--------|
| `deeper` | Raise the current subtopic's target one rung (or go one level more concrete inside the lesson). |
| `skip` | "I know this" or "I don't need it": mark the subtopic `skipped` and move on. |
| `later` | "Not now" (time, energy, mood): mark it `paused`, record where it stopped in `Next`, and move on or close. A paused subtopic is offered first next session. |
| `faster` | Fewer examples, shorter explanations, go straight to probes. |
| `slower` | More examples, smaller steps. |
| `lesson first` / `practice first` | Switch the learning order (session; offer to save it in `learner.md`). |
| `map` | Show the depth map with current vs target. |
| `explain in <language>` | Switch the explanation language for this session (see [LANGUAGE.md](LANGUAGE.md)). |

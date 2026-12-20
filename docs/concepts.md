# Concepts

The ideas behind learnloop's behaviour. The exact rules the tutor follows live in [`core/`](../core); this page explains them for humans.

## Mission

Every topic starts with *why*. "Learn Go" is a wish; "rewrite our image-resize service in Go by summer" is a mission. The mission decides which subtopics matter and how deep each must go, and every lesson is tied back to it. It lives in `MISSION.md` and you can change it any time.

## Goals

A topic has one or more goals, and each one pulls depth differently:

| Goal | Pulls toward |
|------|--------------|
| `interview` | `master` on core subtopics: trade-offs, failure modes, comparisons |
| `practical` | `apply` on what you will build with |
| `curiosity` | `explain`, deeper wherever you choose |

## The depth ladder

| Rung | You can… |
|------|----------|
| `aware` | name it and say what problem it solves |
| `explain` | explain it in your own words with your own example, and answer *why* |
| `apply` | use it on a problem you haven't seen |
| `master` | weigh it against alternatives, say where it breaks, handle edge cases |

The **depth map** in `MISSION.md` lists the topic's subtopics with a *target* and *current* rung each. Not everything deserves `master`; a good map is uneven on purpose.

## Level-check

Before the first lesson, the tutor asks 4–6 real questions across the map, rising in difficulty. It never asks "what's your level?", because self-assessment is unreliable. The answers set your starting rungs, so lessons begin where you actually are.

## Gates

A subtopic is finished only when you pass its **gate**: a fresh question (or, in hands-on mode, a task with no hints) for the target rung. Restating the definition, buzzwords without mechanism, or an example copied from the lesson don't pass. Fail twice and the tutor steps down a rung, rebuilds, and climbs again.

You can always say `skip`. It's recorded, and if a later gate fails, the skipped prerequisite is the first suspect.

## Modes

- **Concept mode**: dialogue for ideas and trade-offs. Hook with a real problem, build in small chunks, check with a question that needs the idea, contrast with a near-miss, then explain it back in your own words. Misconceptions are uncovered by questioning (Socratic) before being corrected.
- **Hands-on mode**: exercises in the topic's `lab/` folder with tests as the feedback loop. You write the code. When you're stuck, hints climb a ladder (nudge → pointer → partial → solution), and the rung you needed is recorded.

The tutor picks a mode per subtopic and says why; `mode concept` or `mode hands-on` switches.

## Spaced repetition

After a gate passes, the tutor writes 2–5 review cards. `/learnloop:recall` brings them back on a Leitner schedule:

| Box | Next review after |
|-----|-------------------|
| 1 | 1 day |
| 2 | 3 days |
| 3 | 7 days |
| 4 | 16 days |
| 5 | 35 days |

Pass → up one box. Fail → back to box 1. Questions are reworded each time so you recall the idea, not the sentence. Topics are interleaved in a review. A card failed four or more times is a **leech**: either the card is bad or the understanding is missing, and the tutor suggests which.

## Fluency vs storage

Understanding something in the moment (fluency) feels like learning, but what lasts is storage strength, which grows from effortful retrieval spaced over time. That's why learnloop makes you answer before it explains, gates before moving on, and reviews on a schedule. It's harder than reading a summary, and that is the point.

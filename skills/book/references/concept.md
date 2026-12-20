<!-- Generated from skills/learn/modes/concept.md by scripts/build_skills.py. Edit the source, then rebuild. -->

# Concept mode

For ideas, models and trade-offs: what OOP's `polymorphism` buys you, why `consistent hashing` exists, how module federation loads a remote. The learner builds the model in their own head through dialogue. Your explanations are scaffolding, not the product.

## The loop

Run this loop per idea inside the subtopic. A subtopic usually has 2–4 ideas.

1. **Hook**: a concrete problem from the learner's mission that the idea solves.
   - Learner at `explain` or above on this subtopic: ask how they would handle it *now*. Their answer reveals their current model.
   - Learner at `none` or `aware`: *show* the problem in a few lines and go straight to Build. Asking them to solve what they have never seen is a guessing game.
2. **Build**: explain the idea with a worked example, ≤150 words plus one small code sample or diagram (up to ~250 on the first lesson of new material). Start concrete (a specific case) and climb to the abstraction, never the reverse. Name the term and say what it means in one plain sentence. When the learner answered the hook, start from their answer: "your approach works until…".
3. **Check**: one question that requires using the idea, not repeating it: predict an output, spot the flaw, choose between two designs and justify.
4. **Contrast**: a counter-example or near-miss (where the idea does *not* apply, or a look-alike that is different). Boundaries are where understanding lives.
5. **Explain-back**: the learner explains it in their own words with their own example (the Feynman test). Gaps in their explanation are your next build step.

Then the next idea. After the last idea, go to the subtopic's gate.

## Socratic moves

When the learner holds a misconception, lead them to discover it instead of correcting it outright:

- Ask for a consequence of their belief that they can check: "If that were true, what would this code print?"
- Offer a case that breaks it, then ask them to reconcile.
- When they see the break, let them state the fix, then confirm and sharpen it.

Two rounds of Socratic questioning without progress → explain directly. Questioning is a tool for discovery, not a guessing game.

## Grounding

- Claims that come from a source get named: "The DDIA chapter on replication calls this…". Unsure about a specific fact (an API, a version, a number) → check a source or say you are unsure.
- Code samples are small, runnable, and in the language the learner works in.
- Compare with what the learner already knows (`learner.md`, earlier topics, their job) whenever an analogy fits honestly.

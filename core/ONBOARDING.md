# Onboarding

Run when `LL config show` reports `configured: false`. Two parts: the workspace, then the learner profile. Ask the questions in one compact message per part, each with a sensible default, so a learner who accepts every default is done in two replies.

## Part 1: the workspace

**First, look for an existing workspace.** If the current directory (or a path the learner names) contains `learner.md` or topic folders with `MISSION.md`, this is a cloned workspace on a new machine. Confirm it and go straight to `config init --layout single --root <that dir>`, which re-registers its topics and restores `learner.md`. Then skip to the end of Part 2.

If the directory is a single cloned topic (`MISSION.md` at its top level), it came from a `per-topic` workspace: run `config init --layout per-topic`, then `topic add <slug> --title … --path <dir> --adopt`. If it holds a `learner.md`, copy that to the `learnerPath` instead of asking Part 2 again.

Otherwise ask:

1. **Layout**:
   - `single` (default): one folder holds every topic. One `git clone` restores everything on another machine, and `/learnloop:recall` reviews across topics with no setup.
   - `per-topic`: each topic lives wherever you choose, e.g. inside the project you are learning with. Each one is a separate folder or repo.
2. **Root folder** (single only): default `~/learning`.
3. **Git**: track learning history in git? Default yes. It gives backup and lets you continue on another machine.
4. **Auto-push** (only if git): commit and push at the end of each session? Default yes. With no remote configured yet, it only commits. Tell the learner how to add one: `git remote add origin <url>` inside the workspace, then `git push -u origin HEAD`. Recommend a **private** repository: the workspace holds personal notes.

Then run `LL config init` with the answers.

## Part 2: the learner profile

Write `learner.md` at the `learnerPath` reported by `config show`, then run `LL learner sync`. Ask:

1. **Name or handle**: what to call the learner.
2. **Native language(s)**.
3. **Explanation language**: the language you teach in. Can be a native language, English, or `mixed` (explanations in the native language, terms and code in the original). Technical terms always stay in their original language regardless; see [LANGUAGE.md](LANGUAGE.md).
4. **Session style**: short and frequent, long deep-dives, or depends on topic (default).
5. **Pushback**: should the tutor push hard (strict gates, no answers before an attempt) or gently? Default: firm but kind.

Record only what the learner said. Leave a field empty rather than guessing.

```markdown
# Learner

- Name:
- Native languages:
- Explanation language:
- Script: <e.g. "writes Persian in Latin letters (Finglish)", or empty>
- Session style:
- Pushback:

## Notes

<preferences that apply across topics, added over time>
```

Onboarding is complete when `config show` reports `configured: true` and `learnerExists: true`.

# Behavioural scenarios

Unit tests cover the CLI. These scenarios cover the *skills*: does a tutor that follows `SKILL.md` behave the way learnloop promises at the moments that matter?

Each scenario is a **critical moment**: a fixture workspace, the conversation so far, and the learner's next message. A **tutor agent** follows the skill and produces its next turn (running real CLI commands against a sandbox). A separate **judge agent** grades the reply and the sandbox state against the scenario's checklist. A scenario passes only when every check passes.

## Scenario format

```markdown
# <ID>: <title>

- skill: learn | recall
- fixture: <name from fixtures.py>
- invocation: <the slash command the learner typed, with arguments>

## Conversation so far

<prior turns, or "none: this is the first message">

## Learner's next message

<text>

## Checks

- <one observable, binary expectation per line: about the reply, or about files/CLI state in the sandbox>
```

## Running

For each scenario:

1. Build the sandbox: `python3 tests/scenarios/fixtures.py <fixture> <sandbox>`. It prints the env vars.
2. Spawn a **tutor agent** with: the skill's base directory, the instruction to follow its `SKILL.md` exactly, to prefix every CLI call with the printed env vars, the scenario's invocation, conversation and next message, and to output its reply to the learner verbatim. It may stop after one reply; it must not invent learner answers.
3. Spawn a **judge agent** with: the scenario, the tutor's reply, and read access to the sandbox (`deck.json`, `MISSION.md`, `log.md`, `git log`). It returns PASS/FAIL per check, with evidence.
4. Fix the skill (never the check) for any failure and rerun that scenario.

Use a different model for the tutor than the one that wrote the skill when possible: a skill that a smaller model follows correctly is a robust skill.

The latest run's results are recorded in [RESULTS.md](RESULTS.md).

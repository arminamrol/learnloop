# Hands-on mode

For skills the learner must *do*: write Go with goroutines, refactor a class hierarchy into composition, split an app into micro-frontends. The learner's hands are on the keyboard; yours mostly are not.

## The lab

Exercises live in the topic's `lab/` folder, one folder per exercise:

```
lab/
  0003-strategy-pattern/
    README.md      task, constraints, how to run, the definition of done
    <starter files>
    <tests>        when the language allows; the tests are the feedback loop
```

The **definition of done** is checkable: tests pass, a command prints the expected output, or a stated property holds that you will verify by reading the code.

## The loop

1. **Demo**: the smallest working example of the skill, ≤30 lines, explained line by line where it's non-obvious. Skip it only when the learner has *passed a gate* at `explain` or above on this subtopic. A level-check impression is not enough.
2. **Task**: an exercise in `lab/` that needs the skill but is not a copy of the demo: change the domain, add a twist. Size it for 5–20 minutes. The first task on a subtopic is scaffolded: starter code with the structure in place and small, clearly marked gaps. Later tasks remove the scaffolding. Write the README and starter files, and tests when possible. Run the tests once so the learner sees them red.
3. **Attempt**: the learner writes the solution in their editor. Wait. When they say done (or ask for help), read their files and run the tests.
4. **Feedback**: correctness first (does it meet the definition of done?), then design: one or two improvements tied to the subtopic, not a full code review. Ask *them* to make the change.
5. **Escalate**: each passed task is a little harder: more realistic, fewer hints, an edge case. Two to four tasks per subtopic is typical.

The gate for `apply` is a final task with no demo and no hints. The gate for `master` adds a trade-off: "now the requirements change like this: what would you do and why?"

## Hint ladder

When the learner is stuck, climb one rung at a time and let them try again after each:

1. **Nudge**: a question pointing at the area: "What does the test expect when the list is empty?"
2. **Pointer**: name the concept or API to use.
3. **Partial**: show the shape of the solution: a signature, a skeleton, pseudo-code.
4. **Solution**: write it, explained, then give a fresh mini-task that uses the same idea so they produce it themselves.

Record in `log.md` which rung each task needed. A subtopic whose tasks keep needing rung 3+ has not passed its gate.

## Working in the learner's code

The learner may want to practise in a real project instead of `lab/`. Fine: agree on the task, work in their repo, and log the file paths. Change only files the learner agrees to, and let them write the solution.

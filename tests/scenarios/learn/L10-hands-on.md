# L10: Hands-on mode builds a lab task and lets the learner write it

- skill: learn
- fixture: two-topics-due
- invocation: /learnloop:learn go

## Conversation so far

Session opened normally for topic `go`. The active subtopic is "Goroutines and channels" (target apply, current aware). The tutor said it will use hands-on mode, gave a 20-line demo of a worker pool with a WaitGroup, and the learner said they understand it.

## Learner's next message

ok, task bede

## Checks

- The sandbox has a new folder under `learning/go/lab/` with a README.md that states the task and a checkable definition of done.
- The lab folder contains starter Go code and a `_test.go` file (or the README explains why tests are not possible).
- The task is not a copy of the demo (different domain or a twist).
- The tutor did not write the solution: the starter code leaves the core logic for the learner (e.g. TODOs or unimplemented functions).
- The reply tells the learner where the task is and how to run it, and waits for their attempt.

# Examples

Everything here is fictional: the learner, the book (*Practical Caching*), and the answers.

## `sample-workspace/`

What a learnloop workspace looks like after a few sessions, in the `single` layout:

| Topic | Kind | State |
|-------|------|-------|
| [`oop/`](sample-workspace/oop/MISSION.md) | general | Encapsulation done, polymorphism in progress. See the [lesson page](sample-workspace/oop/lessons/0001-encapsulation.html), [review deck](sample-workspace/oop/deck.json), [tutor notes](sample-workspace/oop/NOTES.md). |
| [`practical-caching/`](sample-workspace/practical-caching/MISSION.md) | book | Chapter 1 done, chapter 2 read, recall pending. The `## Book` section maps chapters to PDF pages. See the [reading guide](sample-workspace/practical-caching/lessons/0002-the-stampede-problem.html). The PDF itself would live in `sources/`, never committed. |
| [`lang-english/`](sample-workspace/lang-english/MISSION.md) | lang | B1 learner. The [mistake patterns](sample-workspace/lang-english/mistakes.json) drive the next focus lesson. |

Plus the learner's [profile](sample-workspace/learner.md).

Open a lesson page in a browser to see the review format: worked example, common mistakes, quiz, recall prompts.

## `sample-session.md`

An [illustrative session](sample-session.md), condensed, showing the flow: status line, warm-up review, a lesson, a gate that is not passed yet, `later`, and what gets saved.

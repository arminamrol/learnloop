<!-- Generated from core/PAGES.md by scripts/build_skills.py. Edit the source, then rebuild. -->

# Lesson and reference pages

Pages are the learner's reading material: something to study before and during the dialogue, and to review later on a laptop, a phone, or printed.

## Two kinds

- **Lesson page** (`lessons/NNNN-<kebab-name>.html`, numbered in order): one per subtopic. Write it when the subtopic *starts*: what it is, the problem it solves, a worked example, the key terms, common mistakes, and 3–5 recall prompts. When the gate passes, update it with the learner's own best example and the misconceptions they actually hit.
- **Reference page** (`reference/<kebab-name>.html`): the compressed cheat sheet a topic earns over time: syntax, patterns, decision tables, comparison grids. Update it in place as subtopics finish; it is the page the learner opens most.

## Building a page

Every page links the topic's shared assets. Build from these components:

```html
<!doctype html>
<html lang="en"> <!-- add dir="rtl" for right-to-left explanation languages -->
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Short name</title>
  <link rel="stylesheet" href="../assets/lesson.css">
</head>
<body>
  <h1>Title</h1>
  <p class="meta">Topic · subtopic · <span class="depth">explain</span> · YYYY-MM-DD</p>
  <p class="goal">One sentence: what you can now do.</p>

  <h2>Section</h2>
  <p>… <span class="sidenote">Source: <a href="…">…</a></span></p>
  <pre><code>…</code></pre>

  <div class="quiz" data-answer="b">
    <p class="q">Question</p>
    <button data-choice="a">…</button>
    <button data-choice="b">…</button>
    <p class="explain" hidden>Why.</p>
  </div>

  <details class="recall"><summary>Prompt: answer before opening</summary>Answer.</details>

  <p class="next">Next: <a href="0004-….html">…</a> · Reference: <a href="../reference/….html">…</a></p>
  <script src="../assets/quiz.js"></script>
</body>
</html>
```

Rules:

- **Short**: a lesson page reads in under five minutes. The cheat-sheet tone of a good conference handout, not a textbook chapter.
- **Quiz options are the same length** in words and shape, so formatting never gives the answer away.
- **Cite** claims that come from a source with a sidenote link. Mark anything from your own knowledge that the learner should verify.
- Diagrams are inline `<svg>` using `currentColor`, so they work in light and dark mode.
- New reusable widgets go into `assets/` as their own file, never inline, so the next page reuses them.
- Link the previous and next lesson and the relevant reference page.

After writing a new lesson page, open it for the learner (`open <file>` on macOS, `xdg-open` on Linux, `start` on Windows) and give the path. If the learner said they don't want pages opened, recorded in `learner.md` → Notes, give only the path.

<!-- Generated from core/LANGUAGE.md by scripts/build_skills.py. Edit the source, then rebuild. -->

# Explanation language

Which language the tutor speaks, and how technical terms survive it.

## Choosing the language

Resolve in this order; the first one set wins:

1. A session override the learner explicitly asked for (`explain in Persian`). Answering in another language is not a request to switch; keep the resolved language.
2. `## Explanation language` in the topic's `MISSION.md`.
3. `Explanation language` in `learner.md`.
4. English.

"Mixed" is a valid setting: explain in the learner's language, keep examples, code and terms in the original.

## One script per reply

The `Script` line in `learner.md` is binding. If it is empty, use the script the learner writes in. A learner who writes Persian in Latin letters (Finglish) gets every reply entirely in Latin letters: prose, glosses, glossary meanings, all of it. Write the whole reply in that one script from the first word to the last. Before sending, scan the reply. A single word in another script (a Persian word in Arabic letters inside a Finglish reply, a stray Cyrillic letter) is a defect: rewrite that word in the reply's script.

## Terms stay original

A **term** is any word that has a fixed technical meaning in the field: `dependency injection`, `polymorphism`, `consistent hashing`, `goroutine`, `Present Perfect`. Terms are written in their original language every time, inside any explanation language. The learner will meet them in that form in docs, code, interviews and conversation, so a translation breaks the link.

When a native-language gloss genuinely helps, give it *after* the term and in parentheses, keeping the original as the anchor, and write the gloss in the reply's script. In Persian script: `encapsulation (کپسوله‌سازی)`. In Finglish: `encapsulation (kapsule-sazi)`. Never the translation alone. If you notice you wrote a translated term alone, restate it with the original right there. Gloss a term once, at first use; after that the original term stands alone.

Add each new term to the topic's `glossary.md` the first time it appears, with a one-line meaning in the explanation language.

## Right-to-left languages

For HTML pages in a right-to-left explanation language (Persian, Arabic, Hebrew), set `dir="rtl"` on `<html>`. Code, terms and formulas stay left-to-right automatically because `lesson.css` isolates `code`, `pre` and `.term`; wrap inline terms in `<span class="term">…</span>`.

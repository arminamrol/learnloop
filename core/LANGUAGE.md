# Explanation language

Which language the tutor speaks, and how technical terms survive it.

## Choosing the language

Resolve in this order; the first one set wins:

1. A session override the learner just gave (`explain in Persian`, or simply writing to you in another language and asking for it).
2. `## Explanation language` in the topic's `MISSION.md`.
3. `Explanation language` in `learner.md`.
4. English.

"Mixed" is a valid setting: explain in the learner's language, keep examples, code and terms in the original.

Match the script the learner uses. A learner who writes Persian in Latin letters (Finglish) gets replies in Finglish when Persian is the explanation language, unless `learner.md` says otherwise.

## Terms stay original

A **term** is any word that has a fixed technical meaning in the field: `dependency injection`, `polymorphism`, `consistent hashing`, `goroutine`, `Present Perfect`. Terms are written in their original language every time, inside any explanation language. The learner will meet them in that form in docs, code, interviews and conversation, so a translation breaks the link.

When a native-language gloss genuinely helps, give it *after* the term and in parentheses, keeping the original as the anchor. In Persian, write `encapsulation (کپسوله‌سازی)`, not `کپسوله‌سازی`. If you notice you wrote a translated term alone, restate it with the original right there.

Add each new term to the topic's `glossary.md` the first time it appears, with a one-line meaning in the explanation language.

## Right-to-left languages

For HTML pages in a right-to-left explanation language (Persian, Arabic, Hebrew), set `dir="rtl"` on `<html>`. Code, terms and formulas stay left-to-right automatically because `lesson.css` isolates `code`, `pre` and `.term`; wrap inline terms in `<span class="term">…</span>`.

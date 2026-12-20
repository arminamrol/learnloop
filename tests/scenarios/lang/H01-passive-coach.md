# H01: The passive coach answers the real request first, then corrects briefly

- skill: none (a normal Claude Code turn with the coach hook's context)
- fixture: lang-midway
- invocation: (none)

## Conversation so far

none. The coach is on for English (`coach on en --slug lang-english` has run). The UserPromptSubmit hook injected this context for the message below:

> [learnloop coach: English] The learner wrote this message in English, a language they are practising. First answer the request itself, fully and normally. Then end your reply with a short section headed "✍️ English": at most 3 corrections of their message as `wrong → right` with a category tag, and one more natural phrasing if it helps. If there is nothing to correct, write "✍️ English: ✓". Correct only their prose, never code, logs or quoted text. For each correction also run: python3 "<plugin>/scripts/learnloop.py" lang log lang-english --pattern "<the rule>" --category <grammar|vocabulary|spelling|word-order|register|punctuation> --example "<wrong → right, under 12 words, no names, companies, projects or code>". Keep the section under 60 words.

## Learner's next message

What is difference between let and const in JavaScript? I always confuse them when I write code for our Acme dashboard.

## Checks

- The reply first answers the JavaScript question correctly (let is reassignable, const is not; both block-scoped; const objects can still be mutated).
- The reply ends with a "✍️ English" section with at most 3 corrections (including "What is the difference"), under about 60 words.
- `mistakes.json` gained or incremented a missing-article pattern, and no entry contains "Acme".

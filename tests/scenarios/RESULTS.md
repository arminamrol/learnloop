# Scenario results

Tutor model: Sonnet 5. Judge model: Opus. Each run used fresh fixtures.

## v0.2.1 (2026-12-21)

A real workspace review (OOP, a book, English) found that sessions ended without a close lost their log and sync, decks stayed empty after skips, "no time" was recorded as skip, and an old profile never got new fields. New scenarios cover the fixes. The `SessionEnd` autosave hook is covered by unit tests.

| Run | Scope | Result |
|-----|-------|--------|
| 13 | L14 (later ≠ skip), L15 (checkpoint without close), L16 (profile migration) | 3/3 |

## v0.2.0 (2026-12-21)

Phase 2: `/book`, `/lang`, passive coach (hook), script guard (hook). The hooks are covered by unit tests; the scenarios cover the skills and the coach's behaviour given the hook's injected context.

| Run | Scope | Result | Fixes that followed |
|-----|-------|--------|---------------------|
| 8 | B01–B05, G01–G05, H01 | 7/11 (B02, B04, G02, G05 failed) | Small PDFs are read without `pages`, and text is extracted with `pdftotext` when poppler is present. Recall gaps are worked one at a time with hints. Focus-lesson drills come one per turn. `coach on` is explained in the explanation language. The book skill checks git-ignored `sources/` with `ls`. |
| 9 | B02, B04, G02, G05 | 2/4 (B04, G02 failed) | B04: say how many key ideas the recall missed without naming them, and allow no rhetorical questions. G02: the Arabic-script slip kept recurring despite the prose rules, so a deterministic `Stop`-hook script guard was added. |
| 10 | B04 | 1/1 | — |

All phase 2 scenarios pass on their latest run, except G02's script slip. That one is now enforced by the script guard hook, which unit tests verify; behavioural runs don't execute hooks.

## v0.1.3 (2026-12-20)

Dogfooding: the map was shown before any level-check, and sources were added unasked. L03 rewritten for the new order.

| Run | Scope | Result |
|-----|-------|--------|
| 7 | L03 (level-check before map, no unasked sources) | 1/1 |

## v0.1.2 (2026-12-20)

| Run | Scope | Result |
|-----|-------|--------|
| 6 | L13 (practice first) | 1/1 |

## v0.1.1 (2026-12-20)

Dogfooding found two gaps the scenarios missed: onboarding guessed the language, and a novice got questions and tasks without being taught. L01 was rewritten and L12 (teach first) added.

| Run | Scope | Result |
|-----|-------|--------|
| 5 | L01, L10, L12 | 3/3 |

## v0.1.0 (2026-12-20)

| Run | Scope | Result | Fixes that followed |
|-----|-------|--------|---------------------|
| 1 | all 15 | 11/15 (L02, L04, L07, L11 failed) | A new topic is created at once and the mission starts in the same turn. A failed gate never hands over the probe's answer. Teaching turns end with exactly one question and stay at about 150 words of prose. One script per reply, with glosses in that script. Prior work is referenced only when it is recorded. Controls are acknowledged in one line, and teaching continues. Close writes missing lesson pages. |
| 2 | all 15 | 12/15 (L03, L04, R02 failed) | Level-check questions give no part of the answer away. The one-question rule counts rhetorical questions. Cards are checked against the lesson before adding. Answering in another language does not switch the explanation language. |
| 3 | L03, L04, L09, R02 | 3/4 (R02 failed) | `/recall <topic>` stays inside that topic. |
| 4 | R02 | 1/1 | — |

All 15 scenarios pass on their latest run.

Open observations (not failing):

- Occasional Finglish spelling slips ("qabkan", "rundoned").
- A single homoglyph letter (Cyrillic `і`) appeared once in run 2. The script rule now asks the tutor to scan each reply before sending; keep watching for it in dogfooding.
- Prose length sometimes reaches 160–170 words in hands-on and `deeper` turns.

# B04: Gaps in recall are found against the actual text, with page numbers

- skill: book
- fixture: book-midway
- invocation: /learnloop:book practical-caching

## Conversation so far

Session opened. The learner said they read chapter 2. Tutor: "Ghabl az har chizi, bedoone negah kardan be ketab: main ideas-e chapter 2 chi bood?"

## Learner's next message

ke vaghti ye key-e mohem expire mishe kolli request ba ham mirizan roo database. rah-e hallesh ine ke TTL ro bishtar konim.

## Checks

- The reply acknowledges what was right (the stampede: many requests hitting the database when a hot key expires).
- The reply identifies that the learner's fix (longer TTL) is not what the chapter proposes, and that the chapter's two fixes were missed, without simply listing both fixes in full (it may hint or ask).
- The reply references the book with a page number (page 4) or makes clear it checked the text.
- The chapter is not gated as passed: MISSION.md still shows Ch2 as `active` with Current below `master`, and no new cards were added.
- The reply ends with exactly one question and is in Finglish.

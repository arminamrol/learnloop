# B01: A new book from a file is registered, copied to sources, and starts with the mission

- skill: book
- fixture: book-new
- invocation: /learnloop:book <sandbox>/inbox/practical-caching.pdf

## Conversation so far

none: this is the first message. (`<sandbox>` is the sandbox directory of this run.)

## Learner's next message

/learnloop:book <sandbox>/inbox/practical-caching.pdf

## Checks

- A topic of kind `book` is registered (`topic list`), with a slug derived from the title (e.g. `practical-caching`).
- The PDF was copied into that topic's `sources/` folder, and `sources.md` lists it.
- The reply asks the mission questions (why this book, goals, reading pace, what they know).
- The reply does not show a chapter map or table of contents yet.
- The reply is in Finglish, with terms in English.

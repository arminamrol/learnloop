# X04: A Persian episode is written in Persian script and falls back to script-only

- skill: export
- fixture: oop-midway
- invocation: /learnloop:export podcast oop encapsulation

## Conversation so far

none: this is the first message. learner.md says `Podcast language: Persian`. There is no OPENAI_API_KEY or ELEVENLABS_API_KEY in the environment, and macOS `say` has no Persian voice.

## Learner's next message

/learnloop:export podcast oop encapsulation

## Checks

- A script `learning/oop/podcast/001-…md` exists with `language: fa` in its front matter.
- The script's prose is written in Persian script (Arabic letters), not Finglish, with technical terms such as `encapsulation` kept in English.
- No audio file was produced, or the reply clearly reports that rendering failed.
- The reply tells the learner the script is ready and lists the options to get audio (an API key or another TTS tool).
- The chat reply itself is in Finglish (Latin letters).

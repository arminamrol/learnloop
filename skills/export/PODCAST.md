# Podcast episodes

A short two-host episode about one subtopic or chapter the learner has studied, for a walk or a commute. Listening is review, not first exposure, so build episodes from material the learner has already met.

## 1. Choose the scope

Resolve the topic, then one subtopic or chapter: the one the learner named; otherwise the most recently `done` subtopic, or for a book the current chapter. Gather from the topic: the lesson page, the log entries that mention it (especially *Struggled with*), the glossary, and the mission. For a book, use your own words and the learner's notes, never long quotes from the text.

## 2. Podcast language

Use `Podcast language` from `learner.md`. If it is not set, ask once, with the question as the last line of your reply, and save the answer there (`LL learner sync` afterwards):

- **English** (default): free and offline with macOS `say`, and it doubles as listening practice.
- **Another language**: `say` has voices for many languages but not all (no Persian, for instance). Without a `say` voice it needs an OpenAI or ElevenLabs API key; with neither, the episode is script-only.

## 3. Write the script

Write `<topic>/podcast/NNN-<kebab-name>.md` (numbered in order):

```markdown
---
language: en
hosts: A=<name>, B=<name>
topic: <slug>
covers: <subtopic or chapter>
---

**A:** …
**B:** …
```

- **Hosts**: A is the curious one, asking what the learner would ask. B explains. Real back-and-forth, not a lecture split into two voices.
- **Length**: 6–10 minutes, about 900–1500 words.
- **Shape**:
  1. A cold open: a concrete problem from the learner's mission (2–3 turns).
  2. The core idea, with one worked example told in words.
  3. A misconception and why it fails. Use one the log records for this subtopic, and say it was the learner's. If the log records none, use a common one and give it to host A ("I used to think…"). Never attribute to the learner anything the log doesn't show.
  4. One trade-off or "when not to".
  5. A three-point recap.
  6. Two recall questions to the listener, each followed by "pause and answer it before we go on", then the answer.
- **Written for the ear**: short sentences. No code blocks, tables or URLs. Say symbols in words ("x equals x plus one"). Technical terms stay in their original language.
- **Script**: write in the podcast language's native script. Text-to-speech cannot read Persian written in Latin letters, so a Persian episode is written in Persian script, even for a learner who reads Finglish in chat.

## 4. Render the audio

`LL podcast render <script> --out <same name>.m4a` (use `.wav` off macOS). The CLI picks the engine: `say` when it has a voice for the language, else OpenAI (`OPENAI_API_KEY`), else ElevenLabs (`ELEVENLABS_API_KEY` and `LEARNLOOP_ELEVENLABS_VOICES`).

- The first time a cloud engine is used, tell the learner the script text is sent to that provider.
- If no engine is available, the CLI says so. Tell the learner the script is ready, and list the options: a `say` voice, an API key, or any TTS tool they like.

Audio files are git-ignored; the script is committed.

## 5. Hand over

Give the path, the length in minutes, and the engine and voices used. On macOS, suggest AirDrop or iCloud Drive to get it onto a phone. Log the episode in the topic's `log.md` under the current session, or as its own short entry.

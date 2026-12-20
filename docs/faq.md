# FAQ

**Which topics work?**
Anything you can learn through conversation and practice: programming concepts, languages and frameworks, architecture, books, human languages. Purely physical skills work less well, since the tutor can't watch you.

**How is this different from asking Claude to explain something?**
State and standards. learnloop remembers what you know, decides how deep each part should go for your goal, doesn't move on until you pass a gate, and schedules reviews. A plain chat does none of these.

**The tutor won't move on. Can I force it?**
Say `skip`. It's your call; the tutor records it and moves on.

**Can I learn in my own language?**
Yes. Set the explanation language in `learner.md`, per topic in `MISSION.md`, or say `explain in <language>`. Technical terms always stay in their original form.

**Where are my files? Can I edit them?**
In your workspace folder (default `~/learning`). Markdown files are meant to be read and edited. Leave `deck.json` and `config.json` to the CLI.

**Does anything leave my machine?**
Only what Claude Code itself sends to the model, plus git pushes to the remote *you* configure. Nothing else.

**Can it read my book?**
Yes, if you give it the file. PDFs are read page by page (large PDFs need poppler installed); EPUBs are converted to text with `LL book extract`. Without a file, the tutor works from your recall and asks you for the table of contents instead of guessing it.

**Does the language coach read all my messages?**
The hook only checks whether a message looks like the coached language. When it does, Claude adds corrections to that answer and logs the rule you broke plus a short anonymised example. Your messages themselves are never stored.

**Why is my podcast script-only?**
`say` has no voice for that language (macOS has none for Persian, for example) and no API key is set. Set `OPENAI_API_KEY`, or use the script with any text-to-speech tool you like.

**Will Anki and `/recall` fight over my reviews?**
They keep separate schedules. Pick one place to review each topic: Anki on the phone and `/recall` at the desk works well.

**Do I need Python?**
Yes, `python3` 3.8+ with the standard library only. It's preinstalled on macOS and most Linux distributions.

**How do I uninstall?**
`/plugin uninstall learnloop`. Your workspace and `~/.config/learnloop` stay until you delete them.

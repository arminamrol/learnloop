# Configuration

## Layouts

Chosen on first run:

- **`single`** (default): one root folder holds every topic. One git repository, one clone to restore everything, and cross-topic review works out of the box.
- **`per-topic`**: each topic lives at a path you choose, for example inside the project you are learning with. With git enabled, each topic folder becomes its own repository.

To change layout later, move the folders yourself and re-run setup (`config init --force`). A migration command is planned.

## Settings

Change with the CLI. The tutor runs it for you when you ask ("turn off auto-push"):

```sh
python3 <plugin>/scripts/learnloop.py config set autoPush false
```

| Key | Values | Effect |
|-----|--------|--------|
| `git` | `true` / `false` | Commit workspace changes at the end of each session. |
| `autoPush` | `true` / `false` | Also push after committing. Push failures never lose work: it stays committed locally. |
| `root` | path | Workspace root for the `single` layout. |
| `prefs.<name>` | any | Free-form preferences. |

## Environment variables

| Variable | Effect |
|----------|--------|
| `LEARN_HOME` | Overrides the workspace root of a `single` layout (handy on a second machine with a different path). |
| `LEARNLOOP_CONFIG_DIR` | Config directory. Default `~/.config/learnloop`. |
| `LEARNLOOP_TODAY` | Pretend today is this ISO date. For tests. |

## Git sync

At session start the tutor runs `git pull --ff-only` if the workspace has a remote. At session end it commits with a message like `learnloop(oop): polymorphism gate passed`, then pushes if `autoPush` is on. If something fails (no network, diverged history), you get a one-line warning and the session continues.

`sources/` is always git-ignored. Use a **private** repository: the workspace holds personal notes and your answers.

## Passive language coach

`/learnloop:lang coach on <language>` turns it on; `coach off` turns it off. It is a `UserPromptSubmit` hook shipped with the plugin: when the coach is on and your message looks like it is written in a coached language, Claude gets a short instruction to answer normally and then add at most 3 corrections. Messages in other languages, slash commands and code blocks are left alone. The hook is silent when the coach is off and never blocks a prompt.

## Script guard

A `Stop` hook shipped with the plugin. When your profile says you read Persian in Latin letters (Finglish) and the last reply of a learnloop session contains Arabic-script words, it asks Claude once to send that reply again in Latin letters. It does nothing in other sessions or for other scripts.

## Autosave at session end

A `SessionEnd` hook shipped with the plugin. If the session used learnloop and git is enabled, it commits any changes in your workspace (`learnloop: autosave at session end`) and pushes when `autoPush` is on. It never prompts for credentials and gives up silently on errors.

All hooks run only when `python3` is on the `PATH`; otherwise they do nothing.

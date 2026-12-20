# Contributing

Issues and pull requests are welcome.

## Layout

```
.claude-plugin/     plugin + marketplace manifests
skills/<name>/      one folder per skill (SKILL.md + disclosed reference files)
core/               reference shared by all skills (depth rules, session lifecycle, CLI…): the source
templates/          files copied into a new topic: the source
scripts/learnloop.py  the state CLI: config, topics, deck, sync (stdlib only): the source
scripts/build_skills.py  copies core/, the CLI and templates into every skill folder
scripts/*_hook.py, script_guard.py, session_end.py  Claude Code hooks (hooks/hooks.json)
scripts/validate.py   repository checks run in CI
tests/unit/         CLI unit tests
tests/scenarios/    behavioural scenarios for the skills
docs/               human documentation
```

## Principles

- **Deterministic state goes through the CLI.** Skills never hand-edit `config.json` or `deck.json`.
- **Skills are written for agents.** Keep SKILL.md files short and push detail into disclosed reference files. Put each rule in exactly one place. If a rule is shared, it goes in `core/`.
- **Skills are self-contained.** Installers copy one skill folder at a time, so a skill links only inside its folder. Edit the sources in `core/`, `scripts/learnloop.py` and `templates/`, then run `python3 scripts/build_skills.py`; never edit the generated `skills/*/references`, `scripts` or `templates`. CI fails on stale copies.
- **User-invoked skills** carry both `disable-model-invocation: true` and an `agents/openai.yaml` with `allow_implicit_invocation: false` (Codex).
- **No dependencies.** Python standard library only, Python 3.8+.
- **No personal data.** CI rejects absolute home paths and binary source files.

## Checks

```sh
python3 -m unittest discover tests/unit
python3 scripts/build_skills.py
python3 scripts/validate.py
claude plugin validate .
```

Behaviour changes to a skill need a matching scenario in `tests/scenarios/` (see its README) and a passing scenario run.

## Commits

[Conventional Commits](https://www.conventionalcommits.org/): `feat:`, `fix:`, `docs:`, `test:`, `chore:`, `refactor:`. One logical change per commit. Update `CHANGELOG.md` under `Unreleased`.

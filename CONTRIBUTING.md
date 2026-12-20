# Contributing

Issues and pull requests are welcome.

## Layout

```
.claude-plugin/     plugin + marketplace manifests
skills/<name>/      one folder per skill (SKILL.md + disclosed reference files)
core/               reference shared by all skills (depth rules, session lifecycle, CLI…)
templates/          files copied into a new topic
scripts/learnloop.py  the state CLI: config, topics, deck, sync (stdlib only)
scripts/validate.py   repository checks run in CI
tests/unit/         CLI unit tests
tests/scenarios/    behavioural scenarios for the skills
docs/               human documentation
```

## Principles

- **Deterministic state goes through the CLI.** Skills never hand-edit `config.json` or `deck.json`.
- **Skills are written for agents.** Keep SKILL.md files short and push detail into disclosed reference files. Put each rule in exactly one place. If a rule is shared, it goes in `core/`.
- **No dependencies.** Python standard library only, Python 3.8+.
- **No personal data.** CI rejects absolute home paths and binary source files.

## Checks

```sh
python3 -m unittest discover tests/unit
python3 scripts/validate.py
claude plugin validate .
```

Behaviour changes to a skill need a matching scenario in `tests/scenarios/` (see its README) and a passing scenario run.

## Commits

[Conventional Commits](https://www.conventionalcommits.org/): `feat:`, `fix:`, `docs:`, `test:`, `chore:`, `refactor:`. One logical change per commit. Update `CHANGELOG.md` under `Unreleased`.

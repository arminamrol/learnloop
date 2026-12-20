#!/usr/bin/env python3
"""Make every skill folder self-contained.

Installers such as `npx skills` (skills.sh) and most harnesses copy one skill
folder at a time, so a skill can't reach files outside its folder. The shared
sources stay in one place (core/, scripts/learnloop.py, templates/), and this
script copies what each skill needs into it:

  skills/<name>/references/   core/*.md (+ extra reference files listed below)
  skills/<name>/scripts/      learnloop.py
  skills/<name>/templates/    topic templates and lesson assets

Run after editing anything in core/, scripts/learnloop.py or templates/.
`--check` exits 1 if any copy is stale (used in CI).
"""

import filecmp
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
# Reference files a skill needs besides core/, as paths relative to the repo root.
EXTRA = {"book": ["skills/learn/modes/concept.md"]}
HEADER = "<!-- Generated from {src} by scripts/build_skills.py. Edit the source, then rebuild. -->\n\n"


def wanted(skill):
    """(source, destination, text-header?) for every generated file of a skill."""
    base = SKILLS / skill
    files = [(p, base / "references" / p.name, True) for p in sorted((ROOT / "core").glob("*.md"))]
    files += [(ROOT / e, base / "references" / Path(e).name, True) for e in EXTRA.get(skill, [])]
    files.append((ROOT / "scripts" / "learnloop.py", base / "scripts" / "learnloop.py", False))
    for p in sorted((ROOT / "templates").rglob("*")):
        if p.is_file():
            files.append((p, base / "templates" / p.relative_to(ROOT / "templates"), False))
    return files


def render(src, header):
    data = src.read_bytes()
    if header:
        data = HEADER.format(src=src.relative_to(ROOT).as_posix()).encode() + data
    return data


def main():
    check = "--check" in sys.argv
    stale = []
    for skill_md in sorted(SKILLS.glob("*/SKILL.md")):
        skill = skill_md.parent.name
        expected = set()
        for src, dest, header in wanted(skill):
            expected.add(dest)
            data = render(src, header)
            if not dest.exists() or dest.read_bytes() != data:
                stale.append(dest)
                if not check:
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    dest.write_bytes(data)
                    if dest.suffix == ".py":
                        dest.chmod(0o755)
        for sub in ("references", "scripts", "templates"):
            for extra in (SKILLS / skill / sub).rglob("*") if (SKILLS / skill / sub).exists() else []:
                if extra.is_file() and extra not in expected:
                    stale.append(extra)
                    if not check:
                        extra.unlink()
    for path in stale:
        print(("stale: " if check else "wrote: ") + str(path.relative_to(ROOT)))
    if check and stale:
        print("run: python3 scripts/build_skills.py")
        return 1
    print("build_skills: " + ("OK" if check else f"{len(stale)} file(s) updated"))
    return 0


if __name__ == "__main__":
    sys.exit(main())

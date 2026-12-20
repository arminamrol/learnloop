#!/usr/bin/env python3
"""Repository checks run in CI. Exit 1 with a list of problems if any fail.

- every skill has valid frontmatter and is listed in plugin.json
- every relative markdown link resolves
- JSON manifests parse; plugin version matches the newest CHANGELOG entry
- no personal data: absolute home paths, local usernames, or binary sources
"""

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
PERSONAL = [
    re.compile(r"/Users/[A-Za-z]"),
    re.compile(r"/home/[a-z][a-z0-9_-]*/"),
    re.compile(r"C:\\\\Users\\\\", re.IGNORECASE),
]
FORBIDDEN_SUFFIXES = {".pdf", ".epub", ".mobi", ".apkg", ".mp3", ".wav", ".m4a"}
SELF = Path(__file__).resolve()


def tracked_files():
    try:
        out = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard"],
                             cwd=ROOT, capture_output=True, text=True, check=True).stdout
        return [ROOT / line for line in out.splitlines() if line]
    except (OSError, subprocess.CalledProcessError):
        return [p for p in ROOT.rglob("*") if p.is_file() and ".git" not in p.parts]


def frontmatter(text):
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end == -1:
        return None
    fields = {}
    for line in text[4:end].splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            fields[key.strip()] = value.strip().strip('"')
    return fields


def check_skills(problems):
    manifest = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text())
    listed = {Path(p).name for p in manifest.get("skills", [])}
    found = set()
    for skill_md in sorted((ROOT / "skills").glob("*/SKILL.md")):
        name = skill_md.parent.name
        found.add(name)
        fm = frontmatter(skill_md.read_text(encoding="utf-8"))
        rel = skill_md.relative_to(ROOT)
        if fm is None:
            problems.append(f"{rel}: missing frontmatter")
            continue
        if fm.get("name") != name:
            problems.append(f"{rel}: name '{fm.get('name')}' must equal folder '{name}'")
        if not fm.get("description"):
            problems.append(f"{rel}: empty description")
        if len(fm.get("description", "")) > 1024:
            problems.append(f"{rel}: description over 1024 chars")
    for name in sorted(found - listed):
        problems.append(f"plugin.json: skill '{name}' not listed")
    for name in sorted(listed - found):
        problems.append(f"plugin.json: lists missing skill '{name}'")
    return manifest


def check_links(files, problems):
    for path in files:
        if path.suffix != ".md" or "tests/fixtures" in path.as_posix():
            continue
        text = path.read_text(encoding="utf-8")
        # Ignore links inside fenced code blocks.
        text = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
        for target in LINK.findall(text):
            if re.match(r"^[a-z]+:", target) or target.startswith("#") or "<" in target:
                continue
            file_part = target.split("#", 1)[0]
            if not (path.parent / file_part).exists():
                problems.append(f"{path.relative_to(ROOT)}: broken link {target}")


def check_versions(manifest, problems):
    json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text())
    changelog = ROOT / "CHANGELOG.md"
    if not changelog.exists():
        problems.append("CHANGELOG.md missing")
        return
    match = re.search(r"^## \[?v?(\d+\.\d+\.\d+)", changelog.read_text(), flags=re.MULTILINE)
    if not match:
        problems.append("CHANGELOG.md has no version heading")
    elif match.group(1) != manifest.get("version"):
        problems.append(f"version mismatch: plugin.json {manifest.get('version')} vs CHANGELOG {match.group(1)}")


def check_privacy(files, problems):
    for path in files:
        rel = path.relative_to(ROOT)
        if path.suffix.lower() in FORBIDDEN_SUFFIXES:
            problems.append(f"{rel}: binary source/media file must not be committed")
            continue
        if path.resolve() == SELF or path.suffix not in {".md", ".py", ".json", ".js", ".css", ".html", ".yml", ".yaml", ".txt", ""}:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, IsADirectoryError):
            continue
        for pattern in PERSONAL:
            if pattern.search(text):
                problems.append(f"{rel}: contains an absolute personal path ({pattern.pattern})")


def check_built(problems):
    result = subprocess.run([sys.executable, str(ROOT / "scripts" / "build_skills.py"), "--check"], capture_output=True, text=True)
    if result.returncode != 0:
        problems.append("skill copies are stale: run python3 scripts/build_skills.py")


def check_codex_policy(problems):
    for skill_md in sorted((ROOT / "skills").glob("*/SKILL.md")):
        fm = frontmatter(skill_md.read_text(encoding="utf-8")) or {}
        if fm.get("disable-model-invocation") == "true":
            policy = skill_md.parent / "agents" / "openai.yaml"
            if not policy.exists() or "allow_implicit_invocation: false" not in policy.read_text():
                problems.append(f"{skill_md.parent.relative_to(ROOT)}: user-invoked skill needs agents/openai.yaml with allow_implicit_invocation: false")


def check_self_contained(files, problems):
    for path in files:
        rel = path.relative_to(ROOT).as_posix()
        if not rel.startswith("skills/") or path.suffix != ".md":
            continue
        skill_root = ROOT / "skills" / rel.split("/")[1]
        text = re.sub(r"```.*?```", "", path.read_text(encoding="utf-8"), flags=re.DOTALL)
        for target in LINK.findall(text):
            if re.match(r"^[a-z]+:", target) or target.startswith("#"):
                continue
            resolved = (path.parent / target.split("#", 1)[0]).resolve()
            if skill_root.resolve() not in resolved.parents and resolved != skill_root.resolve():
                problems.append(f"{rel}: link leaves the skill folder ({target}); installers copy one skill at a time")


def main():
    problems = []
    files = [f for f in tracked_files() if f.is_file()]
    manifest = check_skills(problems)
    check_links(files, problems)
    check_versions(manifest, problems)
    check_privacy(files, problems)
    check_built(problems)
    check_codex_policy(problems)
    check_self_contained(files, problems)
    if problems:
        print("validate: FAILED")
        for problem in problems:
            print(f"  - {problem}")
        return 1
    print(f"validate: OK ({len(files)} files)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

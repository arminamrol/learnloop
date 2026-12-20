#!/usr/bin/env python3
"""SessionEnd hook: autosave learnloop workspaces.

Sessions often end without an explicit close (the terminal is simply shut).
If this session used learnloop, commit every workspace repo with changes, and
push when autoPush is on. Silent, bounded in time, and never fails.
"""

import json
import os
import subprocess
import sys
from pathlib import Path


def config():
    base = Path(os.environ.get("LEARNLOOP_CONFIG_DIR", Path.home() / ".config" / "learnloop"))
    return json.loads((base / "config.json").read_text(encoding="utf-8"))


def used_learnloop(transcript_path):
    try:
        return "learnloop:" in Path(transcript_path).read_text(encoding="utf-8")
    except OSError:
        return False


def git(cwd, *args):
    env = {**os.environ, "GIT_TERMINAL_PROMPT": "0"}
    return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, env=env, timeout=20)


def main():
    try:
        event = json.load(sys.stdin)
        if not used_learnloop(event.get("transcript_path", "")):
            return
        cfg = config()
        if not cfg.get("git"):
            return
        if cfg["layout"] == "single":
            repos = {Path(cfg["root"]).expanduser()}
        else:
            repos = {Path(t["path"]).expanduser() for t in cfg["topics"].values()}
        for repo in repos:
            if not (repo / ".git").exists() or not git(repo, "status", "--porcelain").stdout.strip():
                continue
            git(repo, "add", "-A")
            git(repo, "commit", "-q", "-m", "learnloop: autosave at session end")
            if cfg.get("autoPush") and git(repo, "remote").stdout.strip():
                git(repo, "push", "-q")
    except Exception:
        return


if __name__ == "__main__":
    main()

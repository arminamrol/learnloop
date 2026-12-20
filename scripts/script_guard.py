#!/usr/bin/env python3
"""Stop hook: keep learnloop replies in the learner's script.

If the learner reads Persian in Latin letters (Finglish) and the last reply of
a learnloop session contains Arabic-script letters outside code, ask Claude
once to rewrite that reply in Latin letters. Silent in every other case and
never fails: any error means no output.
"""

import json
import os
import re
import sys
from pathlib import Path

ARABIC = re.compile(r"[؀-ۿݐ-ݿﭐ-﷿ﹰ-﻿]")


def learner_wants_latin():
    base = Path(os.environ.get("LEARNLOOP_CONFIG_DIR", Path.home() / ".config" / "learnloop"))
    text = (base / "learner.md").read_text(encoding="utf-8")
    line = next((l for l in text.splitlines() if l.lower().lstrip("- ").startswith("script:")), "")
    return bool(re.search(r"latin|finglish", line, re.IGNORECASE))


def transcript_messages(path):
    for raw in Path(path).read_text(encoding="utf-8").splitlines():
        try:
            yield json.loads(raw)
        except ValueError:
            continue


def text_of(message):
    content = (message.get("message") or {}).get("content")
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "\n".join(part.get("text", "") for part in content if isinstance(part, dict) and part.get("type") == "text")
    return ""


def prose(text):
    text = re.sub(r"```.*?```", " ", text, flags=re.DOTALL)
    return re.sub(r"`[^`]*`", " ", text)


def main():
    try:
        event = json.load(sys.stdin)
        if event.get("stop_hook_active") or not learner_wants_latin():
            return
        messages = list(transcript_messages(event["transcript_path"]))
        user_texts = [text_of(m) for m in messages if m.get("type") == "user" and text_of(m).strip()]
        # Only sessions where a learnloop skill was actually invoked, not ones that merely mention it.
        if not any(re.match(r"\s*(<command-name>)?/learnloop:", t) for t in user_texts):
            return
        # The learner switched script themself: follow them, don't fight them.
        if user_texts and ARABIC.search(prose(user_texts[-1])):
            return
        last = next((m for m in reversed(messages) if m.get("type") == "assistant" and text_of(m).strip()), None)
        if last is None:
            return
        found = sorted(set(re.findall(r"\S*" + ARABIC.pattern + r"\S*", prose(text_of(last)))))
        if found:
            print(json.dumps({
                "decision": "block",
                "reason": ("learnloop: the learner reads Persian in Latin letters (Finglish), but your last reply "
                           f"contains Arabic-script words: {' '.join(found[:6])}. Send the same reply again, "
                           "word for word except those words, written entirely in Latin letters. Add nothing else."),
            }, ensure_ascii=False))
    except Exception:
        return


if __name__ == "__main__":
    main()

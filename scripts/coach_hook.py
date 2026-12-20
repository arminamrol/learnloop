#!/usr/bin/env python3
"""UserPromptSubmit hook: the passive language coach.

When the coach is on and the prompt looks like it is written in one of the
coached languages, add a short instruction asking Claude to answer normally
and then correct the learner's writing. Silent in every other case, and
never fails the prompt: any error means no output.
"""

import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CLI = ROOT / "scripts" / "learnloop.py"

# Function words that are frequent in running text of each language and rare
# in the others (or in Latin-script Persian). Languages without a list are
# coached on any prompt of four or more words.
STOPWORDS = {
    "en": {"the", "is", "are", "was", "to", "and", "of", "it", "that", "this", "with", "for", "what",
           "how", "why", "you", "can", "should", "have", "has", "do", "does", "not", "be", "my", "i"},
    "de": {"der", "die", "das", "und", "ist", "nicht", "ich", "du", "mit", "ein", "eine", "zu", "wie",
           "was", "warum", "kann", "habe", "sind", "auf", "für"},
    "fr": {"le", "la", "les", "et", "est", "pas", "je", "tu", "avec", "un", "une", "pour", "que",
           "comment", "pourquoi", "dans", "sont", "des", "du", "ce"},
    "es": {"el", "la", "los", "las", "y", "es", "no", "yo", "con", "un", "una", "para", "que", "como",
           "por", "qué", "están", "del", "lo", "se"},
}
NAMES = {"en": "English", "de": "German", "fr": "French", "es": "Spanish", "it": "Italian",
         "nl": "Dutch", "pt": "Portuguese", "tr": "Turkish", "ar": "Arabic", "fa": "Persian"}


def config():
    base = Path(os.environ.get("LEARNLOOP_CONFIG_DIR", Path.home() / ".config" / "learnloop"))
    return json.loads((base / "config.json").read_text(encoding="utf-8"))


def prose_only(prompt):
    """Drop code blocks, inline code, URLs and paths: they are not writing practice."""
    text = re.sub(r"```.*?```", " ", prompt, flags=re.DOTALL)
    text = re.sub(r"`[^`]*`", " ", text)
    text = re.sub(r"\S*[/\\]\S*", " ", text)
    return text


def looks_like(code, text):
    words = re.findall(r"[^\W\d_]+", text.lower())
    if len(words) < 4:
        return False
    stop = STOPWORDS.get(code)
    if stop is None:
        return True
    hits = sum(1 for w in words if w in stop)
    return hits >= 2 and hits / len(words) >= 0.12


def instruction(code, slug):
    name = NAMES.get(code, code)
    log = (f"For each correction also run: python3 \"{CLI}\" lang log {slug} --pattern \"<the general rule, e.g. missing article before singular countable noun>\" "
           f"--category <grammar|vocabulary|spelling|word-order|register|punctuation> "
           f"--example \"<wrong → right, under 12 words, no names, companies, projects or code>\". "
           if slug else "")
    return (
        f"[learnloop coach: {name}] The learner wrote this message in {name}, a language they are practising. "
        f"First answer the request itself, fully and normally. Then end your reply with a short section "
        f"headed \"✍️ {name}\": at most 3 corrections of their message as `wrong → right` with a category tag, "
        f"and one more natural phrasing if it helps. If there is nothing to correct, write \"✍️ {name}: ✓\". "
        f"Correct only their prose, never code, logs or quoted text. {log}"
        f"Keep the section under 60 words."
    )


def main():
    try:
        event = json.load(sys.stdin)
        prompt = event.get("prompt", "")
        if not prompt or prompt.lstrip().startswith("/"):
            return
        coach = config().get("coach") or {}
        if not coach.get("enabled"):
            return
        text = prose_only(prompt)
        for lang in coach.get("languages", []):
            if looks_like(lang["code"], text):
                print(json.dumps({"hookSpecificOutput": {
                    "hookEventName": "UserPromptSubmit",
                    "additionalContext": instruction(lang["code"], lang.get("slug")),
                }}, ensure_ascii=False))
                return
    except Exception:
        return


if __name__ == "__main__":
    main()

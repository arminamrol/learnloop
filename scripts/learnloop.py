#!/usr/bin/env python3
"""learnloop state helper.

Owns every deterministic part of learnloop so the skills never hand-edit
state: the global config + topic registry, topic scaffolding, the Leitner
review deck, and git sync. Standard library only (Python 3.8+).

All commands print JSON on stdout. Errors print {"error": ...} and exit 1.

Environment:
  LEARNLOOP_CONFIG_DIR  config dir (default ~/.config/learnloop)
  LEARN_HOME            overrides the workspace root of a `single` layout
  LEARNLOOP_TODAY       ISO date to use as "today" (tests)
"""

import argparse
import datetime as dt
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

CONFIG_VERSION = 1
# Leitner box -> days until next review. Box 1 is "seen today, ask again soon".
BOX_INTERVALS = {1: 1, 2: 3, 3: 7, 4: 16, 5: 35}
MAX_BOX = max(BOX_INTERVALS)
PLUGIN_ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = PLUGIN_ROOT / "templates"
GITIGNORE_LINES = ["**/sources/*", "!**/sources/.gitkeep", "**/exports/", "**/podcast/*.m4a", "**/podcast/*.wav", ".DS_Store"]
TOPIC_DIRS = ["lessons", "reference", "lab", "sources", "assets"]


class LearnloopError(Exception):
    pass


# ---------------------------------------------------------------- helpers


def today():
    override = os.environ.get("LEARNLOOP_TODAY")
    return dt.date.fromisoformat(override) if override else dt.date.today()


def config_dir():
    return Path(os.environ.get("LEARNLOOP_CONFIG_DIR", Path.home() / ".config" / "learnloop"))


def config_path():
    return config_dir() / "config.json"


def out(data):
    print(json.dumps(data, indent=2, ensure_ascii=False))


def parse_bool(value):
    if value.lower() in ("true", "yes", "1", "on"):
        return True
    if value.lower() in ("false", "no", "0", "off"):
        return False
    raise LearnloopError(f"not a boolean: {value}")


def load_config(required=True):
    path = config_path()
    if not path.exists():
        if required:
            raise LearnloopError("no config: run onboarding (`config init`) first")
        return None
    cfg = json.loads(path.read_text(encoding="utf-8"))
    home = os.environ.get("LEARN_HOME")
    if home and cfg.get("layout") == "single":
        cfg["root"] = str(Path(home).expanduser())
    return cfg


def save_config(cfg):
    config_dir().mkdir(parents=True, exist_ok=True)
    config_path().write_text(json.dumps(cfg, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def topic_path(cfg, slug):
    topic = cfg["topics"].get(slug)
    if not topic:
        raise LearnloopError(f"unknown topic: {slug}")
    return Path(topic["path"]).expanduser()


def git_root_for(cfg, slug):
    """The directory whose git repo holds this topic."""
    if cfg["layout"] == "single":
        return Path(cfg["root"]).expanduser()
    return topic_path(cfg, slug)


def run_git(cwd, *args):
    result = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True)
    return result.returncode, (result.stdout + result.stderr).strip()


def ensure_git_repo(path):
    if not (path / ".git").exists():
        run_git(path, "init", "-q")
    ignore = path / ".gitignore"
    existing = ignore.read_text(encoding="utf-8").splitlines() if ignore.exists() else []
    missing = [line for line in GITIGNORE_LINES if line not in existing]
    if missing:
        ignore.write_text("\n".join(existing + missing) + "\n", encoding="utf-8")


def copy_learner_profile(dest_dir):
    """Mirror the global learner profile into a synced workspace so a fresh
    machine can restore it after cloning."""
    src = config_dir() / "learner.md"
    if src.exists():
        shutil.copyfile(src, dest_dir / "learner.md")


# ---------------------------------------------------------------- config


def cmd_config_show(args):
    cfg = load_config(required=False)
    learner = config_dir() / "learner.md"
    out({
        "configured": cfg is not None,
        "configPath": str(config_path()),
        "learnerPath": str(learner),
        "learnerExists": learner.exists(),
        "config": cfg,
    })


def cmd_config_init(args):
    if config_path().exists() and not args.force:
        raise LearnloopError("config already exists; pass --force to overwrite")
    if args.layout == "single" and not args.root:
        raise LearnloopError("--root is required for the single layout")
    cfg = {
        "version": CONFIG_VERSION,
        "layout": args.layout,
        "root": str(Path(args.root).expanduser().resolve()) if args.root else None,
        "git": parse_bool(args.git),
        "autoPush": parse_bool(args.auto_push),
        "topics": {},
    }
    if args.layout == "single":
        root = Path(cfg["root"])
        root.mkdir(parents=True, exist_ok=True)
        if cfg["git"]:
            ensure_git_repo(root)
        restored = (root / "learner.md").exists() and not (config_dir() / "learner.md").exists()
        if restored:
            config_dir().mkdir(parents=True, exist_ok=True)
            shutil.copyfile(root / "learner.md", config_dir() / "learner.md")
        # Re-register topics already present in a cloned workspace.
        for child in sorted(root.iterdir()):
            if (child / "MISSION.md").exists():
                cfg["topics"][child.name] = {
                    "path": str(child),
                    "title": child.name,
                    "created": today().isoformat(),
                }
    save_config(cfg)
    out({"ok": True, "config": cfg})


def cmd_config_set(args):
    cfg = load_config()
    key, value = args.key, args.value
    if key in ("git", "autoPush"):
        cfg[key] = parse_bool(value)
    elif key == "root":
        cfg[key] = str(Path(value).expanduser().resolve())
    elif key.startswith("prefs."):
        cfg.setdefault("prefs", {})[key[len("prefs."):]] = value
    else:
        raise LearnloopError(f"unknown or read-only key: {key}")
    save_config(cfg)
    out({"ok": True, "config": cfg})


def cmd_learner_sync(args):
    """Copy learner.md from the config dir into every synced workspace."""
    cfg = load_config()
    targets = set()
    if cfg["layout"] == "single":
        targets.add(Path(cfg["root"]).expanduser())
    else:
        targets.update(topic_path(cfg, slug) for slug in cfg["topics"])
    for target in targets:
        if target.exists():
            copy_learner_profile(target)
    out({"ok": True, "updated": sorted(str(t) for t in targets)})


# ---------------------------------------------------------------- topics


def cmd_topic_add(args):
    cfg = load_config()
    slug = args.slug
    if slug in cfg["topics"]:
        raise LearnloopError(f"topic exists: {slug}")
    if cfg["layout"] == "single":
        path = Path(cfg["root"]).expanduser() / slug
    else:
        if not args.path:
            raise LearnloopError("--path is required for the per-topic layout")
        path = Path(args.path).expanduser().resolve()
    if path.exists() and any(path.iterdir()) and not args.adopt:
        raise LearnloopError(f"{path} is not empty; pass --adopt to use it anyway")
    path.mkdir(parents=True, exist_ok=True)
    for name in TOPIC_DIRS:
        (path / name).mkdir(exist_ok=True)
    (path / "sources" / ".gitkeep").touch()
    for src in (TEMPLATES / "assets").iterdir():
        shutil.copyfile(src, path / "assets" / src.name)
    for name in ("MISSION.md", "log.md", "glossary.md", "sources.md", "NOTES.md"):
        if not (path / name).exists():
            text = (TEMPLATES / "topic" / name).read_text(encoding="utf-8")
            text = text.replace("{{title}}", args.title).replace("{{date}}", today().isoformat())
            (path / name).write_text(text, encoding="utf-8")
    if not (path / "deck.json").exists():
        (path / "deck.json").write_text("[]\n", encoding="utf-8")
    if cfg["git"]:
        repo = path if cfg["layout"] == "per-topic" else Path(cfg["root"]).expanduser()
        ensure_git_repo(repo)
        copy_learner_profile(repo)
    cfg["topics"][slug] = {"path": str(path), "title": args.title, "kind": args.kind, "created": today().isoformat()}
    save_config(cfg)
    out({"ok": True, "slug": slug, "path": str(path)})


def cmd_topic_list(args):
    cfg = load_config()
    topics = []
    for slug, meta in sorted(cfg["topics"].items()):
        path = Path(meta["path"]).expanduser()
        deck = read_deck(path) if path.exists() else []
        topics.append({
            "slug": slug,
            "title": meta["title"],
            "kind": meta.get("kind", "general"),
            "path": str(path),
            "exists": path.exists(),
            "cards": len(deck),
            "due": sum(1 for c in deck if is_due(c)),
            "nextDue": min((c["next"] for c in deck), default=None),
        })
    out({"topics": topics})


def cmd_topic_path(args):
    out({"path": str(topic_path(load_config(), args.slug))})


def cmd_topic_remove(args):
    """Unregister only. Never deletes files."""
    cfg = load_config()
    topic_path(cfg, args.slug)
    del cfg["topics"][args.slug]
    save_config(cfg)
    out({"ok": True, "removed": args.slug, "filesKept": True})


# ---------------------------------------------------------------- deck


def read_deck(path):
    deck_file = path / "deck.json"
    if not deck_file.exists():
        return []
    return json.loads(deck_file.read_text(encoding="utf-8"))


def write_deck(path, deck):
    (path / "deck.json").write_text(json.dumps(deck, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def is_due(card):
    return dt.date.fromisoformat(card["next"]) <= today()


def cmd_deck_add(args):
    cfg = load_config()
    path = topic_path(cfg, args.slug)
    deck = read_deck(path)
    cards = json.loads(args.json)
    if isinstance(cards, dict):
        cards = [cards]
    next_id = max((c["id"] for c in deck), default=0) + 1
    added = []
    for card in cards:
        if not card.get("q") or not card.get("a"):
            raise LearnloopError("each card needs non-empty 'q' and 'a'")
        new = {
            "id": next_id,
            "q": card["q"],
            "a": card["a"],
            "tag": card.get("tag", ""),
            "depth": card.get("depth", "explain"),
            "box": 1,
            "next": (today() + dt.timedelta(days=BOX_INTERVALS[1])).isoformat(),
            "streak": 0,
            "lapses": 0,
            "created": today().isoformat(),
        }
        deck.append(new)
        added.append(new["id"])
        next_id += 1
    write_deck(path, deck)
    out({"ok": True, "added": added, "total": len(deck)})


def cmd_deck_due(args):
    cfg = load_config()
    slugs = [args.slug] if args.slug else sorted(cfg["topics"])
    queues = []
    for slug in slugs:
        path = topic_path(cfg, slug)
        if not path.exists():
            continue
        due = [c for c in read_deck(path) if is_due(c)]
        # Most overdue and lowest box first inside each topic.
        due.sort(key=lambda c: (c["next"], c["box"], c["id"]))
        queues.append([{**c, "topic": slug} for c in due])
    # Interleave topics round-robin so a cross-topic session mixes subjects.
    picked = []
    while any(queues) and len(picked) < args.limit:
        for queue in queues:
            if queue and len(picked) < args.limit:
                picked.append(queue.pop(0))
    remaining = sum(len(q) for q in queues)
    out({"today": today().isoformat(), "cards": picked, "remaining": remaining})


def cmd_deck_grade(args):
    cfg = load_config()
    path = topic_path(cfg, args.slug)
    deck = read_deck(path)
    card = next((c for c in deck if c["id"] == args.id), None)
    if card is None:
        raise LearnloopError(f"no card {args.id} in {args.slug}")
    if args.result == "pass":
        card["box"] = min(card["box"] + 1, MAX_BOX)
        card["streak"] += 1
    else:
        card["box"] = 1
        card["streak"] = 0
        card["lapses"] += 1
    card["next"] = (today() + dt.timedelta(days=BOX_INTERVALS[card["box"]])).isoformat()
    card["lastReviewed"] = today().isoformat()
    write_deck(path, deck)
    out({"ok": True, "card": card})


def cmd_deck_stats(args):
    cfg = load_config()
    slugs = [args.slug] if args.slug else sorted(cfg["topics"])
    stats = {}
    for slug in slugs:
        path = topic_path(cfg, slug)
        deck = read_deck(path) if path.exists() else []
        boxes = {str(b): 0 for b in BOX_INTERVALS}
        for card in deck:
            boxes[str(card["box"])] += 1
        leeches = [c["id"] for c in deck if c["lapses"] >= 4]
        stats[slug] = {"cards": len(deck), "due": sum(1 for c in deck if is_due(c)), "boxes": boxes, "leeches": leeches}
    out({"stats": stats})


# ---------------------------------------------------------------- sync


def git_target(args):
    cfg = load_config()
    if not cfg["git"]:
        return cfg, None
    return cfg, git_root_for(cfg, args.slug)


def cmd_sync_pull(args):
    cfg, root = git_target(args)
    if root is None:
        out({"ok": True, "skipped": "git disabled"})
        return
    code, remotes = run_git(root, "remote")
    if code != 0 or not remotes:
        out({"ok": True, "skipped": "no remote"})
        return
    code, msg = run_git(root, "pull", "--ff-only", "-q")
    out({"ok": code == 0, "warning": None if code == 0 else msg})


def cmd_sync_push(args):
    cfg, root = git_target(args)
    if root is None:
        out({"ok": True, "skipped": "git disabled"})
        return
    ensure_git_repo(root)
    copy_learner_profile(root)
    run_git(root, "add", "-A")
    code, _ = run_git(root, "diff", "--cached", "--quiet")
    committed = False
    if code != 0:
        code, msg = run_git(root, "commit", "-q", "-m", args.message)
        if code != 0:
            out({"ok": False, "warning": f"commit failed: {msg}"})
            return
        committed = True
    result = {"ok": True, "committed": committed, "pushed": False}
    if cfg["autoPush"]:
        code, remotes = run_git(root, "remote")
        if remotes:
            code, msg = run_git(root, "push", "-q")
            result["pushed"] = code == 0
            if code != 0:
                result["warning"] = f"push failed (work is committed locally): {msg}"
        else:
            result["warning"] = "autoPush is on but the repo has no remote"
    out(result)


# ---------------------------------------------------------------- language coach


def read_mistakes(path):
    f = path / "mistakes.json"
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else []


def cmd_lang_log(args):
    """Record one error pattern. Same pattern (case-insensitive) → count up."""
    cfg = load_config()
    path = topic_path(cfg, args.slug)
    mistakes = read_mistakes(path)
    key = args.pattern.strip().lower()
    entry = next((m for m in mistakes if m["pattern"].lower() == key), None)
    if entry is None:
        entry = {"pattern": args.pattern.strip(), "category": args.category, "count": 0,
                 "examples": [], "first": today().isoformat()}
        mistakes.append(entry)
    entry["count"] += 1
    entry["last"] = today().isoformat()
    if args.example and args.example not in entry["examples"]:
        entry["examples"] = (entry["examples"] + [args.example])[-3:]
    (path / "mistakes.json").write_text(json.dumps(mistakes, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    out({"ok": True, "entry": entry})


def cmd_lang_mistakes(args):
    cfg = load_config()
    mistakes = read_mistakes(topic_path(cfg, args.slug))
    mistakes.sort(key=lambda m: m.get("last", ""), reverse=True)
    mistakes.sort(key=lambda m: m["count"], reverse=True)
    out({"mistakes": mistakes[:args.top]})


def cmd_coach(args):
    cfg = load_config()
    coach = cfg.setdefault("coach", {"enabled": False, "languages": []})
    if args.action == "on":
        if not args.language:
            raise LearnloopError("coach on needs a language code, e.g. `coach on en --slug lang-english`")
        if args.slug:
            topic_path(cfg, args.slug)
        langs = [l for l in coach["languages"] if l["code"] != args.language]
        langs.append({"code": args.language, "slug": args.slug})
        coach.update(enabled=True, languages=langs)
    elif args.action == "off":
        if args.language:
            coach["languages"] = [l for l in coach["languages"] if l["code"] != args.language]
            coach["enabled"] = bool(coach["languages"])
        else:
            coach["enabled"] = False
    if args.action != "status":
        save_config(cfg)
    out({"coach": coach})


# ---------------------------------------------------------------- books


class _TextOnly(__import__("html.parser").parser.HTMLParser):
    BLOCK = {"p", "div", "br", "li", "h1", "h2", "h3", "h4", "h5", "h6", "tr", "section"}

    def __init__(self):
        super().__init__()
        self.parts, self.skip = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style"):
            self.skip += 1
        elif tag in self.BLOCK:
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in ("script", "style") and self.skip:
            self.skip -= 1

    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)

    def text(self):
        import re
        return re.sub(r"\n\s*\n+", "\n\n", "".join(self.parts)).strip()


def cmd_book_extract(args):
    """EPUB → one numbered text file per spine item, so the Read tool can page through it."""
    import posixpath
    import re
    import zipfile
    src = Path(args.file).expanduser()
    dest = Path(args.out).expanduser()
    if not zipfile.is_zipfile(src):
        raise LearnloopError(f"not an EPUB (zip) file: {src}")
    dest.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(src) as z:
        container = z.read("META-INF/container.xml").decode("utf-8", "replace")
        opf_path = re.search(r'full-path="([^"]+)"', container).group(1)
        opf = z.read(opf_path).decode("utf-8", "replace")
        base = posixpath.dirname(opf_path)
        manifest = {m.group(1): m.group(2) for m in re.finditer(r'<item\b[^>]*\bid="([^"]+)"[^>]*\bhref="([^"]+)"', opf)}
        manifest.update({m.group(2): m.group(1) for m in re.finditer(r'<item\b[^>]*\bhref="([^"]+)"[^>]*\bid="([^"]+)"', opf)})
        spine = re.findall(r'<itemref\b[^>]*\bidref="([^"]+)"', opf)
        files = []
        for n, idref in enumerate(spine, 1):
            href = manifest.get(idref)
            if not href:
                continue
            parser = _TextOnly()
            parser.feed(z.read(posixpath.join(base, href)).decode("utf-8", "replace"))
            text = parser.text()
            if not text:
                continue
            first = text.splitlines()[0][:80]
            out_file = dest / f"{n:03d}.txt"
            out_file.write_text(text + "\n", encoding="utf-8")
            files.append({"file": str(out_file), "firstLine": first, "chars": len(text)})
    out({"ok": True, "files": files})


# ---------------------------------------------------------------- export: anki


def _anki_rows(cfg, slugs):
    for slug in slugs:
        for card in read_deck(topic_path(cfg, slug)):
            tags = " ".join(t for t in ("learnloop", slug, card.get("tag", "").replace(" ", "-"), card.get("depth", "")) if t)
            yield slug, card, tags


def _clean(text):
    return " ".join(str(text).replace("\t", " ").split())


def cmd_export_anki(args):
    """Deck → Anki. TSV (any Anki ≥ 2.1.55) by default; .apkg when genanki is installed."""
    import hashlib
    cfg = load_config()
    slugs = args.slugs or sorted(cfg["topics"])
    out_path = Path(args.out).expanduser()
    rows = list(_anki_rows(cfg, slugs))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    if out_path.suffix == ".apkg":
        try:
            import genanki
        except ImportError:
            raise LearnloopError("genanki is not installed: `pip install genanki`, or export to .txt instead")

        def stable_id(text):
            return int(hashlib.sha1(text.encode()).hexdigest()[:8], 16)

        model = genanki.Model(stable_id("learnloop-basic"), "learnloop basic",
                              fields=[{"name": "Front"}, {"name": "Back"}],
                              templates=[{"name": "Card", "qfmt": "{{Front}}", "afmt": "{{FrontSide}}<hr id=answer>{{Back}}"}])
        decks = {}
        for slug, card, tags in rows:
            deck = decks.setdefault(slug, genanki.Deck(stable_id("learnloop::" + slug), f"learnloop::{slug}"))
            deck.add_note(genanki.Note(model=model, fields=[card["q"], card["a"]], tags=tags.split(),
                                       guid=genanki.guid_for("learnloop", slug, card["id"])))
        genanki.Package(list(decks.values())).write_to_file(str(out_path))
    else:
        lines = ["#separator:tab", "#html:false", "#columns:GUID\tFront\tBack\tDeck\tTags",
                 "#guid column:1", "#deck column:4", "#tags column:5"]
        for slug, card, tags in rows:
            lines.append("\t".join([f"learnloop-{slug}-{card['id']}", _clean(card["q"]), _clean(card["a"]),
                                     f"learnloop::{slug}", tags]))
        out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    out({"ok": True, "file": str(out_path), "cards": len(rows), "topics": slugs})


# ---------------------------------------------------------------- export: podcast audio

SAY_NOVELTY = {"Albert", "Bad News", "Bahh", "Bells", "Boing", "Bubbles", "Cellos", "Good News", "Jester",
               "Organ", "Superstar", "Trinoids", "Whisper", "Wobble", "Zarvox", "Deranged", "Hysterical"}
SAY_PREFERRED = ["Samantha", "Daniel", "Karen", "Moira", "Tessa", "Alex", "Fred", "Rishi", "Anna", "Thomas", "Amélie", "Paulina"]
SAMPLE_RATE = 22050


def parse_podcast(text):
    """Front matter (language, hosts) + turns written as `**A:** …` / `**B:** …`."""
    import re
    meta, body = {}, text
    m = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if m:
        body = m.group(2)
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip()] = v.strip()
    turns = []
    for line in body.splitlines():
        t = re.match(r"\s*\*\*\s*([AB])\b[^*]*\*\*\s*:?\s*(.+)", line) or re.match(r"\s*([AB])\s*:\s*(.+)", line)
        if t:
            turns.append((t.group(1), t.group(2).strip()))
        elif turns and line.strip() and not line.lstrip().startswith(("#", "<!--")):
            turns[-1] = (turns[-1][0], turns[-1][1] + " " + line.strip())
    if not turns:
        raise LearnloopError("no turns found: write lines as **A:** … and **B:** …")
    return meta, turns


def _say_voices(language):
    result = subprocess.run(["say", "-v", "?"], capture_output=True, text=True)
    voices = []
    for line in result.stdout.splitlines():
        import re
        m = re.match(r"(.+?)\s+([a-z]{2}_[A-Z]{2})\s+#", line)
        if m and m.group(2).startswith(language + "_") and m.group(1).strip() not in SAY_NOVELTY:
            voices.append(m.group(1).strip())
    voices.sort(key=lambda v: SAY_PREFERRED.index(v) if v in SAY_PREFERRED else len(SAY_PREFERRED))
    return voices


def _pcm_from_wav(data):
    import io
    import wave
    with wave.open(io.BytesIO(data)) as w:
        return w.getframerate(), w.getsampwidth(), w.getnchannels(), w.readframes(w.getnframes())


def _tts_say(text, voice, tmp):
    target = tmp / "turn.wav"
    subprocess.run(["say", "-v", voice, "-o", str(target), "--file-format=WAVE",
                    f"--data-format=LEI16@{SAMPLE_RATE}", text], check=True, capture_output=True)
    return _pcm_from_wav(target.read_bytes())


def _http_post(url, headers, payload):
    import urllib.request
    req = urllib.request.Request(url, data=json.dumps(payload).encode(), headers={"Content-Type": "application/json", **headers})
    with urllib.request.urlopen(req, timeout=120) as resp:
        return resp.read()


def _tts_openai(text, voice, tmp):
    data = _http_post("https://api.openai.com/v1/audio/speech",
                      {"Authorization": "Bearer " + os.environ["OPENAI_API_KEY"]},
                      {"model": os.environ.get("LEARNLOOP_OPENAI_TTS_MODEL", "gpt-4o-mini-tts"),
                       "voice": voice, "input": text, "response_format": "wav"})
    return _pcm_from_wav(data)


def _tts_elevenlabs(text, voice, tmp):
    data = _http_post(f"https://api.elevenlabs.io/v1/text-to-speech/{voice}?output_format=pcm_{SAMPLE_RATE}",
                      {"xi-api-key": os.environ["ELEVENLABS_API_KEY"]},
                      {"text": text, "model_id": os.environ.get("LEARNLOOP_ELEVENLABS_MODEL", "eleven_multilingual_v2")})
    return SAMPLE_RATE, 2, 1, data


def _tts_fake(text, voice, tmp):
    # Tests only: 10 ms of silence per word.
    return SAMPLE_RATE, 2, 1, b"\x00\x00" * (SAMPLE_RATE // 100) * max(1, len(text.split()))


def pick_engine(requested, language):
    if requested != "auto":
        return requested
    if os.environ.get("LEARNLOOP_TTS_FAKE"):
        return "fake"
    if shutil.which("say") and _say_voices(language):
        return "say"
    if os.environ.get("OPENAI_API_KEY"):
        return "openai"
    if os.environ.get("ELEVENLABS_API_KEY") and os.environ.get("LEARNLOOP_ELEVENLABS_VOICES"):
        return "elevenlabs"
    raise LearnloopError(f"no text-to-speech engine for language '{language}': on macOS `say` needs a voice for it, "
                         "or set OPENAI_API_KEY (or ELEVENLABS_API_KEY + LEARNLOOP_ELEVENLABS_VOICES). "
                         "The script itself is ready to use with any TTS tool.")


def engine_voices(engine, language):
    if engine == "say":
        voices = _say_voices(language)
        if not voices:
            raise LearnloopError(f"`say` has no voice for '{language}'")
        return voices[0], voices[1] if len(voices) > 1 else voices[0]
    if engine == "openai":
        a, _, b = os.environ.get("LEARNLOOP_OPENAI_VOICES", "alloy,verse").partition(",")
        return a, b or a
    if engine == "elevenlabs":
        a, _, b = os.environ.get("LEARNLOOP_ELEVENLABS_VOICES", "").partition(",")
        if not a:
            raise LearnloopError("set LEARNLOOP_ELEVENLABS_VOICES to two ElevenLabs voice IDs, comma-separated")
        return a, b or a
    return "fake-a", "fake-b"


def cmd_podcast_render(args):
    import tempfile
    import wave
    meta, turns = parse_podcast(Path(args.script).expanduser().read_text(encoding="utf-8"))
    language = args.language or meta.get("language", "en")
    engine = pick_engine(args.engine, language)
    voice = dict(zip("AB", engine_voices(engine, language)))
    tts = {"say": _tts_say, "openai": _tts_openai, "elevenlabs": _tts_elevenlabs, "fake": _tts_fake}[engine]
    out_path = Path(args.out).expanduser()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmpdir:
        tmp = Path(tmpdir)
        frames, params = [], None
        for host, text in turns:
            rate, width, channels, pcm = tts(text, voice[host], tmp)
            if params and params != (rate, width, channels):
                raise LearnloopError("engine returned mixed audio formats")
            params = (rate, width, channels)
            frames += [pcm, b"\x00" * width * channels * int(rate * 0.35)]
        wav_path = out_path if out_path.suffix == ".wav" else tmp / "episode.wav"
        with wave.open(str(wav_path), "wb") as w:
            w.setnchannels(params[2])
            w.setsampwidth(params[1])
            w.setframerate(params[0])
            w.writeframes(b"".join(frames))
        if out_path.suffix != ".wav":
            if not shutil.which("afconvert"):
                raise LearnloopError("only .wav output is available here (afconvert is macOS-only)")
            subprocess.run(["afconvert", "-f", "m4af", "-d", "aac", str(wav_path), str(out_path)], check=True, capture_output=True)
        seconds = sum(len(f) for f in frames) / (params[0] * params[1] * params[2])
    out({"ok": True, "file": str(out_path), "engine": engine, "voices": voice, "turns": len(turns),
         "minutes": round(seconds / 60, 1)})


# ---------------------------------------------------------------- cli


def build_parser():
    p = argparse.ArgumentParser(prog="learnloop")
    sub = p.add_subparsers(dest="group", required=True)

    config = sub.add_parser("config").add_subparsers(dest="cmd", required=True)
    config.add_parser("show").set_defaults(func=cmd_config_show)
    init = config.add_parser("init")
    init.add_argument("--layout", choices=["single", "per-topic"], required=True)
    init.add_argument("--root")
    init.add_argument("--git", default="true")
    init.add_argument("--auto-push", default="true")
    init.add_argument("--force", action="store_true")
    init.set_defaults(func=cmd_config_init)
    setp = config.add_parser("set")
    setp.add_argument("key")
    setp.add_argument("value")
    setp.set_defaults(func=cmd_config_set)

    learner = sub.add_parser("learner").add_subparsers(dest="cmd", required=True)
    learner.add_parser("sync").set_defaults(func=cmd_learner_sync)

    topic = sub.add_parser("topic").add_subparsers(dest="cmd", required=True)
    add = topic.add_parser("add")
    add.add_argument("slug")
    add.add_argument("--title", required=True)
    add.add_argument("--path")
    add.add_argument("--adopt", action="store_true")
    add.add_argument("--kind", choices=["general", "book", "lang"], default="general")
    add.set_defaults(func=cmd_topic_add)
    topic.add_parser("list").set_defaults(func=cmd_topic_list)
    tp = topic.add_parser("path")
    tp.add_argument("slug")
    tp.set_defaults(func=cmd_topic_path)
    rm = topic.add_parser("remove")
    rm.add_argument("slug")
    rm.set_defaults(func=cmd_topic_remove)

    deck = sub.add_parser("deck").add_subparsers(dest="cmd", required=True)
    dadd = deck.add_parser("add")
    dadd.add_argument("slug")
    dadd.add_argument("--json", required=True, help='card or list: {"q","a","tag","depth"}')
    dadd.set_defaults(func=cmd_deck_add)
    due = deck.add_parser("due")
    due.add_argument("slug", nargs="?")
    due.add_argument("--limit", type=int, default=8)
    due.set_defaults(func=cmd_deck_due)
    grade = deck.add_parser("grade")
    grade.add_argument("slug")
    grade.add_argument("id", type=int)
    grade.add_argument("result", choices=["pass", "fail"])
    grade.set_defaults(func=cmd_deck_grade)
    stats = deck.add_parser("stats")
    stats.add_argument("slug", nargs="?")
    stats.set_defaults(func=cmd_deck_stats)

    lang = sub.add_parser("lang").add_subparsers(dest="cmd", required=True)
    log = lang.add_parser("log")
    log.add_argument("slug")
    log.add_argument("--pattern", required=True, help="the rule, e.g. 'missing article before singular countable noun'")
    log.add_argument("--category", required=True, help="grammar | vocabulary | spelling | word-order | register | punctuation")
    log.add_argument("--example", default="", help="short, anonymised: 'I have meeting → I have a meeting'")
    log.set_defaults(func=cmd_lang_log)
    mis = lang.add_parser("mistakes")
    mis.add_argument("slug")
    mis.add_argument("--top", type=int, default=10)
    mis.set_defaults(func=cmd_lang_mistakes)

    book = sub.add_parser("book").add_subparsers(dest="cmd", required=True)
    ext = book.add_parser("extract")
    ext.add_argument("file", help="an .epub file")
    ext.add_argument("--out", required=True, help="folder for the text files, inside the topic's sources/")
    ext.set_defaults(func=cmd_book_extract)

    export = sub.add_parser("export").add_subparsers(dest="cmd", required=True)
    anki = export.add_parser("anki")
    anki.add_argument("slugs", nargs="*", help="topics to export (default: all)")
    anki.add_argument("--out", required=True, help=".txt (tab-separated, any Anki) or .apkg (needs genanki)")
    anki.set_defaults(func=cmd_export_anki)

    podcast = sub.add_parser("podcast").add_subparsers(dest="cmd", required=True)
    render = podcast.add_parser("render")
    render.add_argument("script", help="episode script: front matter + **A:** / **B:** turns")
    render.add_argument("--out", required=True, help=".m4a (macOS) or .wav")
    render.add_argument("--engine", choices=["auto", "say", "openai", "elevenlabs", "fake"], default="auto")
    render.add_argument("--language", help="ISO 639-1 code; default from the script's front matter")
    render.set_defaults(func=cmd_podcast_render)

    coach = sub.add_parser("coach")
    coach.add_argument("action", choices=["on", "off", "status"])
    coach.add_argument("language", nargs="?", help="ISO 639-1 code, e.g. en, de, fr")
    coach.add_argument("--slug", help="the language topic that collects the patterns")
    coach.set_defaults(func=cmd_coach)

    sync = sub.add_parser("sync").add_subparsers(dest="cmd", required=True)
    pull = sync.add_parser("pull")
    pull.add_argument("slug")
    pull.set_defaults(func=cmd_sync_pull)
    push = sync.add_parser("push")
    push.add_argument("slug")
    push.add_argument("--message", required=True)
    push.set_defaults(func=cmd_sync_push)
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        args.func(args)
    except (LearnloopError, json.JSONDecodeError, ValueError, KeyError, OSError, AttributeError, subprocess.CalledProcessError) as exc:
        out({"error": str(exc)})
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

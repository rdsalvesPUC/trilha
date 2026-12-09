"""The session log: one JSON line per prompt, hash-chained per file."""

import hashlib
import json
import re
from datetime import datetime
from pathlib import Path

from .redact import MARKER, describe_file, redact, strip_paths

FORMAT_VERSION = 1
LOG_DIR = "trilha"
MARKER_FILE = "config.json"  # in LOG_DIR: trilha is enabled in this project


def _utf8(text):
    # A lone surrogate (an emoji cut in half) would make the write fail.
    return str(text).encode("utf-8", "replace").decode("utf-8")


def _file_name_part(text):
    return re.sub(r"[^A-Za-z0-9_.-]", "-", text).strip(".") or "unknown"


def entry_hash(entry):
    """SHA-256 of the entry without its own `hash`, in a canonical JSON form."""
    body = {k: v for k, v in entry.items() if k != "hash"}
    canonical = json.dumps(body, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def _lines(path):
    # Not splitlines(): U+2028 inside a prompt is not a line break in JSON Lines.
    return [x for x in path.read_text(encoding="utf-8", errors="replace").split("\n") if x.strip()]


def record(project_dir, *, platform, session, author, prompt,
           branch=None, mode=None, files=(), now=None, home=None):
    """The single entry point for platform adapters: records one prompt.

    `project_dir` is the root of the repository and `files` the paths of the
    attached files, as the platform gave them. The prompt must already be free
    of text added by the app. Returns the session file, or None when trilha is
    not enabled in this project. Errors are raised: the adapter must catch them
    and let the prompt go through.
    """
    log_dir = Path(project_dir) / LOG_DIR
    if not (log_dir / MARKER_FILE).is_file():
        return None
    now = now or datetime.now().astimezone()
    folder = log_dir / _file_name_part(author)
    name = _file_name_part(session)
    # A session keeps its file, even past midnight: one file, one chain.
    existing = sorted(folder.glob(f"????-??-??_{name}.jsonl"))
    path = existing[0] if existing else folder / f"{now:%Y-%m-%d}_{name}.jsonl"

    previous, newline = "", ""
    if path.exists():
        lines = _lines(path)
        try:
            previous = json.loads(lines[-1])["hash"]
        except (IndexError, ValueError, KeyError, TypeError):
            pass  # damaged last line: keep recording, verify() will report it
        if lines and not path.read_bytes().endswith(b"\n"):
            newline = "\n"

    entry = {
        "v": FORMAT_VERSION,
        "ts": now.isoformat(timespec="seconds"),
        "platform": _utf8(platform),
        "session": _utf8(session),
        "author": _utf8(author),
        "branch": None if branch is None else _utf8(branch),
        "mode": None if mode is None else _utf8(mode),
        "prompt": redact(strip_paths(_utf8(prompt), project_dir, home)),
        "files": [describe_file(_utf8(f), project_dir, home) for f in files],
        "prev": previous,
    }
    entry["hash"] = entry_hash(entry)

    folder.mkdir(parents=True, exist_ok=True)
    # ponytail: no lock; a platform sends one prompt at a time per session.
    with open(path, "a", encoding="utf-8", newline="\n") as f:
        f.write(newline + _line(entry))
    return path


def _line(entry):
    return json.dumps(entry, ensure_ascii=False, separators=(",", ":")) + "\n"


def redact_log(path, text, now=None):
    """Manual redaction: hides `text` in one session file and rebuilds its chain.

    Each changed entry gets the time in `manual_redactions`, so the reader knows
    something was hidden, not what. Returns how many entries changed. A broken
    chain is refused: rebuilding it would make a tampered file look intact.
    """
    path = Path(path)
    if verify(path) is not None:
        raise ValueError("broken chain")
    stamp = (now or datetime.now().astimezone()).isoformat(timespec="seconds")
    marker = MARKER.format("manual")
    hits = 0

    def hide(value):
        nonlocal hits
        # Existing markers are left alone: "chave" must not break "chave de API".
        parts = re.split(r"(\*dado ocultado: [^*\n]*\*)", value)
        hits += sum(part.count(text) for part in parts[::2])
        parts[::2] = [part.replace(text, marker) for part in parts[::2]]
        return "".join(parts)

    entries, previous, changed = [json.loads(line) for line in _lines(path)], "", 0
    for entry in entries:
        before = hits
        entry["prompt"] = hide(entry["prompt"])
        for file in entry["files"]:
            for key in ("name", "path"):
                if key in file:
                    file[key] = hide(file[key])
        if hits > before:
            changed += 1
            entry["manual_redactions"] = [*entry.get("manual_redactions", []), stamp]
        entry["prev"] = previous
        entry["hash"] = previous = entry_hash(entry)

    if changed:
        # ponytail: no lock, like record(); replaced in one step, never half-written.
        temporary = path.with_suffix(".tmp")
        temporary.write_text("".join(map(_line, entries)), encoding="utf-8", newline="\n")
        temporary.replace(path)
    return changed


def verify(path):
    """Checks a session file's hash chain.

    Returns None if it is intact, or the number (from 1) of the first entry that
    does not match. Lines cut from the end cannot be detected: git history does.
    """
    previous = ""
    for number, line in enumerate(_lines(Path(path)), start=1):
        try:
            entry = json.loads(line)
            if entry["prev"] != previous or entry["hash"] != entry_hash(entry):
                return number
            previous = entry["hash"]
        except (ValueError, KeyError, TypeError, AttributeError):
            return number
    return None

"""The reading layer in Python: loading the logs and searching them.

The report itself is a fixed page (relatorio.html) that reads the logs in the
browser; see project.install_page and the `relatorio` command.
"""

import json
import unicodedata
from datetime import datetime
from pathlib import Path

from .record import LOG_DIR, _lines, verify



def load(root, author="*"):
    """Returns (prompts in time order, {session file: first broken line}).

    Damaged lines are skipped: verify() reports their file as altered.
    """
    prompts, broken = [], {}
    for path in sorted((Path(root) / LOG_DIR).glob(f"{author}/*.jsonl")):
        line_number = verify(path)
        if line_number:
            broken[path] = line_number
        previous = None
        for line in _lines(path):
            try:
                entry = json.loads(line)
                when = datetime.fromisoformat(entry["ts"])
                if when.tzinfo is None:
                    when = when.astimezone()
                prompt = {
                    "when": when,
                    "gap": None if previous is None else (when - previous).total_seconds(),
                    "path": path,
                    "author": path.parent.name,
                    "session": str(entry["session"]),
                    "platform": str(entry["platform"]),
                    "branch": str(entry["branch"] or ""),
                    "mode": str(entry["mode"] or ""),
                    "text": str(entry["prompt"]),
                    "files": [str(f.get("path") or f["name"]) for f in entry["files"]],
                    "manual": [datetime.fromisoformat(t)
                               for t in entry.get("manual_redactions", [])],
                }
            except (ValueError, KeyError, TypeError, AttributeError):
                continue
            previous = when
            prompts.append(prompt)
    prompts.sort(key=lambda p: p["when"])
    return prompts, broken



def _fold(text):
    return "".join(c for c in unicodedata.normalize("NFD", text)
                   if not unicodedata.combining(c)).casefold()


def search(root, words):
    """Prompts holding every word (ignoring case and accents), newest first."""
    words = [_fold(w) for w in words]
    prompts, _ = load(root)
    return [p for p in reversed(prompts)
            if all(w in _fold(p["text"] + " " + " ".join(p["files"])) for w in words)]


def snippet(text, words, size=200):
    """One line of `text` around the first word found."""
    line = " ".join(text.split())
    folded = _fold(line)
    found = [i for i in (folded.find(_fold(w)) for w in words) if i >= 0]
    start = max(0, min(found, default=0) - size // 3)
    end = start + size
    return ("…" if start else "") + line[start:end] + ("…" if end < len(line) else "")

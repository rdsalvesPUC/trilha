"""Hides sensitive data and absolute paths before anything reaches the disk."""

import math
import re
import tomllib
from collections import Counter
from functools import cache
from pathlib import Path

from .patterns import PATTERNS

MARKER = "*dado ocultado: {}*"

# ---------------------------------------------------------------------------
# gitleaks rules (gitleaks.toml, copied verbatim from v8.30.1, MIT license in
# gitleaks.LICENSE). They are written for Go's RE2; these are the adaptations.

# Rules we cannot use, with the reason.
SKIPPED_RULES = {
    "pkcs12-file": "matches a file path, has no content regex",
}
# Text replaced inside a rule's regex before compiling.
REGEX_FIXES = {
    # Python reads POSIX classes as something else, silently.
    "airtable-personnal-access-token": ("[[:alnum:]]", "[a-zA-Z0-9]"),
    # Would hide every full commit hash in a prompt that mentions Sourcegraph.
    "sourcegraph-access-token": ("|[a-fA-F0-9]{40})", ")"),
    # RE2 is linear; Python backtracks, and an unbounded .* after every "curl"
    # takes a minute on a 100 KB line.
    "curl-auth-header": (".*", ".{0,500}"),
    "curl-auth-user": (".*", ".{0,500}"),
}


def to_python(pattern, rule_id=""):
    """Translates an RE2 pattern to `re`; returns (pattern, flags)."""
    if rule_id in REGEX_FIXES:
        pattern = pattern.replace(*REGEX_FIXES[rule_id])
    flags = re.ASCII  # RE2's \w, \d and \b are ASCII
    # Python only accepts global flags at the start. Applying (?i) to the whole
    # pattern hides slightly more than gitleaks would; (?-i:...) still works.
    if "(?i)" in pattern:
        pattern = pattern.replace("(?i)", "")
        flags |= re.IGNORECASE
    return pattern.replace(r"\z", r"\Z"), flags


@cache
def _config():
    with open(Path(__file__).with_name("gitleaks.toml"), "rb") as f:
        return tomllib.load(f)


@cache
def compile_rule(pattern, rule_id=""):
    return re.compile(*to_python(pattern, rule_id))


def _entropy(text):
    return -sum(n / len(text) * math.log2(n / len(text)) for n in Counter(text).values())


def _allowed(allowlists, secret, match, line):
    for allow in allowlists:
        # With AND, every check must pass, including paths we do not have.
        if allow.get("condition") == "AND" and "paths" in allow:
            continue
        target = {"match": match, "line": line}.get(allow.get("regexTarget"), secret)
        if any(compile_rule(r).search(target) for r in allow.get("regexes", [])):
            return True
        if any(word.lower() in secret.lower() for word in allow.get("stopwords", [])):
            return True
    return False


def _gitleaks_spans(text):
    config = _config()
    lowered = text.lower()
    for rule in config["rules"]:
        rule_id = rule["id"]
        # The keyword check is part of each rule, not just a speed-up.
        if rule_id in SKIPPED_RULES or not any(
            k.lower() in lowered for k in rule.get("keywords", [])
        ):
            continue
        label = "chave privada" if rule_id == "private-key" else "chave de API"
        for m in compile_rule(rule["regex"], rule_id).finditer(text):
            group = rule.get("secretGroup") or next(
                (i for i in range(1, m.re.groups + 1) if m.group(i)), 0
            )
            secret = m.group(group)
            if not secret or _entropy(secret) <= rule.get("entropy", -1):
                continue
            start = text.rfind("\n", 0, m.start()) + 1
            end = text.find("\n", m.end())
            line = text[start:] if end < 0 else text[start:end]
            allowlists = [config["allowlist"], *rule.get("allowlists", [])]
            if not _allowed(allowlists, secret, m.group(0), line):
                yield (*m.span(group), label)


# Student numbers are never hidden, even when they look like a phone or a CPF.
# Only punctuation and a few words may sit between: "matrícula e CPF 529..."
# is a CPF.
_STUDENT_NUMBER = re.compile(
    r"(?i)matr[ií]cula(?:\s+d[oa]\s+alun[oa])?"
    r"(?:[\s:=.,-]|\b(?:é|eh|n[º°o]|n[uú]mero|num)\b)*$"
)


def _own_spans(text):
    for label, pattern, valid in PATTERNS:
        for m in re.finditer(pattern, text):
            groups = [i for i in range(1, m.re.groups + 1) if m.group(i)]
            for i in groups or [0]:
                if _STUDENT_NUMBER.search(text, max(0, m.start(i) - 40), m.start(i)):
                    continue
                if valid is None or valid(m.group(i)):
                    yield (*m.span(i), label)


def redact(text):
    """Returns `text` with every sensitive span replaced by a visible marker."""
    # All spans are found on the original text, then replaced in one pass, so
    # no rule ever matches inside another rule's marker.
    spans = [*_gitleaks_spans(text), *_own_spans(text)]
    merged = []
    for start, end, label in sorted(spans, key=lambda s: s[0]):  # stable: gitleaks first
        if merged and start < merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end, label])
    for start, end, label in reversed(merged):
        text = text[:start] + MARKER.format(label) + text[end:]
    return text


# ---------------------------------------------------------------------------
# Absolute paths carry the student's user name, so they are never recorded:
# project files become relative paths, anything else keeps only its name.

def _folder_regex(folder):
    """Matches `folder` written with any slash style, also as /c/... in Git Bash."""
    parts = [p for p in re.split(r"[\\/]+", str(folder)) if p]
    if parts and re.fullmatch(r"[A-Za-z]:", parts[0]):
        drive = parts.pop(0)[0]
        head, flags = rf"(?:\b{drive}:|(?<![\w.])(?:/mnt)?/{drive})", re.IGNORECASE
    else:
        head, flags = r"(?<![\w.])", 0
    body = "".join(r"[\\/]+" + re.escape(p) for p in parts)
    return re.compile(head + body + r"(?![\w-]|\.\w)", flags)


# Start of an absolute path. POSIX paths only count under well-known system
# folders: "/api/users/1" is a route, not a file on this machine.
_ROOT = (
    r"(?:"
    r"(?<![A-Za-z0-9])[A-Za-z]:(?P<sep>[\\/])[\\/]*"
    r"|\\\\[A-Za-z0-9][\w.-]+\\(?=[\w$. -]+\\)"
    r"|(?<![\w.~])~[\\/]+"
    r"|(?<![\w.])(?<!:/)(?:/mnt)?(?:/[a-z](?=/Users/))?"
    r"/(?=(?:home|Users|root|Volumes|mnt|media|tmp|var|private|opt|etc|usr|srv|workspaces)/)"
    r")"
)
_SEGMENT = r"""[^\\/\s"'`<>|*?:]+"""
# A folder name, which may contain spaces if the same kind of slash follows it
# (any slash after ~ or a network share). Long names: "Ana Carolina de Souza e Silva".
_FOLDERS = (
    rf"(?:{_SEGMENT}(?:(?: {_SEGMENT}){{0,7}}(?=(?(sep)(?P=sep)|[\\/])))?[\\/]+)*"
)
_ABSOLUTE = re.compile(_ROOT + _FOLDERS)


def strip_paths(text, project_dir, home=None):
    """Rewrites every absolute path found in `text`."""
    home = str(home or Path.home())
    text = _folder_regex(project_dir).sub("\0", text)
    text = re.sub("\0" r"[\\/]+([^\s\"'`<>|]*)", lambda m: re.sub(r"[\\/]+", "/", m[1]), text)
    text = text.replace("\0", ".")
    # The home folder goes first: a user name with spaces is only safe this way.
    text = _folder_regex(home).sub("~", text)
    return _ABSOLUTE.sub("", text)


def describe_file(path, project_dir, home=None):
    """The `files` entry for one attached file: name, type and relative path."""
    path = str(path)
    project = _folder_regex(project_dir).match(path)
    if project:
        relative = path[project.end():]
    elif re.match(r"[A-Za-z]:|[\\/~]", path):
        relative = None
    else:
        relative = path
    parts = []
    for part in re.split(r"[\\/]+", relative or ""):
        if part == "..":
            if not parts:  # climbs out of the project
                parts = []
                break
            parts.pop()
        elif part not in ("", "."):
            parts.append(part)
    name = re.split(r"[\\/]+", path.rstrip("\\/"))[-1]
    extension = name.rpartition(".")[2].lower() if "." in name[1:] else ""
    entry = {"name": redact(name), "type": extension}
    if parts:
        entry["path"] = redact("/".join(parts))
    return entry

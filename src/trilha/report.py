"""The reading layer: search, and the report per student and per branch.

A report depends only on the logs on disk, with no generation time: the same
logs give the same files, so a commit only changes a report that has news.
"""

import html
import json
import re
import unicodedata
from datetime import datetime
from pathlib import Path

from .record import LOG_DIR, _file_name_part, _lines, verify

TRUNKS = ("main", "master")
LONG_CHARS, LONG_LINES = 600, 10  # longer prompts start collapsed
PLATFORMS = {"claude-code": "Claude Code", "codex": "Codex"}
_MARKER = re.compile(r"\*dado ocultado: [^*\n]*\*")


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


def slug(branch):
    """The report file name of a branch."""
    return _file_name_part(branch) if branch else "sem-branch"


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


def _when(moment):
    return f"{moment:%d/%m/%Y %H:%M}"


def _gap(seconds):
    seconds = max(0, int(seconds))
    if seconds < 60:
        return f"{seconds} s"
    if seconds < 3600:
        return f"{seconds // 60} min"
    if seconds < 86400:
        return f"{seconds // 3600} h {seconds % 3600 // 60:02d} min"
    return f"{seconds // 86400} d {seconds % 86400 // 3600} h"


def _plural(count, word, plural=None):
    return f"{count} {word if count == 1 else plural or word + 's'}"


def _platform(name):
    return PLATFORMS.get(name, name)


def _summary(author, prompts, broken):
    """The header of a report."""
    branches = sorted({p["branch"] for p in prompts})
    trunk = all(b in TRUNKS for b in branches)
    name = ", ".join(b or "sem branch (HEAD destacado)" for b in branches)
    files = {}
    for p in prompts:
        for f in p["files"]:
            files[f] = files.get(f, 0) + 1
    manual = sorted(t for p in prompts for t in p["manual"])
    markers = sum(len(_MARKER.findall(" ".join([p["text"], *p["files"]]))) for p in prompts)
    automatic = markers - sum(" ".join([p["text"], *p["files"]]).count(
        "*dado ocultado: manual*") for p in prompts)
    paths = {p["path"] for p in prompts}
    # A file too damaged to yield any prompt still has to be reported.
    altered = [f"{path.name}, linha {line}" for path, line in sorted(broken.items())]
    return {
        "author": author,
        "branch": name,
        "trunk": trunk,
        "rows": [
            ("Aluno", author),
            ("Branch", name + (" (trabalho direto na main, sem branch)" if trunk else "")),
            ("Período", f"{_when(prompts[0]['when'])} a {_when(prompts[-1]['when'])}"),
            ("Sessões", str(len(paths))),
            ("Prompts", str(len(prompts))),
            ("Plataformas", ", ".join(sorted({_platform(p["platform"]) for p in prompts}))),
            ("Arquivos enviados à IA", ", ".join(
                f if n == 1 else f"{f} ({n}×)" for f, n in files.items()) or "nenhum"),
            ("Ocultações automáticas", str(automatic)),
            ("Ocultações manuais", "nenhuma" if not manual else
             f"{len(manual)} (em {', '.join(dict.fromkeys(_when(t) for t in manual))})"),
            ("Integridade", "ALTERADO: " + "; ".join(altered) if altered else "íntegro"),
        ],
        "altered": bool(altered),
    }


def _timeline(prompts, by_day):
    """[(day or None, [(session number, prompts)])], in time order."""
    numbers, days = {}, {}
    for p in prompts:
        numbers.setdefault(p["path"], len(numbers) + 1)
        day = f"{p['when']:%d/%m/%Y}" if by_day else None
        days.setdefault(day, {}).setdefault(numbers[p["path"]], []).append(p)
    return [(day, list(sessions.items())) for day, sessions in days.items()]


def _session_title(number, prompts):
    first = prompts[0]
    return (f"Sessão {number} · {_when(first['when'])} · {_platform(first['platform'])} · "
            f"{_plural(len(prompts), 'prompt')}")


def _meta(p):
    parts = [f"{p['when']:%H:%M}"]
    if p["gap"] is not None:
        parts.append(f"{_gap(p['gap'])} depois do anterior")
    if p["mode"] and p["mode"] != "default":
        parts.append(f"modo {p['mode']}")
    parts += [f"ocultação manual em {_when(t)}" for t in p["manual"]]
    return parts


def _is_long(text):
    return len(text) > LONG_CHARS or text.count("\n") >= LONG_LINES


# ---------------------------------------------------------------------------
# Markdown: the prompt is the student's text, never Markdown or HTML of ours.

def _md(text):
    """Escapes only what GitHub would read as formatting: the raw file shows in diffs."""
    text = re.sub(r"([\\`*_\[\]<>&|~$#])", r"\\\1", text)
    # At the start of a line: lists and heading underlines.
    return re.sub(r"^(\d*)([-+=.)])", r"\1\\\2", text)


def _md_quote(text):
    """A quoted block that keeps line breaks and indentation, and wraps."""
    lines = []
    for line in text.replace("\r", "").split("\n"):
        indent = len(line) - len(line.lstrip(" \t"))
        spaces = len(line[:indent].expandtabs(4))
        lines.append("&nbsp;" * spaces + _md(line[indent:]))
    return "> " + "<br>\n> ".join(lines)


def markdown(summary, timeline, html_name):
    out = [f"# Trilha de {_md(summary['author'])}: {_md(summary['branch'])}", "",
           "| | |", "|---|---|"]
    out += [f"| **{label}** | {_md(value)} |" for label, value in summary["rows"]]
    out += ["", f"Versão com busca e filtros: baixe e abra `{html_name}` no navegador.", ""]
    for day, sessions in timeline:
        if day:
            out += [f"## {day}", ""]
        for number, prompts in sessions:
            out += [f"{'###' if day else '##'} {_session_title(number, prompts)}", ""]
            for p in prompts:
                out += [f"**{_md(' · '.join(_meta(p)))}**", ""]
                if p["files"]:
                    out += [f"📎 {_md(', '.join(p['files']))}", ""]
                if not p["text"]:
                    out += ["*(só anexos)*", ""]
                elif _is_long(p["text"]):
                    start = html.escape(snippet(p["text"], [], 100))
                    out += ["<details>",
                            f"<summary>{start} ({len(p['text'])} caracteres)</summary>", "",
                            _md_quote(p["text"]), "", "</details>", ""]
                else:
                    out += [_md_quote(p["text"]), ""]
    return "\n".join(out)


# ---------------------------------------------------------------------------
# HTML: one file, no external resources, opens offline.

_CSS = """
:root{color-scheme:light dark;--bg:#f6f5f2;--card:#fff;--ink:#141a24;--muted:#626b78;
--line:#e2dfd8;--accent:#3c6f6c;--soft:#e8f0ef;--bad:#c02c24}
@media(prefers-color-scheme:dark){:root{--bg:#11151c;--card:#1a202a;--ink:#e8e6e1;
--muted:#9aa3b0;--line:#2c3441;--accent:#7fb8b4;--soft:#203033;--bad:#ff7b72}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);
font:15px/1.55 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
main{max-width:860px;margin:0 auto;padding:32px 20px 80px}
h1{font-size:24px;margin:0 0 4px;overflow-wrap:anywhere}
h2{font-size:18px;margin:36px 0 0}
h3{font-size:13px;font-weight:600;color:var(--muted);margin:28px 0 10px;
text-transform:uppercase;letter-spacing:.04em}
.sub{color:var(--muted);margin:0 0 20px}
dl{display:grid;grid-template-columns:max-content 1fr;gap:6px 20px;margin:0;
background:var(--card);border:1px solid var(--line);border-radius:10px;padding:16px 20px}
dt{color:var(--muted)}dd{margin:0;overflow-wrap:anywhere}
.bad{color:var(--bad);font-weight:600}
.filters{position:sticky;top:0;background:var(--bg);display:flex;flex-wrap:wrap;gap:10px;
align-items:center;padding:12px 0;margin-top:20px;border-bottom:1px solid var(--line)}
input[type=search]{flex:1;min-width:200px}
input,select,button{font:inherit;color:var(--ink);background:var(--card);
border:1px solid var(--line);border-radius:6px;padding:6px 10px}
label{display:flex;gap:6px;align-items:center}
#count{color:var(--muted);font-size:13px}
article{background:var(--card);border:1px solid var(--line);border-left:3px solid var(--accent);
border-radius:8px;padding:10px 16px;margin:0 0 10px}
.meta{display:flex;flex-wrap:wrap;gap:6px;align-items:center;font-size:12.5px;
color:var(--muted);margin-bottom:6px}
.meta b{color:var(--ink);font-size:13.5px}
.tag{background:var(--soft);color:var(--accent);border-radius:99px;padding:1px 9px}
.text{white-space:pre-wrap;overflow-wrap:anywhere;margin:0}
summary{cursor:pointer;overflow-wrap:anywhere;color:var(--muted)}
details[open] summary{margin-bottom:8px}
mark{background:var(--soft);color:var(--accent);border-radius:3px;padding:0 3px;font-style:italic}
[hidden]{display:none!important}
@media print{.filters{display:none}article{break-inside:avoid}}
"""

_JS = """
const $=s=>document.querySelector(s),all=s=>[...document.querySelectorAll(s)];
const fold=s=>s.normalize('NFD').replace(/\\p{M}/gu,'').toLowerCase();
const cards=all('article').map(e=>[e,fold(e.textContent)]);
function filter(){
  const q=fold($('#q').value),mode=$('#mode').value,files=$('#files').checked;
  let n=0;
  for(const [e,text] of cards){
    const show=text.includes(q)&&(!mode||e.dataset.mode===mode)&&(!files||!!e.dataset.files);
    e.hidden=!show;n+=show;
  }
  for(const s of all('section'))s.hidden=!s.querySelector('article:not([hidden])');
  $('#count').textContent=n+' de '+cards.length+' prompts';
}
for(const id of ['#q','#mode','#files'])$(id).addEventListener('input',filter);
const openAll=v=>all('details').forEach(d=>d.open=v);
$('#open').addEventListener('click',()=>openAll(all('details').some(d=>!d.open)));
addEventListener('beforeprint',()=>openAll(true));
filter();
"""


def _h(text):
    return html.escape(text)


def _marked(text):
    """Escaped text with the redaction markers highlighted."""
    return _MARKER.sub(lambda m: f"<mark>{m[0].strip('*')}</mark>", _h(text))


def _html_prompt(p):
    time, *rest = _meta(p)
    out = [f'<article data-mode="{_h(p["mode"])}" data-files="{"1" if p["files"] else ""}">',
           f'<div class="meta"><b>{time}</b>',
           *(f"<span>· {_h(part)}</span>" for part in rest),
           *(f'<span class="tag">📎 {_marked(f)}</span>' for f in p["files"]), "</div>"]
    body = f'<p class="text">{_marked(p["text"])}</p>'
    if _is_long(p["text"]):
        start = _h(snippet(p["text"], [], 100))
        body = f"<details><summary>{start} ({len(p['text'])} caracteres)</summary>{body}</details>"
    return "".join([*out, body, "</article>"])


def page(summary, timeline):
    rows = "".join(
        f'<dt>{label}</dt><dd{" class=bad" if label == "Integridade" and summary["altered"] else ""}>'
        f"{_h(value)}</dd>" for label, value in summary["rows"])
    modes = sorted({p["mode"] for _, sessions in timeline for _, prompts in sessions
                    for p in prompts if p["mode"] not in ("", "default")})
    options = "".join(f'<option value="{_h(m)}">{_h(m)}</option>' for m in modes)
    body = []
    for day, sessions in timeline:
        if day:
            body.append(f"<section><h2>{day}</h2>")
        for number, prompts in sessions:
            body.append(f"<section><h3>{_h(_session_title(number, prompts))}</h3>")
            body += [_html_prompt(p) for p in prompts]
            body.append("</section>")
        if day:
            body.append("</section>")
    title = f"Trilha de {_h(summary['author'])}: {_h(summary['branch'])}"
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<style>{_CSS}</style>
</head>
<body>
<main>
<h1>👣 {title}</h1>
<p class="sub">Os prompts, na ordem em que foram enviados. As respostas da IA não são gravadas.</p>
<dl>{rows}</dl>
<div class="filters">
<input type="search" id="q" placeholder="Buscar nos prompts" aria-label="Buscar nos prompts">
<select id="mode" aria-label="Modo"><option value="">Todos os modos</option>{options}</select>
<label><input type="checkbox" id="files">Só com arquivos</label>
<button type="button" id="open">Abrir/fechar longos</button>
<span id="count"></span>
</div>
{chr(10).join(body)}
</main>
<script>{_JS}</script>
</body>
</html>
"""


def _write(path, content):
    if not path.is_file() or path.read_text(encoding="utf-8", errors="replace") != content:
        path.write_text(content, encoding="utf-8", newline="\n")


def write_reports(root, author):
    """Writes `<branch>.md` and `.html` for every branch in this student's logs.

    Returns {slug: path of the .html}.
    """
    folder = _file_name_part(author)
    prompts, broken = load(root, folder)
    groups = {}
    for p in prompts:
        # Case-insensitive: Windows would give "Feat" and "feat" the same file.
        groups.setdefault(slug(p["branch"]).casefold(), []).append(p)
    unreadable = set(broken) - {p["path"] for p in prompts}
    written = {}
    for group in groups.values():
        name = slug(group[0]["branch"])
        paths = {p["path"] for p in group} | unreadable
        summary = _summary(folder, group, {k: v for k, v in broken.items() if k in paths})
        timeline = _timeline(group, by_day=summary["trunk"])
        base = Path(root) / LOG_DIR / folder / name
        html_path = base.parent / f"{name}.html"
        _write(base.parent / f"{name}.md", markdown(summary, timeline, html_path.name))
        _write(html_path, page(summary, timeline))
        written[name] = html_path
    return written

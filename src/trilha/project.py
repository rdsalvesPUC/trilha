"""What trilha needs around the log: git, the GitHub login, enable and disable."""

import json
import re
import subprocess
import time
from datetime import datetime
from pathlib import Path

from .record import FORMAT_VERSION, LOG_DIR, MARKER_FILE

AUTHOR_FILE = "author"  # in the plugin data folder: one login per machine
OFF_FILE = "trilha-off"  # in the Git folder: `desligar` for this clone only
SIGNATURE = "# trilha pre-commit"
PAGE = Path(__file__).with_name("relatorio.html")  # copied into LOG_DIR
MEMBERS = "integrantes.json"  # in LOG_DIR: the repository's collaborators on GitHub
MEMBERS_CHECKED = "trilha-members-checked"  # in the Git folder: when we last asked
PRE_COMMIT = f"""#!/bin/sh
{SIGNATURE}
# Written by trilha: edits here are lost.
# `git commit <paths>` uses a temporary index: adding there would show the log
# as deleted in the real one. The next full commit takes it.
case "$GIT_INDEX_FILE" in *next-index*) exit 0 ;; esac
if [ -d {LOG_DIR} ]; then
  git add -- {LOG_DIR} || true
fi
"""


def run(*command, cwd=None):
    """Output of a command, or None if it is missing, fails or hangs."""
    try:
        done = subprocess.run(command, cwd=cwd, capture_output=True, encoding="utf-8",
                              errors="replace", timeout=10, check=True)
    except (OSError, subprocess.SubprocessError):
        return None
    return done.stdout.strip()


def enabled_root(folder):
    """The repository holding `folder`, if trilha is enabled in it."""
    folder = Path(folder).resolve()
    for candidate in (folder, *folder.parents):
        if (candidate / LOG_DIR / MARKER_FILE).is_file():
            return candidate
        if (candidate / ".git").exists():  # never reach into an outer repository
            return None
    return None


def github_login():
    # Read from gh's own configuration: works offline and inside a sandbox.
    return run("gh", "config", "get", "-h", "github.com", "user") or None


def stored_author(data_dir):
    try:
        return (Path(data_dir) / AUTHOR_FILE).read_text(encoding="utf-8").strip() or None
    except (OSError, TypeError):
        return None


def store_author(data_dir, login):
    Path(data_dir).mkdir(parents=True, exist_ok=True)
    (Path(data_dir) / AUTHOR_FILE).write_text(login + "\n", encoding="utf-8")


def install_pre_commit(root):
    """Installs or updates the git hook. False if another tool owns the hooks."""
    folder = run("git", "rev-parse", "--git-path", "hooks", cwd=root)
    git_dir = run("git", "rev-parse", "--git-common-dir", cwd=root)
    if folder is None or git_dir is None:
        raise RuntimeError("git did not say where the hooks are")
    path = (Path(root) / folder / "pre-commit").resolve()
    # core.hooksPath may point into the project or to every repository of the machine.
    if not path.is_relative_to((Path(root) / git_dir).resolve()):
        return False
    script = PRE_COMMIT
    if path.exists():
        current = path.read_text(encoding="utf-8", errors="replace")
        if SIGNATURE not in current:
            return False
        if current == script:
            return True
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(script, encoding="utf-8", newline="\n")
    path.chmod(0o755)
    return True


def _page_version(text):
    found = re.search(r'name="trilha-page" content="(\d+)"', text)
    return int(found.group(1)) if found else 0


def install_page(root):
    """Copies the report page into the project, never over a newer one.

    The page holds no data, so every student writes the same file and Git sees
    no conflict; only two students on different trilha versions could differ.
    """
    page = PAGE.read_text(encoding="utf-8")
    target = Path(root) / LOG_DIR / PAGE.name
    if target.exists() and _page_version(target.read_text(encoding="utf-8", errors="replace")) \
            >= _page_version(page):
        return
    target.write_text(page, encoding="utf-8", newline="\n")


def refresh_members(root, max_age=86400):
    """Writes the GitHub collaborators to LOG_DIR/MEMBERS, at most once a day.

    They are who should appear in the report, even without a single prompt.
    """
    git_dir = run("git", "rev-parse", "--git-common-dir", cwd=root)
    if git_dir is None:
        return
    stamp = Path(root) / git_dir / MEMBERS_CHECKED
    if stamp.exists() and time.time() - stamp.stat().st_mtime < max_age:
        return
    stamp.write_text("", encoding="utf-8")
    # gh fills in {owner}/{repo} from the repository's remote.
    # ponytail: up to 10 s once a day inside a prompt; move to the background if it shows.
    logins = run("gh", "api", "repos/{owner}/{repo}/collaborators", "--paginate",
                 "--jq", ".[].login", cwd=root)
    if not logins:
        return  # not on GitHub, offline, or no access: keep what is there
    path = Path(root) / LOG_DIR / MEMBERS
    content = json.dumps({"collaborators": sorted(set(logins.split()), key=str.casefold)},
                         ensure_ascii=False, indent=1) + "\n"
    if not path.exists() or path.read_text(encoding="utf-8", errors="replace") != content:
        path.write_text(content, encoding="utf-8", newline="\n")


def last_prompt(root, author=None):
    """When the last prompt was recorded (of `author`, or of anyone)."""
    times = []
    for path in (Path(root) / LOG_DIR).glob(f"{author or '*'}/*.jsonl"):
        for line in path.read_text(encoding="utf-8", errors="replace").split("\n"):
            try:
                times.append(datetime.fromisoformat(json.loads(line)["ts"]).astimezone())
            except (ValueError, KeyError, TypeError):
                pass
    return max(times, default=None)


def enable(folder, data_dir=None):
    """Returns (success, messages for the person)."""
    root = run("git", "rev-parse", "--show-toplevel", cwd=folder)
    if root is None:
        if run("git", "--version") is None:
            return False, ["Git não encontrado. Instale o Git e tente de novo."]
        return False, ["Esta pasta não é um repositório Git. Rode `git init` e tente de novo."]
    root = Path(root)
    login = github_login()
    if not login:
        return False, ["Usuário do GitHub não encontrado. Instale o GitHub CLI (`gh`), "
                       "rode `gh auth login` e tente de novo."]
    messages = []
    marker = root / LOG_DIR / MARKER_FILE
    off = off_file(root)
    if marker.is_file() and off and off.is_file():
        off.unlink()
        messages.append("Trilha religado para você neste projeto: os próximos prompts serão "
                        "gravados em trilha/.")
    elif marker.is_file():
        messages.append("O trilha já estava ligado neste projeto.")
    else:
        marker.parent.mkdir(parents=True, exist_ok=True)
        marker.write_text(json.dumps({"v": FORMAT_VERSION}) + "\n", encoding="utf-8")
        messages.append("Trilha ligado: os próximos prompts deste projeto serão gravados "
                        "em trilha/.")
    messages.append(f"Autor: {login}")
    # A sandbox may forbid these two writes; the capture hook does both later.
    if data_dir:
        try:
            store_author(data_dir, login)
        except OSError:
            pass
    try:
        install_page(root)
        refresh_members(root, max_age=0)
        if not install_pre_commit(root):
            messages.append("Atenção: os hooks do Git deste repositório são de outra ferramenta "
                            "(um pre-commit próprio ou o `core.hooksPath`). Acrescente no "
                            "pre-commit dela a linha `git add -- trilha`.")
    except (OSError, RuntimeError):
        messages.append("O pre-commit do Git ou a página do relatório não puderam ser criados "
                        "agora; serão criados no próximo prompt.")
    when = last_prompt(root, login)
    messages.append(f"Último prompt gravado: {when:%d/%m/%Y %H:%M}" if when
                    else "Último prompt gravado: nenhum ainda.")
    return True, messages


def off_file(root):
    """The switch that turns trilha off for this clone only.

    It lives in the Git folder, so it is never committed: disabling stops the
    person who ran it, never the colleagues who share the committed marker.
    """
    git_dir = run("git", "rev-parse", "--git-common-dir", cwd=root)
    return None if git_dir is None else Path(root) / git_dir / OFF_FILE


def switched_off(root):
    off = off_file(root)
    return off is not None and off.is_file()


def disable(folder):
    root = enabled_root(folder)
    if root is None or switched_off(root):
        return True, ["O trilha não está ligado para você neste projeto."]
    off = off_file(root)
    if off is None:
        return False, ["Não foi possível desligar: o Git não respondeu. Tente de novo."]
    off.write_text("", encoding="utf-8")
    return True, ["Trilha desligado para você neste projeto: nada novo seu será gravado. "
                  "Os colegas do grupo continuam gravando, e o que já foi gravado continua "
                  "em trilha/. Para voltar, ligue de novo."]

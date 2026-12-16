"""Capture adapter: the UserPromptSubmit hook of Claude Code and Codex.

Translates the platform's JSON into a call to the core. It must never get in the
way: no output, always exit 0, errors go to a log in the plugin data folder.
"""

import json
import os
import re
import sys
import traceback
from datetime import datetime
from pathlib import Path

# A file written inside the plugin folder can revoke the hook's approval on Codex.
sys.dont_write_bytecode = True

_APP_BLOCKS = re.compile(r"<system-reminder>.*?</system-reminder>", re.DOTALL)
_CLAUDE_MENTION = re.compile(r'@"([^"\n]+)"')
_CODEX_FILES = "# Files mentioned by the user:"
_CODEX_REQUEST = re.compile(r"^## My request[^\n]*:[ \t]*$", re.MULTILINE)
_CODEX_FILE = re.compile(r"^## .+?: (.+?)[ \t\r]*$", re.MULTILINE)


def normalize(platform, prompt):
    """Returns (what the person wrote, paths of the attached files)."""
    if platform == "claude-code":
        prompt = _APP_BLOCKS.sub("", prompt).strip()
        return prompt, _CLAUDE_MENTION.findall(prompt)
    prompt = prompt.strip()
    request = _CODEX_REQUEST.search(prompt)
    if not (request and prompt.startswith(_CODEX_FILES)):
        return prompt, []
    return prompt[request.end():].strip(), _CODEX_FILE.findall(prompt[:request.start()])


def capture(payload, platform, data_dir):
    from trilha import project
    from trilha.record import record

    root = project.enabled_root(payload["cwd"])
    if root is None or project.switched_off(root):
        return
    prompt, files = normalize(platform, payload["prompt"])
    if not (prompt or files):
        return
    # `ligar` stores the login; a colleague who only cloned never ran it.
    author = project.stored_author(data_dir)
    if not author:
        author = project.github_login()
        if author and data_dir:
            try:
                project.store_author(data_dir, author)
            except OSError:
                pass  # only a cache: the prompt still gets recorded
    author = author or "unknown"
    record(root, platform=platform, session=payload["session_id"],
           author=author, prompt=prompt, files=files,
           branch=project.run("git", "branch", "--show-current", cwd=root) or None,
           mode=payload.get("permission_mode"))
    project.install_pre_commit(root)
    project.install_page(root)
    project.refresh_members(root)


def main():
    data_dir = None
    try:
        # PLUGIN_ROOT only exists on Codex.
        platform = "codex" if os.environ.get("PLUGIN_ROOT") else "claude-code"
        data_dir = os.environ.get("PLUGIN_DATA") or os.environ.get("CLAUDE_PLUGIN_DATA")
        # Bytes: Windows would decode a piped stdin as cp1252.
        capture(json.loads(sys.stdin.buffer.read().decode("utf-8")), platform, data_dir)
    except BaseException:
        try:
            Path(data_dir).mkdir(parents=True, exist_ok=True)
            with open(Path(data_dir) / "errors.log", "a", encoding="utf-8",
                      errors="replace") as log:
                log.write(f"{datetime.now().isoformat(timespec='seconds')}\n"
                          f"{traceback.format_exc()}\n")
        except BaseException:
            pass


if __name__ == "__main__":
    main()
    sys.exit(0)

"""The reading layer: loading, search, manual redaction, verification and the page."""

import json
import re
import shutil
import subprocess
import tempfile
import unittest
from unittest import mock
from datetime import datetime, timedelta, timezone
from pathlib import Path

from trilha import project
from trilha.record import record, redact_log, verify
from trilha.report import load, search, snippet

TZ = timezone(timedelta(hours=-3))
START = datetime(2026, 12, 1, 14, 0, tzinfo=TZ)


class Logs(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        (self.root / "trilha").mkdir()
        (self.root / "trilha" / "config.json").write_text('{"v": 1}', encoding="utf-8")

    def add(self, prompt, minutes=0, author="aluno123", session="s1", branch="feat/login",
            mode="default", files=()):
        return record(self.root, platform="claude-code", session=session, author=author,
                      prompt=prompt, branch=branch, mode=mode, files=files,
                      now=START + timedelta(minutes=minutes))

    def read(self, name, author="aluno123"):
        return (self.root / "trilha" / author / name).read_text(encoding="utf-8")

    def test_tampering_is_detected_and_shown(self):
        path = self.add("faz aí")
        self.add("corrija o teste", minutes=1)
        path.write_text(path.read_text(encoding="utf-8").replace("faz aí", "planeje com calma"),
                        encoding="utf-8")
        self.assertEqual(verify(path), 1)
        self.assertEqual(load(self.root)[1], {path: 1})
        with self.assertRaises(ValueError):  # redacting must not repair the chain
            redact_log(path, "calma")
        self.assertEqual(verify(path), 1)

    def test_destroyed_file_is_still_reported(self):
        self.add("um")
        bad = self.root / "trilha" / "aluno123" / "2026-12-01_s2.jsonl"
        bad.write_text("lixo\n[1]\n", encoding="utf-8")
        prompts, broken = load(self.root)
        self.assertEqual((len(prompts), broken), (1, {bad: 1}))

    def test_manual_redaction(self):
        path = self.add("oi")
        self.add("moro na Rua das Flores, 10", minutes=1, files=["Rua das Flores.png"])
        self.add("a chave de acesso é api_key", minutes=2)
        self.assertEqual(redact_log(path, "Rua das Flores", START + timedelta(hours=1)), 1)
        self.assertIsNone(verify(path))
        entries = [json.loads(x) for x in path.read_text(encoding="utf-8").splitlines()]
        self.assertEqual(entries[1]["prompt"], "moro na *dado ocultado: manual*, 10")
        self.assertEqual(entries[1]["manual_redactions"], ["2026-12-01T15:00:00-03:00"])
        self.assertNotIn("manual_redactions", entries[2])
        self.add("segue", minutes=70)  # the session goes on, on the new chain
        self.assertIsNone(verify(path))
        redact_log(path, "manual")  # never inside a marker
        self.assertIn("*dado ocultado: manual*", path.read_text(encoding="utf-8"))

    def test_search(self):
        self.add("Faça a AUTENTICAÇÃO com token")
        self.add("outra coisa", minutes=1)
        self.add("autenticacao de novo", minutes=2, author="colega456", session="s9")
        self.assertEqual([p["author"] for p in search(self.root, ["autenticação"])],
                         ["colega456", "aluno123"])
        self.assertEqual(len(search(self.root, ["autenticacao", "token"])), 1)
        short = snippet("x " * 500 + "agulha " + "y " * 500, ["agulha"])
        self.assertIn("agulha", short)
        self.assertLessEqual(len(short), 202)


class Page(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        (self.root / "trilha").mkdir()
        (self.root / "trilha" / "config.json").write_text('{"v": 1}', encoding="utf-8")
        self.page = self.root / "trilha" / "relatorio.html"

    def test_page_is_self_contained_and_holds_no_data(self):
        project.install_page(self.root)
        text = self.page.read_text(encoding="utf-8")
        self.assertIn("const FILES=/*FILES*/null;", text)
        for external in ("http://", "https://", "src=", "<link", "@import"):
            self.assertNotIn(external, text)

    def test_page_is_never_replaced_by_an_older_one(self):
        project.install_page(self.root)
        newer = self.page.read_text(encoding="utf-8").replace(
            'name="trilha-page" content="', 'name="trilha-page" content="9')
        self.page.write_text(newer, encoding="utf-8")
        project.install_page(self.root)
        self.assertEqual(self.page.read_text(encoding="utf-8"), newer)
        self.page.write_text("<!-- old page -->", encoding="utf-8")
        project.install_page(self.root)
        self.assertEqual(self.page.read_text(encoding="utf-8"),
                         project.PAGE.read_text(encoding="utf-8"))

    def test_members_come_from_github_once_a_day(self):
        calls = []

        def run(*command, cwd=None):
            calls.append(command[0])
            return ".git" if command[0] == "git" else "Zeca\nana\nana"

        (self.root / ".git").mkdir()
        with mock.patch.object(project, "run", run):
            project.refresh_members(self.root)
            project.refresh_members(self.root)
        self.assertEqual(calls.count("gh"), 1)
        members = json.loads((self.root / "trilha" / "integrantes.json").read_text("utf-8"))
        self.assertEqual(members, {"collaborators": ["ana", "Zeca"]})

    @unittest.skipUnless(shutil.which("node"), "node not installed")
    def test_page_checks_the_hash_chain_like_python(self):
        """The page recomputes record.entry_hash in JavaScript: they must agree."""
        tricky = 'aspas " barra \\ tab\t nova\nlinha \x01 \u2028 ação 😀 </script>'
        for minute, text in enumerate([tricky, "segundo", "*dado ocultado: senha*"]):
            path = record(self.root, platform="codex", session="s1", author="aluno123",
                          prompt=text, files=["docs/a b.pdf"], now=START + timedelta(minutes=minute))
        script = project.PAGE.read_text(encoding="utf-8")
        functions = re.search(r"const canon=.*?\n(?=\nlet )", script, re.S).group(0)
        check = functions + """
const fs=require('fs');
(async()=>{let prev='';for(const line of fs.readFileSync(process.argv[2],'utf8').split('\\n').filter(x=>x.trim())){
  const e=JSON.parse(line),{hash,...body}=e;
  if(e.prev!==prev||hash!==await sha256(canon(body))){console.log('mismatch');process.exit(1)}prev=hash}
  console.log('ok')})();"""
        js = self.root / "check.js"
        js.write_text(check, encoding="utf-8")
        done = subprocess.run(["node", str(js), str(path)], capture_output=True, encoding="utf-8")
        self.assertEqual(done.stdout.strip(), "ok", done.stderr)


if __name__ == "__main__":
    unittest.main()

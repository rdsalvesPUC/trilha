"""The reading layer: reports, search, manual redaction and verification."""

import json
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

from trilha.record import record, redact_log, verify
from trilha.report import search, snippet, write_reports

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

    def test_branch_report(self):
        self.add("planeje o login", mode="plan", files=["docs/enunciado.pdf"])
        self.add("agora implemente", minutes=7)
        self.add("minha chave: senha=abc12345xyz", minutes=90, session="s2")
        self.add("ajuste o README", minutes=95, branch="main")
        written = write_reports(self.root, "aluno123")
        self.assertEqual(sorted(written), ["feat-login", "main"])
        for name in ("feat-login.md", "feat-login.html"):
            with self.subTest(name=name):
                text = self.read(name)
                for expected in ("feat", "planeje", "Claude Code", "docs", "enunciado",
                                 "modo plan", "7 min depois do anterior", "íntegro"):
                    self.assertIn(expected, text)
                self.assertNotIn("abc12345xyz", text)
                self.assertNotIn("ajuste o README", text)
        page = self.read("feat-login.html")
        self.assertIn("<dt>Sessões</dt><dd>2</dd>", page)
        self.assertIn("<dt>Prompts</dt><dd>3</dd>", page)
        self.assertIn("<dt>Ocultações automáticas</dt><dd>1</dd>", page)
        for external in ("http://", "https://", "src=", "<link"):
            self.assertNotIn(external, page)

    def test_main_is_one_report_sliced_by_day(self):
        self.add("primeiro", branch="main")
        self.add("no dia seguinte", minutes=60 * 24, branch="main")
        self.assertEqual(list(write_reports(self.root, "aluno123")), ["main"])
        text = self.read("main.md")
        self.assertIn("trabalho direto na main", text.replace("\\", ""))
        self.assertLess(text.index("## 01/12/2026"), text.index("primeiro"))
        self.assertLess(text.index("primeiro"), text.index("## 02/12/2026"))
        self.assertIn("<h2>02/12/2026</h2>", self.read("main.html"))

    def test_detached_head(self):
        self.add("sem branch", branch=None)
        self.assertEqual(list(write_reports(self.root, "aluno123")), ["sem-branch"])

    def test_group_each_student_writes_only_their_own(self):
        self.add("meu prompt")
        self.add("prompt de colega", author="colega456", session="s9")
        write_reports(self.root, "aluno123")
        self.assertNotIn("colega", self.read("feat-login.md"))
        self.assertEqual(list((self.root / "trilha" / "colega456").glob("*.md")), [])
        write_reports(self.root, "colega456")
        self.assertIn("prompt de colega", self.read("feat-login.md", "colega456"))

    def test_same_logs_do_not_touch_the_files(self):
        self.add("um")
        path = write_reports(self.root, "aluno123")["feat-login"]
        before = path.stat().st_mtime_ns
        write_reports(self.root, "aluno123")
        self.assertEqual(path.stat().st_mtime_ns, before)

    def test_prompt_text_is_never_markup(self):
        self.add("<script>alert(1)</script>\n```\n# não é título\n    recuado\n- item\n1. um\n===")
        self.add("linha\n" * 30, minutes=1)
        write_reports(self.root, "aluno123")
        page, md = self.read("feat-login.html"), self.read("feat-login.md")
        self.assertNotIn("<script>alert", page)
        self.assertNotIn("<script>", md)
        self.assertNotIn("\n```", md)
        self.assertNotIn("\n# não", md)
        self.assertIn("&nbsp;&nbsp;&nbsp;&nbsp;recuado", md)
        for escaped in (r"> \- item", r"> 1\. um", r"> \==="):
            self.assertIn(escaped, md)
        self.assertIn("<details>", md)
        self.assertEqual(page.count("<details>"), 1)

    def test_tampering_is_detected_and_shown(self):
        path = self.add("faz aí")
        self.add("corrija o teste", minutes=1)
        path.write_text(path.read_text(encoding="utf-8").replace("faz aí", "planeje com calma"),
                        encoding="utf-8")
        self.assertEqual(verify(path), 1)
        write_reports(self.root, "aluno123")
        self.assertIn(f"ALTERADO: {path.name}, linha 1", self.read("feat-login.html"))
        with self.assertRaises(ValueError):  # redacting must not repair the chain
            redact_log(path, "calma")
        self.assertEqual(verify(path), 1)

    def test_destroyed_file_is_still_reported(self):
        self.add("um")
        (self.root / "trilha" / "aluno123" / "2026-12-01_s2.jsonl").write_text(
            "lixo\n[1]\n", encoding="utf-8")
        write_reports(self.root, "aluno123")
        self.assertIn("ALTERADO: 2026-12-01_s2.jsonl", self.read("feat-login.html"))

    def test_manual_redaction(self):
        path = self.add("oi")
        self.add("moro na Rua das Flores, 10", minutes=1, files=["Rua das Flores.png"])
        self.add("a chave de acesso é api_key", minutes=2)
        write_reports(self.root, "aluno123")
        self.assertEqual(redact_log(path, "Rua das Flores", START + timedelta(hours=1)), 1)
        self.assertIsNone(verify(path))
        entries = [json.loads(x) for x in path.read_text(encoding="utf-8").splitlines()]
        self.assertEqual(entries[1]["prompt"], "moro na *dado ocultado: manual*, 10")
        self.assertEqual(entries[1]["manual_redactions"], ["2026-12-01T15:00:00-03:00"])
        self.assertNotIn("manual_redactions", entries[2])
        write_reports(self.root, "aluno123")
        for name in ("feat-login.md", "feat-login.html"):
            text = self.read(name)
            self.assertNotIn("Flores", text)
            self.assertIn("ocultação manual em 01/12/2026 15:00", text.replace("\\", ""))
        self.assertIn("<dt>Ocultações manuais</dt><dd>1 (em 01/12/2026 15:00)</dd>",
                      self.read("feat-login.html"))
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


if __name__ == "__main__":
    unittest.main()

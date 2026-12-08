import json
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

from trilha.record import record, verify
from trilha.redact import describe_file, strip_paths

TZ = timezone(timedelta(hours=-3))
WIN_HOME = r"C:\Users\aluno"
WIN_PROJECT = r"C:\Users\aluno\Documents\projeto"
NIX_HOME = "/home/aluno"
NIX_PROJECT = "/home/aluno/dev/projeto"


class Paths(unittest.TestCase):
    def test_windows(self):
        cases = {
            r'@"C:\Users\aluno\Documents\enunciado.pdf"' + "\nanexos": '@"enunciado.pdf"\nanexos',
            r"abra C:\Users\aluno\Documents\projeto\src\app.py agora": "abra src/app.py agora",
            "abra c:/users/aluno/documents/projeto/src/app.py": "abra src/app.py",
            "cd /c/Users/aluno/Documents/projeto": "cd .",
            r"na pasta C:\Users\aluno\Documents\projeto.": "na pasta ..",
            r"C:\Users\aluno\Documents\projeto-antigo\a.py": "a.py",
            r"D:\Faculdade\Meus Trabalhos\lista 1.docx": "lista 1.docx",
            r'"C:\\Users\\aluno\\Downloads\\a.csv"': '"a.csv"',
            r"\\servidor\turma\aluno\nota.txt": "nota.txt",
            r"~\Downloads\a.pdf": "a.pdf",
            "file:///C:/Users/outro/x/a.pdf": "file:///a.pdf",
            r"C:\Users\aluno": "~",
            r"o C:\temp\x.py e/ou outro": "o x.py e/ou outro",
        }
        for text, expected in cases.items():
            with self.subTest(text=text):
                self.assertEqual(strip_paths(text, WIN_PROJECT, WIN_HOME), expected)

    def test_posix(self):
        cases = {
            "leia /home/aluno/dev/projeto/docs/a.md": "leia docs/a.md",
            "leia /Users/outra/Meus Docs/a.md hoje": "leia a.md hoje",
            "erro em /var/log/app/erro.log": "erro em erro.log",
            "~/segredos/notas.txt": "notas.txt",
            "GET /api/users/123 e https://example.com/home/page":
                "GET /api/users/123 e https://example.com/home/page",
        }
        for text, expected in cases.items():
            with self.subTest(text=text):
                self.assertEqual(strip_paths(text, NIX_PROJECT, NIX_HOME), expected)

    def test_user_name_with_spaces(self):
        text = r"veja C:\Users\Fulana de Tal\Desktop\a.pdf e C:\Users\Fulana de Tal"
        out = strip_paths(text, r"C:\Users\Fulana de Tal\proj", r"C:\Users\Fulana de Tal")
        self.assertEqual(out, "veja a.pdf e ~")
        cases = {
            r"C:\Users\Fulana de Tal\OneDrive - PUCPR\x.txt": "x.txt",
            r"C:\Users\Ana Carolina de Souza e Silva\Desktop\a.pdf": "a.pdf",
            r"\\servidor\turma\Meus Trabalhos\a.pdf": "a.pdf",
        }
        for text, expected in cases.items():
            with self.subTest(text=text):
                self.assertEqual(strip_paths(text, WIN_PROJECT, r"C:\Users\Fulana de Tal"),
                                 expected)

    def test_files(self):
        cases = [
            ("C:/Users/aluno/Documents/projeto/docs/enunciado.pdf",
             {"name": "enunciado.pdf", "type": "pdf", "path": "docs/enunciado.pdf"}),
            ("C:/Users/aluno/Documents/imagem.PNG", {"name": "imagem.PNG", "type": "png"}),
            (r"docs\a.md", {"name": "a.md", "type": "md", "path": "docs/a.md"}),
            (r"..\fora\a.md", {"name": "a.md", "type": "md"}),
            (WIN_PROJECT + r"\..\fora.txt", {"name": "fora.txt", "type": "txt"}),
            (r"C:\x\.env", {"name": ".env", "type": ""}),
            (r"C:\x\RG_joao_silva.pdf",
             {"name": "*dado ocultado: documento pessoal*.pdf", "type": "pdf"}),
        ]
        for path, expected in cases:
            with self.subTest(path=path):
                self.assertEqual(describe_file(path, WIN_PROJECT, WIN_HOME), expected)


class Log(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.project = Path(temp.name)
        (self.project / "trilha").mkdir()
        (self.project / "trilha" / "config.json").write_text("{}", encoding="utf-8")

    def send(self, prompt, when=datetime(2026, 12, 7, 23, 59, tzinfo=TZ), **extra):
        values = {"platform": "claude-code", "session": "a1b2", "author": "aluno123",
                  "branch": "feat/login", "mode": "plan", **extra}
        return record(self.project, prompt=prompt, now=when, **values)

    def entries(self, path):
        return [json.loads(x) for x in path.read_text(encoding="utf-8").split("\n") if x]

    def three(self):
        path = self.send("primeiro")
        self.send("segundo\u2028com acentuação 🚀")
        self.send("terceiro")
        return path

    def test_line_has_the_fields_of_the_architecture(self):
        attached = str(self.project / "docs" / "enunciado.pdf")
        path = self.send(f'@"{attached}"\nmeu CPF é 529.982.247-25', files=[attached])
        self.assertEqual(path, self.project / "trilha" / "aluno123" / "2026-12-07_a1b2.jsonl")
        [entry] = self.entries(path)
        self.assertEqual(list(entry), ["v", "ts", "platform", "session", "author", "branch",
                                       "mode", "prompt", "files", "prev", "hash"])
        self.assertEqual(entry["ts"], "2026-12-07T23:59:00-03:00")
        self.assertEqual(entry["prompt"], '@"docs/enunciado.pdf"\nmeu CPF é *dado ocultado: CPF*')
        self.assertEqual(entry["files"], [{"name": "enunciado.pdf", "type": "pdf",
                                           "path": "docs/enunciado.pdf"}])
        self.assertEqual(entry["prev"], "")
        self.assertNotIn(b"529.982", path.read_bytes())

    def test_default_timestamp_has_timezone(self):
        path = self.send("oi", when=None)
        self.assertIsNotNone(datetime.fromisoformat(self.entries(path)[0]["ts"]).tzinfo)

    def test_nothing_is_recorded_without_the_marker(self):
        (self.project / "trilha" / "config.json").unlink()
        self.assertIsNone(self.send("oi"))
        self.assertEqual(list((self.project / "trilha").iterdir()), [])

    def test_session_keeps_its_file_after_midnight(self):
        first = self.send("antes")
        second = self.send("depois", when=datetime(2026, 12, 8, 0, 5, tzinfo=TZ))
        self.assertEqual(first, second)
        other = self.send("outra", session="x_a1b2")
        self.assertNotEqual(other, first)
        self.assertEqual(self.send("de volta"), first)

    def test_session_id_cannot_escape_the_folder(self):
        path = self.send("oi", session="../../x", author="..")
        self.assertEqual(path.parent, self.project / "trilha" / "unknown")

    def test_broken_unicode_does_not_lose_the_prompt(self):
        path = self.send("emoji cortado \ud83d", branch="feat/\ud83d", mode="\ud83d")
        self.assertIsNone(verify(path))
        self.send("sem modo", mode=None)
        self.assertIsNone(verify(path))

    def test_intact_chain(self):
        path = self.three()
        entries = self.entries(path)
        self.assertEqual(entries[1]["prev"], entries[0]["hash"])
        self.assertIsNone(verify(path))

    def test_chain_survives_crlf_checkout(self):
        path = self.three()
        path.write_bytes(path.read_bytes().replace(b"\n", b"\r\n"))
        self.assertIsNone(verify(path))

    def test_tampering_is_detected(self):
        path = self.three()
        lines = path.read_bytes().split(b"\n")[:3]
        for name, tampered in {
            "edited": [lines[0], lines[1].replace(b"segundo", b"Segundo"), lines[2]],
            "removed": [lines[0], lines[2]],
            "reordered": [lines[1], lines[0], lines[2]],
            "garbage": [lines[0], b"[1]", lines[2]],
        }.items():
            with self.subTest(name):
                path.write_bytes(b"\n".join(tampered) + b"\n")
                self.assertIsNotNone(verify(path))

    def test_recording_goes_on_after_a_half_written_line(self):
        path = self.send("primeiro")
        with open(path, "ab") as f:
            f.write(b'{"v":1,"ts"')
        self.send("segundo")
        self.assertEqual(path.read_bytes().count(b"\n"), 3)
        self.assertEqual(verify(path), 2)

    def test_codex_entry_with_attachments(self):
        # What the adapter hands over for the Codex payload in anexo-payloads.md.
        outside = ["C:/Users/aluno/Documents/enunciado.pdf",
                   "C:/Users/aluno/Documents/imagem.png"]
        path = self.send("anexos", platform="codex", mode="default", files=outside,
                         home=WIN_HOME)
        [entry] = self.entries(path)
        self.assertEqual(entry["files"], [{"name": "enunciado.pdf", "type": "pdf"},
                                          {"name": "imagem.png", "type": "png"}])
        self.assertNotIn(b"Users", path.read_bytes())


if __name__ == "__main__":
    unittest.main()

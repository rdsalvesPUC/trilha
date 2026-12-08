"""All personal data and credentials here are made up."""

import re
import time
import unittest
import warnings

from trilha import redact as R
from trilha.patterns import PATTERNS

# Fake credentials are assembled at run time so GitHub's push protection and
# secret scanners do not flag this file.
RANDOM = "q7Hf2LxR9mZpT4vWc8KdN3sJyB6aGe1Uo5Xi"
GITHUB = "ghp_" + RANDOM[:36]
AWS = "AKIA" + "Z7QK4MXR2WTN5PLB"
STRIPE = "sk_" + "live_" + RANDOM[:24]
PRIVATE_KEY = ("-----BEGIN RSA PRIVATE " + "KEY-----\n" + (RANDOM * 3) +
               "\n-----END RSA PRIVATE " + "KEY-----")
SHA = "9fceb02d0ae598e95dc970b74767f19372d61af8"


class Hidden(unittest.TestCase):
    CASES = [
        # (text, secret that must disappear, label)
        (f"usa o token {GITHUB} no CI", GITHUB, "chave de API"),
        (f"AWS_KEY: {AWS}", AWS, None),
        (f"stripe {STRIPE} falhou", STRIPE, "chave de API"),
        (f"minha chave:\n{PRIVATE_KEY}\n", RANDOM, "chave privada"),
        ("matrícula 202612345, CPF 529.982.247-25", "529.982.247-25", "CPF"),
        ("minha matrícula e meu CPF 529.982.247-25", "529.982.247-25", "CPF"),
        ("Matrícula / RG 12.345.678-9", "12.345.678-9", "RG"),
        ("matrícula, celular 41 99999-8888", "99999-8888", "telefone"),
        ("meu CPF é 529.982.247-25", "529.982.247-25", "CPF"),
        ("cpf 52998224725.", "52998224725", "CPF"),
        ("CNPJ 11.222.333/0001-81", "11.222.333/0001-81", "CNPJ"),
        ("CNPJ novo 12.ABC.345/01DE-35", "12.ABC.345/01DE-35", "CNPJ"),
        ("cartão 4111 1111 1111 1111 recusado", "4111 1111 1111 1111", "cartão"),
        ("RG 12.345.678-9", "12.345.678-9", "RG"),
        ("o rg dele é 123456789", "123456789", "RG"),
        ("CNH nº 12345678901", "12345678901", "CNH"),
        ("título de eleitor 1234 5678 9012", "1234 5678 9012", "título de eleitor"),
        ("PIS 120.12345.67-8", "120.12345.67-8", "PIS/NIS"),
        ("NIS: 12012345678", "12012345678", "PIS/NIS"),
        ("liga (41) 99999-8888", "99999-8888", "telefone"),
        ("whats 41999998888", "41999998888", "telefone"),
        ("+55 41 3333-4444", "3333-4444", "telefone"),
        ("CEP 80215-901", "80215-901", "CEP"),
        ("agência 1234 conta 56789-0", "56789-0", "dados bancários"),
        ("pix 123e4567-e89b-12d3-a456-426614174000", "426614174000", "chave Pix"),
        ("o carro ABC1D23", "ABC1D23", "placa"),
        ("placa abc-1234", "abc-1234", "placa"),
        ("data de nascimento: 12/03/2005", "12/03/2005", "data de nascimento"),
        ("nasci em 3 de março de 2005", "3 de março de 2005", "data de nascimento"),
        ("escreve para fulano.silva@example.com.br", "fulano.silva@example.com.br", "e-mail"),
        ("senha: abacaxi123", "abacaxi123", "senha ou token"),
        ('DB_PASSWORD="um segredo longo"', "um segredo longo", "senha ou token"),
        ('DB_PASSWORD="correct.horse.battery.staple"', "correct.horse", "senha ou token"),
        ("senha: 'abre(te)sesamo'", "sesamo", "senha ou token"),
        (f"TOKEN={SHA}", SHA, None),
        (f"Authorization: Bearer {RANDOM}", RANDOM, None),
        ("minha senha é girassol", "girassol", "senha ou token"),
        ("senha do wifi: casa2024", "casa2024", "senha ou token"),
        ("pass=hunter22", "hunter22", "senha ou token"),
        ("ligue 4199999-8888", "99999-8888", "telefone"),
        ("cel: 99999 8888", "99999 8888", "telefone"),
        ("nasci 12/03/2005", "12/03/2005", "data de nascimento"),
        ("aniversário 12/03/2005", "12/03/2005", "data de nascimento"),
        ("postgres://admin:s3nh@forte@db.local:5432/app", "s3nh@forte", "credencial em conexão"),
        ("veja RG_joao_silva.pdf", "joao_silva", "documento pessoal"),
    ]

    def test_secret_is_replaced_by_marker(self):
        for text, secret, label in self.CASES:
            with self.subTest(text=text):
                out = R.redact(text)
                self.assertNotIn(secret, out)
                self.assertIn(f"*dado ocultado: {label}" if label else "*dado ocultado: ", out)

    def test_only_the_secret_is_replaced(self):
        self.assertEqual(R.redact("senha=abacaxi123 e roda"),
                         "senha=*dado ocultado: senha ou token* e roda")


class Kept(unittest.TestCase):
    CASES = [
        f"volta para o commit {SHA}",
        f"git revert {SHA[:7]}",
        f"o Sourcegraph aponta o commit {SHA} como culpado",
        f"o token expirou depois do commit {SHA}",
        "minha matrícula é 100012345678",
        "matrícula: 202612345",
        "matrícula 41912345678",
        "número de matrícula: 52998224725",
        "matrícula do aluno nº 41912345678",
        "a falha CVE-2024-3094",
        "timestamp 1767225600 e id 1234567890123",
        "CPF inválido de exemplo 111.111.111-11 e 12345678900",
        "o intervalo 2019-2023 na ISO-8601 e na RFC-2616",
        "rota GET /api/users/123 devolve 404",
        "def login(user: str, password: str) -> None:",
        "password = input('Senha: ')",
        "const token = await getToken();",
        "token = os.environ['TOKEN']",
        "max_tokens: 4096",
        "palavra-chave: python",
        "a senha é obrigatória no formulário",
        "git remote add origin git@github.com:org/repo.git",
        "use actions/checkout@v4 e icon@2x.png",
        "cpf_validator.py e o teste de RG-parser.js",
        "o título da página tem 120 caracteres",
        "a API key deve vir do ambiente",
        "upgrade para a versão 10.2.3.4567",
        "o teste passou: true e o bypass: false",
        "abra o Excel 2024",
    ]

    def test_text_is_untouched(self):
        for text in self.CASES:
            with self.subTest(text=text):
                self.assertEqual(R.redact(text), text)


class Rules(unittest.TestCase):
    def test_every_gitleaks_rule_compiles_or_is_listed_as_skipped(self):
        config = R._config()
        self.assertGreater(len(config["rules"]), 200)
        with warnings.catch_warnings():
            warnings.simplefilter("error")  # a silent mis-parse must fail
            re.purge()
            skipped = {r["id"] for r in config["rules"] if "regex" not in r}
            for rule in config["rules"]:
                if "regex" in rule:
                    R.compile_rule.__wrapped__(rule["regex"], rule["id"])
            for allow in [config["allowlist"], *(a for r in config["rules"]
                                                 for a in r.get("allowlists", []))]:
                for pattern in allow.get("regexes", []):
                    R.compile_rule.__wrapped__(pattern)
            for _, pattern, _ in PATTERNS:
                re.compile(pattern)
        self.assertEqual(skipped, set(R.SKIPPED_RULES))

    def test_regex_fixes_still_apply(self):
        rules = {r["id"]: r.get("regex", "") for r in R._config()["rules"]}
        for rule_id, (old, _) in R.REGEX_FIXES.items():
            self.assertIn(old, rules[rule_id])

    def test_large_pasted_text_is_fast(self):
        keywords = " ".join(k for r in R._config()["rules"] for k in r.get("keywords", []))
        log = ("2026-12-07 INFO curl -H x api key token secret password em "
               "/usr/lib/app.py linha 42 " + SHA + "\n") * 1000
        minified = "a.b_c-d=" * 5000
        text = (keywords + "\n" + log + minified + "\n" + "curl " * 20000 + "\n" +
                "ab://" + "x:" * 50000)
        started = time.perf_counter()
        R.redact(text)
        self.assertLess(time.perf_counter() - started, 10)  # Claude Code gives 30 s


if __name__ == "__main__":
    unittest.main()

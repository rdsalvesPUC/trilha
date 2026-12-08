"""Sensitive data patterns of our own (docs/arquitetura.md, section 5).

To add one, append a tuple to PATTERNS: (label, regex, validator).
- label: shown to the user as "*dado ocultado: <label>*", so it is in Portuguese.
- regex: if it has capture groups, only the groups that matched are hidden;
  otherwise the whole match is.
- validator: None, or a function that gets the hidden text and returns False
  to keep it (check digits, code placeholders).

Technical credentials (AWS, GitHub, Stripe...) come from gitleaks.toml.
"""

import re


def _check_digit(values, weights):
    rest = sum(v * w for v, w in zip(values, weights)) % 11
    return 0 if rest < 2 else 11 - rest


def valid_cpf(text):
    d = [int(c) for c in text if c.isdigit()]
    if len(d) != 11 or len(set(d)) == 1:
        return False
    return all(_check_digit(d, range(n + 1, 1, -1)) == d[n] for n in (9, 10))


def valid_cnpj(text):
    # Since July 2026 the first 12 positions may be letters: value = ord - 48.
    d = [ord(c) - 48 for c in text if c.isalnum()]
    if len(d) != 14 or len(set(d)) == 1:
        return False
    weights = [6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]
    return all(_check_digit(d, weights[13 - n:]) == d[n] for n in (12, 13))


def valid_card(text):
    d = [int(c) for c in text if c.isdigit()]
    if not 13 <= len(d) <= 19 or len(set(d)) == 1:
        return False
    doubled = (n * 2 - 9 if n > 4 else n * 2 for n in d[-2::-2])
    return (sum(d[-1::-2]) + sum(doubled)) % 10 == 0


_CODE_VALUE = re.compile(
    r"""(?ix)
    ^(?: none|null|nil|undefined|true|false|str|string|int|number|bool(?:ean)?|await|new
       | \*+ | <.*> | \$\{.* | \$[A-Za-z_]\w* | %\w+% )$
    | ^[A-Za-z_][\w.]*[(\[]          # call or subscript: input(, os.environ[
    | ^[A-Za-z_]\w*(?:\.[A-Za-z_]\w*)+$   # member access: process.env.TOKEN
    | ^(?:Optional|process\.env|os\.)
    """
)


def not_code(value):
    value = value.rstrip(")}]")
    return len(value) >= 3 and not _CODE_VALUE.search(value)


# Not glued to other letters or digits, so commit hashes are never cut in half.
_A = r"(?<![A-Za-z0-9])"
_Z = r"(?![A-Za-z0-9])"


def _near(keywords, value=r"\d[\d.\-/ ]{3,}[\dXx]"):
    """A number shortly after one of the keywords, on the same line."""
    return rf"(?i)(?<![A-Za-z])(?:{keywords})(?![A-Za-z])[^\d\n]{{0,25}}?{_A}({value}){_Z}"


_SECRET_NAME = (
    r"(?:senha|password|passwd|pwd|(?<![a-z])pass(?![a-z])|secret|segredo|token(?!s)|api[_-]?key|"
    r"chave[_ -](?:de[_ -]api|secreta|privada|de[_ -]acesso))"
)
_ASSIGN = (
    rf"""{_SECRET_NAME}[\w-]{{0,30}}(?:[ \t]+\w{{1,15}}){{0,3}}["']?[ \t]*"""
    r"""(?:=>|:=|=(?!=)|:)[ \t]*"""
)
_DATE = (
    r"(?:\d{1,2}[/.\-]\d{1,2}[/.\-]\d{2,4}|\d{4}-\d{2}-\d{2}|"
    r"\d{1,2}º?\s+de\s+[a-zç]+\s+de\s+\d{4})"
)
_BIRTH = r"(?:nascimento|anivers[aá]rio|nasci(?:d[oa])?(?:\s+(?:em|no\s+dia|dia))?)"
_DOC_FILE = r"\.(?:pdf|jpe?g|png|heic|webp|docx?)(?![A-Za-z0-9])"

PATTERNS = [
    # --- generic ---------------------------------------------------------
    ("credencial em conexão",
     # No ":" in the user name, or a long line of "x:x:x" takes a minute.
     r"""\b[A-Za-z][A-Za-z0-9+.-]{0,30}://([^\s/"'`:]*:[^\s/"'`]+)@""", None),
    ("e-mail",
     r"(?<![\w.+-])(?!git@)[\w.+-]{1,64}@(?:[A-Za-z0-9-]+\.)+"
     r"(?!(?:png|jpe?g|gif|svg|webp)\b)[A-Za-z]{2,}", None),
    # A quoted value is always hidden: "correct.horse.battery" looks like code.
    ("senha ou token",
     rf"""(?i){_ASSIGN}(?:"([^"\n]{{3,}})"|'([^'\n]{{3,}})')""", None),
    ("senha ou token", rf"""(?i){_ASSIGN}([^\s"',;]+)""", not_code),
    # HTTP header pasted from Postman or a raw request (gitleaks needs "curl").
    ("senha ou token", r"(?i)\bbearer\s+([A-Za-z0-9._~+/=-]{16,})", None),
    ("senha ou token",
     r"(?i)\b(?:minha\s+senha|my\s+password)\s*(?:é|eh|is|:)\s*([^\s,;]+)", not_code),
    ("senha ou token",
     r"(?i)\b(?:senha|password)\s+(?:é|eh|is)\s+([^\s,;]*[\d@#$!%&*][^\s,;]*)", not_code),

    # --- Brazilian personal data (LGPD) ----------------------------------
    ("CPF", rf"{_A}\d{{3}}[. ]?\d{{3}}[. ]?\d{{3}}[-/ ]?\d{{2}}{_Z}", valid_cpf),
    ("CNPJ",
     rf"{_A}[A-Z0-9]{{2}}\.?[A-Z0-9]{{3}}\.?[A-Z0-9]{{3}}/?[A-Z0-9]{{4}}-?\d{{2}}{_Z}",
     valid_cnpj),
    ("cartão", rf"{_A}[2-6](?:[ -]?\d){{12,18}}{_Z}", valid_card),
    ("RG", rf"{_A}\d{{1,2}}\.\d{{3}}\.\d{{3}}-[\dXx]{_Z}", None),
    ("RG", _near("RG|identidade", r"(?:[A-Z]{2}[- ]?)?\d[\d.\-]{4,12}[\dXx]"), None),
    ("CNH", _near("CNH|habilita[cç][aã]o"), None),
    ("título de eleitor", _near(r"t[ií]tulo\s+(?:de\s+)?eleitor(?:al)?"), None),
    ("PIS/NIS", rf"{_A}\d{{3}}\.\d{{5}}\.\d{{2}}-\d{_Z}", None),
    ("PIS/NIS", _near("PIS|NIS|PASEP|NIT"), None),
    ("telefone", rf"\+55[ .-]?\(?\d{{2}}\)?[ .-]?9?\d{{4}}[ .-]?\d{{4}}{_Z}", None),
    ("telefone", rf"\(\d{{2}}\) ?9?\d{{4}}[ .-]?\d{{4}}{_Z}", None),
    ("telefone", rf"{_A}(?:\d{{2}}[ -]?)?9\d{{4}}-\d{{4}}{_Z}", None),
    ("telefone", rf"{_A}\d{{2}}[ -]\d{{4}}-\d{{4}}{_Z}", None),
    ("telefone", rf"{_A}[1-9]{{2}} ?9\d{{8}}{_Z}", None),
    ("telefone",
     _near("telefone|fone|celular|cel|whats(?:app)?|zap", r"\d[\d .-]{6,}\d"), None),
    ("CEP", rf"{_A}(?:\d{{5}}|\d{{2}}\.\d{{3}})-\d{{3}}{_Z}", None),
    ("CEP", _near("CEP", r"\d{8}"), None),
    ("dados bancários",
     r"(?i)\bag(?:[eê]ncia|\.)\D{0,10}?(\d{3,5}(?:-[\dx])?)(?!\d)"
     r"(?:\D{0,30}?\b(?:conta|c/c|cc)\b\D{0,20}?(\d{3,12}(?:-?[\dx])?))?", None),
    ("dados bancários",
     r"(?i)\b(?:conta|c/c)(?![A-Za-z])\D{0,20}?(?<!\d)(\d{3,12}-[\dx])(?![A-Za-z0-9])", None),
    ("chave Pix",
     r"(?i)\bpix\b[^\n]{0,30}?\b([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})\b",
     None),
    # Uppercase only; ISO-8601, RFC-2616 and CVE-2024 look like old plates.
    ("placa", rf"{_A}(?!ISO|RFC|CVE)[A-Z]{{3}}-?\d[A-Z0-9]\d{{2}}{_Z}", None),
    ("placa", _near("placa", r"[A-Za-z]{3}-?\d[A-Za-z0-9]\d{2}"), None),
    ("data de nascimento", rf"(?i){_BIRTH}\D{{0,20}}?({_DATE})", None),
    ("data de nascimento",
     rf"(?i)({_DATE})(?=[^\d\n]{{0,25}}(?:data\s+de\s+nascimento|quando\s+nasci))", None),
    # A scanned document named after its owner: RG_joao_silva.pdf
    ("documento pessoal",
     rf"(?i)(?<![A-Za-z])(?:rg|cpf|cnh)[_-][\w-]+(?={_DOC_FILE})", None),
]

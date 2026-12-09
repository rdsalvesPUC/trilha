---
name: verificar
description: Confere se o registro do trilha deste projeto foi alterado (cadeia de hashes). Use só quando a pessoa pedir para verificar ou conferir a integridade da trilha.
---

Verifique rodando o comando abaixo, com a pasta do projeto como pasta de trabalho.

O programa é o `src/cli.py` do plugin, que fica **duas pastas acima da pasta desta skill** (`<pasta-da-skill>/../../src/cli.py`). No Windows use `python`; no Mac e no Linux, `python3`.

```
python "<pasta-do-plugin>/src/cli.py" verify
```

Mostre a saída do comando à pessoa, sem resumir. Se algo estiver alterado, **não tente consertar** os arquivos da pasta `trilha/`.

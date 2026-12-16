---
name: relatorio
description: Abre no navegador o relatório do projeto com a trajetória de prompts (trilha) de todo o grupo e mostra quando foi o último prompt gravado da pessoa. Use só quando a pessoa pedir o relatório do trilha ou quiser ver a própria trajetória.
---

Abra o relatório rodando o comando abaixo, com a pasta do projeto como pasta de trabalho.

O programa é o `src/cli.py` do plugin, que fica **duas pastas acima da pasta desta skill** (`<pasta-da-skill>/../../src/cli.py`). No Windows use `python`; no Mac e no Linux, `python3`.

```
python "<pasta-do-plugin>/src/cli.py" report
```

Mostre a saída do comando à pessoa, sem resumir. Não leia o relatório (gasta tokens à toa) a menos que ela peça, e não edite arquivos da pasta `trilha/`.

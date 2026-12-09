---
name: relatorio
description: Gera agora o relatório da trajetória de prompts (trilha) da pessoa, por branch, em HTML e Markdown, abre no navegador e mostra quando foi o último prompt gravado. Use só quando a pessoa pedir o relatório do trilha ou quiser ver a própria trajetória.
---

Gere o relatório rodando o comando abaixo, com a pasta do projeto como pasta de trabalho.

O programa é o `src/cli.py` do plugin, que fica **duas pastas acima da pasta desta skill** (`<pasta-da-skill>/../../src/cli.py`). No Windows use `python`; no Mac e no Linux, `python3`.

```
python "<pasta-do-plugin>/src/cli.py" report
```

Mostre a saída do comando à pessoa, sem resumir. Não leia o relatório gerado (gasta tokens à toa) a menos que ela peça, e não edite arquivos da pasta `trilha/`.

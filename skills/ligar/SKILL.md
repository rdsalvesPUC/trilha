---
name: ligar
description: Liga a gravação do trilha no projeto atual, ou mostra se já está ligada e quando foi o último prompt gravado. Use só quando a pessoa pedir para ligar, ativar ou conferir o trilha.
---

Ligue o trilha no projeto atual rodando o comando abaixo, com a pasta do projeto como pasta de trabalho.

O programa é o `src/cli.py` do plugin, que fica **duas pastas acima da pasta desta skill** (`<pasta-da-skill>/../../src/cli.py`). No Windows use `python`; no Mac e no Linux, `python3`.

```
python "<pasta-do-plugin>/src/cli.py" enable --data-dir "${CLAUDE_PLUGIN_DATA}"
```

Mostre a saída do comando à pessoa, sem resumir. Não crie nem edite arquivos da pasta `trilha/` por conta própria.

Se o comando falhar por falta de permissão (sandbox), peça a aprovação e rode de novo.

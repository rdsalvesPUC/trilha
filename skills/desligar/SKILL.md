---
name: desligar
description: Desliga a gravação do trilha no projeto atual só para esta pessoa, mantendo o que já foi gravado e sem afetar os colegas do grupo. Use só quando a pessoa pedir para desligar, desativar ou parar o trilha.
---

Desligue o trilha no projeto atual rodando o comando abaixo, com a pasta do projeto como pasta de trabalho.

O programa é o `src/cli.py` do plugin, que fica **duas pastas acima da pasta desta skill** (`<pasta-da-skill>/../../src/cli.py`). No Windows use `python`; no Mac e no Linux, `python3`.

```
python "<pasta-do-plugin>/src/cli.py" disable
```

Mostre a saída do comando à pessoa, sem resumir. Não apague nada da pasta `trilha/`.

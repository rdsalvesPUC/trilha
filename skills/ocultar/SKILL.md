---
name: ocultar
description: Oculta no registro do trilha um trecho sensível que escapou da ocultação automática (nome, endereço, chave), deixando registrado que houve ocultação manual. Use só quando a pessoa pedir para ocultar ou remover um trecho da trilha.
---

Oculte o trecho rodando o comando abaixo, com a pasta do projeto como pasta de trabalho. Passe o trecho **exatamente** como foi escrito (maiúsculas, acentos e espaços), entre aspas simples. Se a pessoa não disse qual é o trecho, pergunte.

O programa é o `src/cli.py` do plugin, que fica **duas pastas acima da pasta desta skill** (`<pasta-da-skill>/../../src/cli.py`). No Windows use `python`; no Mac e no Linux, `python3`.

```
python "<pasta-do-plugin>/src/cli.py" redact 'trecho exato'
```

Mostre a saída do comando à pessoa, sem resumir e **sem repetir o trecho**. Nunca edite os arquivos `.jsonl` à mão: isso quebra a cadeia de hashes e parece adulteração.

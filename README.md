🇧🇷 Português | [🇺🇸 English](README.en.md)

# trilha

> Avaliar a trajetória — como a pessoa formulou, corrigiu e refinou —, e não só o resultado.

## Para que serve

Hoje quase ninguém escreve código à mão: a gente delega para a IA. O trabalho mudou de lugar — de implementar para orientar. Mas sessões com IA acumulam centenas de prompts sem nenhuma forma de buscar, auditar ou compartilhar esse caminho.

O **trilha** registra a trajetória de prompts de um projeto, prompt a prompt, para:

- **auditar** a própria trajetória;
- **responder** "como você fez isso, quais prompts usou?";
- **compartilhar** a experiência para outras pessoas replicarem, analisarem ou aprenderem;
- no futuro, permitir que **professores avaliem alunos** pela trajetória, não só pelo resultado.

## Como funciona (planejado)

1. **Captura:** cada prompt é registrado com contexto (horário, sessão, projeto, o que a IA fez em seguida), usando hooks do Claude Code.
2. **Leitura:** busca, linha do tempo, marcação de pontos de virada e exportação como uma trilha que outra pessoa consiga seguir.

Ordem de construção: primeiro para uso próprio (o autor como benchmark), depois como ferramenta de avaliação para professores.

## Multiplataforma

O trilha não é só para o Claude Code. Ele será distribuído como skill/plugin instalável em qualquer ferramenta de IA comercial de uso comum, por exemplo:

- Claude Code
- Codex
- Gemini
- Antigravity
- Cursor

O núcleo (gravação e leitura da trilha) é independente de plataforma; cada ferramenta ganha só um adaptador fino que conecta a captura aos seus mecanismos (hooks, extensões etc.).

## Estado

Em fase inicial: setup do repositório concluído; captura ainda não implementada. Veja [docs/decisoes.md](docs/decisoes.md).

## Como usar

Ainda não há nada para instalar. As instruções entram aqui quando a captura existir.

## Documentação

- [docs/handoff-inicial.md](docs/handoff-inicial.md) — a origem da ideia.
- [docs/decisoes.md](docs/decisoes.md) — decisões, processo e próximos passos.
- [docs/distribuicao.md](docs/distribuicao.md) — como o trilha será distribuído em cada plataforma.
- [CHANGELOG.md](CHANGELOG.md) — histórico de versões.
- [CLAUDE.md](CLAUDE.md) — regras de trabalho para sessões do Claude neste repositório.

## Uso aberto e créditos

O trilha é um projeto aberto. Você pode usar, copiar, modificar, adaptar para a sua instituição, redistribuir e incorporar em outros projetos, inclusive comerciais.

O único pedido é que **dê os devidos créditos**: mantenha o aviso de licença e cite o projeto original. Por exemplo:

> Baseado no [trilha](https://github.com/rdsalvesPUC/trilha), de Rodrigo Alves.

## Licença

Distribuído sob a [licença MIT](LICENSE), que exige manter o aviso de copyright e de licença em cópias e derivados.

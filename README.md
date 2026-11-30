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

## Estado

Em fase inicial: setup do repositório concluído; captura ainda não implementada. Veja [docs/decisoes.md](docs/decisoes.md).

## Como usar

Ainda não há nada para instalar. As instruções entram aqui quando a captura existir.

## Documentação

- [docs/handoff-inicial.md](docs/handoff-inicial.md) — a origem da ideia.
- [docs/decisoes.md](docs/decisoes.md) — decisões, processo e próximos passos.
- [CLAUDE.md](CLAUDE.md) — regras de trabalho para sessões do Claude neste repositório.

## Licença

[MIT](LICENSE)

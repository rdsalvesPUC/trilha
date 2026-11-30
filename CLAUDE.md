# CLAUDE.md — trilha

Regras de trabalho para qualquer sessão do Claude neste repositório.

## O projeto

Trilha registra a trajetória de prompts de um projeto feito com IA — como a pessoa formulou, corrigiu e refinou —, para auditar, analisar e, no futuro, avaliar alunos. Contexto completo em [docs/handoff-inicial.md](docs/handoff-inicial.md); decisões em [docs/decisoes.md](docs/decisoes.md).

## Idiomas

- **Documentação em português** (público: faculdade no Brasil).
- **Código em inglês**: nomes de variáveis, funções, campos de log, nomes de arquivos de código.
- **Commits, branches e títulos de PR em inglês**, no padrão Conventional Commits (`feat:`, `fix:`, `docs:`, `chore:`, `refactor:`, `test:`).
- **README bilíngue**: `README.md` (pt) é a fonte; `README.en.md` (en) é tradução. Sempre que `README.md` mudar, atualize `README.en.md` **no mesmo commit**. Se a documentação crescer, separar em `docs/pt/` e `docs/en/` com a mesma estrutura.

## Workflow com o repositório

- Nunca commitar direto em `main`.
- Uma tarefa/sessão = uma branch = um PR para `main`. Nome da branch: `<tipo>/<descricao-curta>` em inglês (ex.: `feat/prompt-capture-hook`).
- O PR é a "unidade de problema resolvido": a descrição diz o que foi feito, por quê e o que ficou em aberto.
- Decisões de projeto relevantes vão para [docs/decisoes.md](docs/decisoes.md) no mesmo PR em que foram tomadas.
- Ao concluir um item da lista "Em aberto" de `docs/decisoes.md`, marque-o no mesmo PR.

## Ambiente

- O usuário trabalha **somente pelo app desktop do Claude** (aba Code), nunca pelo terminal/CLI. Hooks, scripts e configurações são criados pelo próprio Claude dentro da sessão.
- Windows 11. Python disponível como `python` (3.13); **não** usar `python3` (resolve para o alias da Microsoft Store).
- Arquivos de texto em UTF-8.

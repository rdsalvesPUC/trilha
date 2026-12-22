# CLAUDE.md — trilha

Regras de trabalho para qualquer sessão do Claude neste repositório.

## O projeto

Trilha registra a trajetória de prompts de um projeto feito com IA — como a pessoa formulou, corrigiu e refinou —, para auditar, analisar e, no futuro, acompanhar alunos. Contexto completo em [docs/handoff-inicial.md](docs/handoff-inicial.md); decisões em [docs/decisoes.md](docs/decisoes.md).

## Idiomas

- **Documentação em português** (público: faculdade no Brasil).
- **Código em inglês**: nomes de variáveis, funções, campos de log, nomes de arquivos de código.
- **Commits, branches e títulos de PR em inglês**, no padrão Conventional Commits (`feat:`, `fix:`, `docs:`, `chore:`, `refactor:`, `test:`).
- **README bilíngue**: `README.md` (pt) é a fonte; `README.en.md` (en) é tradução. Sempre que `README.md` mudar, atualize `README.en.md` **no mesmo commit**. Se a documentação crescer, separar em `docs/pt/` e `docs/en/` com a mesma estrutura.

## Multiplataforma

O trilha é uma skill/plugin para **qualquer** ferramenta de IA comercial de uso comum (Claude Code, Codex, Gemini, Antigravity, Cursor…), não só para o Claude Code.

- O núcleo (gravar e ler a trilha) não pode depender de nenhuma plataforma específica.
- O que é específico de cada ferramenta (hooks, manifestos de plugin, formatos de configuração) fica isolado num adaptador fino por plataforma.
- Levantamento de distribuição por plataforma em [docs/distribuicao.md](docs/distribuicao.md).
- Antes de implementar um adaptador, verifique na documentação oficial atual da plataforma como ela instala skills/plugins e que gatilhos de captura oferece. Não presuma que funciona igual ao Claude Code.

## Versionamento e changelog

- [Versionamento Semântico](https://semver.org/lang/pt-BR/) (`MAJOR.MINOR.PATCH`) para a skill/plugin.
- [CHANGELOG.md](CHANGELOG.md) no formato [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/), em português.
- Todo PR com mudança relevante adiciona sua entrada em `## [Não lançado]`, na categoria certa (Adicionado, Modificado, Obsoleto, Removido, Corrigido, Segurança).
- No lançamento de uma versão, `[Não lançado]` vira `[X.Y.Z] - AAAA-MM-DD`, cria-se a tag git `vX.Y.Z` e atualizam-se os links de comparação no fim do arquivo.

## Workflow com o repositório

- Nunca commitar direto em `main` (a branch é protegida por ruleset; todo PR exige review do code owner).
- Uma tarefa/sessão = uma branch = um PR para `main`. Nome da branch: `<tipo>/<descricao-curta>` em inglês (ex.: `feat/prompt-capture-hook`).
- O PR é a "unidade de problema resolvido": a descrição diz o que foi feito, por quê e o que ficou em aberto.
- Decisões de projeto relevantes vão para [docs/decisoes.md](docs/decisoes.md) no mesmo PR em que foram tomadas.
- Ao concluir um item da lista "Em aberto" de `docs/decisoes.md`, marque-o no mesmo PR.

## Ambiente

- O usuário trabalha **somente pelo app desktop do Claude** (aba Code), nunca pelo terminal/CLI. Hooks, scripts e configurações são criados pelo próprio Claude dentro da sessão.
- Windows 11. Python disponível como `python` (3.13); **não** usar `python3` (resolve para o alias da Microsoft Store).
- Arquivos de texto em UTF-8.
- Repositório público: commits só com o e-mail noreply do GitHub (`145166403+rdsalvesPUC@users.noreply.github.com`, já configurado no `git config` local). Nunca usar e-mail pessoal ou institucional.

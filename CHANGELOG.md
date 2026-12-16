# Changelog

Todas as mudanças relevantes do trilha são registradas neste arquivo.

O formato segue o [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/) e o projeto adota o [Versionamento Semântico](https://semver.org/lang/pt-BR/).

## [Não lançado]

### Adicionado

- Núcleo em `src/trilha/` (Python 3.11+, só biblioteca padrão): grava cada prompt em JSON Lines com hash encadeado, oculta credenciais (regras do [gitleaks](https://github.com/gitleaks/gitleaks), MIT) e dados pessoais brasileiros antes de escrever no disco, e remove caminhos absolutos.
- Plugin para Claude Code e Codex, na versão de desenvolvimento `0.0.1`: um `hooks.json` único grava cada prompt dos projetos em que o trilha foi ligado, e nunca bloqueia o prompt (erros vão para um log na pasta de dados do plugin).
- Skills `ligar` e `desligar`. `ligar` cria o marcador, instala o pre-commit do Git, confere Git, `gh` e Python e mostra o último prompt gravado. `desligar` vale só para quem o rodou: os colegas do grupo continuam gravando.
- Pre-commit do Git que inclui a pasta `trilha/` em cada commit, sem nunca barrá-lo.
- Relatório do projeto em `trilha/relatorio.html`: uma página fixa, sem dados, que lê os registros quando o professor abre e escolhe a pasta `trilha`. Mostra números gerais, a participação por pessoa, a atividade no tempo e a busca, e desce por pessoa, branch, dia e sessão até o texto de cada prompt. Confere a cadeia de hashes no navegador e abre offline.
- `trilha/integrantes.json` com os colaboradores do repositório no GitHub, para o relatório mostrar também quem nunca mandou um prompt.
- Skills `relatorio` (abre o relatório já com os registros carregados), `buscar`, `verificar` e `ocultar` (ocultação manual registrada, com a cadeia de hashes recalculada). Versão de desenvolvimento `0.0.2`.
- Instruções de instalação e atualização no README.
- `CLAUDE.md` com as regras de trabalho: idiomas, workflow de branch + PR, changelog e requisito multiplataforma.
- `README.md` (pt) e `README.en.md` (en), incluindo a seção de uso aberto com créditos.
- `docs/handoff-inicial.md` com a origem da ideia.
- `docs/decisoes.md` com o registro de decisões e do processo.
- Este `CHANGELOG.md`.
- `docs/anexo-payloads.md` com exemplos reais do que o hook de captura recebe no Claude Code e no Codex.
- `.github/CODEOWNERS`: toda mudança exige review do mantenedor.
- `docs/distribuicao.md` com o levantamento inicial de distribuição multiplataforma.
- `docs/escopo.md` com o escopo do projeto: objetivo, features do MVP, critérios de sucesso, uso, setup, entrega e fontes.
- `docs/referencias/bsi-pucpr/README.md` com o índice do PPC e dos planos de ensino do BSI (PUCPR), base da futura análise de código por período. Os originais ficam fora do repositório.
- `docs/arquitetura.md` com a arquitetura do trilha: runtime em Python, captura por hook com núcleo e adaptador por plataforma, registro em JSON Lines na pasta `trilha/`, ocultação programática de dados sensíveis, entrega por hook `pre-commit` do Git, comandos, a página do relatório e o caminho até o `0.1.0`.

### Modificado

- `docs/distribuicao.md`: resultado do teste do plugin real nos apps do Claude e do Codex, instalado a partir do GitHub.
- `docs/arquitetura.md`: o usuário do GitHub vem da configuração do `gh`, sem internet; no Codex e no clone de um colega quem o guarda é o hook, no primeiro prompt.
- `docs/arquitetura.md`: a versão mínima do Python é a 3.11.
- `docs/escopo.md`: no Codex o hook precisa ser aprovado de novo a cada atualização do trilha.
- `docs/arquitetura.md` e `docs/distribuicao.md`: resultados do protótipo de captura. Um só `hooks.json` serve às duas plataformas; o app do Codex pede nova aprovação a cada atualização; o adaptador precisa tratar anexos, texto acrescentado pelo app e caminhos absolutos.
- `docs/distribuicao.md`: Claude Code e Codex conferidos na documentação oficial, com fontes e limitações.
- `docs/escopo.md`: observação de que a instalação no Codex exige aprovar o hook, e instruções da página de apresentação separadas por plataforma.

[Não lançado]: https://github.com/rdsalvesPUC/trilha/commits/main

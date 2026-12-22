# Changelog

Todas as mudanças relevantes do trilha são registradas neste arquivo.

O formato segue o [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/) e o projeto adota o [Versionamento Semântico](https://semver.org/lang/pt-BR/).

## [Não lançado]

### Adicionado

- Núcleo em `src/trilha/` (Python 3.11+, só biblioteca padrão): grava cada prompt em JSON Lines com hash encadeado, oculta credenciais (regras do [gitleaks](https://github.com/gitleaks/gitleaks), MIT) e dados pessoais brasileiros antes de escrever no disco, e remove caminhos absolutos.
- Plugin para Claude Code e Codex, na versão de desenvolvimento `0.0.1`: um `hooks.json` único grava cada prompt dos projetos em que o trilha foi ligado, e nunca bloqueia o prompt (erros vão para um log na pasta de dados do plugin).
- Skills `ligar` e `desligar`. `ligar` cria o marcador, instala o pre-commit do Git, confere Git, `gh` e Python e mostra o último prompt gravado. `desligar` vale só para quem o rodou: os colegas do grupo continuam gravando.
- Pre-commit do Git que inclui a pasta `trilha/` em cada commit.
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
- `docs/arquitetura.md` com a arquitetura do trilha: runtime em Python, captura por hook com núcleo e adaptador por plataforma, registro em JSON Lines na pasta `trilha/`, ocultação programática de dados sensíveis, entrega por hook `pre-commit` do Git, comandos, relatórios em Markdown e HTML e o caminho até o `0.1.0`.
- `docs/pesquisa-pedagogica/` com a pesquisa pedagógica que fundamenta a leitura das trilhas: plano, plano da releitura, oito blocos de leitura (currículo e alinhamento construtivo, avaliação de processo, taxonomias e autonomia, autorregulação, estudos empíricos, ética e repescagem) e uma síntese com 24 confrontos entre a literatura e a proposta do trilha. Os vereditos são leitura da pesquisa, não decisões de projeto, e ainda serão revistos. Os planos de ensino do 7º e do 8º período ficam registrados como lacuna a rever a partir de março de 2027.
- Decisão da revisão do confronto C1 (`docs/decisoes.md`): as contagens de prompts e de sessões só orientam o professor e nunca são indício; a página de apresentação explica isso ao aluno e cita a pesquisa (`docs/escopo.md`).

### Modificado

- O papel do trilha passa a ser descrito como **acompanhamento**, e não avaliação (README, `CLAUDE.md`, handoff, escopo, decisões e pesquisa); os conceitos pedagógicos e as citações mantêm o termo original.

- Confronto C2 da pesquisa pedagógica revisto com o usuário: a literatura não responde se só os prompts bastam; o trilha segue gravando só os prompts, e o teste vai comparar a leitura com e sem as respostas da IA (`docs/decisoes.md`, `docs/escopo.md`, `docs/arquitetura.md`). Corrigido o que se dizia de Rinja et al. nos blocos 06 e 09.
- Confronto C1 da pesquisa pedagógica revisto com o usuário: o veredito passa a dizer que a literatura não conclui nada sobre contar prompts; Scholl et al., o estudo da UFPI, Alfageeh et al. e Biggs (2014) foram conferidos no original.
- `docs/referencias/bsi-pucpr/README.md`: DevOps é do 7º período do BSI (cursada adiantada numa turma de Ciência da Computação); Governança de Cibersegurança e Computação Forense são eletivas do BSI; a eletiva de Python com IA está na pasta do 6º período por engano; os planos do 7º e do 8º período só estarão acessíveis a partir de março de 2027.
- `docs/distribuicao.md`: resultado do teste do plugin real nos apps do Claude e do Codex, instalado a partir do GitHub.
- `docs/arquitetura.md`: o usuário do GitHub vem da configuração do `gh`, sem internet; no Codex e no clone de um colega quem o guarda é o hook, no primeiro prompt.
- `docs/arquitetura.md`: a versão mínima do Python é a 3.11.
- `docs/escopo.md`: no Codex o hook precisa ser aprovado de novo a cada atualização do trilha.
- `docs/arquitetura.md` e `docs/distribuicao.md`: resultados do protótipo de captura. Um só `hooks.json` serve às duas plataformas; o app do Codex pede nova aprovação a cada atualização; o adaptador precisa tratar anexos, texto acrescentado pelo app e caminhos absolutos.
- `docs/distribuicao.md`: Claude Code e Codex conferidos na documentação oficial, com fontes e limitações.
- `docs/escopo.md`: observação de que a instalação no Codex exige aprovar o hook, e instruções da página de apresentação separadas por plataforma.

[Não lançado]: https://github.com/rdsalvesPUC/trilha/commits/main

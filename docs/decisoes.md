# Registro de decisões e processo

Como o trilha foi criado, para que, e o que foi decidido em cada sessão. Entradas mais recentes no topo.

---

## 2026-11-30 a 2026-12-03 — Sessão 2: escopo

**Como chegamos aqui.** Sessão aberta pela sessão principal para definir o escopo com o mantenedor. Começou como entrevista de múltipla escolha e virou conversa aberta: o formato de perguntas fechadas limitava demais, e várias perguntas eram de solução (formato do log, onde guardar), não de escopo. Resultado completo em [escopo.md](escopo.md).

**Decisões**

| Decisão | Escolha | Por quê |
|---|---|---|
| Objetivo | Ferramenta para o **professor** avaliar *como* o aluno usa IA: com processo e método, ou só repassando mensagens | A faculdade não pode formar "mensageiros" que só repassam pedidos à IA sem ler. |
| Público principal | Professor; recorte inicial Computação/BSI na PUCPR | O autor como benchmark é ordem de construção, não público. |
| Não é | Detector de IA, vigilância, nem substituto do transcript | Parte do princípio de que a IA foi usada. |
| Avaliação | Dois níveis: (1) trajetória de prompts; (2) código lido contra o que o aluno já deveria saber no seu período. Indícios, **nunca nota** | O código ainda revela a aprendizagem, se confrontado com a matriz do curso. |
| Plataformas do MVP | Claude Code + Codex | Provar desde o início que o núcleo é portátil. |
| O que é gravado | Só as mensagens da pessoa, não as respostas da IA (hipótese a testar) | Os dois lados viram uma conversa grande demais para o professor. |
| Gravação | Ligada **por projeto**, vale para todas as sessões dele; roda em segundo plano | Não gravar tudo o que o aluno faz; não atrapalhar o fluxo. |
| Entrega | Embarcada no PR, numa pasta `trilha/`: registro (máquina) + relatório (humano, na linha dos relatórios de cobertura de testes) | O caminho mais liso. PDF no Canvas rejeitado como padrão. |
| Unidade de trabalho | O PR; fallback: push, depois entrega final. A gravação é contínua e a unidade é só um corte no relatório | A maioria não assenta sessões e muitos alunos não usam PR. |
| Dados sensíveis | Detectados e ocultados com marcação visível, já no MVP | O repositório é público; a entrega embarcada depende disso. |
| Integridade | Alteração do log detectável, já no MVP | O log fica sob controle do aluno. |
| Relatório final de consolidação | Fase de avaliação (todos os PRs, contribuição por aluno, análise) | No MVP não há grupo nem análise. |
| Nível 2 (código) | Depois do MVP | Depende de estudar o PPC e os planos de ensino. |
| Setup | Instalação de um comando; pré-requisito: GitHub configurado (também identifica o aluno); período inferido do trabalho | Adoção depende do aluno; tem que ser trivial. |
| Página de apresentação | Depois do MVP, em sessão dedicada | Conquistar professores pelo valor e alunos tirando o medo. |
| Nota atrelada ao uso | Ideia registrada, fora do escopo de desenvolvimento | Decisão dos professores; nunca poderia reprovar (no máximo 30% da nota). |
| Referências do BSI | Originais (PPC 2023 e planos de ensino do 1º ao 6º período) fora do repositório; o repo guarda o [índice](referencias/bsi-pucpr/README.md) e, no futuro, um resumo estruturado próprio | O repositório é público: direitos dos materiais dos professores e ~53 MB que ficariam no histórico. |
| Chat no navegador | Fora do MVP | Não há plugin/skill no navegador. |

---

## 2026-11-30 — Sessão 1: setup técnico e workflow

**Como chegamos aqui.** A ideia nasceu numa conversa no Claude (chat) entre 14 e 15/11/2026, consolidada num handoff ([handoff-inicial.md](handoff-inicial.md)). O repositório `rdsalvesPUC/trilha` foi criado no GitHub com licença MIT e README vazio. Esta primeira sessão no Claude Code (app desktop) começou lendo o handoff.

**Escopo da sessão.** Só setup técnico e workflow. Captura de prompts (hook `UserPromptSubmit`), formato do log e onde ele é guardado ficaram explicitamente para as sessões de desenvolvimento.

**Decisões**

| Decisão | Escolha | Por quê |
|---|---|---|
| Nome do repositório | **trilha** | Favorito do handoff; repo já criado com esse nome. |
| Idioma da documentação | Português | Público: faculdade no Brasil. |
| Idioma do código | Inglês | Convenção da área. |
| Idioma dos commits | Inglês, Conventional Commits | Segue a regra do código. |
| Workflow git | Branch + PR para `main` | Cada PR é uma "unidade de problema resolvido", alinhado à ideia de thread que se abre e assenta (*settle*). |
| README | `README.md` (pt) + `README.en.md` (en), sincronizados no mesmo commit | Decisão do handoff. |
| Regras para sessões futuras | `CLAUDE.md` na raiz | O Claude lê automaticamente ao abrir uma sessão no projeto. |
| Versionamento | SemVer + `CHANGELOG.md` no formato Keep a Changelog (pt) | A skill/plugin será versionada e distribuída; quem instala precisa saber o que mudou entre versões. |
| Uso e créditos | Projeto aberto (MIT); README pede créditos com exemplo de citação | Qualquer pessoa ou instituição pode usar e adaptar, desde que cite a origem. |
| Proteção da `main` | Ruleset do GitHub: PR obrigatório com 1 aprovação do code owner (`.github/CODEOWNERS` → `@rdsalvesPUC`), aprovação anulada se houver novo push, sem force push nem exclusão da branch. O admin pode furar a regra **só via PR** (merge sem aprovação), nunca com push direto. | Ninguém entra na `main` sem review do mantenedor. O GitHub não deixa o autor aprovar o próprio PR; o bypass do admin resolve isso para o mantenedor sem abrir push direto. |
| Visibilidade | Repositório **público** | Necessário para distribuir a skill e coerente com o uso aberto. Antes de abrir, o repositório foi apagado e recriado: commits antigos (mesmo reescritos) continuavam acessíveis no GitHub com um e-mail pessoal. Commits usam o e-mail noreply do GitHub. |
| CI/CD | Não por enquanto | Ainda não há código. Revisitar quando existirem manifestos e scripts de captura (ver [distribuicao.md](distribuicao.md)). |
| Plataformas | Skill/plugin multiplataforma: Claude Code, Codex, Gemini, Antigravity, Cursor e outras | A trajetória com IA não é exclusiva de uma ferramenta; alunos e professores usam ferramentas diferentes. Núcleo independente + adaptador fino por plataforma. |

**Observação para o desenvolvimento.** O Claude Code já guarda transcrições locais das sessões (`~/.claude/projects/...`), e o hook `UserPromptSubmit` recebe `session_id` e `transcript_path`. Isso pode reduzir o que a captura precisa gravar. Atenção: essas transcrições são apagadas por padrão depois de um tempo (`cleanupPeriodDays`), então não servem como armazenamento permanente.

---

## Em aberto

- [x] Definir o nome do repositório.
- [x] Definir o idioma das mensagens de commit.
- [x] Definir o escopo do projeto → [escopo.md](escopo.md).
- [ ] Definir o formato do registro do log: o que cada entrada guarda além do texto do prompt.
- [ ] Definir onde o log fica antes do PR (a entrega no PR já está decidida) e como os dados sensíveis são detectados.
- [ ] Criar o hook `UserPromptSubmit` e o script de gravação (protótipo de captura).
- [x] Decidir se o projeto vira uma skill, um plugin ou só hooks + scripts → skill/plugin multiplataforma.
- [ ] Confirmar nas docs oficiais o levantamento de [distribuicao.md](distribuicao.md) (instalação, marketplace e gatilhos de captura por plataforma).
- [x] Tornar o repositório público (necessário para distribuir).
- [ ] Definir o formato de empacotamento comum e o primeiro lançamento (`0.1.0`).
- [ ] Desenhar a camada de leitura: busca, linha do tempo, pontos de virada, exportação.
- [ ] Pensar como incorporar o ciclo abrir/assentar/reabrir de threads (como dado opcional; a unidade é o PR).
- [ ] Testar a hipótese de que só os prompts bastam para entender a trajetória, sem as respostas da IA.
- [ ] Desenhar o relatório por PR (legível por humanos, na linha dos relatórios de cobertura de testes).
- [ ] Construir os critérios de avaliação do nível 1 (trajetória), partindo das práticas do mantenedor.
- [ ] Estudar o PPC e os planos de ensino e derivar o patamar de conhecimento por período (nível 2). Conseguir os planos do 7º e 8º período.
- [ ] Criar o resumo estruturado por período (texto do próprio projeto) que o nível 2 vai usar.
- [ ] Sessão dedicada: pontos de virada e ciclo de threads.
- [ ] Sessão dedicada: página de apresentação (conteúdo, layout, comunicação).
- [ ] Decidir as sugestões de setup: transparência na instalação e curso/instituição como dado do setup.
- [ ] Levar aos professores a ideia de atrelar parte da nota ao uso do trilha.
- [ ] Transformar a sincronização `README.md` → `README.en.md` em skill.

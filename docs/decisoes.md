# Registro de decisões e processo

Como o trilha foi criado, para que, e o que foi decidido em cada sessão. Entradas mais recentes no topo.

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
- [ ] Definir o formato do registro do log: o que cada entrada guarda além do texto do prompt.
- [ ] Definir onde o log é guardado (local/gitignored vs. comitado) — prompts podem conter dados sensíveis.
- [ ] Criar o hook `UserPromptSubmit` e o script de gravação (protótipo de captura).
- [x] Decidir se o projeto vira uma skill, um plugin ou só hooks + scripts → skill/plugin multiplataforma.
- [ ] Confirmar nas docs oficiais o levantamento de [distribuicao.md](distribuicao.md) (instalação, marketplace e gatilhos de captura por plataforma).
- [x] Tornar o repositório público (necessário para distribuir).
- [ ] Definir o formato de empacotamento comum e o primeiro lançamento (`0.1.0`).
- [ ] Desenhar a camada de leitura: busca, linha do tempo, pontos de virada, exportação.
- [ ] Pensar como incorporar o ciclo abrir/assentar/reabrir de threads.
- [ ] Transformar a sincronização `README.md` → `README.en.md` em skill.

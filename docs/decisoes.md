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

**Observação para o desenvolvimento.** O Claude Code já guarda transcrições locais das sessões (`~/.claude/projects/...`), e o hook `UserPromptSubmit` recebe `session_id` e `transcript_path`. Isso pode reduzir o que a captura precisa gravar. Atenção: essas transcrições são apagadas por padrão depois de um tempo (`cleanupPeriodDays`), então não servem como armazenamento permanente.

---

## Em aberto

- [x] Definir o nome do repositório.
- [x] Definir o idioma das mensagens de commit.
- [ ] Definir o formato do registro do log: o que cada entrada guarda além do texto do prompt.
- [ ] Definir onde o log é guardado (local/gitignored vs. comitado) — prompts podem conter dados sensíveis.
- [ ] Criar o hook `UserPromptSubmit` e o script de gravação (protótipo de captura).
- [ ] Decidir se o projeto vira uma skill, um plugin ou só hooks + scripts.
- [ ] Desenhar a camada de leitura: busca, linha do tempo, pontos de virada, exportação.
- [ ] Pensar como incorporar o ciclo abrir/assentar/reabrir de threads.
- [ ] Transformar a sincronização `README.md` → `README.en.md` em skill.

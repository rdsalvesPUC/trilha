# Distribuição multiplataforma

Como o trilha chega às ferramentas de IA e como as atualizações chegam a quem instalou. Levantamento inicial de 2026-11-30, feito com **fontes secundárias** (blogs e repositórios da comunidade). Confirmar na documentação oficial de cada plataforma antes de implementar o adaptador.

## Ideia central

Um único repositório no GitHub é a fonte de tudo:

1. **A skill** (`SKILL.md`, padrão aberto [Agent Skills](https://agentskills.io)) é o conteúdo portátil. Claude Code, Codex, Gemini CLI, Cursor, Antigravity e dezenas de outras ferramentas leem o mesmo formato.
2. **Cada plataforma tem um manifesto próprio** (um arquivo JSON pequeno) que transforma o repositório num plugin/extensão instalável ali. Todos os manifestos apontam para a mesma skill.
3. **Atualização:** quem instala aponta para o repositório; cada versão é uma tag `vX.Y.Z` com entrada no `CHANGELOG.md`. A ferramenta de cada um busca a versão nova a partir do repositório.

## Por plataforma (a confirmar)

| Plataforma | Skill (`SKILL.md`) | Empacotamento / distribuição |
|---|---|---|
| Claude Code | `.claude/skills/` | Plugin com marketplace próprio: `.claude-plugin/marketplace.json`; instalação com `/plugin marketplace add <repo>`. |
| Codex | `.agents/skills/` | Catálogo em `.agents/plugins/marketplace.json`; submissão a um marketplace oficial ainda não aberta a terceiros. |
| Gemini CLI | `.gemini/skills/` ou `.agents/skills/` | Extensão com `gemini-extension.json` na raiz; instalação a partir da URL do repositório. A galeria exige repo público com o tópico `gemini-cli-extension`. |
| Cursor | `.cursor/skills/` (lê também `.agents/skills/`) | Plugins do marketplace do Cursor usam formato próprio (`.cursor-plugin/`). |
| Antigravity | Suporta `SKILL.md` | Pouca informação sobre caminhos e distribuição; pesquisar. |

## Ponto de atenção: a skill sozinha não captura

Uma skill é instrução para o modelo; ela não roda sozinha a cada prompt. A **captura automática** depende de hooks (ou equivalente) de cada plataforma, e hooks são código (scripts). Portanto:

- o trilha vai ter algum código: os scripts de captura e de leitura;
- o mecanismo de captura é exatamente o que muda de uma plataforma para outra e o que cada adaptador precisa resolver.

## Consequências para o repositório

- **O repositório precisa ser público** para a maioria das formas de distribuição (marketplaces, galeria do Gemini, instalação por URL sem autenticação).
- **CI:** não é necessário agora. Quando existirem manifestos e scripts, vale um CI mínimo que valide os manifestos e confira que a versão é a mesma em todos eles e no `CHANGELOG.md`.

## Fontes

- [Agent Skills Marketplace Guide 2026: Claude, Codex, Cursor, and Gemini CLI](https://baeseokjae.github.io/posts/agent-skills-marketplace-guide-2026-claude-codex-cursor-and-gemini-cli/)
- [Every AI Agent That Supports SKILL.md in 2026](https://www.agensi.io/learn/every-ai-agent-that-supports-skill-md-2026)
- [The Agent Skills Standard: One SKILL.md, Every Tool](https://agentscamp.com/guides/skills/agent-skills-open-standard)
- [How to build cross-AI assistant plugins for Claude, Copilot, Codex, and Gemini](https://blog.lpains.net/posts/2026-04-28-cross-ai-plugins/)
- [ai-plugin-marketplace template (Claude, Cursor, Kiro, Gemini, Agent Skills)](https://github.com/mike-north/ai-plugin-marketplace-template)
- [awesome-codex-plugins](https://github.com/hashgraph-online/awesome-codex-plugins)

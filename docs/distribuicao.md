# Distribuição multiplataforma

Como o trilha chega às ferramentas de IA e como as atualizações chegam a quem instalou.

- **2026-11-30:** levantamento inicial com fontes secundárias (blogs e repositórios da comunidade), para todas as plataformas.
- **2026-12-04 (Sessão 3):** Claude Code e Codex, as duas plataformas do MVP, **conferidos na documentação oficial** (ver [Claude Code](#claude-code-confirmado) e [Codex](#codex-confirmado)). Gemini, Cursor e Antigravity continuam só com o levantamento inicial.

- **2026-12-07 (Sessão 4):** protótipo de captura nas duas plataformas; ver [O que o protótipo mostrou](#o-que-o-protótipo-mostrou), que prevalece sobre as tabelas onde divergirem.

Onde a fonte oficial foi lida só em resumo (página longa demais) ou não diz nada, o item está marcado como **a confirmar**.

## Ideia central

Um único repositório no GitHub é a fonte de tudo:

1. **A skill** (`SKILL.md`, padrão aberto [Agent Skills](https://agentskills.io)) é o conteúdo portátil. Claude Code, Codex, Gemini CLI, Cursor, Antigravity e dezenas de outras ferramentas leem o mesmo formato.
2. **Cada plataforma tem um manifesto próprio** (um arquivo JSON pequeno) que transforma o repositório num plugin/extensão instalável ali. Todos os manifestos apontam para a mesma skill.
3. **Atualização:** quem instala aponta para o repositório; cada versão é uma tag `vX.Y.Z` com entrada no `CHANGELOG.md`. A ferramenta de cada um busca a versão nova a partir do repositório.

## Ponto de atenção: a skill sozinha não captura

Uma skill é instrução para o modelo; ela não roda sozinha a cada prompt. A **captura automática** depende de hooks (ou equivalente) de cada plataforma, e hooks são código (scripts). Portanto:

- o trilha vai ter algum código: os scripts de captura e de leitura;
- o mecanismo de captura é exatamente o que muda de uma plataforma para outra e o que cada adaptador precisa resolver.

**Confirmado:** Claude Code e Codex têm, os dois, um hook `UserPromptSubmit` que recebe o texto do prompt em JSON pelo stdin, e os dois permitem que um plugin traga seus próprios hooks em `hooks/hooks.json`.

## Claude Code (confirmado)

| Tema | O que a documentação oficial diz |
|---|---|
| Gatilho de captura | Hook `UserPromptSubmit`, a cada prompt enviado. Recebe pelo stdin os campos comuns (`session_id`, `prompt_id`, `transcript_path`, `cwd`, `permission_mode`, `hook_event_name`…) mais `prompt`. |
| O hook pode alterar o prompt? | Não. Pode bloquear (exit 2 ou `"decision": "block"`) ou acrescentar contexto (`additionalContext`); um log silencioso só grava e sai com 0. |
| Tempo limite | 30 s por padrão no `UserPromptSubmit` (600 s nos outros eventos). `SessionEnd` tem orçamento de ~1,5 s. |
| Outros eventos úteis | `SessionStart` (`startup`, `resume`, `clear`, `compact`, `fork`), `SessionEnd`, `Stop`. Campos de entrada do `SessionEnd` e do `Stop`: **a confirmar** (lidos só em resumo). |
| Onde roda | "Claude Code fires the same hook events wherever it runs": CLI, app desktop e sessões na nuvem. Sessões na nuvem não leem `~/.claude/settings.json`. |
| Windows | Hooks em forma de shell rodam no Git Bash; sem Git Bash, no PowerShell. A forma *exec* (`command` + `args`) não passa por shell nenhum. |
| Plugin | Pasta com `.claude-plugin/plugin.json` (opcional; `name` é o único campo obrigatório), `skills/<nome>/SKILL.md`, `hooks/hooks.json`, `commands/`, `bin/`… Caminhos começam com `./`. |
| Variáveis para os scripts | `${CLAUDE_PLUGIN_ROOT}` (pasta da versão instalada; muda a cada atualização, **não guardar estado ali**), `${CLAUDE_PLUGIN_DATA}` (persiste entre atualizações, apagada ao desinstalar), `${CLAUDE_PROJECT_DIR}`. |
| Marketplace | `.claude-plugin/marketplace.json` com `name`, `owner` e `plugins[]` (cada um com `name` e `source`). Instalação: `claude plugin marketplace add <owner>/<repo>` e `claude plugin install <plugin>@<marketplace>`; dentro de uma sessão, `/plugin`. |
| Escopos | Usuário (todos os projetos da máquina), projeto (via `.claude/settings.json` comitado; vale para todos do repositório) e local (só você, só este repositório). Formato exato de `enabledPlugins`: **a confirmar**. |
| Atualizações | Auto-atualização vem **desligada** por padrão; a pessoa liga em `/plugin` → Marketplaces, ou roda `/plugin marketplace update`. Só chega versão nova se o `version` do `plugin.json` mudar ("If you set `"version": "1.0.0"` and push new commits without changing it, users don't receive them"). Não repetir `version` no `plugin.json` e no `marketplace.json`. |
| Validação | `claude plugin validate <pasta>`. |

**No app desktop** (testado): ver a pergunta 5 em [O que o protótipo mostrou](#o-que-o-protótipo-mostrou).

## Codex (confirmado)

A documentação oficial do Codex mudou de `developers.openai.com/codex` para `learn.chatgpt.com` (redirecionamento permanente). O empacotamento de plugins continua em `developers.openai.com/plugins`.

| Tema | O que a documentação oficial diz |
|---|---|
| Gatilho de captura | Hook `UserPromptSubmit`, ligado por padrão (desliga com `[features] hooks = false`). Recebe `session_id`, `transcript_path`, `cwd`, `hook_event_name`, `model`, mais `turn_id` e `prompt`. |
| Formato | `hooks.json` ou `[hooks]` no `config.toml`. Locais: usuário `~/.codex/hooks.json` (no Windows, `%USERPROFILE%\.codex\hooks.json`), projeto `.codex/hooks.json` (só em projeto confiável), sistema. |
| Tempo limite | 600 s por padrão (1 s no `SessionEnd`). Os comandos rodam com o `cwd` da sessão. |
| **Confiança (trust)** | "Non-managed hooks must be reviewed and trusted before they run." Hooks de plugin também: o Codex os ignora até a pessoa revisar e confiar (`/hooks` na CLI; "Review hooks" / Settings › Hooks no app). A documentação fala em nova revisão quando o script muda; o app testado exige nova revisão quando **qualquer arquivo do plugin** muda. |
| Windows | Existe `commandWindows` (`command_windows` no TOML) para sobrescrever o comando no Windows. Shell observado: PowerShell 7 (`pwsh`). |
| Transcrição | `transcript_path` existe, mas "the transcript format isn't a stable interface for hooks". |
| Skills | `SKILL.md` em `.agents/skills/` (da pasta atual até a raiz do repositório) e `~/.agents/skills/`. |
| Plugin | `plugin.json` na raiz (esquema `agent-plugins.org`), com `name`, `version`, `description`; `skills/`, `hooks/hooks.json`. O formato antigo `.codex-plugin/plugin.json` ainda é aceito. Os scripts recebem `PLUGIN_ROOT` e `PLUGIN_DATA`, e também `CLAUDE_PLUGIN_ROOT` e `CLAUDE_PLUGIN_DATA` por compatibilidade. |
| Marketplace | `.agents/plugins/marketplace.json` no repositório. O app desktop também lê `.claude-plugin/marketplace.json`. Instalação: `codex plugin marketplace add owner/repo`, depois `/plugins` na CLI ou a aba Plugins no app. Atualização: `codex plugin marketplace upgrade`. |
| Restrições | Plugins com hooks **não podem entrar no diretório público**. A página de empacotamento diz que hooks de plugin são suportados "for plugins installed manually in Codex desktop"; no protótipo, rodaram também na CLI. A extensão de IDE do Codex não suporta plugins. |

## O que isso muda para o trilha

1. **Um só gatilho, o mesmo nas duas plataformas.** `UserPromptSubmit` com `prompt`, `session_id` e `cwd` no stdin. O núcleo pode receber o mesmo JSON das duas; o adaptador só diz de qual plataforma veio.
2. **Um só pacote para as duas.** Confirmado no protótipo com um `hooks.json` único e `commandWindows`. Cada plataforma teve seu manifesto no teste; se o Codex dispensa o dele: não testado.
3. **Não depender da transcrição da plataforma.** O Codex diz que o formato não é estável, e o Claude Code apaga as transcrições depois de `cleanupPeriodDays`. O trilha guarda o próprio registro.
4. **Instalação no Codex não é "um comando só".** Além de adicionar o marketplace, a pessoa precisa confiar no hook uma vez, e de novo **a cada atualização**. Conflito com "instala uma vez" do [escopo](escopo.md); tratado em [arquitetura.md](arquitetura.md#2-confiança-no-hook-do-codex).
5. **Hooks são scripts e precisam de um runtime na máquina do aluno.** Nenhuma das duas plataformas garante Python (ou outro interpretador). Tratado em [arquitetura.md](arquitetura.md).
6. **Nenhuma das duas dispara nada quando um PR é aberto.** Levar a trilha para dentro do PR é um mecanismo do próprio trilha. Tratado em [arquitetura.md](arquitetura.md).

## O que o protótipo mostrou

Testado em 2026-12-07 em Windows 11 (só Windows), com um plugin local descartável que anexava num arquivo tudo o que o hook recebia. Claude Code 2.1.335 (app desktop) e 2.1.296 (CLI); app do Codex 26.1201 (binário 0.167.0-alpha.3.2) e Codex CLI 0.160.0. Payloads em [anexo-payloads.md](anexo-payloads.md).

### 1. Um único `hooks.json` serve às duas? Sim

O mesmo arquivo, em `hooks/hooks.json`, rodou nas duas. O Claude Code executou `command` no Git Bash; o Codex executou `commandWindows` no PowerShell. As duas trocaram `${CLAUDE_PLUGIN_ROOT}` pelo caminho do plugin, e `claude plugin validate` aceitou o arquivo com `commandWindows`.

### 2. O hook enxerga arquivos anexados? Codex sim; Claude Code só em parte

| Anexado pelo app | Claude Code | Codex |
|---|---|---|
| PDF | `@"caminho absoluto"` no texto | nome e caminho num bloco antes do pedido |
| Imagem | **nada** | nome, caminho e `Image attachment: true` |
| Conteúdo do arquivo | não | não |

O caso do Claude Code foi observado numa sessão real do app (o formato do envio) e reproduzido contra o hook com a mesma versão do binário. Imagem colada da área de transferência: não testada no Codex.

### 3. Quando o Codex pede nova aprovação?

| Mudança no plugin instalado | CLI 0.160.0 | Binário do app (0.167.0-alpha) |
|---|---|---|
| Só o núcleo (arquivo importado pelo hook) | continua rodando | **nova aprovação** |
| O script chamado pelo hook | continua rodando | **nova aprovação** |
| O comando no `hooks.json` | para de rodar | **nova aprovação** |
| Só o número da versão, ou um arquivo sem relação | não testado | **nova aprovação** |
| `__pycache__` criado pelo Python | não testado | continua aprovado |

O app guarda dois hashes: o da definição do hook e o do conteúdo do plugin (`trusted_content_hash`, que a CLI 0.160 ignora). A mensagem, vista pela interface de programação do Codex, é "plugin contents changed; hook approval required". No teste de uso, o prompt enviado antes da nova aprovação **não foi gravado e o mantenedor não viu aviso**; aprovado o hook, o prompt seguinte da mesma conversa foi gravado. Os hooks de plugin rodaram na CLI e no app.

### 4. Qual comando chama o Python no Windows?

`python`, nas duas. `python3` resolve para o atalho da Microsoft Store e sai com código 49 sem rodar nada. Não testado: máquina em que o Python só responde por `py`, máquina sem PowerShell 7, Mac e Linux.

### 5. Como instalar um plugin pelo app desktop do Claude?

1. Botão **+** ao lado da caixa de mensagem → **Plugins** → **Manage plugins**.
2. Na tela Plugins: **Add** → **Add marketplace** → **Add from a repository**. Aceita um repositório do GitHub (escolhido numa lista ou digitado) ou uma URL Git. **Não aceita pasta local.** A janela avisa para só adicionar marketplaces de confiança.
3. Buscar o plugin na própria tela e clicar em **Add to this computer** (instala no escopo do usuário).
4. O hook passa a rodar sem nenhuma aprovação, em sessões novas e também numa que já estava aberta.

Testados os passos 3 e 4 com um marketplace local registrado pela CLI; o passo 2 foi só visto na tela. Instalar a partir de um repositório de verdade fica para a etapa 3.

### Outros achados

- **O app do Claude acrescenta texto ao prompt:** a primeira mensagem de uma sessão sem pasta chega com um `<system-reminder>` que lista pastas de projetos recentes.
- **`CLAUDE_PROJECT_DIR` não é o `cwd`** numa sessão em *worktree*: aponta para o repositório principal.
- **Código de saída 2 bloqueia o prompt** no Claude Code (confirmado com um hook que sai com 2). Um script inexistente também faz o Python sair com 2, mas nesse caso específico o Claude Code 2.1.335 não bloqueou. No Codex: não testado.
- **`codex features list` mostra `plugin_hooks removed false`**, mas hooks de plugin rodam: o que saiu foi a *flag*, não o recurso.
- **Os payloads também diferem** (reserva para detectar a plataforma): o Codex manda `turn_id` e `model`; o Claude Code, `prompt_id`.
- **A transcrição ainda não existe** quando o hook roda no primeiro prompt de uma sessão do Claude Code.

## O que o teste do plugin mostrou

Testado em 2026-12-08, Windows 11, com o plugin real instalado a partir de uma branch no GitHub (pela linha de comando) e usado nos apps desktop do Claude e do Codex.

| Pergunta | Claude Code | Codex |
|---|---|---|
| Marketplace com o plugin na raiz do repositório | `"source": "./"` funciona | `{"source": "local", "path": "./"}` funciona |
| Prompt vira uma linha em `trilha/`, com acentos e sem nome de usuário | sim | sim, com o anexo em `files` e só o pedido no texto |
| O commit leva `trilha/` | sim | sim |
| `ligar` cria o pre-commit | sim | **não**: a *sandbox* protege `.git`; o hook cria no prompt seguinte |
| `ligar` sabe qual é a pasta de dados | sim (`${CLAUDE_PLUGIN_DATA}` é trocado no `SKILL.md`) | não (a variável chega vazia) |

**No app do Codex**, visto na tela (sem completar a instalação): **Plugins** → **Add** → **Add a marketplace** abre os campos **Source** (repositório do GitHub, URL Git ou pasta local), **Git ref** e **Sparse paths**.

Não testado: adicionar o marketplace e atualizar pela interface dos apps, `desligar` pelos apps (só nos testes automáticos), Mac e Linux.

## Demais plataformas (levantamento inicial, a confirmar)

| Plataforma | Skill (`SKILL.md`) | Empacotamento / distribuição |
|---|---|---|
| Gemini CLI | `.gemini/skills/` ou `.agents/skills/` | Extensão com `gemini-extension.json` na raiz; instalação a partir da URL do repositório. A galeria exige repo público com o tópico `gemini-cli-extension`. |
| Cursor | `.cursor/skills/` (lê também `.agents/skills/`) | Plugins do marketplace do Cursor usam formato próprio (`.cursor-plugin/`). |
| Antigravity | Suporta `SKILL.md` | Pouca informação sobre caminhos e distribuição; pesquisar. |

## Consequências para o repositório

- **O repositório precisa ser público** para a maioria das formas de distribuição (marketplaces, galeria do Gemini, instalação por URL sem autenticação). Já é.
- **CI:** não é necessário agora. Quando existirem manifestos e scripts, vale um CI mínimo que valide os manifestos (`claude plugin validate`) e confira que a versão é a mesma em todos eles e no `CHANGELOG.md`.

## Fontes

Oficiais (consultadas em 2026-12-04):

- Claude Code — [Hooks reference](https://code.claude.com/docs/en/hooks)
- Claude Code — [Plugins](https://code.claude.com/docs/en/plugins), [Plugins reference](https://code.claude.com/docs/en/plugins-reference), [Plugin marketplaces](https://code.claude.com/docs/en/plugin-marketplaces), [Host a marketplace](https://code.claude.com/docs/en/plugins/host-marketplace), [Skills](https://code.claude.com/docs/en/skills)
- Codex — [Hooks](https://learn.chatgpt.com/docs/hooks.md), [Config reference](https://learn.chatgpt.com/codex/config-file/config-reference), [Build skills](https://learn.chatgpt.com/codex/build-skills), [Plugins](https://learn.chatgpt.com/codex/plugins)
- OpenAI — [Build plugins](https://developers.openai.com/plugins/build/plugins)

Oficiais (consultadas em 2026-12-08):

- Claude Code — [Manifest reference](https://code.claude.com/docs/en/plugins/manifest-reference), [Marketplace reference](https://code.claude.com/docs/en/plugins/marketplace-reference)
- Codex — [Package your plugin](https://developers.openai.com/codex/plugins/build)

Secundárias (levantamento de 2026-11-30):

- [Agent Skills Marketplace Guide 2026: Claude, Codex, Cursor, and Gemini CLI](https://baeseokjae.github.io/posts/agent-skills-marketplace-guide-2026-claude-codex-cursor-and-gemini-cli/)
- [Every AI Agent That Supports SKILL.md in 2026](https://www.agensi.io/learn/every-ai-agent-that-supports-skill-md-2026)
- [The Agent Skills Standard: One SKILL.md, Every Tool](https://agentscamp.com/guides/skills/agent-skills-open-standard)
- [How to build cross-AI assistant plugins for Claude, Copilot, Codex, and Gemini](https://blog.lpains.net/posts/2026-04-28-cross-ai-plugins/)
- [ai-plugin-marketplace template (Claude, Cursor, Kiro, Gemini, Agent Skills)](https://github.com/mike-north/ai-plugin-marketplace-template)
- [awesome-codex-plugins](https://github.com/hashgraph-online/awesome-codex-plugins)

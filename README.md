<div align="center">

🇧🇷 Português | [🇺🇸 English](README.en.md)

# 👣 trilha

**O `git log` do seu raciocínio com IA.**
Registra, prompt a prompt, como você formulou, corrigiu e refinou um projeto feito com IA, para auditar, compartilhar e avaliar a trajetória, e não só o resultado.

![versão](https://img.shields.io/badge/versão-não%20lançado-c02c24)
![estado](https://img.shields.io/badge/estado-em%20construção-f2c08c)
![plataformas](https://img.shields.io/badge/plataformas-Claude%20·%20Codex%20·%20Gemini%20·%20Cursor%20·%20Antigravity-3c6f6c)
![licença](https://img.shields.io/badge/licença-MIT-141a24)

[O problema](#o-problema) · [O que o trilha faz](#o-que-o-trilha-faz) · [Como vai funcionar](#como-vai-funcionar) · [Instalação](#instalação) · [Multiplataforma](#multiplataforma) · [Estado](#estado-e-próximos-passos) · [Repositório](#o-que-tem-neste-repositório) · [Créditos](#uso-aberto-e-créditos) · [Versões](CHANGELOG.md)

</div>

---

## O problema

Quase ninguém escreve código à mão hoje: a gente delega para a IA. O trabalho não acabou, mudou de lugar. Antes, pensar e implementar dividiam o tempo; hoje, a maior parte é **estratégia para orientar a IA** até o resultado.

Só que essa estratégia some. Uma sessão longa acumula centenas de prompts, e não há como:

| | |
|---|---|
| 🔎 **Buscar** | Achar "a última vez que pedi para gerar o grafo" exige rolar a conversa mensagem por mensagem. |
| 🧾 **Auditar** | Rever a própria trajetória: onde errei o rumo, onde corrigi, o que funcionou. |
| 💬 **Responder** | "Como você fez isso? Quais prompts usou?" |
| 🤝 **Compartilhar** | Passar o caminho para alguém replicar, analisar ou aprender. |
| 🎓 **Avaliar** | Na faculdade, o código feito com IA perdeu valor como evidência. O que revela o aluno é **como ele orientou a IA**. |

> **Norte do projeto.** Avaliar a trajetória (como a pessoa formulou, corrigiu e refinou), e não só o resultado.

A origem da ideia está em [docs/handoff-inicial.md](docs/handoff-inicial.md).

---

## O que o trilha faz

Duas camadas, construídas nesta ordem: primeiro para uso próprio (o autor como benchmark), depois como ferramenta para professores avaliarem alunos.

| Camada | O que faz |
|---|---|
| **Captura** | Registra cada prompt automaticamente, com contexto: horário, sessão, projeto e o que a IA fez em seguida. Sem depender das empresas de IA. |
| **Leitura** | Busca, linha do tempo, marcação dos **pontos de virada** (onde houve correção de rumo) e exportação como uma trilha que outra pessoa consiga seguir. |

---

## Como vai funcionar

> Desenho planejado. A gravação, o relatório e a busca já funcionam no Claude Code e no Codex; os pontos de virada ainda não.

```mermaid
flowchart LR
    U(["🧑‍💻 Você"]) -- prompt --> IA["🤖 Ferramenta de IA<br/>Claude Code, Codex, Gemini…"]
    IA -- gatilho a cada prompt --> AD["🔌 Adaptador da plataforma<br/>hook, extensão"]
    AD --> CORE["👣 Núcleo do trilha<br/>grava a entrada"]
    CORE --> LOG[("📜 Log da trajetória")]
    LOG --> LER["🔎 Leitura<br/>busca · linha do tempo · pontos de virada"]
    LER --> EXP["📤 Trilha exportada"]
    EXP --> P(["👥 Quem vai ler<br/>você, colegas, professor"])
```

### Threads que se abrem e se assentam

Inspirado no inbox de threads do T3 Code: cada problema é uma thread que se abre e, quando resolvido, se **assenta** (*settle*). O momento do settle é o gatilho natural para consolidar a trajetória daquela thread.

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Aberta: novo problema
    Aberta --> Assentada: resolvido → consolida a trajetória
    Assentada --> Aberta: reaberta → registra o retorno
    Assentada --> [*]
```

Reabrir uma thread também é dado: voltar a um problema que parecia resolvido é sinal de correção de rumo. Assim, a trajetória do projeto vira a soma de **unidades de problema resolvido**, e o professor avalia cada uma em vez de uma conversa de semanas.

---

## Instalação

> Versão de desenvolvimento (`0.0.2`), antes do lançamento `0.1.0`. Testada no Windows 11; Mac e Linux ainda não.

**Antes:** instale o [Git](https://git-scm.com/downloads), o [Python](https://www.python.org/downloads/) **3.11 ou mais novo** e o [GitHub CLI](https://cli.github.com/) (`gh`), e entre na sua conta com `gh auth login`.

O trilha é instalado uma vez por máquina e **ligado em cada projeto**. Projeto sem o trilha ligado não grava nada.

### Claude Code (app desktop, aba Code)

1. Botão **+** ao lado da caixa de mensagem → **Plugins** → **Manage plugins**.
2. **Add** → **Add marketplace** → **Add from a repository** → digite `rdsalvesPUC/trilha`.
3. Procure **trilha** e clique em **Add to this computer**.

Pela linha de comando:

```
claude plugin marketplace add rdsalvesPUC/trilha
claude plugin install trilha@trilha
```

**Atualizar:** atualize o marketplace `trilha` na mesma tela de plugins, ou rode `claude plugin marketplace update trilha` e `claude plugin update trilha@trilha`.

### Codex (app desktop)

1. Tela **Plugins** → **Add** → **Add a marketplace**.
2. Em **Source**, digite `rdsalvesPUC/trilha` (deixe os outros campos vazios) e clique em **Add marketplace**.
3. Instale o plugin **trilha**.
4. **Aprove o hook** em **Settings › Hooks**. Sem isso nada é gravado.

Pela linha de comando:

```
codex plugin marketplace add rdsalvesPUC/trilha
codex plugin add trilha@trilha
```

**Atualizar:** atualize o marketplace `trilha` na tela Plugins, ou rode `codex plugin marketplace upgrade`; depois **aprove o hook de novo**.

> ⚠️ **No Codex, toda atualização do trilha exige aprovar o hook de novo.** Até você aprovar, a gravação fica parada **sem aviso nenhum**. Para conferir, peça para ligar o trilha: ele mostra a data e a hora do último prompt gravado.

### Ligar num projeto

Dentro do projeto (um repositório Git), peça "liga o trilha neste projeto" ou use o atalho: `/trilha:ligar` no Claude Code, `$` → **ligar** no Codex.

- A partir daí, cada prompt vira uma linha em `trilha/<seu-usuário>/`, já com os dados sensíveis ocultados.
- Cada commit leva a pasta `trilha/` junto. Você vê tudo no diff antes de entregar.
- Para parar: "desliga o trilha" (`/trilha:desligar`). Vale só para você: os colegas do grupo continuam gravando, e o que já foi gravado continua no projeto.
- Colega que clona um projeto com o trilha ligado, e tem o trilha instalado, também grava, na própria pasta.

### Ler a trilha

Peça em linguagem natural ou use o atalho (no Codex, `$` → o nome):

| Atalho | Para quê |
|---|---|
| `/trilha:relatorio` | Abre no navegador o relatório do projeto e mostra o seu último prompt gravado. |
| `/trilha:buscar` | Acha prompts passados por palavra. |
| `/trilha:verificar` | Diz se o registro foi alterado. |
| `/trilha:ocultar` | Esconde um trecho que escapou da ocultação automática. Fica registrado que houve ocultação, não o quê. O que já foi commitado continua no histórico do Git. |

O relatório do projeto fica em `trilha/relatorio.html`. Depois de baixar o repositório, abra com dois cliques e escolha a pasta `trilha`. A página mostra quem participou, a atividade no tempo e cada sessão até o texto dos prompts. Os registros são lidos só pelo navegador, sem enviar nada. Ela também lista os colaboradores do repositório no GitHub, inclusive quem nunca mandou um prompt. Os números servem para achar onde ler, não para dar nota.

---

## Multiplataforma

O trilha não é só para o Claude Code. Ele será uma skill/plugin instalável em qualquer ferramenta de IA comercial de uso comum.

```mermaid
flowchart TB
    CORE["👣 Núcleo do trilha<br/>independente de plataforma"]
    SK["📘 SKILL.md<br/>padrão aberto Agent Skills"]
    CORE --- SK
    SK --> CC["Claude Code"] & CX["Codex"] & GM["Gemini"] & CU["Cursor"] & AG["Antigravity"]
```

| Peça | O que é |
|---|---|
| **Núcleo** | Grava e lê a trilha. Não depende de nenhuma plataforma. |
| **Skill** | Um `SKILL.md` no padrão aberto Agent Skills, lido pelas principais ferramentas. |
| **Adaptador por plataforma** | Um manifesto e o gatilho de captura de cada ferramenta (hooks, extensões). É a única parte que muda entre plataformas. |
| **Distribuição** | Um único repositório no GitHub; cada versão é uma tag `vX.Y.Z` com entrada no [CHANGELOG](CHANGELOG.md). |

O levantamento de como cada plataforma instala e distribui está em [docs/distribuicao.md](docs/distribuicao.md).

---

## Estado e próximos passos

**Em construção.** A gravação (com ocultação de dados sensíveis e hash encadeado) e a leitura (relatório, busca, verificação) já funcionam no Claude Code e no Codex ([instalação](#instalação)); falta o uso real antes do lançamento. A primeira versão lançada será a `0.1.0`.

Próximos passos (lista completa em [docs/decisoes.md](docs/decisoes.md#em-aberto)):

- [x] Arquitetura: registro, dados sensíveis, captura, relatório e empacotamento ([docs/arquitetura.md](docs/arquitetura.md)).
- [x] Confirmar a distribuição no Claude Code e no Codex nas docs oficiais.
- [x] Protótipo de captura no Claude Code e no Codex.
- [x] Núcleo: registro, ocultação e hash encadeado ([src/trilha/](src/trilha/)).
- [x] Adaptadores, plugin nas duas plataformas, `ligar`/`desligar` e pre-commit do Git.
- [x] Relatórios e comandos de leitura.
- [ ] Uso real e lançamento do `0.1.0`.
- [ ] Ciclo abrir, assentar e reabrir de threads.

---

## O que tem neste repositório

```
trilha/
├── docs/
│   ├── handoff-inicial.md   # Origem da ideia
│   ├── decisoes.md          # Decisões, processo e o que está em aberto
│   ├── escopo.md            # O que o trilha é, faz e entrega
│   ├── distribuicao.md      # Como distribuir em cada plataforma
│   ├── arquitetura.md       # Como o trilha funciona por dentro
│   ├── anexo-payloads.md    # O que o hook de captura recebe, na prática
│   └── referencias/         # Índice do PPC e planos de ensino do BSI (PUCPR)
├── .claude-plugin/          # Plugin e marketplace do Claude Code
├── .codex-plugin/           # Plugin do Codex
├── .agents/plugins/         # Marketplace do Codex
├── hooks/hooks.json         # Gatilho de captura, o mesmo nas duas plataformas
├── skills/                  # Atalhos: ligar, desligar, relatorio, buscar, verificar, ocultar
├── src/hook.py              # Adaptador: o que o hook roda
├── src/cli.py               # O que os atalhos rodam
├── src/trilha/              # Núcleo em Python (3.11+, só biblioteca padrão)
├── tests/                   # Testes: python -m unittest
├── .github/CODEOWNERS       # Toda mudança passa por review do mantenedor
├── CHANGELOG.md             # O que mudou em cada versão
├── CLAUDE.md                # Regras para quem desenvolve com o Claude
├── README.md                # Este arquivo (pt)
└── README.en.md             # Versão em inglês
```

### Regras do projeto

- Documentação em português; código, commits e branches em inglês.
- Nada entra na `main` sem PR e review do mantenedor.
- Toda decisão relevante vai para [docs/decisoes.md](docs/decisoes.md), e toda mudança relevante, para o [CHANGELOG](CHANGELOG.md).

---

## Uso aberto e créditos

O trilha é um projeto aberto. Você pode usar, copiar, modificar, adaptar para a sua instituição, redistribuir e incorporar em outros projetos, inclusive comerciais.

O único pedido é que **dê os devidos créditos**: mantenha o aviso de licença e cite o projeto original. Por exemplo:

> Baseado no [trilha](https://github.com/rdsalvesPUC/trilha), de Rodrigo Alves.

Distribuído sob a [licença MIT](LICENSE), que exige manter o aviso de copyright e de licença em cópias e derivados.

As regras de detecção de credenciais vêm do [gitleaks](https://github.com/gitleaks/gitleaks), de Zachary Rice, também sob [licença MIT](src/trilha/gitleaks.LICENSE).

---

<div align="center">

Feito na PUCPR, com IA. Histórico completo no [CHANGELOG](CHANGELOG.md).

</div>

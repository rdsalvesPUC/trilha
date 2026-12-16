# Arquitetura do trilha

Como o trilha funciona por dentro. Definida em conversa com o mantenedor a partir de 2026-12-04 (Sessão 3). O **quê** está em [escopo.md](escopo.md); este documento diz **como**. Fatos sobre cada plataforma, com fontes, em [distribuicao.md](distribuicao.md).

## Visão geral

```mermaid
flowchart LR
    A(["Aluno"]) -- prompt --> IA["Claude Code / Codex"]
    IA -- UserPromptSubmit --> AD["Adaptador<br/>hooks.json"]
    AD --> N["Núcleo Python<br/>oculta · encadeia hash"]
    N --> R[("trilha/&lt;aluno&gt;/*.jsonl")]
    G["git commit"] -- pre-commit --> REL["Relatórios .md + .html"]
    R --> REL
    REL --> PR(["PR no GitHub<br/>professor lê"])
```

## Índice

1. [Runtime: Python 3](#1-runtime-python-3-só-a-biblioteca-padrão)
2. [Confiança no hook do Codex](#2-confiança-no-hook-do-codex)
3. [Como a trilha entra no PR](#3-como-a-trilha-entra-no-pr-hook-pre-commit-do-git)
4. [O registro](#4-o-registro-onde-fica-e-o-que-guarda)
5. [Dados sensíveis](#5-dados-sensíveis-detecção-programática)
6. [Captura](#6-captura-núcleo-adaptador-e-ligar-por-projeto)
7. [Comandos](#7-comandos)
8. [Relatório e camada de leitura](#8-relatório-por-pr-e-camada-de-leitura)
9. [Empacotamento e caminho até o `0.1.0`](#9-empacotamento-e-caminho-até-o-010)

## 1. Runtime: Python 3, só a biblioteca padrão

**Decisão.** O núcleo e os scripts dos adaptadores são escritos em **Python 3, só com a biblioteca padrão**. Python vira pré-requisito do setup, ao lado do Git. A versão mínima é a **3.11** ([decisões](decisoes.md), Sessão 5).

**Por quê.** Os hooks das plataformas são scripts, e nenhuma delas garante um interpretador na máquina do aluno. Alternativas consideradas:

| Opção | O aluno instala algo? | Por que não |
|---|---|---|
| PowerShell (Windows) + Bash (Mac/Linux) | Nada | Dois núcleos para manter iguais; ler JSON e ocultar dados sensíveis em shell puro é frágil. |
| Só Bash (Git Bash no Windows) | Nada além do Git | Um núcleo, mas o mesmo problema com JSON e ocultação. |
| Compilado (Go/Rust) | Nada | 2–5 MB por sistema, mas executável sem assinatura digital dispara aviso de antivírus no Windows e bloqueio no Mac, o que afasta o aluno desconfiado; e exige CI para compilar cada versão. |
| Java | Java | Ninguém mais tem instalado por padrão; mais pesado que Python, sem vantagem. |

Python dá um núcleo só, robusto, sem dependências externas.

**Consequências.**

- O setup verifica se o Python está presente e avisa se não estiver.
- O nome do comando varia (`python` no Windows, `python3` no Mac/Linux), e no Windows `python3` cai no atalho da Microsoft Store, que falha com código 49. O `hooks.json` resolve ([seção 6](#6-captura-núcleo-adaptador-e-ligar-por-projeto)).
- Muitos alunos do 1º período veem Python só no Google Colab e não têm Python instalado. **Git e Python como pré-requisitos entram nas instruções da página de apresentação.**

## 2. Confiança no hook do Codex

**Limite da plataforma.** O Codex só roda um hook trazido por plugin depois que a pessoa o revisa e aprova (`/hooks` na CLI; Settings › Hooks no app). O [protótipo](distribuicao.md#o-que-o-protótipo-mostrou) mostrou que, no app, a aprovação vale para o **conteúdo inteiro do plugin**: mudar qualquer arquivo dele, até só o número da versão, exige aprovar de novo. Até lá o hook não roda, **o prompt não é gravado e não vimos aviso nenhum na tela**. Não há como contornar sem desligar a segurança, o que não se recomenda a ninguém. O Claude Code não tem esse passo.

**Decisão.** Aceitar a regra do Codex. O "instala uma vez e esquece" do escopo é o ideal; no Codex vale com um asterisco ([escopo.md](escopo.md#instalação-tão-simples-quanto-um-gerenciador-de-pacotes)).

- **A aprovação vira argumento.** Ao aprovar, o aluno vê exatamente o que o hook faz: só grava o prompt dele. Isso ajuda a "não dar medo".
- **Toda atualização pede nova aprovação.** A ideia anterior de um "hook mínimo e estável", para que atualizações raramente pedissem aprovação, **caiu**: a CLI 0.160 só olhava o comando do hook, mas o app já olha o plugin inteiro. A instrução de atualização precisa dizer "aprove o hook de novo".
- **Nada se grava dentro da pasta do plugin:** um arquivo novo ali também invalida a aprovação (o `__pycache__` do Python é ignorado). Estado e log vão na pasta de dados.
- **Como o aluno percebe que a gravação parou (decidido):** a instrução de atualização traz o passo de aprovar o hook de novo, e `ligar` e `relatorio` mostram a data e a hora do último prompt gravado. Entra nas etapas 3 e 4; a etapa 5 confere se basta.
- **Distribuição pelo próprio repositório.** Plugins com hooks não entram no diretório público do Codex; o trilha já ia ser instalado a partir do GitHub dele.
- **Instruções por cenário.** A página de apresentação terá uma aba por plataforma, cada uma com seu passo a passo (referência: página de instalação do Tailwind CSS). A aba do Codex inclui o passo de aprovação.

## 3. Como a trilha entra no PR: hook `pre-commit` do Git

**Limite das plataformas.** Nem o Claude Code nem o Codex disparam algo quando um PR é aberto, e um PR aberto pelo site do GitHub não roda nada na máquina do aluno.

**Decisão.** O trilha pega carona no **commit**, que sempre acontece antes de o código chegar ao GitHub. O comando que liga a gravação no projeto instala um hook `pre-commit` do Git naquele repositório; a cada commit, o hook atualiza os relatórios na pasta `trilha/` e a inclui no commit.

**Como o pre-commit acha o trilha.** Ele roda fora da plataforma, e a pasta do plugin muda a cada versão. O hook de captura grava dentro do próprio pre-commit o Python que o rodou, o caminho do `cli.py` e o autor, e o reescreve quando mudam. Se o código não estiver lá, o pre-commit só inclui a pasta; falha no relatório vai para `trilha-errors.log` na pasta do Git. O commit nunca é barrado.

**Por quê.**

- Funciona não importa quem faz o commit (aluno ou IA) nem por onde o PR é aberto depois.
- Cobre o fallback do escopo de uma vez: PR, push e entrega final são todos feitos de commits. O corte por PR acontece na montagem do relatório, pelas datas e pelos commits do PR (gravação contínua; a unidade é só um corte).
- Encaixa na gravação por projeto: o hook do Git só existe nos repositórios em que o trilha foi ligado.

**Alternativas descartadas.**

| Alternativa | Por que não |
|---|---|
| A skill pede à IA que exporte antes do PR | Depende de a IA obedecer; não cobre PR aberto pelo site. |
| Passo no CI (GitHub Actions) | Roda no servidor, que não enxerga o log local. Pode servir no futuro para gerar o relatório a partir do que já subiu. |
| Hook `pre-push` | Os commits já estão prontos; não dá para incluir nada neles de forma limpa. |

**Limites conhecidos.**

- Prompts enviados depois do último commit só sobem no commit seguinte.
- Pode conflitar com outros gerenciadores de hooks do Git (husky, por exemplo). Raro entre alunos.
- Commits feitos fora da máquina (editor do site do GitHub) não levam trilha nova; os seguintes levam.

## 4. O registro: onde fica e o que guarda

### Onde fica: na pasta `trilha/` do projeto, já ocultado

- O hook de captura **oculta os dados sensíveis na hora em que grava**. O texto original nunca chega ao disco (nem num log escondido, nem no repositório) e não é guardado; ninguém precisa dele, porque a IA já o recebeu.
- O registro é gravado direto em `trilha/`, dentro do projeto. O aluno vê a pasta mudar no diff antes de cada commit: é o "você vê tudo antes de entregar" do escopo, sem tela nova.
- **Por que ocultar na captura, e não no commit:** a integridade usa hash encadeado. Se o hash fosse do texto original e a ocultação viesse depois, o que chega ao professor não bateria com os hashes. Ocultando antes, o hash já é do texto ocultado.

### Organização: um arquivo por sessão, por aluno

```
trilha/
└── <usuário-do-github>/
    └── <data-de-abertura>_<sessão>.jsonl
```

- Em grupo, cada aluno escreve só na própria pasta: sem conflito de merge, e a autoria sai do caminho.
- Sessões simultâneas escrevem em arquivos diferentes.
- O hash encadeado vale dentro de cada arquivo.
- Formato JSON Lines: **cada linha é um envio do aluno** (um prompt).

### O que cada linha guarda

| Campo | Conteúdo | Para quê |
|---|---|---|
| `v` | Versão do formato | Evoluir o formato sem quebrar leitores antigos. |
| `ts` | Data e hora **daquele prompt**, com fuso (ISO 8601) | Linha do tempo; cortar por PR, push ou dia; ver o intervalo entre prompts (o aluno parou para ler ou disparou em sequência?). |
| `platform` | `claude-code` ou `codex` | Origem. |
| `session` | Identificador da sessão na plataforma | Quantas sessões o aluno abriu e o que cada uma fez. |
| `author` | Usuário do GitHub | Autoria em grupo (redundante com a pasta; a linha fica autossuficiente). |
| `branch` | Branch do Git no momento do prompt | Ajuda o corte por PR e mostra se o aluno trabalhava em branch ou direto na `main`. |
| `mode` | Modo da sessão, quando a plataforma informa (ex.: *plan mode*) | Indício de método, barato de guardar. |
| `prompt` | Texto enviado, já ocultado | A trajetória em si. |
| `files` | Arquivos enviados naquele prompt: nome, tipo e, se for do projeto, caminho relativo | Saber o que foi dado à IA (ex.: o PDF do enunciado). Quantidade = tamanho da lista. |
| `prev`, `hash` | Hash da linha anterior e desta | Integridade encadeada. |
| `manual_redactions` | Data e hora de cada ocultação manual feita na linha (só quando houve) | O professor vê que houve ocultação, não o quê. |

A data de abertura da sessão aparece só no nome do arquivo, para navegar na pasta.

Exemplo (três prompts de uma sessão):

```json
{"v":1,"ts":"2026-12-04T14:02:11-03:00","platform":"claude-code","session":"a1b2","author":"aluno123","branch":"feat/login","mode":"plan","prompt":"Antes de codar, me explica as opções de autenticação…","files":[{"name":"enunciado.pdf","type":"pdf","path":"docs/enunciado.pdf"}],"prev":"…","hash":"…"}
{"v":1,"ts":"2026-12-04T14:09:47-03:00","platform":"claude-code","session":"a1b2","author":"aluno123","branch":"feat/login","mode":"default","prompt":"Vamos de JWT. Minha chave é *dado ocultado*","files":[],"prev":"…","hash":"…"}
{"v":1,"ts":"2026-12-04T14:31:05-03:00","platform":"claude-code","session":"a1b2","author":"aluno123","branch":"feat/login","mode":"default","prompt":"O teste falhou, corrige sem mudar a interface","files":[],"prev":"…","hash":"…"}
```

### Arquivos enviados

- **Citados no texto** (`@docs/enunciado.pdf`): a citação vem no texto do prompt; o hook vê.
- **Anexados** (arrastar PDF ou imagem para o chat), conforme o [protótipo](distribuicao.md#o-que-o-protótipo-mostrou):
  - **Codex:** o prompt chega com um bloco `# Files mentioned by the user:` (nome e caminho de cada arquivo, imagens incluídas) antes de `## My request:`. O adaptador separa o bloco: os arquivos vão para `files` e só o pedido vai para `prompt`.
  - **Claude Code:** o PDF chega como `@"caminho absoluto"` no texto. A **imagem não chega**. A transcrição a registra depois, sem o nome original. **Decidido:** no MVP, a imagem fica sem registro; ler a transcrição para acrescentar uma linha só volta à mesa depois do `0.1.0`, se o uso real (etapa 5) mostrar que faz falta.
- O conteúdo do arquivo nunca é gravado. O nome passa pela mesma ocultação do texto (`RG_joao_silva.pdf` também é dado sensível).
- **Caminhos absolutos nunca são gravados**, nem em `files` nem dentro do texto: contêm o nome de usuário do aluno. Arquivo do projeto vira caminho relativo; de fora, só o nome.
- **O app pode acrescentar texto ao prompt.** No Claude Code, a primeira mensagem de uma sessão sem pasta chega precedida de um `<system-reminder>` com pastas de projetos recentes. O adaptador remove esses blocos antes de gravar.

### Fora de propósito

- **Pasta do projeto (`cwd`):** contém caminhos como `C:\Users\nome-do-aluno\...`, dado pessoal num repositório público.
- **Resposta da IA:** decisão do escopo.
- **Caminho da transcrição da plataforma:** não é estável e é apagada com o tempo.

## 5. Dados sensíveis: detecção programática

**Decisão.** A detecção é **programática**: código Python com uma lista de padrões (expressões regulares), sem modelo de IA. Roda no hook de captura, sobre o texto do prompt e os nomes dos arquivos. Cada trecho encontrado é trocado por uma marcação visível com o tipo, sem o conteúdo: `*dado ocultado: chave de API*`.

**Por que não usar modelo.** O hook roda fora da IA. Chamar um modelo exigiria chave de API, consumiria tokens do aluno e mandaria o dado sensível para mais um serviço. Regex é previsível (o mesmo texto dá sempre o mesmo resultado, o que importa para evidência), rápida e funciona offline. Uma segunda camada com o modelo da sessão foi considerada e **descartada** pelo mesmo motivo: consumo de tokens do aluno.

**A lista de padrões** fica num arquivo próprio, fácil de aumentar:

1. **Credenciais técnicas:** as regras do [gitleaks](https://github.com/gitleaks/gitleaks) (MIT, ~200 regras mantidas pela comunidade: AWS, Azure, Google, GitHub, Stripe, OpenAI, Anthropic, bancos de dados, chaves privadas…), copiadas para o trilha com o crédito exigido pela licença. Não se instala a ferramenta.
2. **Dados pessoais brasileiros** (LGPD), lista própria: CPF e CNPJ (com dígito verificador); RG (formatos mais comuns por estado), CNH, título de eleitor, PIS/NIS; telefone e CEP; dados bancários ("agência … conta …"); chave Pix (CPF, e-mail ou telefone já cobertos); placa de carro; data de nascimento perto de "nascimento"/"nasci em"; cartão de crédito (com verificação de Luhn).
3. **Genéricos:** e-mail, senhas em atribuição (`senha:`, `password=`, `TOKEN=`), strings de conexão com credencial.

**Na dúvida, oculta.** Ocultar à toa custa uma palavra; deixar passar uma chave num repositório público custa caro.

**Fora de propósito.**

- **Número de matrícula:** não é ocultado; ninguém tem o que fazer com ele, e o professor já identifica o aluno pelo GitHub.
- **Texto aleatório longo** só é tratado como segredo quando está numa atribuição (`TOKEN=…`); do contrário, hashes de commit, comuns em prompts de programação, seriam ocultados.
- **Nomes e endereços escritos livremente** não são detectados (exigiria modelo de linguagem). Limite aceito; o aluno pode usar a ocultação manual.

**Ocultação manual.** Se o aluno vir no diff algo que escapou, um comando do trilha oculta o trecho: troca pela marcação, recalcula a cadeia de hashes e **registra que houve uma ocultação manual**, com data e hora. O professor vê que houve ocultação, não o quê. Editar o arquivo à mão quebraria a cadeia e pareceria adulteração.

## 6. Captura: núcleo, adaptador e "ligar por projeto"

**Instala uma vez por máquina, liga por projeto com um marcador.**

- O plugin é instalado no escopo **do usuário** (vale para a máquina toda), no Claude Code e no Codex.
- O hook dispara em todo projeto, mas o núcleo primeiro verifica se o repositório tem o **marcador do trilha** (um arquivo de configuração em `trilha/`). Sem marcador, sai na hora, sem gravar nada.
- Ligar o trilha num projeto é um comando da skill: cria o marcador e instala o pre-commit do Git.
- **Por que não instalar o plugin por projeto:** no Claude Code, o escopo de projeto grava uma configuração no repositório que liga o plugin para todo mundo; no Codex, hook de projeto só roda em projeto confiável. O marcador funciona igual nas duas plataformas e nas próximas.

**Grupo.** O marcador é commitado: um colega que clona o repositório e tem o trilha instalado passa a gravar também, na própria pasta. O pre-commit do Git não vai no clone (o Git não versiona hooks); se o hook de captura encontrar o marcador sem o pre-commit, ele o instala, uma vez.

**Núcleo e adaptador.**

- **Núcleo** (único): recebe a entrada no formato comum, oculta dados sensíveis, encadeia o hash e acrescenta a linha no arquivo da sessão. Também implementa os comandos (ligar, ocultação manual, relatório…).
- **Adaptador** (um por plataforma): um script de poucas linhas que traduz o JSON da plataforma para o formato comum (arquivos anexados, blocos acrescentados pelo app). O `hooks.json` é **um só** para as duas.

**O comando do hook.** O mesmo `hooks.json` roda nas duas plataformas: o Claude Code usa `command` e ignora `commandWindows`; o Codex no Windows usa `commandWindows`. Forma testada nas duas plataformas (etapa 3):

```json
{
  "type": "command",
  "command": "if python3 -c \"\" 2>/dev/null; then P=python3; else P=python; fi; \"$P\" \"${CLAUDE_PLUGIN_ROOT}/src/hook.py\"; exit 0",
  "commandWindows": "python \"${CLAUDE_PLUGIN_ROOT}/src/hook.py\"; exit 0",
  "timeout": 30
}
```

- **Plataforma:** como o arquivo é um só, não há `--platform`. O script reconhece o Codex pela variável `PLUGIN_ROOT`, que o Claude Code não define.
- **`exit 0` no fim:** código de saída 2 bloqueia o prompt no Claude Code, e o próprio Python sai com 2 em alguns erros (argumento inválido, script não encontrado).
- **Pasta do projeto:** usar o `cwd` do JSON, não `CLAUDE_PROJECT_DIR`, que numa sessão em *worktree* aponta para o repositório principal.

**Autor.** O usuário do GitHub é lido da configuração do `gh` (sem internet) e guardado na pasta de dados do plugin (por máquina: `CLAUDE_PLUGIN_DATA` / `PLUGIN_DATA`). Não vai no marcador, que é compartilhado com o grupo. Quem guarda é o `ligar` no Claude Code, que informa a pasta de dados à skill; no Codex, onde só o hook a conhece, e no clone de um colega, é o hook, no primeiro prompt.

**Regra de ouro: o hook nunca atrapalha.** Qualquer falha (Python ausente, disco cheio, erro no código) faz o hook sair em silêncio e deixar o prompt seguir; o erro vai para um log na pasta de dados do plugin. Perder um registro é ruim; travar o aluno acaba com a adoção.

**Integridade.** O hash encadeado detecta alteração no meio do arquivo. Depois do commit, o histórico do Git reforça: apagar ou cortar linhas já commitadas aparece no histórico. O que ainda não foi commitado não tem essa garantia (limite já previsto no escopo).

## 7. Comandos

O aluno não precisa decorar nada: pode pedir em linguagem natural ("liga o trilha neste projeto") e a skill entende. Quem preferir usa o atalho da skill. Por trás, tudo é um único programa Python com subcomandos, que a IA executa.

**Nomes:** atalhos em português (o que o aluno vê); código e subcomandos em inglês (regra do projeto).

| Atalho | Subcomando | O que faz |
|---|---|---|
| `/trilha:ligar` | `enable` | Cria o marcador, instala o pre-commit, guarda o usuário do GitHub e confere Git, `gh` e Python. Avisa se o projeto já está ligado. |
| `/trilha:desligar` | `disable` | Para de gravar **só para quem rodou**, neste projeto: grava um arquivo na pasta do Git do clone, que nunca é commitado; o marcador e os colegas não são afetados. O que já foi gravado fica. Ajuda a "não dar medo". |
| `/trilha:ocultar` | `redact` | Ocultação manual de um trecho, registrada (seção 5). |
| `/trilha:buscar` | `search` | Acha prompts passados por palavra e mostra data, sessão e texto. A IA lê só o resultado: poucos tokens, só quando o aluno pede. |
| `/trilha:relatorio` | `report` | Gera o relatório agora e abre, para o aluno ver antes de commitar (o pre-commit também gera). |
| `/trilha:verificar` | `verify` | Confere a cadeia de hashes e diz se algo foi alterado. |

O formato do atalho no Codex (menção da skill) segue a convenção da plataforma.

**Fora do MVP:** um comando de status (o `ligar` já informa) e exportação para outros formatos (o navegador imprime em PDF).

**Nenhum comando depende do modelo.** Todos são código Python determinístico; o atalho só faz a IA rodar o script no lugar da pessoa. O relatório que vai no PR é gerado pelo pre-commit, sem IA.

## 8. Relatório por PR e camada de leitura

### Dois formatos, os dois commitados pelo pre-commit

| Formato | Para quê | Como se abre |
|---|---|---|
| **Markdown** (`.md`) | Relatório oficial da entrega | O professor clica no arquivo dentro do PR; o GitHub mostra formatado. |
| **HTML** (`.html`), arquivo único com estilo e filtros embutidos | Relatório completo, na linha dos relatórios de cobertura | Baixar ou clonar o repositório e dar dois cliques; abre offline, sem IA, sem Python, sem instalar nada. |

**Por quê.** O GitHub não renderiza HTML: clicar num `.html` no PR mostra o código-fonte. O padrão de mercado dos relatórios de cobertura é o mesmo: resumo em Markdown no PR e HTML completo fora dele (o ReportGenerator tem uma saída em Markdown para o GitHub; Codecov e Coveralls comentam um resumo em Markdown com link). O HTML é commitado para que **ler o relatório nunca dependa de abrir uma IA nem de rodar o trilha**: nem o professor nem ninguém.

**Custo aceito:** os relatórios são regenerados a cada commit e o histórico do Git cresce um pouco (dezenas a centenas de KB por relatório num trabalho de faculdade).

### Branch no lugar do PR

Na hora do commit o PR muitas vezes nem existe, e descobrir o número exigiria consultar o GitHub. Pela regra "uma tarefa = uma branch = um PR", **a branch faz o papel do PR**: um relatório por aluno e por branch.

```
trilha/
├── config.json                        ← marcador: o trilha está ligado neste projeto
└── aluno123/
    ├── 2026-12-04_a1b2.jsonl          ← registro de uma sessão
    ├── feat-login.md                  ← relatório da branch (lido no GitHub)
    └── feat-login.html                ← relatório completo da branch
```

- Segue o fallback do escopo sozinho: quem usa branch tem um relatório por branch (= por PR); quem trabalha direto na `main` tem um relatório só, fatiado por dia, e o próprio relatório mostra ao professor que não houve branch.
- Em grupo, cada aluno gera só os próprios arquivos: sem conflito de merge num relatório compartilhado.
- O nome da branch vira nome de arquivo trocando `/` (e outros caracteres especiais) por `-`.
- O corte usa o campo `branch` de cada linha. Cada commit regenera todos os relatórios do autor, para que sempre correspondam ao registro do mesmo commit; sem prompt novo, o arquivo não muda.

### O que o relatório mostra (MVP: organização, sem análise)

1. **Cabeçalho:** aluno, branch, período (primeiro ao último prompt), número de sessões e de prompts, plataformas, arquivos enviados à IA, ocultações (automáticas e manuais) e o resultado da verificação de integridade (íntegro / alterado).
2. **Linha do tempo:** sessão por sessão; cada prompt com hora, intervalo desde o anterior, modo (ex.: *plan*), arquivos enviados e texto. Prompts longos ficam recolhidos e abrem com um clique.

### Camada de leitura no MVP

| Peça | Como |
|---|---|
| Busca | Comando `/trilha:buscar` |
| Linha do tempo | O próprio relatório |
| Exportação | O relatório: Markdown no PR, HTML commitado, PDF pela impressão do navegador |
| Pontos de virada | Sessão dedicada (como no escopo) |

### GitHub Pages: descartado

Publicar o HTML no Pages por CI (GitHub Actions) daria um link direto no PR, mas:

- **Privacidade:** em conta gratuita o Pages só funciona em repositório público; em privado exige GitHub Pro, e **o site gerado é público na internet** mesmo assim (Pages privado só no GitHub Enterprise). Os prompts do aluno ficariam abertos.
- **Permissão:** no GitHub Classroom o repositório é da organização da faculdade; o aluno não é administrador e não consegue ligar o Pages.
- **Exclusividade:** cada repositório tem um único site Pages. O trilha tomaria do aluno uma funcionalidade do GitHub que ele pode querer usar para outra coisa.

Guardar o HTML como anexo da execução do CI é privado, mas obriga a baixar e descompactar um `.zip`: não é melhor que o HTML commitado.

## 9. Empacotamento e caminho até o `0.1.0`

### Um repositório, um pacote para as duas plataformas

```
trilha/  (este repositório)
├── .claude-plugin/
│   ├── plugin.json                    ← manifesto do Claude Code
│   └── marketplace.json               ← marketplace (o app do Codex também lê)
├── .codex-plugin/plugin.json          ← manifesto do Codex
├── .agents/plugins/marketplace.json   ← marketplace para a CLI do Codex
├── skills/                            ← ligar/, desligar/, relatorio/, buscar/, verificar/, ocultar/
├── hooks/hooks.json                   ← um só para as duas plataformas
├── src/hook.py                        ← adaptador de captura
├── src/cli.py                         ← subcomandos que as skills rodam
└── src/trilha/                        ← núcleo em Python
```

- **Skills iguais nas duas plataformas:** cada uma é um `SKILL.md` curto que manda a IA rodar o subcomando.
- **Adaptador mínimo:** um `hooks.json` único, confirmado nas duas plataformas ([seção 6](#6-captura-núcleo-adaptador-e-ligar-por-projeto)).
- **Versão:** a mesma nos dois manifestos, no `CHANGELOG.md` e na tag `vX.Y.Z` (no `plugin.json`, nunca repetida no `marketplace.json`). No Claude Code a atualização só chega se a versão mudar: mudou o código, sobe a versão.
- **Testes:** `unittest`, da biblioteca padrão.

### Etapas (um PR por etapa)

1. **Protótipo de captura (descartável)** — feito em 2026-12-07. As cinco perguntas estão respondidas em [distribuicao.md](distribuicao.md#o-que-o-protótipo-mostrou), com payloads em [anexo-payloads.md](anexo-payloads.md).
2. **Núcleo:** registro, ocultação (gitleaks + lista brasileira), hash encadeado, com testes.
3. **Adaptadores e empacotamento:** manifestos, `hooks.json`, `ligar`/`desligar`, pre-commit.
4. **Leitura:** relatórios Markdown e HTML, `buscar`, `verificar`, `ocultar` — feito em 2026-12-08.
5. **Uso real:** o mantenedor usa o trilha no próprio repositório como benchmark; testa a hipótese "só os prompts bastam".
6. **Lançamento do `0.1.0`:** `CHANGELOG`, tag e instruções de instalação.

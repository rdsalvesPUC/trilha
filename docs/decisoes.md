# Registro de decisões e processo

Como o trilha foi criado, para que, e o que foi decidido em cada sessão. Entradas mais recentes no topo.

---

## 2026-12-08 — Sessão 7: leitura

**Como chegamos aqui.** Etapa 4 do caminho até o `0.1.0`: o relatório ([`src/trilha/relatorio.html`](../src/trilha/relatorio.html)), `relatorio`, `buscar`, `verificar` e `ocultar`. A primeira versão gerava, a cada commit, um relatório por aluno e por branch em Markdown e HTML. O mantenedor a recusou (2026-12-09): era a trilha formatada, não um relatório. Um relatório organiza a informação para ser consumida, como os relatórios de cobertura de testes: números primeiro, e o leitor desce clicando até o texto.

**O que o professor precisa ver** (mantenedor, 2026-12-09). Primeiro, quem participou, sempre por aluno, mesmo num grupo. Depois ele executa o projeto e o confronta com a rubrica, fora do trilha. Só então vem o processo, que é onde o trilha entra. O trilha apoia o acompanhamento formativo e nunca dá nem tira ponto por número nenhum (revisão do C1). Por isso a página não tem barra de progresso, meta, semáforo nem ranking. Os números servem para achar onde ler.

**Descartado na conversa.**

- **Comparar modo plano com os outros modos:** quase ninguém usa, e o Codex nem tem esse modo.
- **Tamanho do primeiro prompt e proporção de prompts curtos, como indício de "colou o enunciado e mandou resolver":** o mantenedor achou a análise boba, porque nem todo prompt precisa ser longo ou curto.
- **Dicionário de palavras-chave:** a presença da palavra não mede qualidade e é fácil de enganar.

**O relatório é uma página fixa.** `trilha/relatorio.html` não guarda dados. Ao abrir, o professor escolhe a pasta `trilha` e a página lê os registros no próprio navegador, sem enviar nada. Ela é o mesmo arquivo para todo mundo, então o Git não vê conflito, venha de qual aluno vier. Um relatório do projeto inteiro gerado no commit seria reescrito por cada aluno na sua branch e daria conflito em quase todo merge. O professor já precisa baixar o projeto para executá-lo, e abre a página ali. Perdemos o relatório legível direto no site do GitHub.

**Como o professor abre o relatório: provisório, a debater com os professores** (mantenedor, 2026-12-16). Fica a opção 1 por enquanto. As três opções:

1. **Página no repositório, escolhendo a pasta (a atual).** O professor baixa o projeto, abre `trilha/relatorio.html` com dois cliques e escolhe a pasta `trilha`. A página não carrega sozinha porque o navegador proíbe uma página aberta do disco de ler outros arquivos, mesmo os da própria pasta. O navegador também pede para confirmar um "upload", embora nada seja enviado. Não precisa de IA, de Python nem de instalar nada.
   - Variação discutida: gravar os registros também em arquivos `.js`, que a página pode carregar sozinha. Isso dobra o tamanho dos dados e exige uma lista das sessões por aluno (com junção de linhas no `.gitattributes` para evitar conflito).
2. **GitHub Actions gera o relatório e o professor baixa um `.zip`.** Como num relatório de cobertura, o relatório é gerado a cada merge a partir dos registros já juntados, sem IA. O professor abre o PR, vai até a execução, baixa o `.zip`, descompacta e abre. Os pontos contra:
   - o GitHub apaga o artefato em até 90 dias (dá para gerar de novo);
   - precisa de um workflow no repositório do aluno;
   - o Actions precisa estar ligado na organização da faculdade.
3. **O professor gera o relatório com o próprio trilha.** Pode ser por uma skill, que gasta tokens do professor, ou por um script, que não gasta. O caminho preferido é o script. Contra a skill pesa a regra de que gerar o relatório nunca pode depender de um modelo.

Em qualquer opção, o relatório é derivado dos registros, como o relatório de cobertura é derivado do código: os `.jsonl` são a fonte e sempre vão no commit.

**Quem participa.** O trilha só sabe de quem gravou prompt. Para aparecer também quem nunca usou, o trilha do aluno busca os colaboradores do repositório no GitHub (`gh api repos/{owner}/{repo}/collaborators`) e grava `trilha/integrantes.json`. Isso acontece ao ligar e, depois, no máximo uma vez por dia, durante um prompt. Como todos gravam a mesma lista, o Git não vê conflito. O login bate com o nome da pasta de cada aluno. O professor pode ocultar na página quem não é aluno (ele mesmo, um monitor). A escolha fica guardada só no navegador dele.

**O pre-commit só faz `git add -- trilha`.** Ele não roda Python, então não há caminho do plugin a gravar dentro dele nem erro que possa aparecer no commit. O hook de captura escreve a página (nunca por cima de uma versão mais nova) e a lista de integrantes. O pre-commit sobe as duas junto com os registros.

**Detalhes que a arquitetura não definia**

| Detalhe | Escolha | Por quê |
|---|---|---|
| Navegação | Projeto (números, participação, atividade no tempo, busca) › pessoa (por branch, atividade, sessões) › branch (por dia) › dia (sessões) › sessão (prompts) | Os números primeiro, e o texto só no fim, como num relatório de cobertura. |
| Atividade no tempo | Uma faixa de dias por pessoa ou por branch, mais escura onde houve mais prompts | Mostra onde se concentrou o trabalho sem ninguém precisar ler. |
| Integridade | A página confere a cadeia de hashes em JavaScript, refazendo o JSON canônico de `entry_hash`. Um teste confere que o JavaScript e o Python concordam | Assim o professor vê se algo foi alterado sem rodar nada. Se o navegador não tiver a função de hash, a página diz que não conferiu e aponta o `verificar`. |
| Intervalo | Desde o prompt anterior da mesma sessão | É o tempo entre a resposta da IA e a reação do aluno. |
| Prompt longo | Com mais de 600 caracteres ou 10 linhas, começa recolhido | Cabe na tela sem esconder o comum. |
| `relatorio` | Abre uma cópia da página com os registros dentro, fora do projeto (pasta temporária), sem precisar escolher a pasta | Para o aluno ver a própria trilha. A cópia nunca vai para o repositório. |
| Versão da página | Um número dentro dela. O trilha só troca a página por uma de versão maior | Dois alunos em versões diferentes do trilha não ficam trocando a página de um lado para o outro. |
| Ocultação manual | Nos registros do autor presentes na pasta (e em `unknown`), em todas as ocorrências. Deixa a marcação `*dado ocultado: manual*` e o campo `manual_redactions` (data e hora) na linha | O próprio pedido de ocultar já foi gravado, com o trecho: ele é ocultado junto. |
| Ocultação manual em arquivo já adulterado | Recusada | Recalcular a cadeia faria o arquivo parecer íntegro. |
| `buscar` | Em todos os autores, sem ligar para maiúsculas e acentos, do mais recente para o mais antigo, em 10 trechos curtos | Gasta poucos tokens. |
| Versão | `0.0.2` | Mudou o código do plugin. |

**Limites conhecidos.**

- A página mostra os registros da pasta que o professor escolheu: o que está só em outra branch não aparece. O professor vê o projeto inteiro depois dos merges (ou na branch de entrega).
- A lista de integrantes só existe para repositórios no GitHub, e só depois que algum aluno com o trilha mandou um prompt ou ligou o trilha.
- A busca da lista pode atrasar um prompt por até 10 segundos, uma vez por dia.
- A ocultação manual não alcança o que já foi commitado (histórico do Git) nem registros que só existem em outra branch.
- Ocultar e depois recalcular a cadeia é algo que o próprio código aberto permite fazer sem deixar marca; quem protege o que já foi commitado é o histórico do Git.

---

## 2026-12-08 — Sessão 6: adaptadores e empacotamento

**Como chegamos aqui.** Etapa 3 do caminho até o `0.1.0`: o adaptador ([`src/hook.py`](../src/hook.py)), os manifestos, `ligar`/`desligar` ([`src/cli.py`](../src/cli.py)) e o pre-commit. Testado de verdade nos apps do Claude e do Codex, instalando a partir da branch no GitHub ([resultado](distribuicao.md#o-que-o-teste-do-plugin-mostrou)).

**Detalhes que a arquitetura não definia**

| Detalhe | Escolha | Por quê |
|---|---|---|
| Versão | `0.0.1` nos dois `plugin.json`, fora dos marketplaces; um teste confere que são iguais | Pré-`0.1.0`. No Claude Code a atualização só chega se o número mudar. |
| Manifesto do Codex | `.codex-plugin/plugin.json` | A documentação atual prefere um `plugin.json` na raiz e chama este de compatibilidade; é o formato que testamos. |
| Autor | `gh config get -h github.com user`, sem consultar a internet. O hook pergunta e guarda quando não há login guardado | Funciona offline e na *sandbox*. Quem só clonou o projeto nunca rodou o `ligar`; no Codex o `ligar` não sabe qual é a pasta de dados (só o hook sabe). |
| Sem usuário do GitHub | `ligar` se recusa a ligar; o hook grava como `unknown` | É pré-requisito, mas perder o prompt de quem só clonou seria pior. |
| Raiz do projeto | A primeira pasta acima do `cwd` com `trilha/config.json`, sem passar de um repositório Git | Sem marcador, o hook sai sem rodar nenhum comando. |
| Prompt vazio | Se só havia texto do app e nenhum anexo, nada é gravado | A pessoa não escreveu nada. |
| Menções `@"caminho"` | Entram em `files` e continuam no texto (sem o caminho absoluto) | Não dá para separar o anexo de uma citação digitada. |
| `desligar` | Vale só para quem rodou: cria `trilha-off` na pasta do Git (`rev-parse --git-common-dir`), que não vai para o repositório; o marcador commitado fica. `ligar` religa removendo o arquivo | Decisão do mantenedor: desligar não pode parar a gravação dos colegas sem eles saberem. |
| Pre-commit | `git add -- trilha` quando a pasta existe, mesmo depois de desligado; nunca barra o commit. Criado onde o Git mandar (`rev-parse --git-path hooks`) | O que foi gravado antes de desligar ainda precisa subir. |
| Pre-commit de outra ferramenta | Não é alterado; o `ligar` avisa. O mesmo vale quando o `core.hooksPath` aponta para fora do `.git` | Editar o hook alheio pode quebrá-lo; fora do `.git`, o arquivo iria para o repositório do grupo ou para todos os repositórios da máquina. |

**Limites conhecidos.** Num `git commit <arquivos>` (commit parcial) o pre-commit não acrescenta a trilha, que vai no commit seguinte: o Git usa um índice temporário, e acrescentar ali faria a trilha aparecer como apagada no índice real. Um bloco `<system-reminder>` escrito pelo próprio aluno no Claude Code também é removido. No Codex, a *sandbox* impede o `ligar` de criar o pre-commit; o hook o cria no prompt seguinte. A pasta de dados do plugin é separada por plataforma. O plugin instalado é o repositório inteiro (o Codex copia até `docs/` e `.git`): qualquer commit, mesmo só de documentação, muda o conteúdo e pede nova aprovação no Codex depois de atualizar.

---

## 2026-12-07 — Sessão 5: núcleo

**Como chegamos aqui.** Etapa 2 do caminho até o `0.1.0`: registro, ocultação e hash encadeado em [`src/trilha/`](../src/trilha/), com testes (`python -m unittest`). A porta de entrada dos adaptadores é `record()`, em `src/trilha/record.py`; `verify()` confere a cadeia.

**Detalhes que a arquitetura não definia**

| Detalhe | Escolha | Por quê |
|---|---|---|
| Versão mínima do Python | **3.11** | As regras do gitleaks são lidas como vêm, com `tomllib`; as versões anteriores já saíram de suporte. O Python que vem no macOS é mais antigo: o `ligar` (etapa 3) precisa conferir a versão. |
| Regras do gitleaks | `gitleaks.toml` da v8.30.1 copiado sem alteração, com a licença em `gitleaks.LICENSE`; adaptado ao carregar | Atualizar é trocar o arquivo; um teste falha se uma regra nova não compilar. |
| O que vale de cada regra | Palavras-chave, entropia, listas de exceção e o grupo do segredo, como no gitleaks. O filtro por tipo de arquivo (`path`) é ignorado | Sem esses filtros, texto comum seria ocultado. O prompt não tem tipo de arquivo, e na dúvida se oculta. |
| Adaptações RE2 → Python | `(?i)` no meio passa a valer para a regra toda; `\z` vira `\Z`; classe POSIX reescrita; classes só ASCII | O `re` do Python não aceita, ou interpreta diferente. |
| Regra descartada | `pkcs12-file` | Só olha o nome do arquivo, não o conteúdo. |
| Regras alteradas | `sourcegraph-access-token` sem a opção "40 caracteres hexadecimais"; `curl-auth-*` limitadas a 500 caracteres por trecho | A primeira ocultaria hashes de commit; as outras levavam um minuto numa linha longa. |
| Documento no nome do arquivo | `RG_…`, `CPF_…` ou `CNH_…` seguidos de PDF, imagem ou Word são ocultados | O exemplo `RG_joao_silva.pdf` da arquitetura não seria pego pelos números; `cpf_validator.py` continua visível. |
| Matrícula | Número logo depois da palavra "matrícula" nunca é ocultado pela lista própria; entre os dois só cabem pontuação e "é", "nº", "número", "do aluno" (em "matrícula e CPF …" o CPF é ocultado) | Um número de 11 dígitos passaria por telefone ou CPF. |
| CNPJ | Aceita o formato com letras (vigente desde julho de 2026) | Mesma verificação de dígito. |
| CNH, título, PIS/NIS | Ocultados quando vêm perto do nome do documento, sem conferir dígito | Na dúvida, oculta. |
| Caminhos fora do Windows | No texto, só são reconhecidos os que começam em pastas do sistema (`/home`, `/Users`, `/var`…) ou na pasta do projeto ou do usuário | `/api/users/1` é uma rota, não um arquivo. |
| Marcador | `record()` não grava nada se não houver `trilha/config.json` | A arquitetura põe a verificação no núcleo. |
| Hash | SHA-256 do JSON canônico da linha sem o campo `hash`; a primeira linha tem `prev` vazio | Não muda se o Git trocar o fim de linha. |
| Arquivo da sessão | Continua o mesmo se a sessão passar da meia-noite | Uma sessão, um arquivo, uma cadeia. |
| Última linha danificada | A gravação continua numa linha nova, e a verificação aponta o problema | Perder o próximo prompt seria pior. |

**O que o adaptador (etapa 3) precisa fazer:** passar a raiz do repositório (não o `cwd`, que pode ser uma subpasta), o texto já sem os blocos acrescentados pelo app, os caminhos dos anexos, a branch e o autor; e capturar qualquer exceção, para o prompt nunca ser bloqueado.

**Limites conhecidos.** Cortar linhas do fim do arquivo não quebra a cadeia (o histórico do Git cobre o que já foi commitado). Os padrões erram para os dois lados: nomes e endereços livres não são detectados, e uma frase como `senha: obrigatória` ou um código de tarefa como `BUG-1234` (igual a uma placa antiga) é ocultado à toa. Uma matrícula citada sem a palavra "matrícula" por perto pode ser ocultada se parecer telefone ou CPF.

---

## 2026-12-07 — Sessão 4: protótipo de captura

**Como chegamos aqui.** Etapa 1 do caminho até o `0.1.0`: responder com testes reais o que a documentação não respondeu. Um plugin descartável (não commitado) anotava tudo o que o hook recebia; o mantenedor aprovou hooks, anexou arquivos e instalou o plugin pelos apps. Resultado em [distribuicao.md](distribuicao.md#o-que-o-protótipo-mostrou). Só Windows.

**O que o teste mudou na arquitetura**

| Antes | Agora | Por quê |
|---|---|---|
| Hook mínimo e estável faria o Codex raramente pedir aprovação | Toda atualização pede aprovação; sem ela a gravação para sem aviso visível | O app do Codex confere o conteúdo inteiro do plugin. |
| Talvez um `hooks.json` por plataforma, com `--platform` | Um só `hooks.json`; plataforma detectada por `PLUGIN_ROOT` | O mesmo arquivo rodou nas duas. |
| Gravar o texto do prompt como chega | O adaptador separa anexos, remove blocos do app e tira caminhos absolutos | Os apps colocam no prompt o nome de usuário e, num caso, pastas de outros projetos. |
| Anexos que o hook não visse sairiam da transcrição | Imagem no Claude Code fica sem registro por enquanto | A transcrição é escrita depois do hook e não guarda o nome do arquivo. |

**Decidido depois do teste (mantenedor, 2026-12-07)**

- **Gravação parada no Codex:** a instrução de atualização traz o passo de aprovar o hook de novo, e `ligar` e `relatorio` mostram a hora do último prompt gravado. Implementação nas etapas 3 e 4; a etapa 5 confere se basta.
- **Imagem anexada no Claude Code:** aceitar a falta no MVP. Ler a transcrição para registrar a imagem fica para depois do `0.1.0`, se o uso real mostrar que faz falta.

---

## 2026-12-04 a 2026-12-05 — Sessão 3: arquitetura

**Como chegamos aqui.** Sessão aberta pela sessão principal para definir **como** o trilha funciona por dentro, sem reabrir o escopo. Primeiro, as documentações oficiais do Claude Code e do Codex foram conferidas ([distribuicao.md](distribuicao.md)); três limites técnicos apareceram (runtime, aprovação de hook no Codex, nenhum gatilho de PR) e foram tratados um a um. Depois, conversa aberta, um tema por vez. Resultado completo em [arquitetura.md](arquitetura.md).

**Decisões**

| Decisão | Escolha | Por quê |
|---|---|---|
| Runtime | Python 3, só biblioteca padrão; Git e Python como pré-requisitos | Um núcleo só e robusto. Shell duplica o código e é frágil com JSON; compilado dispara antivírus sem assinatura; Java ninguém tem. |
| Hook no Codex | Aceitar a aprovação exigida pelo Codex; hook mínimo e estável; asterisco no escopo | Regra de segurança da plataforma; a aprovação mostra ao aluno o que é gravado. |
| Página de apresentação | Instruções em abas, uma por plataforma (referência: Tailwind CSS) | Cada plataforma tem seu passo a passo. |
| Entrada no PR | Hook `pre-commit` do Git, instalado ao ligar o trilha | Nenhuma plataforma dispara algo no PR; o commit sempre acontece e cobre PR, push e entrega final. |
| Onde o log fica | Direto em `trilha/` no projeto, já ocultado; um JSON Lines por sessão, por aluno | O dado sensível nunca chega ao disco; o aluno vê no diff; sem conflito em grupo. |
| Entrada do registro | `v`, `ts` (por prompt), `platform`, `session`, `author`, `branch`, `mode`, `prompt`, `files` (nome, tipo, caminho relativo), `prev`, `hash`; sem `cwd` nem resposta da IA | Linha do tempo, autoria, corte por branch, indícios de método e integridade, sem dado pessoal. |
| Dados sensíveis | Detecção programática (regex), sem modelo: regras do gitleaks + lista brasileira (LGPD); matrícula não é ocultada; ocultação manual registrada | Previsível, offline, sem consumir tokens do aluno. |
| Ligar por projeto | Plugin no escopo do usuário + marcador em `trilha/`; colega que clona com o trilha instalado também grava | Funciona igual nas duas plataformas. |
| Falhas | O hook nunca bloqueia o prompt; erro vai para um log local | Travar o aluno acaba com a adoção. |
| Comandos | `ligar`, `desligar`, `ocultar`, `buscar`, `relatorio`, `verificar`; atalhos em português, código em inglês; nenhum depende de modelo | Público brasileiro; regra de idioma do código. |
| Relatório | Markdown + HTML, os dois commitados pelo pre-commit, por aluno e por branch | O GitHub não renderiza HTML; ler nunca depende de IA nem do trilha. A branch faz o papel do PR. |
| GitHub Pages | Descartado | Site público mesmo com repositório privado; aluno sem permissão no Classroom; tomaria o único Pages do repositório. |
| Empacotamento | Um repositório com manifestos das duas plataformas, skills e núcleo compartilhados; versão única | Codex e Claude Code compartilham boa parte do formato. |
| Caminho até o `0.1.0` | Protótipo → núcleo → adaptadores → leitura → uso real → lançamento | Tirar primeiro as dúvidas que a documentação não respondeu. |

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
- [x] Definir o formato do registro do log: o que cada entrada guarda além do texto do prompt → [arquitetura.md](arquitetura.md#4-o-registro-onde-fica-e-o-que-guarda).
- [x] Definir onde o log fica antes do PR (a entrega no PR já está decidida) e como os dados sensíveis são detectados → [arquitetura.md](arquitetura.md).
- [x] Criar o hook `UserPromptSubmit` e o script de gravação (protótipo de captura) e responder as dúvidas da documentação → [distribuicao.md](distribuicao.md#o-que-o-protótipo-mostrou).
- [x] **Decidir:** como o aluno percebe que a gravação no Codex parou depois de uma atualização → instrução de atualização com o passo de aprovar, e `ligar`/`relatorio` mostrando a hora do último prompt gravado.
- [x] **Decidir:** imagens anexadas no Claude Code → aceitar a falta no MVP; ler a transcrição fica para depois do `0.1.0`, se fizer falta.
- [ ] Verificar se mensagens que o aluno não digitou (outras sessões, tarefas agendadas) disparam o hook, e como marcá-las ou ignorá-las.
- [ ] Testar o que o protótipo não cobriu: Mac e Linux; Python só como `py`; Windows sem PowerShell 7; adicionar o marketplace e atualizar o plugin, pela interface dos dois apps e pelos comandos de atualização do README (só a instalação a partir do GitHub foi testada, pela linha de comando); se o app do Codex atualiza o marketplace sozinho (a gravação pararia sem o aluno fazer nada).
- [x] Implementar o núcleo: registro, ocultação (regras do gitleaks com crédito MIT + lista brasileira) e hash encadeado.
- [x] Implementar adaptadores, manifestos, `ligar`/`desligar` e o pre-commit.
- [x] Etapa 4: como o pre-commit encontra o código do trilha para gerar os relatórios → deixou de precisar: o relatório é uma página fixa que lê os registros, e o pre-commit só faz `git add` (Sessão 7).
- [x] **Decidir:** `desligar` vale por pessoa ou para o grupo? → **por pessoa** (mantenedor, 2026-12-08): o `desligar` grava `trilha-off` na pasta do Git do clone, que nunca é commitada; o marcador fica e os colegas continuam gravando. O `ligar` remove o `trilha-off`.
- [ ] Etapa 5: no Codex o login guardado na pasta de dados nunca se atualiza (o `ligar` não sabe qual é a pasta). Troca de conta no `gh` ou máquina compartilhada gravam o autor errado até reinstalar o plugin.
- [x] Implementar o relatório (página fixa com lista de integrantes do GitHub), `buscar`, `verificar` e `ocultar`.
- [ ] Uma sessão que atravessa duas branches ainda não mescladas gera arquivos com o mesmo nome (ou o mesmo arquivo) nas duas: conflito no merge, e resolver à mão quebra a cadeia. Decidir antes do `0.1.0`.
- [ ] Etapa 5: testar pelos apps a página, a lista de integrantes (inclusive na *sandbox* do Codex, que pode bloquear o `gh api`) e as quatro skills novas. Abrir a página no Firefox e no Safari (só foi conferida no Chrome/Edge).
- [ ] Lançar o `0.1.0`.
- [x] Decidir se o projeto vira uma skill, um plugin ou só hooks + scripts → skill/plugin multiplataforma.
- [x] Confirmar nas docs oficiais o levantamento de [distribuicao.md](distribuicao.md) (instalação, marketplace e gatilhos de captura por plataforma) → Claude Code e Codex confirmados; demais plataformas ficam para quando entrarem.
- [x] Tornar o repositório público (necessário para distribuir).
- [x] Definir o formato de empacotamento comum e o primeiro lançamento (`0.1.0`) → [arquitetura.md](arquitetura.md#9-empacotamento-e-caminho-até-o-010).
- [x] Desenhar a camada de leitura: busca, linha do tempo, exportação → [arquitetura.md](arquitetura.md#8-relatório-por-pr-e-camada-de-leitura). Pontos de virada ficam para a sessão dedicada.
- [ ] Pensar como incorporar o ciclo abrir/assentar/reabrir de threads (como dado opcional; a unidade é o PR).
- [ ] Testar a hipótese de que só os prompts bastam para entender a trajetória, sem as respostas da IA.
- [x] Desenhar o relatório por PR (legível por humanos, na linha dos relatórios de cobertura de testes) → página fixa em `trilha/relatorio.html`, que lê os registros quando o professor abre (Sessão 7).
- [ ] Debater com os professores como eles abrem o relatório: página que pede a pasta, `.zip` do GitHub Actions ou script do trilha (as três opções estão na Sessão 7).
- [ ] Construir os critérios de avaliação do nível 1 (trajetória), partindo das práticas do mantenedor.
  - [ ] Pesquisa pedagógica: como a pedagogia estrutura e avalia o aprendizado, e o que um pedagogo tiraria da trilha. Pesquisar frameworks populares de skills de IA foi descartado (mantenedor, 2026-12-09): popularidade não tem validade pedagógica e esses frameworks envelhecem rápido.
  - [ ] Classificar os prompts por quem toma a decisão (o aluno decide ou entrega a decisão à IA), com o nível esperado por período. Seria uma leitura assistida, que o professor pede à IA dele, e não código do trilha (que continua offline e só com a biblioteca padrão). As categorias dependem da pesquisa acima.
- [ ] Estudar o PPC e os planos de ensino e derivar o patamar de conhecimento por período (nível 2). Conseguir os planos do 7º e 8º período.
- [ ] Criar o resumo estruturado por período (texto do próprio projeto) que o nível 2 vai usar.
- [ ] Sessão dedicada: pontos de virada e ciclo de threads.
- [ ] Sessão dedicada: página de apresentação (conteúdo, layout, comunicação).
- [ ] Decidir as sugestões de setup: transparência na instalação e curso/instituição como dado do setup.
- [ ] Levar aos professores a ideia de atrelar parte da nota ao uso do trilha.
- [ ] Transformar a sincronização `README.md` → `README.en.md` em skill.

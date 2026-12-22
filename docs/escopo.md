# Escopo do trilha

Definição de escopo feita em conversa com o mantenedor a partir de 2026-11-30 (Sessão 2). Complementa o [handoff inicial](handoff-inicial.md) e o [registro de decisões](decisoes.md); não repete o que já está decidido lá (nome, idiomas, workflow, licença, multiplataforma).

Este documento diz **o quê** o trilha precisa ser e fazer. **Como** fazer (formatos, armazenamento, mecanismos) é solução e fica para as sessões de desenvolvimento; ideias de solução que aparecerem vão para [Notas para a fase de solução](#notas-para-a-fase-de-solução).

> **Norte.** Acompanhar a trajetória (como a pessoa formulou, corrigiu e refinou), e não só o resultado.

## Índice

1. [O que o trilha é e o que não é](#1-o-que-o-trilha-é-e-o-que-não-é) — objetivo, público, limites
2. [Features](#2-features) — MVP vs. depois
3. [Expectativas e critérios de sucesso](#3-expectativas-e-critérios-de-sucesso)
4. [Uso no dia a dia](#4-uso-no-dia-a-dia) — aluno, professor, quem audita
5. [Setup na máquina de outras pessoas](#5-setup-na-máquina-de-outras-pessoas) — instalação por plataforma, pré-requisitos
6. [Entrega dos dados para acompanhamento](#6-entrega-dos-dados-para-acompanhamento) — o que é entregue, a quem, privacidade
7. [Fontes que o trilha consome](#7-fontes-que-o-trilha-consome) — PPC, planos de ensino, docs oficiais das plataformas
8. [Notas para a fase de solução](#notas-para-a-fase-de-solução)

---

## 1. O que o trilha é e o que não é

### Objetivo

O trilha é uma forma de **o professor acompanhar como o aluno usa IA**: se ele está construindo processo e aplicando método ao usar a ferramenta, ou se está só **repassando mensagens** entre quem pede e a IA.

### Premissa: abraçar a IA, não lutar contra ela

- Desenvolver com IA já é o processo real. As turmas que entraram nos últimos ~3 anos já se formam assim.
- O trilha **assume a IA como parte do processo**, em vez de tentar proibir ou minimizar o uso.
- Programar com IA é, entre muitas aspas, um **novo paradigma**: assim como os cursos ensinam muito orientação a objetos, vai ser preciso ensinar a programar com IA. Professores da PUCPR já trabalham num currículo novo para 2028 (a submeter ao MEC), revisando como se ensina programação depois de 40 anos do mesmo modelo.
- O objetivo do ensino passa a ser que a pessoa **tenha a IA sob controle, e não o inverso**.

### O problema que o trilha ataca

1. **O que acompanhar, se o código agora é feito pela IA?** Olhar só o resultado perdeu valor como evidência.
2. **Como a faculdade continua formando pessoas que pensam a própria profissão**, e não pessoas que pegam um pedido (do professor, do chefe), mandam para a IA e entregam de volta o que ela devolveu, sem ler.

**O antipadrão: o "mensageiro".** Já acontece no trabalho: o chefe pede à IA o planejamento, o escopo e os testes e repassa ao funcionário. O funcionário não lê, manda para a IA, não lê o que ela produziu e devolve ao chefe. O chefe também não confere: pede à IA dele que confira. Ninguém fez nada de fato; todo mundo virou intermediário ("flanelinha", "garoto de correio"), e intermediário que só repassa mensagem é dispensável. **A faculdade não pode formar mensageiros.**

### O que o trilha é

Um registro automático da trajetória de prompts de um projeto feito com IA, com uma camada de leitura (busca, linha do tempo, exportação), que serve para:

- o **professor** distinguir o aluno mensageiro do aluno que orienta, corrige e constrói processo com a IA;
- a **própria pessoa** auditar, buscar e compartilhar a sua trajetória.

### O que o professor recebe

Uma **visão de como o aluno desenvolveu o trabalho pedido**: o fluxo de trabalho e o fluxo de pensamento, e não só o resultado. É o insumo para o professor poder dizer: "você fez o aplicativo, mas fez da pior maneira possível, sem processo nenhum".

**Exemplo.** O professor pede um aplicativo mobile de um pequeno marketplace. O que o aluno fez?

- Pesquisou antes (mesmo que com IA)?
- Questionou a IA sobre qual arquitetura usar?
- Deu à IA o material das aulas (PDFs do professor) para ela se contextualizar sobre o que foi ensinado e o que vai ser cobrado?
- Ou só pediu "faz aí um marketplace para iOS"? Ou, pior, jogou o PDF do enunciado numa sessão e escreveu "faz aí"?

Em todos os casos a IA entrega *algo* que atende ao pedido. A diferença está no processo. Num trabalho pequeno, sem deploy, sem produção e sem criticidade de segurança, o processo ruim até funciona; numa empresa séria, onde uma falha pode custar milhões por hora, ele não pode existir.

### Dois níveis de acompanhamento

**Nível 1 — Trajetória de prompts.** Analisar os prompts que o aluno deu ao modelo ao longo das sessões do projeto: quantas sessões abriu, como o diálogo evoluiu, como o trabalho foi escopado desde o início, executado e revisado, e o quão organizado o aluno foi.

**Nível 2 — Código à luz do período do aluno.** Contra a ideia de que "ler código não adianta mais, porque é feito por IA": o código ainda revela muito, desde que seja lido **contra o que o aluno já deveria saber**.

- O curso é uma **escada**: 8 períodos (4 anos), cada um somando conhecimento ao anterior até o TCC. No 1º período a expectativa é zero; a partir do 2º já existe uma base.
- Conhecendo a **estrutura do curso** (ex.: BSI — Bacharelado em Sistemas de Informação, PUCPR), as **disciplinas de cada período** e as **ementas**, dá para saber o que o aluno já aprendeu.
- Com isso, um trabalho do período N tem um **patamar mínimo** de qualidade de código, arquitetura e pensamento crítico: a soma do que foi ensinado do 1º ao período N−1.
- Exemplos:
  - Aluno do 2º período com erros graves de lógica booleana (AND, OR, NOT, tabelas-verdade, ensinadas em Raciocínio Lógico/Algorítmico no 1º): sinal de que não absorveu o 1º período.
  - Aluno do 6º período, que já aprendeu MVC vs. MVVM e a importância de escolher uma arquitetura, entregando um app que funciona mas sem arquitetura nenhuma, ou um *Fat Model* com toda a lógica no modelo: o código mostra o quão ruim está a aprendizagem.

### O que o trilha não é

- **Detector de uso de IA nem ferramenta de vigilância (proctoring).** Parte do princípio de que a IA foi usada; o que interessa é *como*.
- **Substituto do transcript das plataformas.** Não copia a conversa inteira; guarda a trajetória de prompts e o contexto mínimo para entendê-la.

"Não analisa o código" ficou **deliberadamente fora** desta lista: analisar o código é o [nível 2 de acompanhamento](#dois-níveis-de-acompanhamento). "Não dá nota" também ficou fora; o que está decidido é que a análise gera indícios e a nota é do professor (ver [Features](#2-features)).

### Público

- **Público principal: o professor**, que acompanha como os alunos usam IA.
- **Alunos:** produzem a trajetória; também podem usá-la para auditar e compartilhar o próprio processo.
- **Recorte inicial:** Computação na PUCPR, onde o problema foi observado. Generalização para outros cursos e profissões depois.

**Ordem de construção** (não confundir com público): primeiro o mantenedor usa em si mesmo, como benchmark (MVP); depois vem a ferramenta para o professor.

## 2. Features

### MVP (`0.1.0`)

| Feature | Decisão |
|---|---|
| Plataformas | **Claude Code + Codex.** Dois adaptadores desde o início, para provar que o núcleo é mesmo portátil. |
| Gravação por projeto | Ligada uma vez por projeto; vale para todas as sessões dele (ver [Setup](#gravação-por-projeto-decidido)). |
| Captura | Vai haver um log da trajetória, gravado automaticamente a cada prompt, sem intervenção manual. Registra **só as mensagens da pessoa**, não as respostas da IA (hipótese a testar, ver [Entrega](#6-entrega-dos-dados-para-acompanhamento)). |
| Fluidez | Roda em segundo plano e não atrapalha o fluxo de trabalho (ver [Uso no dia a dia](#4-uso-no-dia-a-dia)). |
| Entrega no PR | A trajetória vai embarcada no PR, numa pasta `trilha/`: o registro e um relatório legível por humanos (ver [Entrega](#6-entrega-dos-dados-para-acompanhamento)). |
| Dados sensíveis | Detectados e ocultados com marcação visível antes de irem para o repositório. Necessário já no MVP: o próprio repositório do trilha é público e o mantenedor embarca a sua trajetória nele. |
| Integridade | Alteração do log precisa ser detectável. |
| Busca | Achar um prompt passado sem rolar a conversa. |
| Relatório por PR | Uma trilha que outra pessoa consegue ler e seguir. |

### Restrições do uso real e unidade de trabalho

- **Assentar sessões (*settle*) não é o modelo de trabalho da maioria.** Abrir uma sessão para um problema e fechá-la quando resolvido é uma prática nova, defendida pelo Theo (T3 Code) e adotada pelo mantenedor. A maioria abre um chat e fica nele por dias, acumulando contexto e decisões, sem nunca fechar. O trilha **não pode depender** de a pessoa assentar sessões.
- **A maioria nem usa os apps desktop ou a CLI:** usa o ChatGPT e o Claude no navegador. O trilha funciona onde há plugin/skill (Claude Code, Codex…); **o chat no navegador fica fora do MVP**. Usar o app ou a CLI pode entrar nas instruções sobre como usar IA de maneira adequada.

**Quando uma unidade de trabalho está "resolvida" (decidido).** O critério não depende de settle: a unidade é o **PR**. Como a entrega já é por PR, a trajetória de um PR são os prompts do projeto desde o PR anterior, não importa em quantas sessões, nem se elas foram fechadas. Uma sessão de vários dias que gera três PRs vira três trajetórias.

**Problema: nem todo aluno usa PR.** Alunos dos primeiros períodos (talvez até o 3º) ainda não sabem o que é um PR, e alunos mais velhos às vezes fazem push direto na `main`. Ensinar PR mais cedo é desejável, mas o trilha precisa de um **fallback** (decidido):

- **A gravação é contínua; a "unidade" é só um corte na hora de montar o relatório.** Como cada mensagem tem data e hora, a mesma gravação pode ser fatiada depois por PR, por push ou por dia, sem decidir nada na captura.
- **Ordem de preferência do corte:**
  1. **PR**, quando existe.
  2. **Push**, quando não há PR: a trajetória desde o push anterior sobe junto com o push. Todo aluno que entrega pelo GitHub faz push, com ou sem PR.
  3. **Entrega final**, se nem isso separar: uma única trajetória do projeto inteiro, fatiada por dia no relatório.
- O que não passa pelo GitHub fica fora, coerente com o GitHub ser pré-requisito do setup.
- O próprio relatório pode mostrar ao professor que o aluno não usou PR. Isso também é dado sobre o processo.

### A discutir em sessão dedicada

O mantenedor considera todos estes válidos, mas quer decidir **se e quando** entram numa discussão própria:

- Ciclo de threads: abrir, assentar (*settle*) e reabrir. Não é requisito (a unidade é o PR), mas pode entrar como dado a mais para quem assenta sessões.
- Pontos de virada: marcar onde houve correção de rumo.

### Depois do MVP

- Adaptadores para Gemini, Cursor e Antigravity.
- **Página de apresentação** para professores e alunos, com as instruções de instalação (sessão dedicada; ver [Setup](#adoção-apresentação-e-incentivo)).
- **Fase de acompanhamento:** análise assistida por IA que gera **indícios, nunca nota**. A nota é sempre do professor.
  - Nível 1, trajetória: pontos de virada, padrões, recorrências (por exemplo, um comando manual repetido que deveria virar skill).
  - Nível 2, código: confrontar o código entregue com o patamar esperado para o período do aluno, a partir da matriz curricular e das ementas do curso.
  - **Relatório final de consolidação** (todos os PRs, contribuição de cada aluno, análise consolidada). No MVP não há grupo nem análise, então o MVP entrega só o relatório por PR.
- Garantias de integridade mais fortes que as do MVP.

## 3. Expectativas e critérios de sucesso

**O MVP funcionou quando**, usando o mantenedor como benchmark:

1. **Captura:** todo prompt enviado no Claude Code e no Codex é gravado sem nenhuma intervenção manual.
2. **Busca:** achar "a última vez que pedi X" leva segundos, sem rolar a conversa.
3. **Relatório:** cada PR traz um relatório legível que outra pessoa consegue seguir.
4. **Integridade básica:** alterar o log é detectável.
5. **Fluidez:** depois de instalar, a pessoa não precisa fazer nada no dia a dia.
6. **Só prompts bastam:** lendo só as mensagens da pessoa, sem as respostas da IA, dá para entender o processo. É uma hipótese, a testar comparando a leitura com e sem as respostas; se o teste mostrar que não dá, revisitar.

**Por que integridade já no MVP.** O log fica sob controle de quem o produz. Para a trilha servir de evidência no acompanhamento, adulteração precisa ser detectável desde o começo, mesmo que garantias mais fortes fiquem para a fase de acompanhamento.

### Critérios de acompanhamento por nível

**Nível 2 (código) tem base documental:** o Projeto Pedagógico do Curso (PPC) e os planos de ensino (ver [Fontes](#7-fontes-que-o-trilha-consome)) definem o que o aluno já deveria saber em cada período.

**Nível 1 (trajetória) é, por enquanto, subjetivo.** Ainda não existe uma definição clara do que é o processo correto de trabalhar com IA; os critérios **precisam ser construídos e testados**. Ponto de partida: as práticas do próprio mantenedor, que ele aplica em todo projeto:

- estabelecer o repositório antes de tudo;
- definir o escopo do projeto;
- definir a arquitetura;
- exigir pirâmide de testes e uma meta de cobertura (por exemplo, 90%);
- dar à IA o material que o professor está cobrando na disciplina (os PDFs postados no Canvas).

**Lição:** algumas boas práticas são do contexto e não aparecem numa pesquisa genérica. "Trazer a documentação do professor" dificilmente surgiria de uma busca por boas práticas de projeto de faculdade. Os critérios do nível 1 precisam vir da prática de alunos e professores, não só da literatura.

## 4. Uso no dia a dia

**Requisito central: liso e invisível.** Já vai ser difícil convencer o aluno a instalar a skill/plugin; se ela ainda atrapalhar o fluxo de trabalho, o projeto está fadado ao fracasso. O aluno não deveria nem sentir que está sendo acompanhado.

**Aluno**

1. Instala uma vez.
2. Trabalha normalmente com a IA. O trilha roda **em segundo plano**, coletando a cada prompt, como outros plugins que agem a cada mensagem sem a pessoa perceber.
3. Ao fechar o trabalho (abrir o PR), a trajetória **vai junto automaticamente**, numa pasta `trilha/` no repositório (ver [Entrega](#6-entrega-dos-dados-para-acompanhamento)).

**Professor:** recebe a trajetória no próprio repositório do trabalho, junto com o código. No MVP, lê o relatório de cada PR. Na fase de acompanhamento, poderá partir do **relatório final de consolidação**, que reúne todos os PRs e a contribuição de cada aluno do grupo (ver [Entrega](#6-entrega-dos-dados-para-acompanhamento)).

**Quem audita a própria trajetória** (o aluno, o mantenedor): busca e lê o próprio log quando precisar.

## 5. Setup na máquina de outras pessoas

**Ponto de partida: a adoção depende do aluno.** O trilha não controla se o aluno instala. O que dá para fazer é tornar a instalação trivial e convencer.

### Instalação: tão simples quanto um gerenciador de pacotes

- Um comando, como `npm install`, `pip install` ou `brew install`, pelo mecanismo de plugins/skills da própria ferramenta (o Claude Code tem marketplace com instalação por comando; as outras plataformas, a confirmar).
  - \* **No Codex não é só um comando.** Ele exige que a pessoa revise e aprove o hook uma vez, e de novo a cada atualização do trilha. É regra de segurança da plataforma; o trilha se adapta (ver [arquitetura.md](arquitetura.md#2-confiança-no-hook-do-codex)).
- Ou pedir à própria IA no chat: "instala o trilha", e ela encontra o repositório e instala.
- **Nada de** baixar arquivo do GitHub, abrir, arrastar para uma pasta.

### Setup inicial: o mínimo

Alguns plugins têm um passo de setup (o do Matt Pocock, por exemplo). O do trilha deve ser muito simples:

1. **GitHub configurado na máquina** (conta autenticada, `gh` configurado). É pré-requisito, porque a entrega vai para o repositório. De quebra, **identifica o aluno**, o que resolve a autoria dos registros em trabalhos em grupo.
2. **Período do aluno.** Provavelmente nem precisa ser perguntado: o enunciado ou a rubrica do trabalho costuma trazer a disciplina e o período no cabeçalho; e, só com a disciplina, as ementas dizem o período. Só é necessário para o nível 2, que fica depois do MVP.

**Sugestões a avaliar** (propostas na conversa, ainda não decididas):

- **Transparência na instalação:** mostrar, no setup, o que é gravado e o que não é (as respostas da IA não são; dados sensíveis são ocultados), e que o aluno vê tudo antes de qualquer entrega. Responde direto ao medo dos alunos (ver abaixo).
- **Curso e instituição:** inferir o período a partir da disciplina pressupõe saber a matriz curricular. Com um curso só (BSI na PUCPR) é implícito; ao generalizar, vira um dado do setup.

### Gravação por projeto (decidido)

O trilha **não grava tudo** o que o aluno faz no computador, nem sobe trajetória para todos os repositórios dele.

- A gravação é ligada **por projeto**, com um comando de início ("este projeto precisa ser gravado").
- **Não é por sessão:** depois de ligado, **todas as sessões** abertas naquele projeto são gravadas, sem o aluno precisar lembrar de ligar de novo.
- Projetos em que o comando não foi dado não são gravados.

### Adoção: apresentação e incentivo

**Página de apresentação** (landing page, possivelmente hospedada no próprio GitHub). Não é técnica como este documento: é **comunicação de marketing**, que vende a ideia e quebra resistências. Traz as instruções de instalação, separadas por cenário em abas (uma por plataforma: Claude Code, Codex, Gemini, Antigravity…), cada uma com seu passo a passo, como na página de instalação do Tailwind CSS; os pré-requisitos (Git, Python) aparecem ali. Não é *must have* do MVP; terá uma **sessão dedicada** para conteúdo, layout e comunicação.

Dois públicos, duas conquistas:

- **Professores:** conquistados pelo **valor** do que recebem.
- **Alunos:** conquistados garantindo que o trilha **não dê medo**. "Vamos instalar algo que registra tudo o que você digita para a IA" deixa qualquer um desconfiado. Argumentos iniciais:
  - **O trilha é para você se avaliar**, não só para o professor te acompanhar. Não é monitoramento que leva a crítica: você lê o relatório antes de entregar e vê se está trabalhando mal. Vale para a faculdade, o estágio, projetos pessoais.
  - **O trilha passa o seu modelo mental adiante.** Se você constrói bem com a IA e os colegas do grupo não, eles podem ver como você cria contexto, instrui, questiona e faz o setup antes de pedir.
  - **Os números não dizem nada sozinhos.** O relatório mostra quantos prompts e sessões houve, mas isso só orienta o professor sobre onde olhar. Muitos prompts podem ser debate ou inexperiência, e a pesquisa não conclui nada sobre a contagem. Inflar ou enxugar os números não traz vantagem ([decisões, revisão do C1](decisoes.md#2026-12-16--revisão-do-c1-contagens-só-orientam)).

A página também mostra **por que** o trilha funciona como funciona, com a [pesquisa pedagógica](pesquisa-pedagogica/bloco-09-sintese.md) e a bibliografia que a fundamentam.

**Incentivo pela nota: ideia registrada, fora do escopo de desenvolvimento.** Conversando com alunos (não com professores), surgiu a ideia de atrelar parte da nota de cada avaliação ao uso do trilha. O mantenedor reconhece que é agressiva e não sabe se é boa. Limites já claros:

- não se pode reprovar um aluno por não usar o trilha; critérios de reprovação seguem as regras do MEC, a ética e os critérios de docência;
- por isso, o trilha nunca poderia valer mais que 30% da nota (se a média é 7, no máximo 3 pontos);
- quanto valeria, e se deve valer algo, é decisão dos professores.

## 6. Entrega dos dados para acompanhamento

**Onde a trilha é entregue: embarcada no PR**, numa pasta `trilha/` no repositório do trabalho, com os relatórios do processo de desenvolvimento. É o caminho mais liso: o aluno não faz nada além de entregar o trabalho como já entregaria.

**Registro ≠ relatório.** São duas coisas diferentes, e as duas sobem juntas em cada PR:

- **Registro:** as mensagens da pessoa ao longo das sessões, em formato para máquina. É a matéria-prima.
- **Relatório:** o que o professor consome. Precisa ser **pensado para um humano ler**, não linhas soltas, números, JSON ou XML. Vale **mesmo sem análise automática**: só organizar e apresentar bem a trajetória já é entrega.

**Referência: relatórios de cobertura de testes.** Ferramentas de cobertura (por exemplo, Coverlet com ReportGenerator, no ASP.NET Core) não entregam números soltos: geram uma página HTML organizada, que se abre no navegador e mostra o que está coberto e o que não está. O relatório do trilha deve ter essa qualidade de apresentação.

**Dois níveis de relatório.** Um trabalho tem vários PRs: ao longo do tempo e, em trabalhos em **grupo**, de vários alunos (mesmo que cada um faça um só PR).

| Relatório | Escopo | O que traz |
|---|---|---|
| **Por PR** | O que foi feito naquele PR | A trajetória das sessões que levaram àquele PR. |
| **Final de consolidação** | O trabalho inteiro | Todos os PRs, com link para o relatório de cada um; **a contribuição de cada aluno** ao trabalho; e uma **análise consolidada** do que foi trabalhado, **nunca nota**. |

Consequência: cada registro precisa dizer **de qual aluno** ele é, para o relatório final separar a contribuição de cada um.

**Alternativa rejeitada como padrão:** o aluno gerar um relatório (PDF ou similar) e subir no Canvas junto com o trabalho. Quebra a fluidez. Só volta a ser considerada se não houver tratamento viável para dados sensíveis.

**O que é registrado: só as mensagens da pessoa, não as respostas da IA.** Motivo: com os dois lados, a trilha vira uma conversa gigantesca que o professor não consegue processar. *Hipótese a testar:* pode acontecer de, sem as respostas, a conversa ficar incompreensível; nesse caso, revisitar.

**Dados sensíveis.** Embarcar no repositório expõe o que o aluno mandou à IA (ex.: uma API key colada num prompt). Requisito:

- algo acompanha a trajetória e **detecta dados sensíveis** (chaves de API, tokens, senhas, dados pessoais) antes de irem para o repositório;
- o dado é **ocultado com uma marcação visível**, como faz o Reclame Aqui em reclamações públicas: o trecho some e no lugar aparece algo como "\*dado ocultado". Quem lê sabe que havia algo ali, mas não vê o conteúdo.

O objetivo é resolver os dados sensíveis **sem abrir mão** da entrega embarcada.

## 7. Fontes que o trilha consome

**Para o nível 2 (código):**

- **Planos de ensino (ementas)** das disciplinas do BSI (PUCPR), do 1º ao 6º período. Faltam o 7º e o 8º.
- **Projeto Pedagógico do Curso (PPC)** de BSI, versão 2023: documento da PUCPR, seguindo as diretrizes do MEC, que define o escopo geral do curso.
- Os originais ficam **fora do repositório** (direitos e tamanho); o [índice](referencias/bsi-pucpr/README.md) lista o que existe. **Ainda não analisados.**
- O nível 2 vai usar um **resumo estruturado** por período, escrito pelo projeto (a fazer).
- Uso: derivar que conhecimento o aluno tem a cada período e, daí, o patamar mínimo esperado num trabalho de cada período.

**Para o nível 1 (trajetória):** ainda não há documento de referência. Ponto de partida: as práticas do mantenedor (ver [Critérios](#critérios-de-acompanhamento-por-nível)).

**Para a captura em cada plataforma:** documentação oficial de cada ferramenta (hooks e instalação de plugins/skills). Levantamento inicial em [distribuicao.md](distribuicao.md), a confirmar nas fontes oficiais.

---

## Notas para a fase de solução

Ideias que surgiram na conversa e **não são escopo**. Ficam aqui só para não se perderem; serão decididas nas sessões de solução.

- Integridade: o mantenedor indicou **hash encadeado** (cada entrada guarda o hash da anterior). Limite conhecido: não impede apagar o log inteiro nem truncar o final.
- Busca: uma opção é a própria skill consultar o log quando a pessoa pergunta à IA, o que funciona igual em toda plataforma.
- Dados sensíveis: entre criptografar, eliminar e ocultar, o mantenedor prefere **ocultar com marcação visível**.
- Registro: JSON (uma linha por mensagem) foi a direção sugerida; a confirmar.
- Relatório: **HTML** é a direção indicada pelo mantenedor, como nos relatórios de cobertura. É mais barato de gerar que PDF (não precisa de motor de renderização), abre em qualquer navegador e permite navegação e filtros; se alguém precisar de PDF, o próprio navegador imprime.
- Estas notas foram decididas na Sessão 3: ver [arquitetura.md](arquitetura.md).

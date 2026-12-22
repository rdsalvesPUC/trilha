# Pesquisa pedagógica: plano

Fase 1 da pesquisa pedagógica do trilha: o plano. As fases seguintes são os blocos de execução descritos na [seção 6](#6-blocos-de-execução); cada um grava o seu arquivo nesta pasta.

## 1. Para que serve

A pesquisa quer saber **como a pedagogia estrutura e avalia o aprendizado, e o que um pedagogo tiraria de uma trilha de prompts de um aluno**. O resultado orienta:

- os critérios do **nível 1** (trajetória de prompts), que hoje partem só das práticas do mantenedor ([escopo.md](../escopo.md#critérios-de-acompanhamento-por-nível));
- a **régua por período**: o que se espera do aluno do 1º ao 6º período no eixo "quem decide, o aluno ou a IA";
- uma **conversa com um pedagogo de verdade** (por exemplo, da PUCPR). A pesquisa prepara essa conversa; não a substitui.

O trilha produz **indícios, nunca nota**. A pesquisa não procura uma fórmula de avaliação; procura o que a literatura sustenta como evidência de processo e quais cuidados ela pede.

### O que o trilha consegue observar

Toda proposta da síntese tem que caber no que o trilha grava ([arquitetura.md](../arquitetura.md#4-o-registro-onde-fica-e-o-que-guarda)): o texto do prompt (já com os dados sensíveis ocultados), a hora, a sessão, o autor, a branch, o modo e os arquivos anexados. **A resposta da IA não é gravada.** Um critério que dependa da resposta da IA, do código ou de algo dito fora da ferramenta precisa ser marcado como tal.

### Fora desta pesquisa

- O estudo completo do PPC e dos planos de ensino para o nível 2 (patamar de conhecimento por período) é outro item em aberto de [decisoes.md](../decisoes.md#em-aberto). Aqui o currículo entra só no que toca avaliação, alinhamento construtivo e autonomia/uso de IA.
- Pesquisa de frameworks de skills de IA, dicionário de palavras-chave e modo plano como métrica foram descartados pelo usuário.
- Classificar prompts automaticamente. Se houver classificação, ela é uma leitura assistida que o professor pede à IA dele, não código do trilha.

## 2. O que a calibração mostrou

Buscas leves feitas em 09/12/2026, só para dimensionar os blocos (lista em [Fontes da calibração](#9-fontes-da-calibração)):

1. **O próprio PPC do BSI já fala a língua da pesquisa.** O capítulo sobre o modelo do plano de ensino diz que a PUCPR usa as taxonomias de **Fink (2003)** e de **Bloom revisada (Krathwohl, 2002)** para redigir os resultados de aprendizagem (RA); que cada plano traz um **quadro de alinhamento construtivo** com indicadores de desempenho por RA; que os indicadores geram **rubricas**; e que o plano deve prever avaliações **formativas e somativas** e planejamento de feedback (diagnósticas são recomendadas). Cada RA aparece uma única vez no curso. Consequência: o ponto de partida da pergunta 2 é Bloom + Fink, que é o vocabulário que um pedagogo da PUCPR vai usar, e o alinhamento construtivo é um mecanismo que já existe em cada plano, não uma ideia abstrata.
2. **Pelos nomes dos arquivos, nenhuma disciplina obrigatória do 1º ao 6º período ensina a trabalhar com IA** (o B01 confere nos RA). O plano de "AI-Assisted Python for Business Problem Solving" está na pasta do 6º período, mas é uma **eletiva** guardada no lugar errado (correção do usuário, 09/12/2026). Ela **não** é parâmetro: não vale a ideia de que o uso correto de IA só pode ser cobrado a partir do período em que essa disciplina é cursada. Consequência: o alinhamento construtivo no eixo da IA precisa sair do que as disciplinas obrigatórias já ensinam (decidir, especificar, projetar, testar, revisar), não de uma disciplina de IA.
3. **A pergunta 4 tem muito material de 2024 a 2026, mas boa parte é preprint** (arXiv). Os estudos mais próximos do trilha (trajetórias de prompts, agência do aluno) são de 2026; um deles já tem versão revisada (LNCS 16585). Por isso há um nível próprio para preprints nos critérios.
4. **A pergunta 5 tem clássicos fáceis de achar** (Slade e Prinsloo), mas "efeito de ser observado" e "ausência de rastro ≠ ausência de raciocínio" não aparecem com esses nomes. Precisam de buscas dirigidas: reatividade da medida, *think-aloud*, *gaming the system*, limites dos dados de rastro.
5. **SciELO tem textos sobre portfólio e avaliação na era da IA generativa, nenhum em computação.** A lacuna brasileira em computação precisa de busca dirigida na SBC (SBIE, WEI, RBIE).

## 3. Critérios de seleção das fontes

### Inclusão

| Nível | O que é | Como é usado |
|---|---|---|
| **A** | Artigo revisado por pares com dados empíricos (periódico ou conferência com revisão completa: SIGCSE, ITiCSE, ICER, Koli Calling, CHI, LAK, EDM, FIE…) | Evidência |
| **B** | Revisão sistemática, de escopo ou meta-análise revisada por pares | Evidência agregada e mapa do campo |
| **C** | Obra teórica de referência: livro, capítulo, artigo conceitual clássico | Fonte de conceito, não de evidência |
| **D** | Preprint (arXiv, SciELO Preprints, SSRN) | Aceito, sempre marcado "preprint, não revisado". Procurar se há versão publicada e preferi-la |
| **E** | Documento institucional ou normativo (PPC e planos da PUCPR, LGPD, guias de agências como a TEQSA) | Diz o que a instituição ou a lei pede, não o que funciona |

- **Fonte de primeira mão:** a afirmação é conferida no trabalho que a fez, não em quem a citou. Uma revisão vale como mapa; o achado que importa é conferido no estudo original sempre que der.
- **Recência onde importa:** pergunta 4 só **2023+** (o ChatGPT saiu em novembro de 2022); avaliação na era da IA generativa, 2023+; ética de *learning analytics*, 2012+; conceitos clássicos (Bloom, SOLO, Zimmerman, Black e Wiliam…) sem limite de data.
- **Idiomas:** inglês, português e espanhol.

### Exclusão

- Popularidade como critério (número de seguidores, estrelas, visualizações).
- Influenciadores, vídeos, posts de blog ou LinkedIn e matérias de imprensa sem fonte. Podem servir de **pista** para achar o trabalho original, nunca de fonte.
- Resumos de papers gerados por IA e agregadores (por exemplo, themoonlight.io e emergentmind.com, que apareceram nas buscas).
- Periódicos predatórios e anais sem revisão.
- Trabalhos sobre IA em educação que não tocam programação, avaliação de processo ou autorregulação, salvo quando forem a melhor fonte de um conceito.

## 4. Como cada bloco registra o que achou

Cada bloco grava `docs/pesquisa-pedagogica/bloco-NN-<tema>.md` com esta estrutura:

1. **Cabeçalho:** perguntas cobertas, datas, situação (completo ou parcial, e onde parou).
2. **Achados por subpergunta.** Cada afirmação leva:
   - a referência completa (autores, ano, título, veículo, DOI) e o link;
   - a página, seção ou um trecho curto (no máximo uma frase; de resto, paráfrase com página, porque o repositório é público);
   - o tipo: **empírico** (o estudo mostrou com dados), **opinião/interpretação do autor**, **teórico** ou **institucional**;
   - o acesso: texto completo, **só resumo** ou **paywall**.
3. **Fontes lidas:** tabela com referência, nível (A–E), acesso e uma linha sobre o que serviu.
4. **Paywall a recuperar:** trabalhos importantes que não abriram. O usuário deixa o Portal de Periódicos CAPES logado no Chrome dele; o bloco lê pelo Claude in Chrome (ferramentas `mcp__claude-in-chrome__*`, não o navegador embutido), numa aba nova, **só lendo**: sem mexer na conta, sem sair do login, sem aceitar termos e sem baixar arquivos sem pedir ao usuário. A citação usa a referência e o DOI, nunca o link do proxy da CAPES. Se o login não estiver aberto, o trabalho fica na lista para o B08. Nunca contornar paywall (Sci-Hub, espelhos e afins).
5. **Lacunas** e o que o bloco muda no plano.
6. **Perguntas para o pedagogo** que o bloco levantou. A síntese junta todas.

### Regras práticas

- **Checkpoints:** cada bloco tem 2 ou 3 pontos de parada. Em cada um, acrescenta o que já leu ao arquivo e faz commit local. Se o limite de uso cortar a sessão, o bloco seguinte retoma do arquivo, a partir da linha "parou em".
- **Commit** local ao fim de cada checkpoint e de cada bloco, na branch `docs/pedagogical-research`, em inglês (`docs: …`). Nada de push sem o ok do usuário.
- **PDFs:** nunca ler o PDF inteiro com a ferramenta de leitura (ela renderiza as páginas como imagem, o que gasta muito, e o parâmetro de páginas não funciona nesta máquina). Extrair o texto com `pdftotext -enc UTF-8 -layout` (vem com o Git para Windows) para o scratchpad e ler o texto. Para papers da web, o web-fetch salva o PDF baixado num arquivo local: rodar o `pdftotext` nesse arquivo. Scripts Python que leem esse texto rodam com `python -I -X utf8` (o `-I` ignora `PYTHONIOENCODING`). Nada de instalar pacotes.
- **Currículo da PUCPR:** os PDFs de `trilha-referencias/bsi-pucpr/` são só para consulta, citados por arquivo e página. Nunca copiar trechos longos nem commitar os PDFs. Onde houver várias versões do mesmo plano (v1 a v4), vale a mais recente.
- **Sementes "a verificar":** os trabalhos-semente da seção 5 vêm de memória ou de resultados de busca, sem leitura. Antes de citar, o bloco confere autor, ano, título e veículo na fonte. Se a semente não existir ou não disser o que se esperava, o arquivo do bloco diz isso.

## 5. Perguntas, termos, bases e sementes

### Bases de busca

| Base | Para quê |
|---|---|
| ACM Digital Library | SIGCSE, ITiCSE, ICER, Koli Calling, CHI, TOCE (educação em computação e IHC) |
| IEEE Xplore | FIE, EDUCON, ICSE-SEET |
| ERIC | Educação em geral: avaliação, portfólio, autorregulação |
| Google Scholar e Semantic Scholar | Busca ampla, rastrear citações para frente e para trás |
| arXiv (cs.CY, cs.HC, cs.SE) | Preprints recentes da pergunta 4 |
| SciELO e SciELO Preprints | Produção brasileira e latino-americana |
| SBC OpenLib (SBIE, WEI, RBIE) | Educação em computação no Brasil |
| Portal de Periódicos CAPES (Scopus, Web of Science) | Acesso a texto completo pago, com login do usuário |
| Journal of Learning Analytics, anais do LAK e do EDM | Dados de rastro, ética de *learning analytics* |
| BDTD | Teses e dissertações brasileiras, quando faltar produção em periódicos |

Na seção de cada pergunta, as bases estão em ordem de prioridade.

---

### P1. Formas de avaliar o processo e as evidências que aceitam

**Subperguntas**

1. Qual é a distinção entre avaliação formativa, somativa e diagnóstica, e de onde ela vem? O que caracteriza a avaliação *para* a aprendizagem?
2. Que instrumentos avaliam processo: portfólio, diário de bordo (*learning journal*), caderno de laboratório ou de projeto, relato reflexivo, defesa oral? Que evidências cada um aceita e com que critérios são lidos?
3. Em programação, que dados de processo já se usam para avaliar (snapshots de código, *keystrokes*, histórico de commits)? O que esses estudos dizem sobre validade?
4. Como a avaliação mudou com a IA generativa? O que propõem os guias de avaliação da era da IA (escalas de uso permitido, avaliação do processo, conversa com o aluno)?
5. Uma trilha de prompts é que tipo de evidência nessas categorias: portfólio involuntário, diário de bordo, dado de rastro? O que isso implica para a leitura?

**Termos de busca**

- en: `formative assessment higher education`, `assessment for learning`, `process-oriented assessment`, `portfolio assessment validity`, `learning journal assessment`, `reflective log assessment engineering`, `programming process data assessment`, `assessment generative AI higher education`, `AI assessment scale`, `assessing process not product generative AI`
- pt: `avaliação formativa ensino superior`, `avaliação mediadora`, `portfólio avaliação`, `diário de bordo avaliação`, `avaliação da aprendizagem inteligência artificial generativa`, `avaliação de processo computação`

**Bases:** ERIC, ACM DL, Google Scholar, SciELO, SBC OpenLib, CAPES.

**Sementes (a verificar)**

- Scriven (1967), origem dos termos formativa e somativa.
- Sadler (1989), *Formative assessment and the design of instructional systems*, Instructional Science.
- Black e Wiliam (1998), *Assessment and classroom learning*, Assessment in Education.
- Wiliam (2011), *What is assessment for learning?*, Studies in Educational Evaluation.
- Hattie e Timperley (2007), *The power of feedback*, Review of Educational Research.
- Nicol e Macfarlane-Dick (2006), formativa e autorregulação, Studies in Higher Education (ponte com a P3).
- Boud (2000), *sustainable assessment*; Carless e Boud (2018), *feedback literacy*.
- Paulson, Paulson e Meyer (1991), *What makes a portfolio a portfolio?*
- Moon (2006), *Learning journals*.
- Perrenoud (1999), *Avaliação: da excelência à regulação das aprendizagens*.
- Hoffmann, *Avaliação mediadora*; Luckesi, *Avaliação da aprendizagem escolar*; Villas Boas, *Portfólio, avaliação e trabalho pedagógico*.
- Blikstein (2011), dados de processo em programação aberta (LAK); Ihantola et al. (2015), grupo de trabalho do ITiCSE sobre *learning analytics* em programação.
- Perkins, Furze, Roe e MacVaugh (2024), *AI Assessment Scale*.
- Lodge, Howard, Bearman, Dawson et al. (2023), *Assessment reform for the age of artificial intelligence* (TEQSA).
- Corbin, Dawson e Liu (2025), mudanças estruturais na avaliação na era da IA, Assessment & Evaluation in Higher Education.
- Cheng e Lyons (2024), *learning analytics* para avaliar escrita colaborativa humano–IA (arXiv 2401.08964).
- Lopes, Lemos e Toledo Jr. (2025), portfólio na era da IA, revisão narrativa (SciELO Preprints 13645).
- Tessaro (2026), avaliação formativa mediada por portfólio, Revista Docência do Ensino Superior.

---

### P2. Taxonomia para descrever autonomia de decisão por período

O eixo do trilha é **quem toma a decisão: o aluno ou a IA**, e o esperado muda com o período: no 1º, perguntar muito é bom; no 6º, o aluno deve decidir sozinho e dar instruções claras.

**Atenção:** Bloom e SOLO descrevem complexidade cognitiva, não quem decide. O bloco precisa **testar** se essas taxonomias servem para o eixo, e não presumir que servem. Se não servirem, a resposta pode ser combinar uma taxonomia cognitiva (o que o aluno sabe fazer) com uma escala de autonomia (quem decide).

**Subperguntas**

1. Como Bloom revisada e Fink, as duas que o PPC usa, descrevem progressão? Qual é a relação entre elas, e como aparecem nos RA do BSI?
2. O que SOLO e as taxonomias específicas de computação acrescentam? Elas já foram usadas para classificar o trabalho de programação de alunos?
3. Que escalas descrevem a divisão de decisão entre pessoa e máquina (níveis de automação, agência humana na interação com IA)? Alguma foi adaptada para educação?
4. O que a literatura diz sobre ajuda que precisa diminuir com a experiência (andaime e retirada gradual, aprendizagem cognitiva, efeito de reversão da expertise, modelo novato–especialista)? Isso sustenta a inversão da régua entre o 1º e o 6º período?
5. Fink tem a dimensão "aprender a aprender". Ela liga a taxonomia à autorregulação (P3)?

**Termos de busca**

- en: `revised Bloom taxonomy programming`, `Fink taxonomy significant learning`, `SOLO taxonomy novice programmers`, `computer science learning taxonomy`, `levels of automation human decision`, `human agency AI interaction students taxonomy`, `scaffolding fading`, `cognitive apprenticeship`, `expertise reversal effect`, `Dreyfus novice expert model`, `learner autonomy progression higher education`
- pt: `taxonomia de Bloom revisada`, `taxonomia de Fink aprendizagem significativa`, `taxonomia SOLO`, `autonomia do estudante ensino superior`, `andaime aprendizagem`

**Bases:** ACM DL, ERIC, Google Scholar, arXiv, SciELO.

**Sementes (a verificar)**

- Anderson e Krathwohl (2001), taxonomia revisada; Krathwohl (2002), *A revision of Bloom's taxonomy: an overview*, Theory into Practice (é a que o PPC cita).
- Fink (2003), *Creating significant learning experiences*.
- Biggs e Collis (1982), taxonomia SOLO.
- Fuller et al. (2007), *Developing a computer science-specific learning taxonomy* (grupo de trabalho do ITiCSE).
- Lister, Simon, Thompson, Whalley e Prasad (2006), novatos em programação e SOLO.
- Sheridan e Verplank (1978), níveis de automação; Parasuraman, Sheridan e Wickens (2000), modelo de tipos e níveis de automação.
- *Human Agency Depth Taxonomy* (arXiv 2611.04783), agência de calouros na interação com IA.
- Framework APCP de IA agêntica em aprendizagem colaborativa (arXiv 2508.14825).
- Metamodelo de autonomia em colaboração humano–IA na engenharia de software (arXiv 2609.06720).
- Wood, Bruner e Ross (1976), andaime.
- Collins, Brown e Newman (1989), aprendizagem cognitiva (*cognitive apprenticeship*).
- Kalyuga, Ayres, Chandler e Sweller (2003), *The expertise reversal effect*, Educational Psychologist. É quase exatamente a regra "muita pergunta é bom no 1º período e estranho no 6º".
- Dreyfus e Dreyfus (1980/1986), modelo novato–especialista.

---

### P3. O que um registro de prompts mostra sobre autorregulação

**Subperguntas**

1. Quais são os modelos de autorregulação mais usados e as fases de cada um (planejar, monitorar, refletir)?
2. Dados de rastro (*trace data*) servem como evidência de autorregulação? Que limites de validade a literatura aponta, comparados com autorrelato e *think-aloud*?
3. Busca de ajuda: qual é a diferença entre ajuda **instrumental** (para aprender) e **executiva** (para que outro faça)? "Colou o enunciado e mandou resolver" é ajuda executiva; essa literatura dá ao nível 1 um enquadramento citável?
4. O que se sabe de autorregulação e metacognição em programação, antes e depois da IA generativa?
5. Que estudos codificaram prompts por fase ou estratégia de autorregulação? Que categorias usaram?
6. Delegar à IA reduz o esforço metacognitivo (*metacognitive laziness*, *cognitive offloading*)? Com que tipo de evidência?

**Termos de busca**

- en: `self-regulated learning models review`, `trace data self-regulated learning validity`, `help seeking instrumental executive`, `help-seeking interactive learning environments`, `metacognition programming problem solving`, `self-regulation generative AI programming`, `prompts self-regulated learning coding`, `metacognitive laziness generative AI`, `cognitive offloading AI learning`
- pt: `aprendizagem autorregulada`, `autorregulação da aprendizagem ensino superior`, `metacognição programação`, `busca de ajuda acadêmica`

**Bases:** ERIC, ACM DL, Journal of Learning Analytics, anais do LAK e do EDM, Google Scholar, arXiv, SciELO.

**Sementes (a verificar)**

- Zimmerman (2000), modelo cíclico de fases; Zimmerman (2002), *Becoming a self-regulated learner: an overview*, Theory into Practice.
- Winne e Hadwin (1998), modelo COPES; Winne (2010), *Improving measurements of self-regulated learning*, Educational Psychologist (dados de rastro).
- Pintrich (2000); Panadero (2017), *A review of self-regulated learning: six models and four directions for research*, Frontiers in Psychology.
- Veenman (2005), medidas *online* × *offline* de metacognição.
- Nelson-Le Gall (1981, 1985), ajuda instrumental × executiva; Karabenick (1998, 2004).
- Aleven, Stahl, Schworm, Fischer e Wallace (2003), *Help seeking and help design in interactive learning environments*, Review of Educational Research.
- Loksa e Ko (2016), autorregulação na resolução de problemas de programação (ICER); Loksa et al. (2016), orientação explícita (CHI).
- Prather et al. (2020), *What do we think we think we are doing? Metacognition and self-regulation in programming* (ICER).
- Prather et al. (2024), *The widening gap: the benefits and harms of generative AI for novice programmers* (ICER; arXiv 2405.17739).
- Margulieux et al. (2024), autorregulação, autoeficácia e uso de IA generativa (ITiCSE).
- Pôster do EDM 2024 sobre ações epistêmicas e mineração de processo no uso do ChatGPT em programação.
- Estudo de Utrecht (Springer, 2025): agrupamento de 364 prompts e codificação por estratégia de autorregulação.
- Trajetórias de busca de ajuda com IA sob a ótica da autorregulação (arXiv 2606.22809).
- *Scaffolding metacognition in programming education*: mais de 10 mil diálogos em três anos (arXiv 2511.04144).
- Fan et al. (2024/2025), *metacognitive laziness*, British Journal of Educational Technology.

---

### P4. Estudos empíricos recentes sobre a interação de estudantes de programação com IA

Só **2023+**. É a maior pergunta; por isso tem dois blocos: **4a** (revisões, estudos com chat e Copilot, métodos e categorias) e **4b** (trajetórias, agência, ferramentas agênticas).

**Subperguntas**

1. Que revisões sistemáticas existem, e o que mapeiam?
2. Que **métodos** os estudos usam para analisar a interação (codificação qualitativa de logs, mineração de processo, análise de sequências, agrupamento, análise de redes epistêmicas, codificação assistida por LLM)? Como tratam a concordância entre codificadores?
3. Que **categorias** de uso e de prompt aparecem (delegação total, passo a passo, híbrido, manual; exploração × aceleração; perfis de interação)? Quais delas se repetem entre estudos?
4. O que os estudos acham da relação entre padrão de uso e aprendizagem ou desempenho? Que efeitos negativos estão documentados (dependência, aprendizagem prejudicada)?
5. Os estudos analisam só os prompts ou prompt e resposta? O que se perde só com os prompts? Isso alimenta a hipótese em aberto de que só os prompts bastam ([decisoes.md](../decisoes.md#em-aberto)).
6. Quase todos os estudos são de chat ou autocompletar. O que existe sobre **ferramentas agênticas** (Claude Code, Codex, Cursor), que é o caso do trilha?
7. Há estudos com alunos de períodos diferentes, ou só com iniciantes (CS1)? Isso pesa na régua por período.
8. Há estudos brasileiros?

**Termos de busca**

- en: `students generative AI programming interaction logs`, `novice programmers ChatGPT prompts analysis`, `LLM code generators novices CS1`, `student prompts programming categories`, `prompt trajectories programming education`, `AI help-seeking programming students`, `generative AI harm learning`, `agentic coding tools students`, `Copilot novices interaction`, `systematic review generative AI programming education`
- pt: `estudantes programação ChatGPT`, `inteligência artificial generativa ensino de programação`, `IA generativa educação em computação`

**Bases:** ACM DL, arXiv, IEEE Xplore, Google Scholar, SBC OpenLib, SciELO.

**Sementes 4a (a verificar)**

- Prather et al. (2023), *The robots are here* (grupo de trabalho do ITiCSE; arXiv 2310.00658).
- Becker et al. (2023), *Programming is hard – or at least it used to be* (SIGCSE).
- Denny et al. (2024), *Computing education in the era of generative AI*, Communications of the ACM.
- Revisão de 58 estudos de 2022 a 2025 sobre chatbots, IA generativa e tutores em programação (arXiv 2510.03884).
- Revisões e estudos na IJAIED (s40593-025-00524-3) e na Education and Information Technologies (s10639-025-13337-7: perfis de interação e efeito de intervenções).
- Kazemitabaar et al. (2023), geradores de código com novatos (CHI) e *How novices use LLM-based code generators to solve CS1 coding tasks* (Koli Calling), com padrões de delegação.
- Kazemitabaar et al. (2024), CodeAid (CHI); Liffiton et al. (2023), CodeHelp (Koli Calling).
- Prather et al. (2023), novatos com Copilot, *It's weird that it knows what I want*, ACM TOCHI.
- Barke, James e Polikarpova (2023), *Grounded Copilot*: modos de aceleração e exploração (OOPSLA).
- Lau e Guo (2023), visão de professores de programação sobre IA (ICER).
- Ghimire e Edwards (2024), uso do ChatGPT em disciplinas introdutórias (AIED).
- Scholl e Kiesler (2024), novatos e ChatGPT em exercícios de programação (FIE).
- Rahe e Maalej (2025), *How do programming students use generative AI?* (arXiv 2501.10091).

**Sementes 4b (a verificar)**

- Shao et al. (2026), *Tracing prompt-level trajectories to understand student learning with AI in programming education* (arXiv 2604.10400; versão curta em LNCS 16585). Trajetórias da delegação total ao refinamento iterativo, 163 alunos.
- *Human Agency Depth Taxonomy* (arXiv 2611.04783), também na P2.
- TutorTrace: conjunto de dados e taxonomia de estados de comportamento (arXiv 2608.26184).
- Três anos de IA em sala em programação introdutória (arXiv 2603.22672).
- *From prompts to propositions*, leitura lógica das interações aluno–LLM (arXiv 2504.18691).
- ASEE, trabalho em andamento sobre padrões de interação de programadores iniciantes com IA generativa.
- Bastani et al. (2025), *Generative AI without guardrails can harm learning*, PNAS (ensino médio, matemática; serve de contraste).
- Estudos com desenvolvedores profissionais e ferramentas agênticas (2025–2026), a localizar.

---

### P5. Cuidados éticos ao avaliar alguém pelo registro do que faz

**Subperguntas**

1. Quais são os princípios e os *frameworks* de ética em *learning analytics* (consentimento, transparência, finalidade, agência do aluno, assimetria de poder)?
2. **Efeito de ser observado:** registrar muda o comportamento? O que dizem a literatura sobre efeito Hawthorne, a reatividade da medida e a reatividade do *think-aloud*?
3. **Escrever para o avaliador:** quando o aluno sabe que o registro conta, ele passa a otimizar o registro (lei de Campbell, lei de Goodhart, *gaming the system*)? Que desenhos reduzem isso?
4. **Ausência de rastro ≠ ausência de raciocínio:** o que os dados de rastro não capturam (pensar sem escrever, conversar com o grupo, outra ferramenta, papel)? Quem é prejudicado pela leitura do rastro (quem escreve pouco, quem não é nativo, neurodivergentes)?
5. Percepção dos estudantes sobre serem analisados: o que pesquisas com alunos mostram?
6. LGPD e dados educacionais: o que a lei exige para dados de estudantes maiores de idade? Qual o papel da instituição?
7. Tensão com o escopo: o requisito "o aluno não deveria nem sentir que está sendo acompanhado" ([escopo.md](../escopo.md#4-uso-no-dia-a-dia)) convive com transparência e consentimento? O que a literatura diz sobre isso?

**Termos de busca**

- en: `learning analytics ethics framework`, `student privacy learning analytics`, `student perceptions learning analytics`, `Hawthorne effect systematic review`, `reactivity think-aloud meta-analysis`, `gaming the system intelligent tutoring`, `Campbell's law education`, `limitations trace data learning`, `surveillance higher education datafication`, `algorithmic fairness learning analytics`
- pt: `ética learning analytics`, `privacidade dados educacionais LGPD`, `vigilância educação dados`, `datificação da educação`

**Bases:** Journal of Learning Analytics, anais do LAK, ERIC, British Journal of Educational Technology, Google Scholar, SciELO.

**Sementes (a verificar)**

- Slade e Prinsloo (2013), *Learning analytics: ethical issues and dilemmas*, American Behavioral Scientist.
- Prinsloo e Slade (2016/2017), vulnerabilidade e agência do estudante; consentimento.
- Pardo e Siemens (2014), *Ethical and privacy principles for learning analytics*, BJET.
- Drachsler e Greller (2016), checklist DELICATE (LAK).
- Kitto e Knight (2019), *Practical ethics for building learning analytics*, BJET.
- Tsai e Gašević (2017), projeto SHEILA, políticas institucionais.
- Selwyn (2019), *What's the problem with learning analytics?*, Journal of Learning Analytics.
- Ifenthaler e Schumacher (2016), percepção dos estudantes sobre privacidade, ETR&D.
- McCambridge, Witton e Elbourne (2014), revisão sistemática do efeito Hawthorne, Journal of Clinical Epidemiology.
- Fox, Ericsson e Best (2011), meta-análise da reatividade do *think-aloud*, Psychological Bulletin.
- Baker, Corbett, Koedinger e Wagner (2004), *gaming the system* (CHI).
- Campbell (1979), *Assessing the impact of planned social change* (origem da lei de Campbell).
- Lei 13.709/2018 (LGPD) e orientações da ANPD sobre dados educacionais.

---

### Ponto A. Alinhamento construtivo: cobrar na trilha só o que a disciplina ensina

**Subperguntas**

1. O que é alinhamento construtivo segundo Biggs, e como o PPC da PUCPR o aplica (quadro de alinhamento, indicadores, rubricas)?
2. Em que períodos e disciplinas o currículo do BSI ensina algo do eixo do trilha: decidir arquitetura, especificar, planejar, testar, revisar, trabalhar com IA? (Leitura dos RA, não estudo completo do currículo.)
3. Alguma disciplina obrigatória ensina a trabalhar com IA? Se nenhuma ensina, o que a trilha pode cobrar? Só o que os RA da disciplina pedem (decidir, especificar, testar…), lido no registro?
4. Como os indicadores de desempenho de um RA viram critério de leitura da trilha, sem inventar critério novo?

**Termos de busca**

- en: `constructive alignment`, `constructive alignment assessment generative AI`, `backward design assessment`
- pt: `alinhamento construtivo`, `resultados de aprendizagem ensino superior`, `currículo por competências avaliação`

**Bases:** PPC e planos locais; ERIC; Google Scholar; SciELO.

**Sementes (a verificar)**

- Biggs (1996), *Enhancing teaching through constructive alignment*, Higher Education.
- Biggs e Tang, *Teaching for quality learning at university* (edição mais recente).
- Wiggins e McTighe, *Understanding by design* (planejamento reverso).
- PPC do BSI 2023: capítulo do modelo do plano de ensino e quadro de alinhamento construtivo.
- Planos de ensino do 1º ao 6º período, com destaque, pelo eixo da decisão, para Métodos e Ferramentas de Engenharia de Software (4º), Análise e Design de Sistemas de Informação (5º), Desenvolvimento Ágil (5º), Design Patterns (6º) e Especificação de Software (6º). Eletivas (como "AI-Assisted Python for Business Problem Solving" e LGPD, guardadas na pasta do 6º período) ficam fora da régua por período.

### Ponto B. Uso formativo: aluno ou professor olhando no meio do semestre

**Subperguntas**

1. Devolver ao aluno a leitura da própria trilha no meio do semestre ajuda a autorregulação? O que dizem os estudos sobre painéis (*dashboards*) voltados ao estudante?
2. Que efeitos negativos são conhecidos (comparação com colegas, ansiedade, passar a escrever para o painel)?
3. O que a literatura de feedback diz sobre o momento e a forma de devolver (*feed-forward*, letramento em feedback)?
4. O uso formativo muda a ética (P5)? Um registro só para formação pede regras diferentes de um registro que vale nota?

**Termos de busca**

- en: `student-facing learning analytics dashboards review`, `learning analytics dashboards self-regulated learning`, `feedback literacy`, `formative feedback timing`
- pt: `painéis de learning analytics estudantes`, `feedback formativo ensino superior`

**Bases:** Journal of Learning Analytics, anais do LAK, ERIC, Google Scholar.

**Sementes (a verificar)**

- Bodily e Verbert (2017), revisão de painéis voltados ao estudante, IEEE Transactions on Learning Technologies.
- Jivet, Scheffel, Drachsler e Specht (2017/2018), painéis e teoria educacional (EC-TEL e LAK).
- Teasley (2017), painéis e comparação social.
- Carless e Boud (2018), letramento em feedback; Nicol e Macfarlane-Dick (2006), também na P1.

## 6. Blocos de execução

### Tamanho de um bloco

A janela de 5 horas do plano Pro é um orçamento de uso, não de relógio. O que mais gasta é ler texto completo. Por isso cada bloco tem um teto, com folga:

- **15 a 25 buscas**;
- **8 a 12 textos completos** lidos (artigos de até ~20 páginas; um livro conta como os capítulos lidos);
- **2 ou 3 checkpoints** com commit.

Se o bloco chegar ao teto antes de terminar, grava "parou em" no arquivo, faz commit e o resto vira o começo do bloco seguinte. Sementes secundárias podem ficar com leitura só do resumo, marcada como tal.

### Ordem e dependências

```
B01 currículo e alinhamento ──┬─> B02 P1 avaliação de processo + uso formativo
                              └─> B03 P2 taxonomias e autonomia
B04 P3 autorregulação ────────────> B05 P4a revisões e categorias ──> B06 P4b trajetórias e agência
B07 P5 ética (independente; pode entrar em qualquer ponto depois do B01)
B08 repescagem CAPES (opcional; precisa do usuário para o login)
B09 síntese (depende de todos)
```

Ordem sugerida: B01, B02, B03, B04, B05, B06, B07, B08, B09. B04 não depende do B01 e pode trocar de lugar com o B02 ou o B03. O B07 pode adiantar se a conversa com o pedagogo for marcada cedo.

### Os blocos

| Bloco | Arquivo | Cobre | Checkpoints | Entrega |
|---|---|---|---|---|
| **B01** | `bloco-01-curriculo-alinhamento.md` | Ponto A; vocabulário de avaliação do PPC | (1) PPC: modelo de plano, RA, alinhamento, avaliação; (2) RA dos planos do 1º ao 3º período; (3) RA do 4º ao 6º (sem as eletivas), mais Biggs (1996) | Mapa com as palavras do próprio projeto: como a PUCPR estrutura e avalia (com páginas do PPC) e, por período, os RA que tocam decisão, especificação, testes, revisão e IA. Nada copiado dos PDFs |
| **B02** | `bloco-02-avaliacao-processo.md` | P1 e Ponto B | (1) formativa, somativa, diagnóstica e feedback (clássicos); (2) portfólio, diário de bordo e dados de processo em programação; (3) avaliação na era da IA generativa e uso formativo (painéis) | Catálogo das formas de avaliar processo, com as evidências que cada uma aceita e onde a trilha de prompts se encaixa |
| **B03** | `bloco-03-taxonomias-autonomia.md` | P2 | (1) Bloom revisada, Fink, SOLO e taxonomias de computação; (2) níveis de automação e agência humano–IA; (3) andaime, aprendizagem cognitiva, reversão da expertise, Dreyfus; teste de encaixe no eixo "quem decide" | Avaliação de cada taxonomia para o eixo do trilha e um esboço de como descrever a autonomia esperada por período |
| **B04** | `bloco-04-autorregulacao.md` | P3 | (1) modelos de autorregulação e validade dos dados de rastro; (2) busca de ajuda instrumental × executiva; (3) metacognição em programação, antes e depois da IA, e *offloading* | O que um registro de prompts pode e não pode mostrar sobre planejar, monitorar e refletir, com o enquadramento de busca de ajuda |
| **B05** | `bloco-05-estudos-empiricos-a.md` | P4, subperguntas 1 a 4 e 8 | (1) revisões sistemáticas; (2) estudos com chat e Copilot de 2023 e 2024; (3) catálogo de métodos e categorias | Tabela comparativa de estudos (amostra, contexto, método, categorias, achados) e as categorias que se repetem |
| **B06** | `bloco-06-estudos-empiricos-b.md` | P4, subperguntas 5 a 7 | (1) trajetórias e agência (2025–2026); (2) prompts só × prompt e resposta; (3) ferramentas agênticas e alunos de períodos mais avançados | Achados sobre trajetória, o que se perde sem as respostas da IA e o que falta na literatura para o caso do trilha |
| **B07** | `bloco-07-etica.md` | P5 | (1) *frameworks* de ética em *learning analytics* e percepção dos estudantes; (2) reatividade, Hawthorne, *gaming*, lei de Campbell; (3) limites do rastro, equidade e LGPD | Lista de cuidados com a fonte de cada um, e o que muda no desenho do relatório do trilha |
| **B08** | `bloco-08-repescagem.md` | Paywalls listados pelos blocos anteriores | Um por trabalho recuperado | Leitura dos trabalhos que só abriram pelo Portal de Periódicos CAPES, pelo Claude in Chrome, com o login feito pelo usuário (regras na seção 4). Se nenhum paywall for importante, o bloco é pulado e o arquivo diz isso |
| **B09** | `bloco-09-sintese.md` | Tudo | (1) respostas às cinco perguntas e aos dois pontos; (2) proposta de critérios e régua; (3) roteiro do pedagogo | Ver abaixo |

### Bloco final: síntese (B09)

Só usa o que os blocos registraram; busca nova só para fechar uma lacuna pontual. Entrega:

1. **Respostas** às cinco perguntas e aos dois pontos, cada uma com as fontes dos blocos e o grau de certeza (evidência empírica forte, evidência fraca ou preliminar, só teoria, só opinião).
2. **Proposta de critérios do nível 1** (trajetória): cada critério como indício observável no registro, com a fonte que o sustenta, o que ele **não** prova e o risco ético associado. Inclui "colou o enunciado e mandou resolver" e "profundidade do debate", enquadrados pela literatura.
3. **Proposta de régua por período:** o que se espera do 1º ao 6º período no eixo "quem decide", amarrado aos RA do BSI (alinhamento construtivo) e à taxonomia escolhida no B03. Rascunho a validar, nunca regra.
4. **Uso formativo:** recomendação sobre o trilha servir ao meio do semestre, com os cuidados.
5. **Roteiro de conversa com um pedagogo:** o que mostrar, o que perguntar (juntando as perguntas de todos os blocos), onde a literatura discorda e o que só a prática da PUCPR responde.
6. **Lacunas** que a pesquisa não fechou.

Depois do B09, com o ok do usuário: entrada no `CHANGELOG.md` em `[Não lançado]` e PR para `main` no padrão do repositório. `docs/decisoes.md` não é editado por esta pesquisa: a sessão principal marca o item depois.

## 7. Retomada depois de um corte

Uma sessão que comece um bloco faz, nesta ordem:

1. Lê este plano e os arquivos `bloco-NN-*.md` já gravados.
2. Se o bloco anterior ficou parcial, começa pela linha "parou em".
3. Confere a branch (`docs/pedagogical-research`) e o último commit.

## 8. Riscos conhecidos

- **Excesso de preprints na P4.** Mitigação: nível D marcado, preferência pela versão publicada, e a síntese pesa a evidência pelo nível.
- **Literatura de chat, não de ferramentas agênticas.** A maior parte dos estudos é com ChatGPT ou Copilot; o trilha grava Claude Code e Codex. A síntese diz o que transfere e o que não.
- **Iniciantes demais.** A maioria dos estudos é com CS1; faltam alunos de períodos avançados, justamente o que a régua precisa.
- **Taxonomias que não medem decisão.** Tratado no B03 como teste explícito.
- **Prompts sem resposta.** O trilha não grava a resposta da IA; parte dos métodos da literatura depende dela.
- **Sementes de memória.** Algumas podem ter autor, ano ou veículo errados. Por isso todas estão "a verificar".

## 9. Fontes da calibração

Vistas só pelo título e trecho do buscador em 09/12/2026, sem leitura. Servem para dimensionar os blocos, não como evidência.

- Teaching with AI: a systematic review of chatbots, generative tools, and tutoring systems in programming education. arXiv 2510.03884. <https://arxiv.org/abs/2510.03884>
- Prather et al. The robots are here: navigating the generative AI revolution in computing education. arXiv 2310.00658. <https://arxiv.org/abs/2310.00658>
- Education and Information Technologies, s10639-025-13337-7. <https://link.springer.com/article/10.1007/s10639-025-13337-7>
- International Journal of Artificial Intelligence in Education, s40593-025-00524-3. <https://link.springer.com/article/10.1007/s40593-025-00524-3>
- How do programming students use generative AI? arXiv 2501.10091. <https://arxiv.org/abs/2501.10091>
- Scaffolding metacognition in programming education: understanding student–AI interactions and design implications. arXiv 2511.04144. <https://arxiv.org/abs/2511.04144>
- Three years with classroom AI in introductory programming. arXiv 2603.22672. <https://arxiv.org/abs/2603.22672>
- Shao et al. Tracing prompt-level trajectories to understand student learning with AI in programming education. arXiv 2604.10400. <https://arxiv.org/abs/2604.10400>
- AI-assisted help-seeking trajectories in programming education from an SRL-informed perspective. arXiv 2606.22809. <https://arxiv.org/abs/2606.22809>
- TutorTrace. arXiv 2608.26184. <https://arxiv.org/abs/2608.26184>
- From prompts to propositions. arXiv 2504.18691. <https://arxiv.org/abs/2504.18691>
- Who is doing the thinking? Characterising human agency in first-year students' AI interactions. arXiv 2611.04783. <https://arxiv.org/abs/2611.04783>
- From passive tool to socio-cognitive teammate (APCP). arXiv 2508.14825. <https://arxiv.org/abs/2508.14825>
- An autonomy aware metamodel for human–AI collaboration in software engineering. arXiv 2609.06720. <https://arxiv.org/abs/2609.06720>
- Prather et al. The widening gap. arXiv 2405.17739. <https://arxiv.org/abs/2405.17739>
- Mining epistemic actions (pôster, EDM 2024). <https://educationaldatamining.org/EDM2024/proceedings/2024.EDM-posters.65/index.html>
- Chatting with code: exploring LLMs as learning partners in programming education (Utrecht). <https://research-portal.uu.nl/en/publications/chatting-withcode-exploring-llms-aslearning-partners-inprogrammin/>
- Design of AI-powered tool for self-regulation support in programming education. arXiv 2504.03068. <https://arxiv.org/abs/2504.03068>
- Cheng e Lyons. Learning analytics para escrita colaborativa humano–IA. arXiv 2401.08964. <https://arxiv.org/abs/2401.08964>
- Slade e Prinsloo. Learning analytics: ethical issues and dilemmas. <https://oro.open.ac.uk/36594>
- Prinsloo e Slade. Student vulnerability, agency, and learning analytics: an exploration. <https://oro.open.ac.uk/46172>
- Lopes, Lemos e Toledo Jr. Portfólio na era da IA (SciELO Preprints 13645). <https://preprints.scielo.org/index.php/scielo/preprint/view/13645>
- Oliveira. Avaliação multidimensional e IA generativa (SciELO Preprints 17183). <https://preprints.scielo.org/index.php/scielo/preprint/view/17183>
- Tessaro. Avaliação formativa mediada pelo portfólio. Revista Docência do Ensino Superior. <https://periodicos.ufmg.br/index.php/rdes/article/view/58687>
- PPC do BSI PUCPR 2023 (arquivo local, não versionado): capítulo do modelo do plano de ensino, alinhamento construtivo e taxonomias de Fink e Bloom revisada.

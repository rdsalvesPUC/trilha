# Bloco 01: currículo e alinhamento construtivo

- **Cobre:** Ponto A do [plano](plano.md#ponto-a-alinhamento-construtivo-cobrar-na-trilha-só-o-que-a-disciplina-ensina) (alinhamento construtivo) e o vocabulário de avaliação do PPC, que serve de base para a P1 e a P2.
- **Datas:** 09/12/2026; seção 1.8 (TCC) lida em 15/12/2026.
- **Situação:** completo (checkpoints 1, 2 e 3), com uma lacuna: os planos do 7º e do 8º período (ver [Lacunas](#lacunas)).

> **Lacuna de informação, a rever:** os planos de ensino do 7º e do 8º período não estão disponíveis. O usuário só terá acesso a eles a partir de março de 2027. Sem eles, esta pesquisa não conhece os RA nem os indicadores de desempenho de nenhuma disciplina desses dois períodos, exceto DevOps (7º), cujo plano é de uma turma de Ciência da Computação. Tudo o que se diz aqui sobre o 7º e o 8º período vem só do PPC (ementas do Anexo A e seção 1.11, sobre o TCC). Quando os planos chegarem, rever este bloco e os confrontos C16 e C21 do [B09](bloco-09-sintese.md).

## Fontes locais e como são citadas

- **PPC:** *Projeto Pedagógico do Curso de Bacharelado em Sistemas de Informação*, PUCPR, Escola Politécnica, matriz 2023 (arquivo `PPC_BSI_2023_02082024VR.docx`, versão de 02/08/2024). Documento institucional (nível E). O arquivo não é versionado (ver [índice](../referencias/bsi-pucpr/README.md)). As páginas citadas são as do sumário do próprio documento e podem variar de uma impressão para outra; por isso a seção vem sempre junto.
- **Planos de ensino:** citados pelo nome do arquivo na pasta do período.
- Nada foi copiado além de trechos de uma frase. O restante é paráfrase.

## 1. Como a PUCPR estrutura o aprendizado (PPC)

Tudo nesta seção é **institucional**: diz o que a PUCPR declara fazer, não o que funciona.

### 1.1 Competência, elemento de competência e resultado de aprendizagem

- **Competência** segue Scallon (2015): um saber agir que mobiliza e integra recursos (saberes, saber fazer, saber ser) para resolver uma família de situações-problema. O PPC detalha que "interiorizado" quer dizer agir de forma espontânea, segura, sem hesitação, e "eficaz" quer dizer cumprir critérios de desempenho (seção 1.4, "Matriz de competências – concepção pedagógica orientadora", p. 57).
- O BSI tem **três competências** (seção 1.3 e seção 1.4, "Matriz por competência"):
  - **A. Implementar** sistemas de informação "de forma colaborativa, autônoma, sistematizada e integrada";
  - **B. Projetar** sistemas de informação "de forma autorregulada, colaborativa e em consonância com princípios éticos";
  - **C. Intervir na sociedade** (competência identitária, comum a toda a PUCPR).
- Cada competência se divide em **elementos de competência** (EC). Os do eixo técnico, em paráfrase (seção 1.4):

  | EC | Resumo |
  |---|---|
  | A1 | Definir a sequência lógica a partir da análise das especificações |
  | A2 | Codificar conforme requisitos e especificações, com boas práticas e versionamento |
  | A3 | Testar contra requisitos e especificações, de forma **sistematizada, integrada e autorregulada** |
  | A4 | Monitorar a execução do projeto e fazer os ajustes necessários, de forma crítica |
  | B1 | Identificar oportunidades de sistemas a partir do negócio e da análise de viabilidade |
  | B2 | Especificar requisitos combinando métodos, técnicas e ferramentas |
  | B3 | Criar modelos de soluções computacionais |
  | B4 | Planejar arquiteturas de software baseadas em padrões e normas |

- **Internalizar × mobilizar.** Cada EC é atribuído a disciplinas de dois jeitos: algumas o **internalizam** (ensinam; amarelo no mapa) e outras o **mobilizam** (cobram em contexto novo, sem ensinar de novo; laranja). O exemplo do próprio PPC: quem mobiliza "selecionar literatura confiável" avalia se o aluno faz isso, mas não se ocupa mais de ensinar (seção 1.4, p. 57–59, com a Figura 6).
- Um EC precisa ser ensinado em mais de um contexto antes de poder ser mobilizado (seção 1.4).
- **A matriz por competência (Figura 9, p. 86), lida na releitura** (imagem consultada no arquivo local, sem cópia). Marca, para cada disciplina e cada EC, se ela internaliza (amarelo), mobiliza (laranja) ou certifica (vermelho):
  - **Certificação:** Desenvolvimento Ágil de Produto I (7º) certifica os EC da competência A; Desenvolvimento Ágil de Produto II (8º) certifica os da B. A competência C não tem célula de certificação na figura; Gestão de Equipes de Alto Desempenho (7º) mobiliza C1 a C3.
  - **Experiências Criativas:** a do 3º mobiliza A1 e A2; a do 5º mobiliza A1 a A4.
  - **Codificar (A2)** é internalizado do 1º ao 3º e passa a ser mobilizado já no 3º (Experiência Criativa, HTML5 Canvas & Games) e em várias disciplinas do 4º ao 6º.
  - **Sistemas de Informação Inteligentes** (8º) mobiliza A3, A4, B3 e B4.
- **Leitura para o trilha (matriz):** na minha leitura, a matriz dá uma régua que não é por período, e sim **por EC e por disciplina**: internalizar, mobilizar, certificar. Numa disciplina que **mobiliza** um EC, o PPC espera que o aluno o faça sem ser ensinado de novo. Se a IA faz justamente esse EC (por exemplo, codificar numa disciplina que mobiliza A2), o professor está vendo delegado o que a disciplina cobra em contexto. É hipótese a levar ao pedagogo, não conclusão; reforça a regra do B03 de que a régua sai dos RA de cada disciplina.
- **Resultado de aprendizagem (RA):** declaração, do ponto de vista do estudante, do nível cognitivo e de desempenho esperado, apoiada em Biggs e Tang (2007). Cada RA é único no curso, escrito com um verbo no infinitivo, e cada EC a internalizar tem pelo menos um RA (seção 1.4).
- **Disciplinas certificadoras:** depois que todos os EC de uma competência foram desenvolvidos, uma disciplina certificadora avalia a competência numa situação-problema autêntica e nova (seção 1.4 e seção 1.19). O PPC destaca os Projetos Finais (7º e 8º períodos) entre elas.

### 1.2 As taxonomias que o PPC usa

- Os RA são redigidos com apoio de **Fink (2003)** e de **Bloom revisada** ("Krathwool, 2002", grafia do PPC; a referência é Krathwohl, 2002) (seção 1.4, descrição do item "Resultados de aprendizagem" do Quadro 7).
- O PPC liga a **ordem das disciplinas** à taxonomia de **Anderson et al. (2001)**: o aluno sairia das dimensões iniciais (lembrar) até analisar, avaliar e criar, "em um contexto supervisionado" (seção 1.4, "Relação entre teoria e prática").
- Os **indicadores de desempenho** são escritos com verbo na terceira pessoa (aplica, analisa, descreve, identifica), de acordo com a carga cognitiva e "seguindo a taxonomia atual" (seção 1.6, comentário ao Quadro 9).

**Leitura deste bloco (não é afirmação do PPC):** a progressão que o PPC descreve é de **complexidade cognitiva** (Bloom), não de **quem decide**. A palavra "autônoma" aparece na competência A e "autorregulada" na B e no EC A3, mas o PPC não descreve uma progressão de autonomia por período. Isso confirma a atenção que o plano já pedia para o B03: a régua "quem decide" não sai pronta do PPC.

### 1.3 Alinhamento construtivo no plano de ensino

- O plano de ensino tem ementa, relação com disciplinas anteriores e posteriores, temas de estudo, mapa mental, RA, metodologia e avaliação, cronograma e bibliografia. O modelo se baseia em Saroyan et al. (2004) e Spricigo et al. (2017) (seção 1.4, Quadro 7, p. 52).
- O **quadro de alinhamento construtivo** (Quadro 9, p. 81) liga, nesta ordem, RA → indicadores de desempenho → estratégias de avaliação → procedimentos metodológicos, "conforme a estratégia de Backwards Design (Wiggins e McTighe, 2005)" (seção 1.6). Ele é feito pelo professor com o NDE (Núcleo Docente Estruturante). A imagem do quadro, lida na releitura, confirma quem define cada coluna: os RA, com o NDE conforme o mapeamento; os indicadores, pelo professor com parecer do NDE; os processos de avaliação e os métodos, pelo professor.
- **Indicadores de desempenho** são as situações em que o professor pode observar o aluno alcançando o RA. O PPC os chama de "checkpoints" para professor e estudante, observados enquanto o aluno executa a tarefa, com condição de medida e nível de desempenho expresso por qualificadores. Deles saem as **rubricas** (seção 1.4 e seção 1.6).
- O plano também traz a composição da nota, livre para o professor, e um **plano de recuperação contínua**: mais de uma oportunidade de avaliar cada RA ao longo do semestre. A aprovação exige nota 7,0, pela Resolução CONSUN 16/2024 (seção 1.4).

**Para o trilha:** os indicadores de desempenho já são, por definição do PPC, observações **de processo**, feitas enquanto o aluno executa a tarefa. Um critério de leitura da trilha que nasça de um indicador de desempenho de um RA está alinhado ao que a disciplina cobra; um critério que não corresponda a nenhum indicador é um critério novo, que a disciplina não ensinou.

### 1.4 Avaliação: formativa, somativa e diagnóstica

Seção 1.19, "Procedimentos de acompanhamento e de avaliação dos processos de ensino-aprendizagem" (p. 136):

- A avaliação segue o alinhamento construtivo e é, por princípio, **formativa**: um acompanhamento contínuo do desenvolvimento dos RA. O PPC a descreve como "formativo e processual", servindo para o aluno e o professor reverem o processo.
- **Feedback** não é só a devolutiva no fim, mas um retorno durante todo o processo. Toda vez que o professor observa a aprendizagem durante a aula e devolve algo significativo, está fazendo avaliação formativa.
- A **somativa** vem depois de uma ou mais formativas, para consolidar a nota. As formativas não precisam valer nota.
- As atividades têm também caráter **diagnóstico**; o plano de ensino deve prever formativas, somativas e feedback, e é recomendável prever diagnósticas (seção 1.4).
- O PPC liga a matriz por competências ao **protagonismo do estudante na autorregulação**, definida como a regulação das próprias estratégias de aprendizagem. As rubricas tornam a avaliação transparente e estimulam autorreflexão e metacognição.
- O NDE recomenda que os alunos **apliquem as rubricas aos próprios trabalhos e aos dos colegas** (autoavaliação e avaliação por pares) para melhorar o próprio processo de trabalho.
- Nas disciplinas que avaliam competências, o aluno precisa ser posto em situações autênticas e **demonstrar a competência de modo autônomo**.
- A diversidade de instrumentos (provas, trabalhos individuais e em grupo, relatórios, seminários) permite ver "avanços e recuos na trajetória do discente". É a palavra "trajetória" no próprio PPC.

**Para o trilha:** o PPC já trata a avaliação como processo, já fala em trajetória e já pede autoavaliação com rubrica. Uma trilha de prompts entra como **mais um instrumento**, não como uma mudança no modelo de avaliação. O uso formativo (Ponto B do plano) está de acordo com o que o PPC pede, e o uso de rubricas pelo próprio aluno sugere um uso formativo concreto: o aluno lendo a própria trilha contra a rubrica.

### 1.5 Metodologia e autonomia

- Metodologias mais usadas no BSI: aprendizagem baseada em projetos, aprendizagem ativa, sala de aula invertida, aprendizagem baseada em problemas, aprendizagem colaborativa, metodologias ágeis (sobretudo no projeto final) e estudo de caso (seção 1.6, p. 90).
- O PPC apresenta um **contínuo da aprendizagem ativa** (Figura 10), do maior controle do professor ao maior controle do estudante. Diz que as atividades com mais controle do estudante formam a capacidade de aprender ao longo da vida e devem entrar em momentos-chave do currículo (seção 1.6).

- **A figura, lida na releitura** (Figura 10, p. 91): uma seta de "controle pelo professor" a "controle pelo estudante", com quatro métodos de exemplo, nesta ordem: aulas expositivas interativas, aprendizagem colaborativa, aprendizagem baseada em problemas (PBL) e aprendizagem por projetos. Embaixo, as pontas levam "menos efetivos" e "mais efetivos" para formar *life-long learners*. O texto a chama de "adaptação do contínuo de aprendizagem ativa", não exaustiva, sem citar a fonte, e a chama de "Figura 8", embora a legenda seja Figura 10.

**Para o trilha:** o contínuo do controle professor → estudante é o que o PPC tem de mais próximo de uma régua de autonomia. Mas ele mede **quem controla a atividade de aprendizagem** (o método escolhido pelo professor), não **quem decide dentro da tarefa** quando há IA. Na minha leitura, as disciplinas de projeto (Experiências Criativas e Projetos Finais) ficam na ponta do controle pelo estudante, e é nelas que a pergunta "quem decide" do trilha faz mais sentido. Vale pedir ao pedagogo da PUCPR a fonte desse contínuo e se ele é usado para planejar a progressão entre períodos.

### 1.6 Estrutura curricular

- **Matriz 2023**, para ingressantes a partir de 2023 (Resolução CONSUN 545/2023), com 3000 horas em oito semestres (seção 1.4, Quadro 8, p. 71). Disciplinas por período, em paráfrase do Quadro 8:
  - **1º:** Raciocínio Algorítmico; Resolução de Problemas com Lógica Matemática; Fundamentos Ciber-Físicos; Experiência Criativa: Navegando pelos Sistemas de Informação; Desenvolvimento de Carreira.
  - **2º:** Programação Orientada a Objetos; Banco de Dados; Matemática Discreta; Web Development: Front-End; Filosofia.
  - **3º:** Clínica de TIC; Conectividade de Sistemas Ciber-Físicos; Segurança da Informação; Web Development: Framework; Experiência Criativa: Implementação de Sistemas de Informação; Web Development: HTML5 Canvas & Games; Ética.
  - **4º:** Performance em Sistemas Ciber-Físicos; Métodos e Ferramentas de Engenharia de Software; Mobile Development: Android; Database Performance Tuning; Back-End: Web Services; Teologia e Sociedade.
  - **5º:** Big Data; Resolução de Problemas Estruturados; Mobile Development: iOS; Experiência Criativa: Projetando Sistemas de Informação; Análise e Design de Sistemas de Informação; Desenvolvimento Ágil de Software.
  - **6º:** Especificação de Software; Design Patterns; Mobile Development: Framework; Data Analytics; Back-End: Cloud Computing.
  - **7º:** Gestão de Equipes de Alto Desempenho; Gestão de Projetos de TI; DevOps; Desenvolvimento Ágil de Produto I; Inovação e Empreendedorismo em Sistemas de Informação.
  - **8º:** Desenvolvimento Ágil de Produto II; Governança de TI; Management Science; Inovação nos Processos de Negócio; Sistemas de Informação Inteligentes.
  - Mais eletivas, atividades complementares e Projeto Comunitário.
- **Conferência no portal do aluno** (WebAluno, acesso restrito; turma CBSI 2026/2; consulta em 2026-12-09). A grade curricular do portal tem as mesmas disciplinas obrigatórias, nos mesmos períodos, que o Quadro 8. DevOps aparece no 7º período (PSI134A). **Governança de Cibersegurança e Computação Forense não estão na grade obrigatória do BSI.** As eletivas aparecem só como vagas codificadas, sem o nome da disciplina. O usuário confirmou que as duas foram cursadas como **eletivas do BSI**. Notas e situação do aluno não são reproduzidas aqui.
- **Nenhuma disciplina obrigatória da matriz 2023 tem trabalho assistido por IA no nome.** "Sistemas de Informação Inteligentes" (8º) parece tratar a IA como assunto, não como ferramenta de trabalho; o B01 não leu o plano dela, que não está na pasta.
- **A relação de eletivas (Anexo F), lida na releitura** (imagens consultadas no arquivo local). É um relatório institucional de disciplinas de "Formação Específica" abertas como eletivas à grade CBSI 2024/1: um conjunto amplo da universidade inteira (arquitetura, teologia, negócios, jogos, segurança, educação, entre outras), não uma lista feita para o BSI. A matriz (Figura 8) reserva eletivas no 4º, 6º e 7º períodos.
  - Com IA no nome: *Artificial Intelligence and Machine Learning*; Futuro do Trabalho, Gestão e Inteligência Artificial; e a série "Eu, Não Robô" (várias de 40 horas, sobre competências humanas). Nenhuma trata, pelo nome, de trabalhar com IA como ferramenta de desenvolvimento.
  - Forense Computacional aparece na lista; Governança de Cibersegurança não foi vista nas páginas lidas.
- **As Experiências Criativas** (1º, 3º e 5º) são as disciplinas integradoras, com progressão explícita no PPC: no 1º o aluno investiga um problema, define escopo e funcionalidades e faz protótipos de baixa complexidade, documentando a especificação; no 3º especifica e implementa uma aplicação web com banco relacional; no 5º aprofunda especificação, sistemas em camadas, testes, gerência de configuração, versionamento e gestão de mudanças. Os Projetos Finais (Desenvolvimento Ágil de Produto I e II, 7º e 8º) fecham a sequência (seção 1.4, "Interdisciplinaridade curricular").

**Para o trilha:** as Experiências Criativas e os Projetos Finais são candidatas naturais a primeiro uso do trilha. São projetos integradores, em grupo, ao longo do semestre, com escopo, especificação e implementação, e já têm progressão declarada pelo PPC. A régua por período pode começar por elas, em vez de pela matriz inteira.

### 1.7 Achados sobre os arquivos locais

- **O Anexo A do PPC ("Planos de ensino") traz ementa, temas de estudo e bibliografia de todas as disciplinas, inclusive as do 7º e 8º período.** Não traz os RA nem os quadros de alinhamento. Isso cobre em parte a falta dos planos do 7º e 8º apontada no [índice](../referencias/bsi-pucpr/README.md): há ementa, mas não RA. Os planos só estarão acessíveis a partir de março de 2027 (ver [Lacunas](#lacunas)). O Anexo A também traz o nome dos professores, que esta pesquisa não reproduz.
- **DevOps está no 7º período na matriz 2023** (Quadro 8 e seção 1.4, "Relação entre teoria e prática"), mas o plano "Plano de Ensino DevOps 2026.2T8B.pdf" está na pasta do 6º período. *Atualização (revisão de 2026-12-09):* DevOps é disciplina do BSI, do 7º período. O usuário a cursou adiantada, no 6º período, numa turma de Ciência da Computação; por isso o plano traz o cabeçalho desse curso.
- A pasta do 6º período tem ainda "PLANO DE ENSINO - 2026-2.pdf", sem disciplina no nome. É o plano 2026/2 da **eletiva de LGPD** (o cabeçalho diz "Período: Eletiva").

### 1.8 O TCC: Projetos Finais (seção 1.11 do PPC)

Lida em 2026-12-15, no arquivo local (seção 1.11, p. 103–107 pelo sumário). Paráfrase; os trechos entre aspas têm até uma frase.

- **O que é:** o TCC do BSI são as duas disciplinas de Desenvolvimento Ágil de Produto, I no 7º e II no 8º período, com 90 horas-relógio cada. Juntas, consolidam as competências do curso, e o aluno deve demonstrar "autonomia, ética e precisão na condução de projetos".
- **Equipes:** de preferência em duplas; individual ou em trio só por exceção, com acordo do colegiado de orientadores.
- **Acompanhamento semanal:** cada equipe tem ao menos um encontro por semana com um orientador. O orientador registra a orientação e valida as evidências do progresso, contra um cronograma semestral de entregas combinado entre professores e alunos.
- **Processo:** Scrum, com requisitos escritos como histórias de usuário e critérios de aceite (Quadros 10 e 11). O PPC diz de quem é cada etapa:
  - do aluno: o *product backlog* (validado pelos professores), o *sprint backlog*, o quadro kanban, a reunião diária fora da sala e o versionamento em repositório remoto (acompanhado pelo professor);
  - do professor: o papel de *Product Owner* no planejamento da sprint, feito durante a orientação;
  - em conjunto: a revisão da sprint, que é uma defesa para os professores, em que a banca avalia os critérios de aceite combinados.
- **Avaliação:** as regras estão num **Manual do TCC do BSI**, aprovado em colegiado, e na Resolução nº 594/2023 – CONSUN. O PPC resume: entrega de artefatos de especificação, defesa perante a banca de orientadores e **prova de autoria feita individualmente com cada membro da equipe**, para validar a participação efetiva de cada um no sistema. O manual e a resolução não foram lidos (ver [Lacunas](#lacunas)).
- **Ementa (Anexo A):** Desenvolvimento Ágil de Produto I é certificadora, com ênfase em análise e design; o tema é escolhido pelo aluno, e o trabalho é feito "de forma autônoma, colaborativa e autorregulada". A ementa do II repete a estrutura, com ênfase no desenvolvimento ágil; o título que ela usa é "Projeto Final: implementação".

**Para o trilha:** na minha leitura, o TCC já tem os dois usos que o usuário descreveu, como no 1º período (seção 2.2), só que formalizados no PPC: o encontro semanal registrado e validado pelo orientador é acompanhamento de processo, e a prova de autoria individual é comprovação de quem fez o quê dentro da equipe. O versionamento em repositório remoto já é responsabilidade do aluno e já é acompanhado pelo professor, o que é o ambiente onde o trilha grava. É, das disciplinas do curso, a que tem mais pontos de encaixe com o trilha. **Interpretação**, a levar ao pedagogo; como os planos do 7º e do 8º não foram lidos, não se sabe se algum RA fala de uso de IA ou de decisão.

## 2. Os planos de ensino do 1º ao 3º período

Leitura dos RA, dos indicadores de desempenho e dos processos de avaliação. O texto dos PDFs foi extraído com `pdftotext` (instalado com o Git para Windows), só em arquivos temporários fora do repositório. Todos os achados são **institucionais** (nível E). Os planos são de 2024 a 2025; o arquivo citado é o da pasta do período.

### 2.1 "Autonomia" e "autorregulação" já aparecem nos RA desde o 1º período

| Período | Disciplina (arquivo) | Como aparece |
|---|---|---|
| 1º | Raciocínio Algorítmico (`EP-planoEnsino-RaciocinioAlgoritmico.pdf`, `PlanoEnsinoRA 2024-1_Divisão_P2-2.pdf`) | RA1: projetar solução algorítmica com pensamento computacional "de forma autônoma"; outro RA cita resolver problemas de baixa complexidade "com autorregulação" |
| 1º | Resolução de Problemas com Lógica Matemática (`PE_RPLM-CC v2.pdf`) | RA1 e RA2 terminam em "com autorregulação, ética e atitude cooperativa" |
| 2º | Matemática Discreta (`MatematicaDiscretaAplicações2024-2.pdf`) | Os três RA terminam em "com autorregulação, ética e atitude cooperativa" |
| 2º | Programação Web (`Plano de Ensino - Programacão web_turma_b.pdf`; o PPC chama a disciplina web do 2º de Web Development: Front-End, e este plano inclui servidor e banco, então pode ser de outra turma ou curso) | Os três RA terminam em "com autonomia"; a ementa diz que ao final o aluno constrói websites "com autonomia e de modo colaborativo" |
| 3º | Experiência Criativa: Implementação (`Plano de Ensino - Experiência Criativa.pdf`) | RA1: implementar sistema para problema real "de forma colaborativa e autônoma"; RA2: projetar soluções "com autorregulação" |
| 3º | Web Development: HTML5 Canvas & Games (`Plano de Ensino - HTML 5.pdf`) | RA: implementar sistema "de forma colaborativa e autônoma"; ementa: construir aplicações "com autonomia e segurança" |
| 3º | Web Development: Framework (`Plano de Ensino - Web Framework.pdf`) | Ementa: construir aplicações web completas "com autonomia e de modo colaborativo" |

**O que os indicadores medem.** Nos planos lidos, "com autonomia" e "com autorregulação" são **qualificadores do RA**, não indicadores. Os indicadores de desempenho medem o ato técnico (analisa, elabora, codifica, formata, persiste). Exemplos:

- Raciocínio Algorítmico, RA1 "de forma autônoma": os indicadores são analisar o problema com pensamento computacional, elaborar a solução e **verificar se a solução está aderente ao problema** (ID1.1 a ID1.3). No RA2, um indicador é verificar se o programa atende aos requisitos (ID2.3).
- Programação Web (2º): um único indicador repete o qualificador, "elabora requisições síncronas e assíncronas para servidores web com autorregulação" (ID2.1), sem dizer como a autorregulação é observada.
- Experiência Criativa (3º), RA1 "colaborativa e autônoma": os indicadores são implementar a partir da especificação, usar boas práticas e **monitorar a execução do projeto** de forma ética e colaborativa (ID1.1 a ID1.3).

**Leitura deste bloco:**
1. **A autonomia é declarada desde o 1º período, mas não é operacionalizada.** Nenhum indicador lido descreve o que seria fazer "com autonomia" ou "com autorregulação", nem como isso muda entre o 1º e o 3º período. É uma lacuna que a régua "quem decide" poderia ocupar, mas também um alerta de alinhamento construtivo: se nenhuma disciplina ensina ou mede autonomia de forma explícita, a trilha não pode cobrá-la como se fosse um RA. Pode, no máximo, oferecer ao professor evidência para um qualificador que ele já escreveu.
2. **Verificar e monitorar já são indicadores desde o 1º período.** "Verifica se a solução está aderente ao problema" (1º), "verifica se o programa atende aos requisitos" (1º) e "monitora a execução do projeto" (3º) são indicadores de processo que um registro de prompts pode, em parte, evidenciar. Por exemplo: o aluno pede para conferir a solução contra o enunciado, ou corrige o rumo depois de testar. Esses indicadores são o ponto de partida mais seguro para critérios do nível 1, porque já existem e já são cobrados.

### 2.2 Avaliação de processo e de autoria já existe nos projetos

- **Experiência Criativa: Navegando (1º):** a avaliação formativa acontece no desenvolvimento do projeto (aprendizagem baseada em projetos), com feedback coletivo, por equipe e individual **a cada iteração**. Há **acompanhamento semanal da equipe**, que vale 20% de cada RA, e uma **avaliação somativa individual de comprovação de autoria** do projeto e dos artefatos técnicos (`Plano de Ensino - Experiência Criativa Navegando pelos Sistemas de Informação.pdf`, p. 4, quadro de alinhamento e Tabela 1).
- **Experiência Criativa: Implementação (3º):** nota por sprints (20%, 30% e 40%) mais defesa final (10%), com feedback formativo durante as aulas de implementação (`Plano de Ensino - Experiência Criativa.pdf`, quadro de alinhamento).
- **Planos de modelo comum (Raciocínio Algorítmico, Programação Web):** definem quatro tipos de avaliação: **diagnóstica**, **formativa** (feedback imediato do professor ou dos colegas), **somativa** (com avaliação por pares) e **devolutiva** (correção comentada uma ou duas semanas depois).
- **Resolução de Problemas com Lógica Matemática (1º):** usa avaliação por pares e um **protocolo de autocorreção** com gabarito como avaliação formativa (`PE_RPLM-CC v2.pdf`, quadro de alinhamento).

**Para o trilha:** "acompanhamento semanal da equipe" e "comprovação de autoria" são exatamente os dois usos que o usuário descreveu para o trilha: ver o processo e ver quem participou. Já existem como instrumentos nos projetos integradores do 1º período. O trilha não cria uma forma nova de avaliar: dá evidência a instrumentos que os professores já usam, hoje feitos por observação em sala e defesa oral.

### 2.3 Nenhum plano obrigatório do 1º ao 3º trata de trabalhar com IA

- A busca por "inteligência artificial", "IA", "ChatGPT", "Copilot", "LLM" e "generativa" nos planos do 1º ao 3º só encontrou IA como **tema** (o impacto da IA num texto de Filosofia, 2º; um livro sobre aplicações de IA na bibliografia de HTML5, 3º). Nenhum RA, indicador ou atividade menciona usar IA para programar.
- **Leitura deste bloco:** pelo alinhamento construtivo, até o 3º período nenhuma disciplina ensina a trabalhar com IA. O que a trilha pode olhar nesses períodos são os indicadores que já existem (analisar, verificar, monitorar, delimitar escopo), não "usar bem a IA".

### 2.4 Arquivos que não são do BSI ou estão fora do lugar

- `periodo-3/2025-1S-PUCPR-DFE-PlanoEnsino-v1.0.pdf` é de **Forense Computacional** (competências de cibersegurança), que não está no 3º período da matriz 2023 do BSI. *Atualização:* o portal do aluno confirma que Forense não está na grade obrigatória do BSI (seção 1.6). O usuário confirmou que foi cursada como **eletiva do BSI**.
- Alguns planos são compartilhados entre cursos e citam competências de outros cursos: Clínica de TIC lista competências de Ciência da Computação, Engenharia de Software e Sistemas de Informação; Segurança da Informação usa a redação da Engenharia de Software. A redação das competências também varia entre planos e não é idêntica à do PPC (por exemplo, "Construir produtos de software…" em vez de "Implementar sistemas de informação…"). A análise usa a ideia de cada competência, não a redação.

## 3. Os planos de ensino do 4º ao 6º período

Mesmo método da seção 2. Ficam de fora as eletivas guardadas na pasta do 6º período (AI-Assisted Python for Business Problem Solving e as duas versões de LGPD) e, onde há várias versões, valem as mais recentes: Análise e Design de Sistemas de Informação `_v4` e Especificação de Software `- v3`. Todos os achados são **institucionais** (nível E). Os planos do 5º e 6º são de 2026 e seguem um modelo novo do CrEAre ("Percursos Formativos"), com um "RA de recuperação" por disciplina.

### 3.1 Decidir e justificar aparece como RA a partir do 4º período

| Período | Disciplina (arquivo) | RA ou indicador que pede uma decisão do aluno |
|---|---|---|
| 4º | Métodos e Ferramentas de Engenharia de Software (`Plano de Ensino - Métodos e Ferramentas de Engenharia de Software.pdf`) | RA1: **selecionar o modelo de ciclo de vida mais adequado** ao contexto. Os outros RA: identificar requisitos, estimar, verificar e validar, identificar o papel dos modelos de qualidade. Todos os EC estão marcados como internalizados (I) |
| 4º | Back-End: Web Services (`Plano de Ensino - Back-End Web Services.pdf`) | RA2: **projetar novos serviços** com boas práticas e métricas de qualidade; mobiliza o EC B4 (planejar arquiteturas) |
| 4º | Database Performance Tuning (`Plano de Ensino - Database Performance Tuning.pdf`) | Rubrica de uma avaliação somativa: apresentação oral da equipe sobre **o processo e as decisões tomadas** |
| 5º | Desenvolvimento Ágil de Software (`Plano de Ensino - Desenvolvimento Ágil de Software.pdf`) | RA1: **selecionar o framework ágil mais adequado** ao contexto organizacional; RA3: elaborar backlog e plano de entregas |
| 5º | Resolução de Problemas Estruturados (`… (Atualizado).pdf`) | RA1: criar programas com listas "considerando a adequação ao problema" e os recursos, "de forma autônoma"; indicador: implementa listas "de forma autônoma" |
| 5º | Big Data (`Plano de Ensino - Big Data.pdf`) | RA1 e RA2 "de forma correta e autônoma"; indicador ID2.2: **seleciona ferramentas** de acordo com o cenário |
| 5º | Análise e Design de Sistemas de Informação (`PE_…_2026_1_v4.pdf`) | RA1: elaborar a especificação do projeto "de forma autorregulada"; indicador ID1.3: **delimita o escopo** a partir de problemas do domínio |
| 5º | Experiência Criativa: Projetando (`Plano Ensino - Experiencia Criativa Projetando.pdf`) | RA1: propor soluções "com autorregulação"; indicadores: usa um processo de desenvolvimento em equipe "de maneira consciente" (ID1.3) e monitora a execução do projeto (ID1.4) |
| 6º | Design Patterns (`2026_plano de ensino - Design Patterns.pdf`) | RA1: avaliar e estruturar arquiteturas "considerando decisões técnicas"; indicador IA1.1: **avalia e justifica tecnicamente decisões arquiteturais**, com base em prós e contras e princípios de engenharia de software. RA2: aplicar padrões "de forma crítica e contextualizada" |
| 6º | Especificação de Software (`BSI_PE_Especificacao de Software_2026_2 - v3.pdf`) | RA1: analisar o contexto e traduzir necessidades de negócio em especificação clara e consistente; RA2 inclui **técnicas de verificação** dos modelos |

**Leitura deste bloco:**
1. **Existe, no papel, uma progressão de decisão, mas por disciplina, não por período.** No 1º ao 3º, os RA pedem executar e verificar (projetar a solução algorítmica, codificar, conferir se atende). No 4º e 5º aparecem RA de **escolha entre alternativas** (ciclo de vida, framework ágil, ferramenta). No 6º, Design Patterns pede **justificar decisões arquiteturais com prós e contras**. Isso combina com a intuição do usuário (no 6º o aluno deve decidir a arquitetura), e o indicador IA1.1 de Design Patterns é a âncora mais forte encontrada para a ponta alta da régua.
2. **A progressão não é contínua nem garantida.** Disciplinas do mesmo período variam muito: no 6º, Mobile Development: Framework pede "conhecer" e "aplicar componentes"; no 5º, iOS pede o mesmo. A régua por período, se existir, tem que ser lida **por disciplina e por RA**, não pelo número do período. Isso pesa contra uma régua única "1º ao 8º".
3. **Até o 6º, "de forma autônoma" ainda aparece só como qualificador**, com raras exceções (Resolução de Problemas Estruturados e Big Data põem "de forma autônoma" num indicador, sem dizer como observar).
4. **Nenhum RA ou indicador obrigatório do 4º ao 6º trata de trabalhar com IA.** A única menção a IA como prática é uma atividade extraclasse (TDE) chamada "AI Driven Development" no fim do cronograma de Design Patterns (6º), sem RA associado. O que os planos de 2026 trazem é uma **política de uso**, não um ensino (seção 3.3).

### 3.2 Avaliação de processo e de autoria nos projetos do 5º

- Experiência Criativa: Projetando (5º) tem avaliações formativas por "Projeto Critique", "Sprint Review" e feedback em aula. **A recuperação é feita com prova de autoria** do trabalho da disciplina.
- Design Patterns (6º): avaliação baseada em projeto; a recuperação é feita "aplicando objetivos adicionais no projeto, ao longo do semestre".

### 3.3 A política de uso de IA generativa nos planos de 2026

Os planos de 2026 (5º e 6º período) trazem uma seção padrão, "Orientações para uso de Inteligência Artificial Generativa (IAGen)". Ela cita a **Resolução CONSUN 274/2024** e diz, em paráfrase:

- O uso de IA generativa segue orientações explícitas do professor, que diz **quando, se e de que forma** ela pode ser usada.
- O estudante que usar IA deve **declarar o uso** nos materiais, com uma declaração padrão: tipo de conteúdo, ferramenta e versão, motivos, e que revisou o conteúdo e assume a responsabilidade (por exemplo, `PE_Analise e Design de Sistemas de Informacao_2026_1_v4.pdf`, seção 7.1).
- Há um link para "Diretrizes para uso de IA na PUCPR". O documento foi lido depois (abaixo).

**O que a resolução diz.** Fonte: PUCPR, Conselho Universitário. **Resolução nº 274/2024 – CONSUN**: aprova, *ad referendum*, as Diretrizes para uso da Inteligência Artificial – IA na PUCPR, a partir do 2º semestre de 2024. Curitiba, 21 ago. 2024. 8 p. <https://static.pucpr.br/pucpr/2024/08/consun_diretrizes-para-uso-da-ia-na-pucpr-docx.pdf> Lido o texto completo, extraído do PDF público.

- **Que documento é.** É a própria Resolução 274/2024, não um texto que a acompanha. A p. 1 traz a resolução assinada pelo presidente do Conselho Universitário, que aprova as diretrizes *ad referendum* do CONSUN e as põe em vigor na data. As p. 2 a 8 são o anexo, "Diretrizes para uso da Inteligência Artificial – IA na PUCPR", de agosto de 2024, preparado pelo Observatório de Inteligência Artificial no Ensino Superior da PUCPR (OIAES). As páginas citadas abaixo são as do rodapé. **Institucional.**
- **O próprio texto se diz preliminar.** Ele oferece "orientações preliminares", com possibilidade de mudança pelo diálogo com a comunidade acadêmica (Apresentação, p. 5).
- **Sete critérios para escolher e usar ferramentas de IA** (seção 1, p. 6): transparência, rastreabilidade, inclusão, responsabilidade, não discriminação, segurança e privacidade, e centralidade do ser humano. "Rastreabilidade", aqui, quer dizer que **a ferramenta informa as fontes** do conteúdo que gera. Não trata de registrar o uso que a pessoa faz da ferramenta e não serve de apoio direto ao trilha.
- **Quem produz conteúdo com IA** assume a responsabilidade, revisa o que a IA gerou, não lista a IA como coautora e declara o uso com uma declaração padrão: tipo de conteúdo, ferramenta e versão, motivos, e que revisou e assume a responsabilidade (seção 2, itens I, IV, V e IX, p. 6–7). A seção 3.1 estende isso a professores e alunos e cita **códigos computacionais** entre os produtos (p. 7).
- **Cabe ao professor** (seção 3.2, p. 7), em paráfrase:
  - decidir em que circunstâncias a IA pode ou deve ser usada, considerando os resultados de aprendizagem, as atividades e a avaliação, com autonomia docente (I);
  - orientar os alunos sobre critérios e motivos (II);
  - **repensar as avaliações para que o desempenho do aluno não seja mascarado pelo uso de IA** (III);
  - fixar as consequências do uso inadequado, como anular ou reduzir a nota, e **declará-las no plano de ensino** (V).
- **Cabe ao aluno** (seção 3.3, p. 7–8), em paráfrase:
  - seguir a orientação do professor, inclusive nas avaliações formativas e somativas (I);
  - sem orientação explícita, perguntar ao professor antes de usar (II);
  - usar com ética e honestidade e declarar o uso (III);
  - revisar o resultado com senso crítico (IV);
  - zelar pelo próprio desenvolvimento intelectual e não usar a IA em lugar dos "esforços imprescindíveis ao processo de aprendizagem" (V).
  - O uso indevido "se caracteriza como utilização de meio ilícito, passível de sanção disciplinar" (VI).
- **O que a resolução não trata:** registrar, monitorar ou ler o uso de IA dos alunos, detectores de IA, e o que conta como evidência de uso indevido. A LGPD aparece entre os marcos a respeitar (seção 1, p. 5) e, na pesquisa, ao inserir dados em ferramentas de IA (seção 4, III, p. 8).

**Para o trilha:**
- A seção 3.2, III, pede ao professor exatamente o problema que o trilha quer ajudar a resolver: uma avaliação em que o desempenho não fique mascarado pela IA. **Institucional** (o pedido); o trilha ser uma resposta é **opinião**.
- A declaração padrão é feita à mão e diz ferramenta, versão e motivo. A trilha registra a ferramenta e o que foi pedido, mas não o motivo declarado. Na melhor hipótese, ela acompanha a declaração; não a substitui. **Opinião.**
- Numa disciplina que proíbe IA, uma trilha que mostre uso é evidência de "meio ilícito, passível de sanção disciplinar". O peso ético do uso como prova de infração (B07, seção 5) fica maior: passa a ser processo disciplinar, não só nota. **Institucional** (a sanção); a consequência para o trilha é **opinião**.

Cada professor completa a política. Nos planos lidos:

| Período | Disciplina | O que o plano diz sobre IA |
|---|---|---|
| 4º | Performance em Sistemas Ciber-Físicos | Proíbe qualquer tipo de IA para resolver os problemas da disciplina; o uso zera a atividade |
| 5º | Desenvolvimento Ágil de Software | Proíbe IA generativa; casos pontuais são orientados em sala |
| 5º | Experiência Criativa: Projetando | Permite IA para criar *assets* (imagens, sons); **proíbe que a IA construa o código-fonte**, e diz que isso será aferido por defesas e testes de autoria individuais |
| 5º e 6º | Análise e Design, Big Data, iOS, Resolução de Problemas Estruturados, Design Patterns, Especificação de Software, Data Analytics, Mobile Development: Framework | Só o texto padrão, sem regra própria da disciplina |
| 7º (cursada no 6º, em turma de CC) | DevOps | Permite IA como apoio ao projeto, com condições |

Os planos do 1º ao 4º período, mais antigos (2024 e 2025), não têm a seção padrão; só Performance em Sistemas Ciber-Físicos (4º) tem uma regra própria. Tudo aqui é **institucional**.

**Leitura deste bloco:**
1. **A IA não é ensinada, mas é regulada.** A PUCPR já trata o uso de IA como coisa que o professor libera, limita ou proíbe por disciplina, e pede declaração do aluno. Isso muda o enquadramento do trilha: em muitas disciplinas, a pergunta do professor não é "o aluno usou bem a IA?", e sim "o uso respeitou a regra da disciplina?".
2. **A declaração padrão é um registro manual do que o trilha registra automaticamente.** Ferramenta, motivo e revisão são o que a declaração pede; o trilha grava o que foi pedido à ferramenta. Vale perguntar ao pedagogo se a trilha poderia substituir ou acompanhar a declaração.
3. **Cuidado ético sério para o B07.** Numa disciplina que proíbe IA, a trilha vira prova de infração. A trilha passa a ser instrumento disciplinar, o que muda a relação do aluno com o registro, e faz o efeito de ser observado e o incentivo a desligar a gravação pesarem muito mais.
4. **Experiência Criativa: Projetando (5º) proíbe a IA de escrever o código e confere isso por defesa e teste de autoria.** É o mesmo problema que o trilha quer ajudar a resolver, com a regra oposta à premissa do trilha, que parte do princípio de que a IA foi usada ([escopo.md](../escopo.md)). Os projetos integradores, que a seção 1.6 apontou como primeiro uso natural do trilha, podem ser justamente os que proíbem IA no código.

### 3.4 Outros planos fora do lugar

- `periodo-6/Plano de Ensino DevOps 2026.2T8B.pdf` traz o cabeçalho de **Ciência da Computação**, mas DevOps **é disciplina do BSI**, do 7º período (seção 1.6). O usuário a cursou adiantada, numa turma de CC. O plano é o da turma de CC e serve de evidência da disciplina DevOps do BSI, com essa ressalva.
- `periodo-4/Plano de Ensino - Governanca de Ciberseguranca.pdf` e `periodo-3/2025-1S-PUCPR-DFE-PlanoEnsino-v1.0.pdf` (Forense) são do **Bacharelado em Cibersegurança** e não estão na grade obrigatória do BSI (portal do aluno, seção 1.6). O usuário as cursou como **eletivas do BSI**. Os planos servem de evidência do BSI como eletivas, com a ressalva de que são do curso de Cibersegurança.

## 4. Alinhamento construtivo segundo Biggs

**Fonte lida:** Biggs, J. (2014). *Constructive alignment in university teaching*. HERDSA Review of Higher Education, 1 (julho de 2014), 5–22. <https://herdsa.org.au/herdsa-review-higher-education-vol-1/5-22>. Texto completo lido no PDF de acesso aberto em <https://www.tru.ca/__shared/assets/herdsa33493.pdf>. As páginas citadas são as do rodapé do PDF. Revisão do próprio autor do conceito: **teórico**, com um resumo de estudos empíricos de outros autores (evidência de **segunda mão**, não conferida na fonte original).

**Fonte lida na releitura:** Biggs, J. (1996). Enhancing teaching through constructive alignment. *Higher Education*, 32, 347–364. <https://doi.org/10.1007/BF00138871>. **Texto completo**, lido em 2026-12-15 no PDF da Springer pela CAPES (acesso CAFe). Artigo original do conceito: **teórico**, com o relato de uma disciplina do próprio autor (**C**).

- **O sistema inteiro, não um componente bom (p. 350):** ensino é um sistema; se a avaliação cobra nível cognitivo mais baixo que os objetivos, o sistema se equilibra embaixo, puxado pela avaliação. Melhorar o ensino pede mexer no sistema, não só acrescentar componentes "bons".
- **SOLO (p. 351–352):** cinco níveis de entendimento, do pré-estrutural ao abstrato estendido, que inclui voltar o conhecimento para si mesmo (metacognição). Os objetivos da disciplina viram uma hierarquia de "desempenhos de entendimento" com verbos, e a hierarquia vira a escala de notas: a nota é o nível mais alto que o aluno demonstra (p. 352–353).
- **Diário como atividade e como avaliação (p. 355):** na disciplina do relato, o diário registrava incidentes críticos e a reflexão sobre eles, e entrava na avaliação.
- **Somar pontos premia listar (p. 356–357):** correção analítica, que soma pontos por item mencionado, deu a maior nota a uma aluna que listou fatos sem responder à pergunta. Tratar o conhecimento como unidades certas ou erradas que se somam é, nas palavras dele, uma epistemologia bizarra.
- **O professor não prevê tudo o que o aluno constrói (p. 357–358):** daí o portfólio, em que o aluno escolhe parte da evidência e justifica a escolha, com autoavaliação e avaliação por colegas.
- **Resultado relatado (p. 359):** de 82 alunos, 37% atingiram o critério do nível mais alto e 40% o seguinte. **Relato do autor**, numa disciplina dele, sem grupo de comparação.
- **Pressão institucional (p. 361):** o modelo gerencial, com turmas maiores, notas em porcentagem e curva normal, desestimula a avaliação qualitativa por critério.

O que Biggs (2014) diz, em paráfrase:

- **Definição.** Alinhamento construtivo é um desenho de ensino em que o que o aluno deve aprender, e **como ele deve expressar isso**, é definido antes do ensino; as atividades e a avaliação são desenhadas para esses resultados (p. 5–6). "Construtivo" vem do construtivismo: o conhecimento se constrói pela atividade do aluno. "Alinhamento" quer dizer que ensino e avaliação se alinham aos resultados pretendidos (p. 9). **Teórico.**
- **O verbo é o elo.** Cada resultado pretendido usa um verbo (no máximo dois); as atividades de ensino fazem o aluno exercer esse verbo, e a tarefa de avaliação contém o mesmo verbo (p. 8–9). Verbos de nível alto (levantar hipóteses, refletir, aplicar a problemas novos) pedem tarefas abertas, que admitem resultados não previstos (p. 9). **Teórico.**
- **Avaliação holística na somativa, analítica na formativa.** A somativa julga o desempenho inteiro contra rubricas públicas, não soma pontos de partes; a avaliação analítica serve para a formativa, para mostrar ao aluno onde está fraco (p. 8). **Opinião do autor.** A avaliação é por critério, não por curva normal; Biggs relata uma implantação que falhou porque a instituição exigia notas na curva (p. 6 e 10). **Relato do autor.**
- **Portfólio e evidência trazida pelo aluno.** A ideia nasceu numa disciplina em que os alunos montavam um portfólio de exemplos de como a psicologia melhorou sua prática docente, com diário reflexivo entre as atividades (p. 7–8). Biggs defende tarefas em que o aluno **apresenta a própria evidência** de que atingiu os critérios, como portfólios (p. 12). **Relato de experiência e opinião do autor**, sem dados.
- **Evidência empírica que ele resume (segunda mão).** Estudos de outros autores relatam resultados de nível mais alto, aumento de notas e de engajamento, e mais **abordagem profunda** de aprendizagem em disciplinas alinhadas (Wang et al., 2013, *Assessment & Evaluation in Higher Education*, 38(4)); também relatam mais carga de trabalho para professores e alunos (Hoddinott, 2000) (p. 12–14). Biggs diz que faltam estudos controlados maiores, inclusive sobre metacognição e aprendizagem independente (p. 14). **Não conferido nas fontes originais.**

**Para o trilha:**
1. **Um critério de leitura da trilha alinhado é um verbo que já está num RA da disciplina.** Os verbos que o B01 encontrou e que um registro de prompts pode evidenciar em parte são: delimitar escopo, verificar (se a solução atende ao problema ou aos requisitos), monitorar a execução do projeto, selecionar a alternativa mais adequada e justificar decisões técnicas. "Usar bem a IA" não é verbo de nenhum RA obrigatório até o 6º período.
2. **Biggs pede julgamento holístico contra rubrica, não contagem.** Isso sustenta, com uma fonte, a regra que o usuário já tinha: contagem de prompts não mede debate.
3. **A ideia de o aluno apresentar a própria evidência** sugere um uso que o trilha ainda não prevê: o aluno apontar, na própria trilha, os trechos que mostram um RA (por exemplo, onde justificou uma decisão). A ideia fica registrada para a síntese (B09), sem decisão. Biggs (1996, p. 358–359) mostra o mesmo mecanismo no portfólio: o aluno escolhe a evidência e justifica a escolha.
4. **Um componente bom não muda o sistema sozinho.** Pela lógica de Biggs (1996, p. 350), uma ferramenta acrescentada a uma disciplina cuja avaliação não cobra aquilo tende a ser ignorada. Na minha leitura, o trilha pesa mais onde um RA da disciplina já pede o que a trilha mostra. **Interpretação.**

## 5. Síntese do bloco

1. **O PPC já avalia processo, por princípio.** A avaliação é declarada formativa e processual, com feedback ao longo do semestre, indicadores de desempenho observados durante a tarefa ("checkpoints") e rubricas usadas também em autoavaliação. A trilha de prompts entra como mais um instrumento dentro desse modelo, não como um modelo novo.
2. **O alinhamento construtivo limita o que a trilha pode cobrar.** O que vale é o verbo do RA e os indicadores de cada disciplina. Até o 6º período, nenhum RA obrigatório ensina a trabalhar com IA; o que existe é uma **política de uso** (Resolução CONSUN 274/2024), com declaração obrigatória, que o professor completa e que em várias disciplinas proíbe a IA, inclusive no código de um projeto integrador (seção 3.3). Os indicadores que um registro de prompts pode evidenciar já existem: delimitar escopo, verificar, monitorar, selecionar a alternativa adequada e justificar decisões.
3. **Autonomia e autorregulação são declaradas desde o 1º período, mas quase nunca operacionalizadas.** São qualificadores de RA, sem indicador que diga como observá-las. É a lacuna que a régua "quem decide" ocuparia, e também um risco: cobrar autonomia que nenhuma disciplina ensina ou mede explicitamente fere o alinhamento.
4. **A progressão de decisão existe por disciplina, não por período.** Executar e verificar (1º ao 3º), escolher entre alternativas (4º e 5º), justificar decisões arquiteturais (Design Patterns, 6º). Disciplinas do mesmo período variam muito. A régua deve ser lida por disciplina e RA, começando pelos projetos integradores (Experiências Criativas e Projetos Finais).
5. **Acompanhamento de processo e comprovação de autoria já existem nos projetos integradores** (acompanhamento semanal, prova de autoria, defesa), e no TCC estão escritos no próprio PPC (seção 1.8). São os dois usos que o usuário descreveu para o trilha; o trilha daria evidência a instrumentos que hoje dependem de observação e defesa oral.

## Lacunas

- **A Resolução CONSUN 274/2024**, com as Diretrizes de IA da PUCPR em anexo, foi lida depois, no PDF público (seção 3.3). O **Código Humanitas** (agosto de 2026) não foi lido: o texto integral exige cadastro e aceite de termo, e a página pública mostra um texto para colar numa IA, não uma política de avaliação (B02, seção 3.4).
- **Planos do 7º e 8º período (lacuna aberta, a rever a partir de março de 2027).** Não estão disponíveis; o usuário só terá acesso a eles a partir de março de 2027. O Anexo A do PPC traz as ementas, e a seção 1.11 descreve o TCC (seção 1.8 deste bloco), mas nenhum dos dois traz RA nem indicadores de desempenho. Por isso, os Projetos Finais (Desenvolvimento Ágil de Produto I e II), que são certificadores e o caso mais provável de uso do trilha, continuam sem análise de RA, e as demais disciplinas do 7º e do 8º também. Quando os planos chegarem: ler RA, indicadores e avaliação, como nas seções 2 e 3, e rever a seção 1.8 deste bloco e os confrontos C16 e C21 do [B09](bloco-09-sintese.md).
- **Manual do TCC do BSI e Resolução nº 594/2023 – CONSUN:** citados pelo PPC (seção 1.11) como onde estão as regras de avaliação do TCC, inclusive a prova de autoria. Não estão na pasta e não foram lidos.
- **Figuras do PPC em imagem** (mapa de competências, matriz por competência, contínuo da aprendizagem ativa, relação de eletivas): não lidas. O mapa de competências diria **onde cada EC é internalizado e onde é mobilizado**, o que é essencial para a régua. Pedir o mapa ao pedagogo ou à coordenação.
- **Fink (2003) e Krathwohl (2002):** só citados pelo PPC; a leitura fica para o B03. A referência de Krathwohl foi conferida: *Theory Into Practice*, 41(4), 212–218, <https://doi.org/10.1207/s15430421tip4104_2>.
- **Os estudos empíricos que Biggs (2014) resume** não foram conferidos na fonte original. Se a síntese precisar de evidência de que alinhamento construtivo funciona, conferir Wang et al. (2013) no B02.
- **Nada foi buscado em SciELO ou SBC** neste bloco: era um bloco de fontes locais. A literatura brasileira sobre alinhamento construtivo e ensino por competências (Scallon é a referência da PUCPR) fica para o B02.

## Paywall a recuperar

| Trabalho | Por que importa | Prioridade |
|---|---|---|
| Nenhum pendente neste bloco | Biggs (1996) foi lido em 2026-12-15 pela CAPES | — |

## Fontes lidas

| Referência | Nível | Acesso | O que serviu |
|---|---|---|---|
| PUCPR. Projeto Pedagógico do Curso de Bacharelado em Sistemas de Informação, matriz 2023 (versão de 02/08/2024). Arquivo local | E | Completo (texto; figuras não) | Modelo de competências, RA, alinhamento construtivo, avaliação formativa e somativa, matriz curricular, TCC (seção 1.11) |
| PUCPR. Planos de ensino das pastas do 1º ao 6º período (2024 a 2026), sem as versões antigas e sem as eletivas. Arquivos locais; lidas as seções de RA, indicadores e avaliação | E | Completo (texto extraído) | RA e indicadores por período; autonomia, decisão, autoria, uso de IA |
| PUCPR, Conselho Universitário. **Resolução nº 274/2024 – CONSUN**: aprova, *ad referendum*, as Diretrizes para uso da Inteligência Artificial – IA na PUCPR, a partir do 2º semestre de 2024. Curitiba, 21 ago. 2024. 8 p. <https://static.pucpr.br/pucpr/2024/08/consun_diretrizes-para-uso-da-ia-na-pucpr-docx.pdf> | E | Completo | Política de uso de IA: deveres do professor e do aluno, declaração padrão, sanção |
| Biggs, J. (2014). Constructive alignment in university teaching. *HERDSA Review of Higher Education*, 1, 5–22 | C (revisão do autor, com resumo de estudos empíricos) | Completo | Definição, papel do verbo, avaliação holística, portfólio |
| Biggs, J. (1996). Enhancing teaching through constructive alignment. *Higher Education*, 32, 347–364 | C (teórico, com relato do autor) | Completo (Springer, pela CAPES) | Sistema inteiro; SOLO e escala de notas; somar pontos premia listar; portfólio com evidência escolhida pelo aluno |
| Krathwohl, D. R. (2002). A revision of Bloom's taxonomy: an overview. *Theory Into Practice*, 41(4), 212–218 | C | Só a referência conferida; a T&F não liberou o texto pela CAPES (2026-12-15) | Citada pelo PPC |

## Perguntas para o pedagogo

1. O contínuo da aprendizagem ativa (Figura 10 do PPC) é usado para planejar a progressão de autonomia entre os períodos? De onde ele vem?
2. As palavras "autônoma" (competência A) e "autorregulada" (competência B e EC A3) têm indicadores próprios em alguma disciplina, ou ficam implícitas?
3. Uma trilha de prompts poderia ser lida contra os indicadores de desempenho que o professor já tem, em vez de contra critérios novos? Em que disciplinas isso faria mais sentido?
4. Pedir que o aluno leia a própria trilha com a rubrica da disciplina (autoavaliação, como o NDE já recomenda) seria um uso formativo aceitável?
5. Em quais disciplinas o elemento "testar de forma autorregulada" (A3) é internalizado e em quais é só mobilizado?
6. "Com autonomia" e "com autorregulação" aparecem em RA desde o 1º período, mas nenhum indicador lido diz como observá-los. Existe uma orientação do NDE ou do CrEAre sobre como avaliar esses qualificadores?
7. O "acompanhamento semanal da equipe" e a "comprovação de autoria" das Experiências Criativas são feitos como? Que evidência o professor usa hoje?
8. Existe o mapa de competências do BSI com a marcação de onde cada elemento é internalizado e onde é mobilizado? (No PPC ele está só em imagem.)
9. "Selecionar a alternativa mais adequada" (4º e 5º) e "justificar decisões arquiteturais" (Design Patterns, 6º) são vistos pelo NDE como uma progressão planejada de autonomia de decisão, ou são RA independentes de cada disciplina?
10. Os planos do 7º e 8º período, principalmente dos Projetos Finais, têm RA sobre decisão e autonomia? (O usuário só terá acesso a eles a partir de março de 2027.)
11. Em disciplinas que proíbem IA (por exemplo, Desenvolvimento Ágil, ou o código em Experiência Criativa: Projetando), o trilha faz sentido? Ou o trilha só cabe onde o professor libera a IA?
12. A trilha de prompts poderia acompanhar ou substituir a declaração de uso de IA pedida pela Resolução CONSUN 274/2024?
13. No TCC, como é feita a prova de autoria individual, e o que o orientador registra no encontro semanal? O Manual do TCC do BSI pode ser compartilhado?

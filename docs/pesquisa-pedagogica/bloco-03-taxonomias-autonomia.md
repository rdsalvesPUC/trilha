# Bloco 03: taxonomias e autonomia de decisão

- **Pergunta:** P2 (taxonomia para descrever a autonomia de decisão por período, no eixo "quem decide, o aluno ou a IA").
- **Data:** 09/12/2026.
- **Situação:** completo. Leitura enxuta: dois textos completos (Shakiba e Chaffey, 2026; Fuller et al., 2007); o resto pelo resumo ou pelo registro, marcado em cada item. Em 2026-12-15, pela CAPES (acesso CAFe), foram lidos completos Parasuraman et al. (2000, IEEE) e Wood, Bruner e Ross (1976, Wiley).

## 1. Taxonomias cognitivas: Bloom revisada, Fink, SOLO e a de computação (checkpoint 1)

### 1.1 O que cada uma descreve

- **Bloom revisada.** Krathwohl, D. R. (2002). A revision of Bloom's taxonomy: an overview. *Theory Into Practice*, 41(4), 212–218. <https://doi.org/10.1207/s15430421tip4104_2>. **Registro** (texto não lido). É a taxonomia que o PPC cita. Pela descrição que Fuller et al. (2007) fazem dela (texto completo, seção 2.1.1), organiza objetivos numa **matriz de duas dimensões**: tipo de conhecimento (factual, conceitual, procedimental, metacognitivo) × processo cognitivo (lembrar, entender, aplicar, analisar, avaliar, criar). **Teórico.**
- **Fink.** Fink, L. D. (2003). *Creating significant learning experiences*. Jossey-Bass. **Não lido**; só fontes secundárias de centros de ensino (por exemplo, a descrição do próprio Fink hospedada pela Villanova). Seis dimensões **não hierárquicas** e interativas: conhecimento fundamental, aplicação, integração, dimensão humana, cuidado (*caring*) e **aprender a aprender**, que inclui tornar-se um aluno que se dirige sozinho (*self-directing learner*). **Teórico.**
- **SOLO.** Biggs, J. e Collis, K. (1982). *Evaluating the quality of learning: the SOLO taxonomy*. Academic Press. **Registro.** Classifica a **estrutura da resposta** do aluno (de pré-estrutural a abstrato estendido). Fuller et al. (2007) notam que a SOLO não descreve características do aluno, só do desempenho (p. 4 do PDF). **Teórico.**
- **SOLO aplicada a programação.** Lister, R., Simon, B., Thompson, E., Whalley, J. L. e Prasad, C. (2006). Not seeing the forest for the trees: novice programmers and the SOLO taxonomy. *ITiCSE '06*, 118–122. <https://doi.org/10.1145/1140124.1140157>. **Revisado (A), texto completo na releitura** (acesso livre na ACM). **Empírico, pequeno.**
  - **O que fazem (seções 2 a 4):** aplicam os níveis SOLO à **leitura de código**. O nível multiestrutural descreve o código linha a linha (vê as árvores); o relacional diz o que o código faz como um todo (vê a floresta).
  - **Especialistas × alunos:** oito professores resolveram em voz alta uma questão do grupo de Leeds; cinco deram resposta relacional, enquanto as transcrições dos alunos foram quase só multiestruturais (seção 3). Num "explique em português simples" de prova final, com 108 alunos de duas instituições, **um terço** deu resposta relacional, contra **sete de oito** professores; no quartil de cima, cerca de metade (seção 4.1, figura 3).
  - **A alternativa marcada não mostra o nível (p. 119):** numa questão de múltipla escolha, "não é possível" atribuir o nível SOLO só pela opção escolhida; foi preciso ouvir o raciocínio. Um aluno chega à resposta certa executando à mão, sem entender o propósito.
  - **SOLO não é sequência de desenvolvimento (p. 120):** os autores dizem que não defendem ensinar e testar na ordem crescente dos níveis, e que a SOLO "não é um modelo de desenvolvimento cognitivo"; defendem uma mistura de avaliações.
  - **Na visão deles (p. 122):** quem não consegue ler um trecho curto e descrevê-lo de forma relacional não está preparado para escrever código parecido. É opinião, que pedem para testar.
  - **Leitura para o trilha:**
    1. **O produto certo não mostra como se chegou a ele**, já em 2006 e sem IA. É a mesma razão do trilha para olhar o processo ([escopo, seção 1](../escopo.md#objetivo)). Aqui o processo foi visto por pensar em voz alta, não por registro.
    2. **A SOLO classifica texto que o aluno escreve**, então em princípio se aplicaria a um prompt em que o aluno explica o próprio código (descreve linha a linha ou diz o propósito). Na minha leitura é uma ligação possível; ninguém testou SOLO em prompts.
    3. **Cuidado com a régua por período (seção 4):** os próprios autores recusam usar os níveis SOLO como sequência. Se a régua usar SOLO, ela não pode ser lida como "1º período multiestrutural, 6º relacional".
    4. Como as outras taxonomias da seção 1, não diz **quem decidiu**.
- **Taxonomia de computação.** Fuller, U., Johnson, C. G., Ahoniemi, T. et al. (2007). Developing a computer science-specific learning taxonomy. *ACM SIGCSE Bulletin*, 39(4). <https://doi.org/10.1145/1345375.1345438>. **Texto completo** (cópia da Universidade de Kent; as páginas são as do PDF).
  - Dizem que Bloom e SOLO têm limitações em computação, porque **ler, depurar e escrever código são capacidades separáveis**: há alunos que leem, analisam e avaliam código mas não conseguem produzir, e alunos que produzem mas não conseguem depurar a própria solução (p. 12–13). **Opinião dos autores, com base em estudos citados.**
  - Propõem a **taxonomia matricial**: uma dimensão de **interpretar** (lembrar, entender, analisar, avaliar) e outra de **produzir** (aplicar, criar), percorridas de modo independente (seção 6.1, p. 12–13). **Teórico.**

### 1.2 Teste de encaixe no eixo "quem decide"

**Nenhuma das quatro descreve quem decide.** Todas classificam o nível cognitivo de uma tarefa, de um objetivo ou de um produto. A evidência mais direta disso vem de um estudo com prompts:

- **Shakiba, A. e Chaffey, T. (2026).** Who is doing the thinking? Characterising human agency in first-year students' AI interactions. arXiv 2611.04783. <https://arxiv.org/abs/2611.04783>. **Preprint, não revisado (D); texto completo.**
  - Os autores **começaram codificando os prompts com Bloom revisada** e abandonaram a tentativa: o rótulo de Bloom classifica o que a IA produziu, não o que o aluno contribuiu. O mesmo pedido pode ser um prompt de nível "criar" tanto quando o aluno já definiu quase todo o problema quanto quando só colou o enunciado (p. 1 e 3). **Empírico (relato do processo de codificação).**
  - Exemplo deles: um prompt muito específico do projeto pode ter **pouca agência**, quando o aluno cola o enunciado inteiro e pede à IA que resolva (p. 5). É exatamente o caso "colou o enunciado e mandou resolver" do trilha.

**Conclusão do checkpoint:** Bloom e Fink continuam úteis para o que o PPC já usa: dizer **o que** o RA pede (o verbo). Não servem para dizer **quem** fez. O eixo do trilha precisa de uma segunda escala, de agência ou de decisão. A dimensão "aprender a aprender" de Fink é a ligação natural com a autorregulação (B04), mas não é uma escala de autonomia.

## 2. Escalas de divisão de decisão entre pessoa e máquina (checkpoint 2)

### 2.1 Níveis de automação

- **Parasuraman, R., Sheridan, T. B. e Wickens, C. D. (2000).** A model for types and levels of human interaction with automation. *IEEE Transactions on Systems, Man, and Cybernetics, Part A*, 30(3), 286–297. <https://doi.org/10.1109/3468.844354>. **Texto completo** em 2026-12-15, no IEEE Xplore pela CAPES (acesso CAFe).
  - Dividem o que pode ser automatizado em quatro funções: **aquisição** de informação, **análise** de informação, **seleção de decisão e de ação**, e **implementação** da ação. Cada função pode ser automatizada num nível diferente, do manual ao automático (p. 287–289). **Teórico**, com exemplos de aviação e controle de tráfego aéreo; os autores dizem que o modelo é um guia qualitativo, não um método quantitativo (p. 294).
  - **Escala de decisão (p. 287 e 289):** a tabela de dez níveis vem de Sheridan. A tabela é imagem no PDF e não foi extraída; os níveis abaixo vêm do texto. No nível 2, o sistema oferece opções e o humano escolhe; no 4, sugere uma e o humano decide; no 6, executa se o humano não vetar a tempo. Um sistema que assume o controle do avião se o piloto não agir é dado como exemplo de nível 7 (p. 289).
  - **Custos da automação alta (p. 290–291):** perder a noção do que mudou quando outro agente faz a mudança; confiar demais e deixar de checar uma automação quase sempre certa; e perder a habilidade que a máquina passou a exercer. Os autores resumem isso como ficar "fora do circuito".
  - **Destacar sem filtrar (p. 288 e 292):** organizar e destacar a informação preserva o dado bruto; filtrar não preserva. Com automação imperfeita, recomendam que o operador continue vendo o dado bruto.
  - **A última chance de pegar o erro (p. 293):** se a decisão é muito automatizada, exigir uma ação consciente do humano para executá-la ajuda a pegar erros. Em estudos citados, aceitar com um único botão deixou passar mais erros do que digitar os dados.
  - **Leitura para o trilha:** o modelo separa o que o usuário mistura quando diz "a IA fez". Um aluno do 6º período pode deixar a IA **implementar** (escrever o código) e manter consigo a **seleção da decisão** (qual arquitetura, qual padrão). O eixo "quem decide" é a terceira função do modelo, não as outras. Assim, "a IA escreveu todo o código" não implica, por si, falta de autonomia.
  - **Mais leitura para o trilha (texto completo):** na minha leitura, a recomendação de destacar sem filtrar vale para o relatório do trilha, que pode apontar trechos da trilha sem esconder o resto. O custo de perder a habilidade é análogo ao receio do professor com a delegação total, mas o artigo trata de operadores de sistemas, não de aprendizes; a transferência é **analogia**. A última chance de pegar o erro lembra o aluno que aprova as edições de um agente sem lê-las, mas o trilha grava só as mensagens do aluno e não vê a aprovação.
- Sheridan e Verplank (1978), a escala original de dez níveis, não foi lida: o DTIC (ADA057655) estava em manutenção na releitura. Há uma descrição dela de segunda mão no metamodelo da seção 2.3 e em Parasuraman et al. (p. 287 e 289).

### 2.2 Uma taxonomia de agência no prompt

- **Shakiba e Chaffey (2026)**, o mesmo preprint da seção 1.2. Propõem a **HADT** (*Human Agency Depth Taxonomy*), que classifica **cada prompt** pela contribuição de engenharia do aluno, **independentemente da resposta da IA**, em três dimensões: largura de contexto, nível de abstração de engenharia e agência do aluno (p. 1 e 5–6). Seis níveis (p. 5–6, tabela 2):
  - **T0, delegar o problema:** o prompt repassa a tarefa sem contribuição do aluno, por exemplo colando o enunciado.
  - **T1, consultar conhecimento:** pergunta factual ou de "como faço" (definição, sintaxe, recurso de ferramenta).
  - **T2, pedir componentes:** pede um artefato local, nomeando o próprio componente; a IA ainda define o problema.
  - **T3, especificar restrições:** pede um artefato e fixa as restrições do sistema que ele deve respeitar.
  - **T4, analisar o sistema existente:** traz evidência do que o aluno construiu (um erro, uma saída) com uma hipótese, e pede à IA que diagnostique ou avalie. Um "conserta" ou "tenta de novo" sem evidência não conta.
  - **T5, explorar a arquitetura sob restrições:** o aluno enquadra alternativas e **guarda a decisão** para si.
  - **Regras de borda:** um prompt com várias partes recebe o nível mais alto sustentado pelo texto do aluno; anexo sozinho nunca sobe o nível (p. 5).
- **O estudo** (**empírico; preprint**): 962 prompts de 105 alunos, num primeiro semestre de engenharia de software da Universidade de Sydney com IA permitida, em diários de IA (*AI Journals*) semanais (p. 1 e 3).
  - Concordância entre dois codificadores em 261 prompts: 87,4%; kappa ponderado de 0,88 (p. 6). A maior parte das discordâncias foi entre T3 e T5.
  - **84,2% dos prompts** tinham alguma contribuição do aluno além da delegação; T0 foi 15,8% (p. 6–7).
  - **A agência acompanhou a fase do projeto**, não o aluno: só 32% da variação de nível estava entre alunos e 68% dentro do mesmo aluno (ICC = 0,32) (p. 1 e 7).
  - **Mais T0 nas semanas de entrega** (T0 em 19,8% dos prompts das semanas de entrega, 74 de 374, contra 13,3% nas demais), mas o efeito sumiu quando se controlou que os prompts estão agrupados por aluno (p. 7).
  - T3 (especificar restrições) foi raro em todas as semanas; os autores interpretam como **falta de conhecimento** do iniciante, não falta de instrução (p. 1). **Interpretação dos autores.**
  - O diário era uma tarefa obrigatória **sem nota**, e os alunos foram avisados de que ele **nunca** reduziria a nota, para incentivar a declaração honesta (p. 3). O estudo analisa **só os prompts**, não as respostas (p. 3).
- **Leitura para o trilha:**
  1. É a escala mais próxima do eixo "quem decide" que a pesquisa achou, e foi feita com prompts de alunos, sem a resposta da IA, que é o que o trilha grava.
  2. **A agência depende da fase do trabalho.** Uma régua que dê um número por aluno no semestre lê errado. A leitura tem que ser por fase (levantar requisitos, projetar, implementar, verificar).
  3. É um preprint, com uma turma, numa disciplina, com prompts declarados pelo aluno (não gravados automaticamente). Os números não se transferem; a estrutura da escala sim, como ponto de partida a validar.

### 2.3 Escalas de autonomia para IA agêntica (releitura)

Duas sementes do plano, lidas inteiras na releitura (2026-12-14). As duas descrevem **a autonomia da IA**, não a do aluno.

- **Yan, L. (2025).** From passive tool to socio-cognitive teammate: a conceptual framework for agentic AI in human-AI collaborative learning. arXiv 2508.14825. <https://arxiv.org/abs/2508.14825>. **Preprint (D), texto completo**; ensaio conceitual, sem dados próprios.
  - **O que propõe (seção 4):** o modelo APCP, com quatro níveis de agência **da IA** na aprendizagem colaborativa: instrumento adaptativo (a pessoa planeja e decide tudo; a IA executa o comando), assistente proativo (a IA sugere sem ser chamada; a pessoa tem o veto), colega de aprendizagem (agência dividida e negociada) e par colaborador (persona própria, discorda de propósito). A base é Vygotsky e a aprendizagem colaborativa com computador (CSCL), não a computação.
  - **IA agêntica × generativa (seção 3, tabela 1):** na generativa, o controle é da pessoa, pelo prompt; na agêntica, é "compartilhado ou da IA", porque o agente quebra o objetivo em subtarefas e age sozinho.
  - **Agenda (seção 6.3, p. 10–11):** pede interfaces que tornem explícita a divisão do trabalho cognitivo, para atribuir autoria quando um time humano–IA produz algo errado ou plagiado. É pedido de pesquisa, não achado.
  - Os exemplos de cada nível são estudos citados, alguns preprints; nenhum foi conferido aqui.
- **Hasan, M. M., Hasan, M. T., Zhang, Z., Kulonen, K., Kalliokoski, K., Christophe, F., Mikkonen, T. e Abrahamsson, P. (2026).** An autonomy-aware metamodel for human–AI collaboration in software engineering. arXiv 2609.06720. <https://arxiv.org/abs/2609.06720>. **Preprint (D), texto completo**; artigo de visão, de engenharia de software, sem alunos.
  - **O que propõe (seção 3.2):** a autonomia de um ator, humano ou IA, é **função da tarefa, do contexto e do padrão de colaboração**, não uma propriedade fixa. Ela se divide em quatro autoridades: **executar** a tarefa, **decompor** em subtarefas, **iniciar** tarefas sem gatilho externo e **reconfigurar** a colaboração. Daí cinco níveis, de AL0 (ferramenta passiva) a AL4 (orquestrador autônomo), alinhados por faixas à escala de Sheridan e Verplank (tabela 1).
  - **Validação:** só uma instanciação analítica numa ferramenta de requisitos com vários agentes (seção 4). Os próprios autores chamam o trabalho de visão.
  - **De segunda mão:** descreve a escala de Sheridan e Verplank (1978) de LA1, a pessoa decide e executa tudo, a LA10, o computador age sozinho e só informa se quiser (seção 3.2.2). É a única descrição da escala original que este bloco tem.
- **Leitura para o trilha:**
  1. **Nenhuma das duas mede o aluno.** O APCP serve ao professor que desenha o papel da IA na atividade; o metamodelo serve a quem desenha um processo de engenharia. O eixo "quem decide" do trilha olha o aluno, então nenhuma substitui a HADT (seção 2.2).
  2. **As quatro autoridades do metamodelo refinam a separação de Parasuraman (seção 2.1).** Na minha leitura, com um agente de código a pergunta deixa de ser só "quem decidiu e quem implementou" e passa a incluir **quem quebrou a tarefa** e **quem tomou a iniciativa**. Um aluno do 6º período pode delegar a execução e guardar a decomposição. Isso é hipótese a validar com o pedagogo, não achado.
  3. **Com IA agêntica, o prompt mostra menos da decisão.** Se o agente decompõe e inicia subtarefas sozinho (APCP, seção 3; metamodelo, AL3), a mensagem do aluno não diz o que o agente decidiu depois. Na minha leitura, isso reforça o que o B05 achou: a resposta e as ações da IA pesam para o nível 1 ([escopo, seção 1](../escopo.md#dois-níveis-de-acompanhamento)), e o MVP grava só a mensagem da pessoa ([escopo, seção 2](../escopo.md#mvp-010)).
  4. **"Autonomia depende da situação"** aparece aqui como tese e na HADT como dado (a agência varia mais dentro do aluno que entre alunos). As duas apontam para ler por fase, não dar um número por aluno.

## 3. Ajuda que diminui com a experiência (checkpoint 3)

- **Andaime.** Wood, D., Bruner, J. S. e Ross, G. (1976). The role of tutoring in problem solving. *Journal of Child Psychology and Psychiatry*, 17(2), 89–100. <https://doi.org/10.1111/j.1469-7610.1976.tb00381.x>. **Texto completo** em 2026-12-15, no PDF da Wiley pela CAPES (acesso CAFe). **Clássico (C):** observação de 30 crianças de 3, 4 e 5 anos, tutoradas por uma pesquisadora na montagem de uma pirâmide de blocos. Os autores dizem que descrevem, não testam hipótese (p. 91).
  - **Andaime (p. 90):** o tutor controla as partes da tarefa que o aprendiz ainda não alcança, para que ele se concentre nas que alcança. Condição: o aprendiz precisa **reconhecer** a solução antes de conseguir **produzi-la**; sem isso, não aproveita o feedback.
  - **Regra da tutora (p. 92):** deixar a criança fazer o máximo sozinha; instruir por palavras antes de intervir com a mão; o sucesso ou o fracasso define o próximo nível de ajuda.
  - **Reconhecer vem antes de produzir (p. 94):** as crianças de 3 anos montavam muito menos, mas distinguiam uma peça bem montada de uma mal montada tão bem quanto as de 4.
  - **A ajuda se retira (p. 95–96):** a tutora passa de atrair a criança para a tarefa (3 anos) a corrigir por palavras (4 anos) e a só confirmar (5 anos). As operações por intervenção sobem de 1,3 para 1,8 e 2,5.
  - **O meio do aprendizado é o mais difícil de ler (p. 96–97):** a tutora fugiu mais das regras com as crianças de 4 anos, cuja tentativa e erro era difícil de interpretar. Os autores conjecturam que o ensino individualizado, humano ou por máquina, seja mais difícil justamente nessa fase.
  - **Duas teorias (p. 97):** o tutor precisa de uma teoria da tarefa e de uma teoria do aprendiz.
  - **Seis funções (p. 98):** recrutar, reduzir os graus de liberdade, manter a direção, marcar o que é crítico, controlar a frustração e demonstrar. O maior risco é criar dependência do tutor.
  - **Leitura para o trilha (Wood, Bruner e Ross):** na minha leitura, tudo vale só por **analogia**: crianças pequenas, uma tarefa física e uma tutora humana. Três pontos tocam o trilha. A retirada da ajuda aparece como mais ação do aprendiz por intervenção, o que lembra o intervalo entre prompts (B09, C23), sem o trilha ver o que o aluno faz nesse intervalo. Aceitar a resposta da IA mostra, no máximo, que o aluno reconheceu uma solução, não que a produziria. E a fase do meio, a mais difícil de interpretar, reforça ler a trilha por fase, com um humano (B09, C5).
- **Aprendizagem cognitiva.** Collins, A., Brown, J. S. e Newman, S. E. (1987). *Cognitive apprenticeship: teaching the craft of reading, writing, and mathematics* (Technical Report n. 403). Center for the Study of Reading, University of Illinois. <https://www.ideals.illinois.edu/items/18043>. **Texto completo na releitura** (versão de relatório do capítulo publicado depois em Resnick, Org., 1989, *Knowing, learning, and instruction*, Erlbaum; as páginas abaixo são as do relatório). **Teórico**, construído a partir de três casos de ensino (ensino recíproco de leitura, facilitação da escrita, resolução de problemas de Schoenfeld).
  - **Tornar visível o que é interno (p. 4):** nas habilidades cognitivas, o professor "não tem acesso" aos processos do aluno, e o aluno não vê os do especialista; o método existe para trazer esses processos tácitos para fora.
  - **Seis métodos (p. 16–18):** modelagem, *coaching* e andaime são o núcleo; articulação e reflexão dão ao aluno acesso consciente às próprias estratégias; exploração visa a autonomia também em **formular os problemas**. O andaime é o professor **executar as partes da tarefa que o aluno ainda não dá conta**, com a intenção de que o aluno assuma o máximo possível o quanto antes; exige **diagnóstico preciso** do nível atual. A retirada (*fading*) remove o apoio aos poucos.
  - **Exploração como fim da retirada (p. 18):** não basta retirar a ajuda na solução; retira-se também na **definição do problema**.
  - **Reflexão por "replay" (p. 4 e 17):** comparar o próprio processo com o de um especialista, revendo o desempenho gravado em áudio, vídeo ou computador; muitas vezes um *replay* resumido, que destaca o que decidiu o resultado.
  - **Sequência (p. 18–19):** complexidade e diversidade crescentes, e **o global antes do local**: o aluno pode ser poupado do trabalho de baixo nível em que ainda não tem habilidade para se concentrar no raciocínio de alto nível, desde que construa o modelo do todo.
  - **Competição (p. 22):** para a comparação servir, compara-se **o processo, não o produto**, "e isso raramente é o caso".
  - **Leitura para o trilha:**
    1. **É a justificativa clássica mais direta para ler o processo** em vez do produto ([escopo, seção 1](../escopo.md#objetivo)): o professor não vê o processo cognitivo, e o método depende de vê-lo. O texto fala de ensinar, não de dar nota.
    2. **A IA ocupa o lugar do andaime, sem retirada nem diagnóstico.** Na definição de Collins et al., andaime é alguém executar a parte que o aluno ainda não faz, com diagnóstico e retirada planejada. Na minha leitura, a IA faz a primeira parte e não faz as outras duas por conta própria; o registro do trilha poderia ser a matéria do diagnóstico, se o professor o usar assim. É hipótese, não achado.
    3. **"Exploração" sustenta a ponta alta da régua** (seção 4): no fim da retirada, o aluno também formula o problema. Fica próximo do T5 da HADT e da autoridade de "decompor e iniciar" do metamodelo (seção 2.3). Continua sem IA no texto.
    4. **"O global antes do local"** sustenta, por analogia, deixar a IA executar o baixo nível se o aluno guarda o modelo do todo, como a separação decidir × implementar (seção 2.1). Mas, para os autores, é uma etapa da sequência, não o ponto de chegada.
    5. **O "replay" é um uso do registro voltado ao aluno**, não ao professor. O escopo põe o relatório nas mãos do professor ([escopo, seção 1](../escopo.md#o-que-o-professor-recebe)); se um dia a trajetória voltar ao aluno para comparação, Collins et al. dão o nome e a razão. O escopo hoje não trata disso.
- **Efeito de reversão da expertise.** Kalyuga, S., Ayres, P., Chandler, P. e Sweller, J. (2003). The expertise reversal effect. *Educational Psychologist*, 38(1), 23–31. <https://doi.org/10.1207/S15326985EP3801_4>. **Só resumo.** Técnicas de ensino muito eficazes para iniciantes podem perder a eficácia e até **prejudicar** alunos mais experientes. **Empírico de segunda mão** (artigo de síntese dos autores sobre seus experimentos de carga cognitiva).
- **Dreyfus** (modelo novato–especialista): não lido. Na releitura (2026-12-14), o relatório no DTIC (ADA084551) estava em manutenção, e o leitor automático recebeu 403; tentar de novo.

**Teste da inversão da régua.** A literatura sustenta, **por analogia**, a ideia do usuário de que perguntar muito é bom no 1º período e estranho no 6º:
- andaime e retirada gradual dizem que a ajuda deve diminuir conforme o aluno avança;
- a reversão da expertise diz que a ajuda que serve ao iniciante pode atrapalhar quem já sabe.

Collins et al. (1987), lido inteiro na releitura, dão a forma mais completa: a retirada termina na exploração, em que o aluno também define o problema.

**Cuidado:** nenhum desses trabalhos estudou IA nem pedidos de ajuda feitos pelo aluno. Eles falam de ajuda **dada pelo professor ou pelo material**. A transferência para "pedidos à IA" é uma interpretação deste bloco, não um achado.

## 4. Esboço: como descrever a autonomia esperada por período

Proposta de trabalho para a síntese (B09), **a validar com o pedagogo, nunca regra**. Combina duas escalas:

1. **O que o RA pede** (Bloom ou Fink, como o PPC já faz): o verbo da disciplina.
2. **Quem decide no prompt** (níveis da HADT, lidos como indício, e a função de "seleção de decisão" de Parasuraman et al.).

| Período | RA do BSI que ancoram (B01) | O que é esperado no registro | O que acende alerta |
|---|---|---|---|
| 1º ao 3º | Executar e verificar: projetar a solução algorítmica, codificar, verificar se atende aos requisitos | Muitas perguntas de conhecimento e pedidos de componentes (T1, T2) são normais e bons (andaime) | Delegar justamente a tarefa cujo verbo é o RA (T0 sobre o exercício avaliado) |
| 4º e 5º | Escolher entre alternativas: ciclo de vida, *framework* ágil, ferramenta; verificar e validar | Especificar restrições (T3) e diagnosticar com evidência do próprio sistema (T4) aparecem nas fases de projeto e teste | Pedir à IA que escolha sem dar critérios; "conserta" sem evidência |
| 6º | Justificar decisões arquiteturais com prós e contras (Design Patterns, IA1.1) | Enquadrar alternativas e guardar a decisão (T5); a IA pode implementar | A IA decide a arquitetura e o aluno só aceita |

Três regras de leitura que saem do bloco:
- **Ler por fase, não por aluno:** a agência muda com a fase do projeto dentro do mesmo aluno (Shakiba e Chaffey, 2026).
- **Separar decidir de implementar:** a IA escrever o código não é, sozinho, falta de autonomia (Parasuraman et al., 2000).
- **A régua sai dos RA de cada disciplina, não do número do período** (B01, seção 3.1).

## Decisões provisórias (a confirmar com o usuário)

1. **A HADT é a base do eixo de agência**, apesar de ser um preprint de 2026 com uma turma. Escolhida porque é a única escala achada que classifica prompts de alunos sem a resposta da IA. Se aparecer versão revisada, trocar a referência.
2. Fink, Dreyfus e Sheridan e Verplank **não foram lidos**; Bloom e Fink entram só como o vocabulário que o PPC já usa.

## Lacunas

- Nenhuma escala de autonomia **do aluno** foi achada além da HADT. As duas sementes lidas na releitura (APCP e o metamodelo, seção 2.3) descrevem a autonomia da IA.
- Nenhum estudo testou a inversão da régua com IA (mais perguntas no início, mais decisão no fim) em alunos de períodos diferentes.
- A HADT foi aplicada só no primeiro semestre; não se sabe como ela se distribui no 4º ou no 6º período.

## Paywall a recuperar

| Trabalho | Por que importa | Prioridade |
|---|---|---|
| Kalyuga et al. (2003), Educational Psychologist, <https://doi.org/10.1207/S15326985EP3801_4> | Sustenta a inversão da régua | Média |

## Fontes lidas

| Referência | Nível | Acesso | O que serviu |
|---|---|---|---|
| Shakiba e Chaffey (2026), arXiv 2611.04783 | D | Texto completo | Escala de agência por prompt; Bloom não serve; agência depende da fase |
| Lister et al. (2006), ITiCSE | A | Texto completo (releitura) | SOLO na leitura de código; a resposta certa não mostra o nível; SOLO não é sequência |
| Fuller et al. (2007), SIGCSE Bulletin | C | Texto completo | Taxonomia matricial (interpretar × produzir) |
| Krathwohl (2002), Theory Into Practice | C | Registro (descrição via Fuller et al.) | Bloom revisada, que o PPC usa |
| Fink (2003) | C | Fontes secundárias | Dimensão "aprender a aprender" |
| Parasuraman, Sheridan e Wickens (2000) | C | Texto completo (IEEE, pela CAPES) | Quatro funções; decidir × implementar; custos da automação alta; destacar sem filtrar |
| Wood, Bruner e Ross (1976) | C | Texto completo (Wiley, pela CAPES) | Andaime; reconhecer antes de produzir; retirada da ajuda; a fase do meio é a mais difícil de ler |
| Collins, Brown e Newman (1987), relatório técnico 403 | C | Texto completo (releitura) | Tornar visível o processo; andaime exige diagnóstico e retirada; exploração inclui formular o problema; comparar processos |
| Kalyuga et al. (2003) | B | Só resumo | Reversão da expertise |
| Yan (2025), arXiv 2508.14825 | D | Texto completo (releitura) | APCP: quatro níveis de agência da IA; controle na IA agêntica é compartilhado |
| Hasan et al. (2026), arXiv 2609.06720 | D | Texto completo (releitura) | Autonomia = executar, decompor, iniciar, reconfigurar; depende da situação |

## Perguntas para o pedagogo

1. O NDE vê "autonomia" como algo que cresce por período, ou como algo que cada disciplina define? Uma régua por período faz sentido para a PUCPR?
2. Uma escala de agência por prompt (delegar, consultar, pedir componente, especificar, diagnosticar, decidir) é legível para o professor? Que nome a PUCPR daria a esses níveis?
3. No 1º período, delegar à IA o próprio exercício avaliado é sempre problema, ou depende do RA?
4. Para o 6º período: deixar a IA implementar e guardar a decisão é aceitável, ou o professor espera que o aluno também escreva o código?

# Bloco 07: cuidados éticos ao avaliar alguém pelo registro do que faz

- **Pergunta:** P5 (e a subpergunta 4 do Ponto B).
- **Data:** 09/12/2026.
- **Situação:** completo. Na primeira rodada, quase tudo foi lido **só pelo resumo**. Na segunda repescagem, com a CAPES ativa, Slade e Prinsloo e Ifenthaler e Schumacher foram lidos completos ([B08, seções 6.1 e 6.5](bloco-08-repescagem.md#6-segunda-repescagem-com-a-capes-ativa)). Na releitura de 2026-12-15, foram lidos completos Drachsler e Greller, Tsai e Gašević, Selwyn, Prinsloo e Slade (2016 e 2017), McCambridge et al., a LGPD e o guia da ANPD. Depois, pela CAPES (acesso CAFe), foram lidos Pardo e Siemens e Kitto e Knight completos e Campbell em parte. Fox et al. ficou só no resumo: o APA PsycNET pede compra mesmo pela CAPES (2026-12-15). Os cuidados abaixo dizem o grau de certeza de cada um.

## 1. *Frameworks* de ética em *learning analytics* e percepção dos estudantes (checkpoint 1)

- **Slade, S. e Prinsloo, P. (2013).** Learning analytics: ethical issues and dilemmas. *American Behavioral Scientist*, 57(10), 1509–1528. <https://doi.org/10.1177/0002764213479366>. **Texto completo** na segunda repescagem ([B08, seção 6.1](bloco-08-repescagem.md#6-segunda-repescagem-com-a-capes-ativa)). Propõem seis princípios para orientar instituições de ensino superior: prática moral, aluno como agente, identidade temporária, sucesso multidimensional, transparência e o dever de usar os dados. Pedem também consentimento informado, prazo de validade para os dados e acesso do aluno ao que foi guardado sobre ele. Os trabalhos seguintes dos mesmos autores pedem que o aluno seja tratado como **agente** no uso dos próprios dados, decidindo de forma informada o que compartilha (Prinsloo e Slade, 2016, *Journal of Learning Analytics*, só o registro). **Teórico.**
- **Drachsler, H. e Greller, W. (2016).** Privacy and analytics: it's a DELICATE issue. A checklist for trusted learning analytics. *LAK '16*. <https://doi.org/10.1145/2883851.2883893>. **Texto completo** (releitura de 2026-12-15, no ACM DL; cito seções). **Consenso de especialistas (C)**, não estudo empírico. A lista saiu da literatura, da legislação europeia da época (Diretiva 95/46/CE) e de seis oficinas com mais de cem especialistas; um grupo do projeto LACE validou os agrupamentos (seção 5).
  - **A lista DELICATE (figura 1), oito pontos:**
    - *Determination*: por que usar *learning analytics*; que valor traz e que direitos têm os titulares dos dados.
    - *Explain*: que dados, para que fim, por quanto tempo e quem tem acesso.
    - *Legitimate*: por que se pode ter os dados; os dados que já existem não bastam?
    - *Involve*: envolver os interessados, dar acesso aos dados coletados e formar a equipe.
    - *Consent*: pedir consentimento antes da coleta, com perguntas claras e **possibilidade de sair sem consequências**.
    - *Anonymise*: anonimizar o quanto possível.
    - *Technical*: monitorar quem acessa, **pedir novo consentimento se a análise mudar** e guardar com segurança.
    - *External*: com fornecedor externo, contrato que diga as responsabilidades e que os dados **só sirvam ao serviço contratado**.
  - **Integridade contextual (seções 3.2 e 3.3):** dado coletado para um fim e reusado para outro fere a privacidade, mesmo com consentimento. Os autores citam os princípios da diretiva europeia: fim explícito, sem uso secundário, sem excesso e guardado só o tempo necessário.
  - **Anonimizar é difícil (seção 4.3):** trocar o nome por um código costuma ser só pseudonimização, e cruzar bases reidentifica. Sugerem dar prazo de validade aos dados.
  - **Medo de controle (seção 4.5):** o receio é que os dados sirvam contra quem foge do padrão e levem a mais conformidade. A resposta dos autores é declarar o fim, dizer por quanto tempo os dados ficam e como contestar. Também propõem usar a análise para **apoiar a decisão humana e a autorreflexão, não para cobrar resultados**: devolver ao aluno e deixar que ele decida se quer ajuda.
  - **Ética de pesquisa × uso rotineiro (seção 3.1):** a aprovação de um comitê de ética costuma ser exigida só para experimentos. Quando o sistema vira infraestrutura da instituição, vale a lei de proteção de dados.
  - **Leitura para o trilha (Drachsler e Greller):**
    1. ***Explain* já está meio respondido.** O setup mostra o que é gravado ([escopo, seção 5](../escopo.md#setup-inicial-o-mínimo)). O prazo já foi decidido: não há prazo, e a trilha fica no repositório do aluno enquanto ele não a apagar ([B08, seção 6.1](bloco-08-repescagem.md#6-segunda-repescagem-com-a-capes-ativa), decisão do usuário de 2026-12-09). Na minha leitura, ficam abertos **dizer isso ao aluno** e **quem mais lê**. A trilha sobe no repositório do trabalho ([escopo, seção 6](../escopo.md#6-entrega-dos-dados-para-acompanhamento)), então quem tem acesso ao repositório lê a trilha. O escopo também conta com isso como argumento: colegas do grupo podem ver como o aluno trabalha ([escopo, seção 5](../escopo.md#adoção-apresentação-e-incentivo)). Se o repositório for público, a trilha também é. O escopo já pensa nisso para o repositório do próprio trilha (ocultação de dados sensíveis), mas não diz nada sobre o repositório de um aluno.
    2. ***Legitimate* pesa a favor do escopo.** Gravar só as mensagens da pessoa, não as respostas da IA, é coletar menos. Na minha leitura, isso é um argumento de minimização a mais para a escolha, além do motivo do escopo (volume para o professor).
    3. **Sair sem consequências conflita com a ideia de nota pelo uso.** Se parte da nota depender de usar o trilha, quem não usa perde ponto. A ideia está fora do escopo de desenvolvimento e já tem o limite de 30% ([escopo, seção 5](../escopo.md#adoção-apresentação-e-incentivo)). Na minha leitura, é o ponto da lista em que o escopo mais se afasta da literatura de ética, e é pergunta para o pedagogo.
    4. **A trilha não deve mudar de fim sem novo consentimento.** Uma trilha gravada para a disciplina e reusada em pesquisa, em análise institucional ou para treinar um modelo muda de fim. Converge com a Resolução CNE/CP nº 1/2026 sobre dados para modelos de terceiros ([B02, seção 3.4](bloco-02-avaliacao-processo.md#34-normas-brasileiras)).
    5. ***External* entra na fase de acompanhamento.** Se a análise por IA rodar num provedor comercial, o contrato precisa dizer que a trilha só serve àquela análise.
    6. **Devolver ao aluno em vez de cobrar.** O argumento do escopo para os alunos ("o trilha é para você se avaliar") é a mesma recomendação dos autores. Converge com o B02 (seções 1.2 e 3.3).
- **Tsai, Y.-S. e Gašević, D. (2017).** Learning analytics in higher education: challenges and policies. A review of eight learning analytics policies. *LAK '17*, 233–242. <https://doi.org/10.1145/3027385.3027400>. **Texto completo** (releitura de 2026-12-15, no ACM DL; cito seções). **Revisão (B)** de 23 estudos empíricos sobre adoção e de oito políticas: quatro de organizações (Jisc, LACE, LEA's Box e a união nacional de estudantes britânica) e quatro de universidades (Nottingham Trent, Open University, Charles Sturt e Sydney).
  - **Seis desafios (seção 4.2):** falta de liderança; pouca participação de alunos e outros interessados; pouca abordagem pedagógica; pouca formação; pouca evidência de impacto; poucas políticas específicas.
  - **Uma política separa painel de avaliação (seção 5.3.1, tabela 5):** em Nottingham Trent, o painel do aluno deve abrir conversas, não substituí-las, e **não deve ser usado para avaliar**.
  - **Dever de agir (seção 5.3.1):** as políticas divergem. Na Open University, se os dados indicam que o aluno pode ser ajudado, a universidade **tem a responsabilidade de agir**. Em Charles Sturt, os dados **não são registro oficial nem criam obrigação de agir**.
  - **Sair da coleta (seção 5.5.3, tabela 13):** seis das oito políticas permitem sair. O LACE quer saída sem consequências. O Jisc exige que as consequências de sair sejam **explicadas antes**. Nottingham Trent não permite sair, porque o uso dos dados faz parte da matrícula.
  - **Limite do dado (seção 5.3.4, tabela 7):** seis das oito dizem que a análise não capta o processo de aprendizagem inteiro.
  - **O que falta (seções 6.2 e 6.3):** a comunicação é só de cima para baixo, sem canal de mão dupla. **Nenhuma** política diz o que o professor deve fazer, pedagogicamente, com o resultado da análise. Só uma (Sydney) prevê avaliar se a análise atinge o objetivo.
  - **Leitura para o trilha (Tsai e Gašević):**
    1. **Uma universidade já separou o painel da avaliação.** É um precedente institucional para o cuidado 5: dizer antes do semestre se a trilha é formativa, avaliativa ou as duas coisas. Uma política não é evidência de efeito.
    2. **Sair da coleta: o Jisc dá a posição do meio.** Se a ideia de nota pelo uso for adiante ([escopo, seção 5](../escopo.md#adoção-apresentação-e-incentivo)), na minha leitura o mínimo é dizer **antes** quanto o aluno perde se não usar. Isso fica entre o "sem consequências" do LACE (Drachsler e Greller) e o "sem saída" de Nottingham Trent.
    3. **Se o professor lê a trilha e vê um aluno travado, ele tem de agir?** As políticas divergem, e o escopo não trata disso. É pergunta para o pedagogo e para a PUCPR.
    4. **Falta o passo pedagógico.** O escopo diz o que o professor recebe (relatório, indícios, nunca nota; [escopo, seção 6](../escopo.md#6-entrega-dos-dados-para-acompanhamento)), não o que ele faz depois. Na minha leitura, é a lacuna que os autores apontam em todas as políticas, e a que o B02 (seção 1.2) também aponta.
- **Selwyn, N. (2019).** What's the problem with learning analytics? *Journal of Learning Analytics*, 6(3), 11–19. <https://doi.org/10.18608/jla.2019.63.3>. **Texto completo** (releitura de 2026-12-15, aberto; cito seções). **Ensaio crítico (C)**, de um autor de fora da área, que se apresenta como "amigo crítico". Não traz dados.
  - **Consequências (seção 3):**
    - o dado reduz a educação ao que se pode medir;
    - um indicador vira **medida direta** na cabeça de quem o lê, sobretudo em painéis e semáforos (3.1);
    - o sistema que diz apoiar a decisão humana acaba por **dirigi-la** (3.3);
    - o dado criado para apoiar migra para outros fins, de gestão ou de perfil (3.4);
    - o aluno passa a agir para **agradar o indicador** (3.5);
    - há quem "faz dados" e quem "tem dados feitos sobre si" (3.6).
  - **Valores (seção 4):** a fé no dado, a economia de dados (o aluno trabalha de graça gerando valor para o fornecedor) e a lógica de "empurrar" o comportamento, que pode infantilizar em vez de formar.
  - **O que propõe para o desenho (seção 5.1):**
    - transparência dos critérios ("caixa branca") e um responsável humano por cada decisão;
    - adesão ativa (*opt-in*) em vez de saída;
    - **direito de pausar** a coleta a qualquer momento;
    - **curadoria pelo aluno** do que o sistema diz sobre ele.
  - **Leitura para o trilha (Selwyn):**
    1. **Indício não pode virar medida no relatório.** O escopo pede um relatório para um humano ler, não números soltos, e "indícios, nunca nota" ([escopo, seções 2 e 6](../escopo.md#depois-do-mvp)). Na minha leitura, Selwyn adiciona um cuidado de forma: semáforos, pontuações-resumo e ordenações fazem o leitor tratar o indício como medida, mesmo que o texto diga o contrário.
    2. **Adesão e pausa já existem.** O escopo liga a gravação por projeto, com um comando do aluno ([escopo, seção 5](../escopo.md#gravação-por-projeto-decidido)): para quem roda o comando, é adesão ativa. O marcador é commitado, então um colega que clona o repositório com o trilha instalado grava sem rodar o comando ([arquitetura, seção 6](../arquitetura.md#6-captura-núcleo-adaptador-e-ligar-por-projeto)); para ele, a gravação é o padrão e o `desligar` é a saída. O comando `desligar` para a gravação só para quem o rodou, e `ligar` a retoma; o que já foi gravado fica ([arquitetura, seção 7](../arquitetura.md#7-comandos); [decisões, sessão 6](../decisoes.md#2026-12-08--sessão-6-adaptadores-e-empacotamento)). Na minha leitura, é a pausa que Selwyn propõe. O escopo não diz se desligar tem consequência na avaliação.
    3. **Curadoria pelo aluno × integridade do registro.** O aluno vê a trilha antes de entregar. Se puder editá-la, ganha o controle que Selwyn pede e perde a integridade que faltou à planilha editável de Scholl et al. ([B05, seção 2.2](bloco-05-estudos-empiricos-a.md#22-scholl-schiffner-e-kiesler-2024-protocolos-de-conversa-entregues-pelos-alunos)). O projeto já tem um meio-termo: o aluno pode ocultar um trecho que escapou, e a ocultação manual fica **registrada**, com data e hora ([arquitetura, seção 5](../arquitetura.md#5-dados-sensíveis-detecção-programática)). Na minha leitura, isso dá ao aluno controle sobre dado sensível, não sobre o que a trilha diz dele; a curadoria que Selwyn pede iria além disso.
    4. **A economia de dados pesa menos aqui.** A trilha fica no repositório do aluno e não alimenta um fornecedor do trilha. Os prompts, porém, já passam pelo provedor de IA que o aluno usa, fora do alcance do trilha.
- **Prinsloo, P. e Slade, S. (2016).** Student vulnerability, agency, and learning analytics: an exploration. *Journal of Learning Analytics*, 3(1), 159–182. <https://doi.org/10.18608/jla.2016.31.10>. **Texto completo** (releitura de 2026-12-15, aberto; cito páginas da revista). **Artigo conceitual (C)**, sem dados próprios além de uma análise de termos de uso de três plataformas de MOOC.
  - **Vulnerabilidade situacional (p. 162):** uma fase difícil do aluno (dinheiro, família) pode ser **fixada para sempre** por uma classificação de risco que ignora que a fase passa.
  - **Consentir não é prever (p. 170):** no momento de aceitar, ninguém consegue saber que dados serão produzidos nem como serão combinados depois. Por isso, aceitar ou recusar não basta.
  - **Integridade de contexto (p. 174, seção 5.2, a partir de Nissenbaum):** o que se compartilha num contexto não autoriza o uso em outro. Juntar fontes de origens diferentes quebra essa integridade.
  - **Termos de uso de MOOCs (p. 172):** longos demais para serem lidos; nenhum dos três permitia sair da coleta; um deles declarava ser dono das postagens dos alunos para sempre.
  - **O que propõem (seção 5):**
    - termos em linguagem clara: o que se coleta, para quê, com quem se compartilha (p. 173);
    - o aluno poder **verificar, corrigir e dar contexto** aos próprios dados (p. 173 e 175);
    - um ouvidor neutro para as disputas (p. 174);
    - dizer o que fica guardado **depois que o aluno sai** da instituição, e permitir rever o consentimento (seção 5.6, p. 176);
    - trocar o "eu quantificado" (cliques, *logins*, tempo) pelo **"eu qualificado"**: dado com contexto e narrativa, interpretado junto com o aluno (seção 5.8, p. 176–177).
  - **Leitura para o trilha (Prinsloo e Slade):**
    1. **A trilha está mais perto do "eu qualificado" do que do clique.** São as mensagens do próprio aluno, com o contexto que ele deu à IA, e o nível 1 do escopo junta contagem (quantas sessões abriu) com a leitura de como o diálogo evoluiu ([escopo, seção 1](../escopo.md#dois-níveis-de-acompanhamento)). Os autores, porém, querem que o aluno **possa acrescentar contexto** ao que se lê dele. O escopo não prevê isso. Na minha leitura, uma nota do aluno ao lado da trilha atenderia a isso sem editar o registro, e evitaria a tensão com a integridade apontada em Selwyn (item 3).
    2. **O escopo já tem um segundo momento de consentimento.** O aluno liga a gravação sem saber o que vai escrever, que é a crítica da p. 170. Mas ele **vê tudo antes de qualquer entrega** ([escopo, seção 5](../escopo.md#setup-inicial-o-mínimo)), e os dados sensíveis são ocultados antes de ir para o repositório. Na minha leitura, a entrega é o momento em que o aluno já conhece o conteúdo, e responde a parte da crítica.
    3. **O contexto declarado é o acompanhamento.** O aluno escreve para a IA sabendo que a trilha vai no PR para o professor. Ler para acompanhar não quebra a integridade de contexto. Quebraria usar a trilha em outra disciplina, em pesquisa ou depois que o aluno sai. O prazo de guarda já foi decidido (sem prazo; quem apaga é o aluno, [B08, seção 6.1](bloco-08-repescagem.md#6-segunda-repescagem-com-a-capes-ativa)). O reúso não é tratado no escopo; o cuidado 8 cobre isso.
    4. **Uma trilha ruim não deve seguir o aluno.** Um projeto feito num semestre difícil é vulnerabilidade situacional. Na minha leitura, isso dá peso à decisão de deixar a exclusão com o aluno (cuidado 9) e pesa contra comparar trilhas de semestres diferentes do mesmo aluno, se isso um dia for proposto.
- **Prinsloo, P. e Slade, S. (2017).** An elephant in the learning analytics room: the obligation to act. *LAK '17*, 46–55. <https://doi.org/10.1145/3027385.3027406>. **Texto completo** (releitura de 2026-12-15, no ACM DL; cito seções). **Artigo conceitual (C)** com dois estudos de caso: os contratos de tutores da Open University (Reino Unido) e da Unisa (África do Sul). Os autores dizem não ser especialistas em direito (seção 6).
  - **Saber cria o dever de agir (seção 8):** quando os dados indicam um provável dano ao aluno, surge uma obrigação moral e talvez legal de agir. Se a instituição não age, o aluno deveria poder reclamar (seção 8.5.3).
  - **Responsabilidade dividida (seções 3.5 e 8.1):** o aluno também responde pelo próprio aprendizado. Mas o aluno não responder ao contato não livra a instituição.
  - **Dado não é conhecimento (seção 8.2):** as análises que levam a agir têm de ser rigorosas e abertas a revisão.
  - **Na prática, pouca gente olha (seção 7.1.1):** num piloto da Open University, em geral 25% ou menos dos tutores abriam o painel de risco numa semana. O dado vem de um estudo ainda em rascunho, citado pelos autores. Os contratos dos dois casos só pedem que o tutor "acompanhe" o aluno, sem dizer o que fazer com o painel (seção 8.5).
  - **Leitura para o trilha (Prinsloo e Slade, 2017):**
    1. **O dever de agir depende de quando a trilha é lida.** No escopo, a trilha é entregue com o PR ([escopo, seção 6](../escopo.md#6-entrega-dos-dados-para-acompanhamento)). Mas o pre-commit acrescenta a trilha a cada commit ([arquitetura, seção 3](../arquitetura.md#3-como-a-trilha-entra-no-pr-hook-pre-commit-do-git)), então quem tiver acesso ao repositório durante o semestre pode lê-la antes da entrega. Na minha leitura, a questão dos autores aparece **se** o professor ler durante o semestre; se ler só na entrega, não há mais o que salvar no projeto. Isso completa a pergunta do item 3 de Tsai e Gašević para o pedagogo.
    2. **O trilha não produz previsão de risco.** O escopo pede indícios para um humano ler, nunca nota. Na minha leitura, isso afasta o caso típico dos autores (um modelo que aponta quem vai reprovar), mas não o caso de um professor que lê uma trilha e percebe um aluno perdido.
    3. **Dar o dado não garante que alguém o leia.** O piloto da Open University é fraco como evidência, mas vai na mesma direção do motivo do escopo para gravar só as mensagens da pessoa: o professor não consegue processar conversas gigantescas ([escopo, seção 6](../escopo.md#6-entrega-dos-dados-para-acompanhamento)).
- **Ifenthaler, D. e Schumacher, C. (2016).** Student perceptions of privacy principles for learning analytics. *Educational Technology Research and Development*, 64(5), 923–938. <https://doi.org/10.1007/s11423-016-9477-y>. **Texto completo** na segunda repescagem ([B08, seção 6.5](bloco-08-repescagem.md#6-segunda-repescagem-com-a-capes-ativa)). Estudo com 330 alunos de uma universidade alemã, diante de sistemas hipotéticos. Os alunos **não se dispunham a compartilhar todos** os dados, e em especial o **rastro de navegação dentro do sistema de aprendizagem** (caminho, horários online, downloads), que os autores chamam de "comportamento online". Não se trata de redes sociais, que são outro item, nem de uso de IA, que o estudo não pergunta. Os textos que o aluno escreve na disciplina, o item mais próximo de uma trilha de prompts, dividiram os alunos mais ou menos ao meio (B08, seção 6.5). Quanto mais controle sobre os dados esperavam ter, mais aceitavam o sistema. Os autores recomendam transparência, consentimento a cada mudança e envolver alunos, professores e gestores na decisão de implantar. **Empírico**, por autorrelato.
- **Pardo, A. e Siemens, G. (2014).** Ethical and privacy principles for learning analytics. *British Journal of Educational Technology*, 45(3), 438–450. <https://doi.org/10.1111/bjet.12152>. **Texto completo** em 2026-12-15, no PDF da Wiley pela CAPES (acesso CAFe). **Artigo conceitual (C):** os princípios saem da revisão de propostas, leis e diretrizes, sem dado empírico próprio.
  - **Quatro princípios (p. 445):** transparência, controle do aluno sobre os dados, segurança (direito de acesso) e responsabilização com avaliação contínua. Valem para três grupos: alunos, professores e administração.
  - **Transparência além do consentimento (p. 445–446):** dizer o que se coleta, como se guarda e processa, por quanto tempo e se os dados saem da instituição. Garantir que não saem tende a aumentar a confiança. A instituição pode publicar uma lista dos usos e dos não usos dos dados.
  - **Acessar e corrigir (p. 446):** o aluno deve poder ver os dados e, em parte, corrigi-los. Na opinião dos autores, o que vem da simples observação de um evento não se corrige; o resto deveria poder ser modificado. Citam o modelo aberto do aluno, que mostra também o que se inferiu dos dados.
  - **Acesso e anonimização (p. 447):** relatórios para tutores devem ser tratados como confidenciais. Registram, citando outros autores, o ceticismo crescente sobre a anonimização: o dado seria útil ou perfeitamente anônimo, nunca os dois.
  - **Responsabilização (p. 447–448):** cada parte do processo tem um responsável identificado, e a instituição revê a coleta e a segurança continuamente.
  - **Leitura para o trilha (Pardo e Siemens):** na minha leitura, o prompt gravado é observação de um evento, e não se corrige, o que concorda com a integridade do log. O que o relatório infere do prompt é outra coisa, e caberia ao aluno poder contestar. O artigo não trata de quando o professor lê nem do dever de agir.
- **Kitto, K. e Knight, S. (2019).** Practical ethics for building learning analytics. *British Journal of Educational Technology*, 50(6), 2855–2870. <https://doi.org/10.1111/bjet.12868>. **Texto completo** em 2026-12-15, no PDF da Wiley pela CAPES (acesso CAFe). **Artigo teórico (C):** os autores dizem que não usam dado empírico (p. 2868) e partem da experiência de construir ferramentas na UTS.
  - **Três tensões (p. 2858–2861):** pesar dano e benefício, já que a área enfatizou evitar dano e quase não discutiu benefício; conciliar marcos que se contradizem, porque anonimizar, como pede o DELICATE, pode tirar do aluno o direito do GDPR de contestar e corrigir decisões; e a linha borrada entre pesquisa e prática de ensino.
  - **Consentimento em sala (p. 2861):** comitês de pesquisa exigem consentimento informado, mas os autores acham absurdo exigi-lo a cada mudança no ensino. A aprovação ética de um piloto não garante que seja ético levá-lo a toda a instituição.
  - **Códigos não mudam decisões (p. 2861–2862):** citam um estudo em que o código de ética da ACM não teve efeito visível nas decisões de 63 alunos de engenharia de software e 105 desenvolvedores diante de 11 vinhetas. Supõem, sem testar, que o mesmo valha para os *checklists* de *learning analytics*.
  - **Trabalho em grupo (p. 2864):** se um aluno pede os registros da interação com a equipe para provar que sabe colaborar e outro pede, um ano depois, que esses dados sejam apagados, os autores leem o GDPR, citando De Hert et al., como dando prioridade ao apagamento e protegendo o direito dos outros, e esperam que os juízes decidam caso a caso. Não acharam orientação ética para o caso.
  - **Apagar também tira direitos (p. 2865–2866):** dado efêmero impede o aluno de contestar um perfil errado. Para os autores, o DELICATE tende a apagar tudo depois do uso imediato, e um "direito ao esquecimento" aplicado de forma ingênua pode tirar outros direitos.
  - **Proposta (p. 2862–2867):** ética das virtudes, centrada em quem constrói a ferramenta, e um banco aberto de casos-limite.
  - **Leitura para o trilha (Kitto e Knight):** na minha leitura, manter o registro bruto é o que permite ao aluno contestar uma leitura, o que reforça a integridade do log (B09, C15). O caso do grupo bate com o desenho por pasta: cada aluno grava na própria pasta, mas a conversa de um pode citar o colega. O trilha é ferramenta de ensino; usá-lo em pesquisa cai na terceira tensão (B09, C24).

**Cuidado 1, transparência e agência:** a literatura de ética de *learning analytics* converge em que o aluno deve **saber** o que é registrado, para quê e por quem, e ter alguma voz nisso. **Certeza:** consenso teórico; evidência empírica só de que os alunos não aceitam compartilhar tudo, e em especial o rastro de navegação dentro do sistema (Ifenthaler e Schumacher, 2016). Slade e Prinsloo pedem acesso do aluno aos próprios dados e prazo de guarda. O projeto já responde aos dois: o aluno vê a trilha no diff antes de qualquer entrega, e a trilha fica no repositório dele enquanto ele não a apagar (B08, seção 6.1).

## 2. Efeito de ser observado e escrever para o avaliador (checkpoint 2)

### 2.1 Reatividade

- **McCambridge, J., Witton, J. e Elbourne, D. R. (2014).** Systematic review of the Hawthorne effect: new concepts are needed to study research participation effects. *Journal of Clinical Epidemiology*, 67(3), 267–277. <https://doi.org/10.1016/j.jclinepi.2013.08.015>. **Texto completo** (releitura de 2026-12-15, versão aberta no PMC, PMC3969247; cito seções). **Revisão sistemática (B).** Dezenove estudos: 8 ensaios randomizados, 5 quase-experimentais e 6 observacionais. Só um fica fora das ciências da saúde (entrevista antes de uma eleição sueca).
  - **Resultado (seção 3):** 12 dos 19 estudos acharam algum efeito estatisticamente significativo de participar da pesquisa; em 5, claramente não houve efeito. Na meta-análise dos 14 estudos com desfecho binário, a razão de chances geral foi 1,17 (IC 95% 1,06–1,30), com heterogeneidade muito alta (I² = 93%). Só nos ensaios randomizados, o efeito não foi significativo (1,06; IC 0,98–1,14). Nos estudos de **ser observado**, foi maior (1,21; IC 1,03–1,41).
  - **Depende do que se faz (seção 4):** nos estudos com profissionais de saúde, o tamanho do efeito "depende muito do que exatamente eles estão fazendo". A higiene das mãos subiu de 29% para 45% durante uma observação anunciada; outros três estudos com profissionais não acharam efeito.
  - **O efeito passa (seção 4):** quando houve acompanhamento, os efeitos foram de curto prazo; só dois duraram mais de seis meses. Num estudo de consultas observadas, a qualidade voltou ao nível anterior depois de 10 a 15 consultas.
  - **Conclusão:** não existe um efeito Hawthorne único. O mecanismo de sempre (a pessoa se ajusta ao que acha que o observador espera) **não foi testado** por nenhum estudo. Os autores propõem falar em "efeitos de participar da pesquisa". Uma revisão antiga, com crianças em idade escolar, não achou o efeito (seção 1).
  - **Leitura para o trilha (McCambridge et al.):**
    1. **A evidência vem quase toda da saúde.** Nenhum estudo trata de alunos escrevendo prompts. Na minha leitura, a revisão sustenta só que ser observado **pode** mudar o comportamento, não quanto muda o de um aluno que sabe que seus prompts são gravados.
    2. **Muda o que está sendo olhado.** Os profissionais melhoraram justamente o comportamento observado (higiene das mãos, prescrição). Na minha leitura, se o aluno souber o que o relatório olha (escopo, organização, revisão), tende a fazer mais disso. É o lado formativo que o escopo quer ("o trilha é para você se avaliar", [escopo, seção 5](../escopo.md#adoção-apresentação-e-incentivo)), e é também a porta para o *gaming* da seção 2.2.
    3. **Habituação é plausível, não demonstrada.** A gravação do trilha é contínua durante todo o projeto. O retorno ao nível anterior depois de 10 a 15 consultas sugere que o efeito de ser gravado pode diminuir com o tempo, mas nenhum estudo da revisão acompanha registro contínuo como o do trilha.
- **Fox, M. C., Ericsson, K. A. e Best, R. (2011).** Do procedures for verbal reporting of thinking have to be reactive? A meta-analysis and recommendations for best reporting methods. *Psychological Bulletin*, 137(2), 316–344. <https://doi.org/10.1037/a0021663>. **Só resumo** (pela CAPES, com acesso CAFe, o APA PsycNET ofereceu o PDF à venda em 2026-12-15). Meta-análise de 94 estudos, com quase 3.500 participantes (resumo conferido no PubMed, PMID 21090887): **pensar em voz alta** não muda o desempenho (r = −0,03), mas pedir que a pessoa **descreva ou explique** o que pensa **muda** o desempenho (para melhor) e todos os procedimentos aumentam o tempo. **Empírico (meta-análise).**
- **Leitura para o trilha:** o registro automático de prompts se parece com pensar em voz alta (registra o que a pessoa já faria), não com pedir explicação. Por analogia, gravar em si deve mudar pouco o trabalho. O que muda o comportamento é o aluno **saber que o registro vale nota**: aí ele passa a escrever para o leitor. A analogia é deste bloco, não dos autores.

### 2.2 *Gaming* e a lei de Campbell

- **Baker, R. S., Corbett, A. T., Koedinger, K. R. e Wagner, A. Z. (2004).** Off-task behavior in the cognitive tutor classroom: when students "game the system". *CHI 2004*, 383–390. <https://doi.org/10.1145/985692.985741>. **Texto completo** na segunda repescagem ([B08, seção 6.8](bloco-08-repescagem.md#6-segunda-repescagem-com-a-capes-ativa)). Com 70 alunos de 12 a 14 anos, explorar as propriedades do sistema para avançar sem aprender (**gaming**) foi o único comportamento fora da tarefa correlacionado com aprender menos (r = −0,38), mais do que conversar ou navegar na web. **Empírico.** **O estudo não testa** se dar nota ao registro provoca *gaming*: o registro não valia nota.
- **Campbell, D. T. (1979).** Assessing the impact of planned social change. *Evaluation and Program Planning*, 2(1), 67–90. <https://doi.org/10.1016/0149-7189(79)90048-X>. **Lido nas p. 67–68 e 84–87** em 2026-12-15, no PDF do ScienceDirect pela CAPES (acesso CAFe): introdução, problemas políticos, efeito corruptor dos indicadores e comentário final. As seções de estatística e desenho experimental (p. 69–84) não foram lidas. **Clássico (C).**
  - **A lei (p. 85):** quanto mais um indicador social quantitativo é usado para decidir, mais pressão sofre para ser corrompido e mais tende a distorcer o processo que deveria acompanhar. O próprio Campbell diz que a evidência que apresenta é sobretudo anedótica. **Teórico**, com exemplos.
  - **Exemplos (p. 85):** numa agência de emprego, avaliar os funcionários pelo número de atendimentos levou a entrevistas rápidas e ineficazes; pelo número de colocações, a atender só os casos fáceis. No experimento de Texarkana, as empresas pagas pelo ganho nas provas ensinaram as respostas dos itens. Quando a nota da prova vira meta do ensino, perde valor como indicador e distorce o ensino.
  - **Saídas sugeridas (p. 86):** um avaliador de fora e vários indicadores imperfeitos usados juntos, embora ele registre que outro autor duvida que isso resolva.
  - **Avaliar políticas, não pessoas (p. 84):** recomenda que a pesquisa de avaliação não sirva para avaliar pessoas, inclusive os atendidos: avaliam-se as alternativas de política, não os alunos. **Opinião do autor**, sobre avaliação de programas.
- **Corbin, Dawson e Liu (2025)**, do B02: mudanças só de discurso criam uma "ilusão de fiscalização". **Opinião dos autores.**
- **Evidência dos próprios estudos de prompts:**
  - no diário de IA analisado pela HADT, os alunos foram avisados de que o diário **nunca reduziria a nota**, justamente para estimular a declaração honesta (Shakiba e Chaffey, 2026, p. 3; B03);
  - Shao et al. (2026) só analisaram os históricos **depois** de as notas finais saírem (p. 7; B06);
  - Scholl et al. (2024) apontam o **paradoxo do observador** como limitação: os alunos sabiam que seriam estudados (B05, pelo resumo da ferramenta).

**Cuidado 2, não transformar o indicador em meta:** se a trilha virar nota, o aluno aprende a escrever prompts "bonitos" (com restrições e justificativas de fachada), e o indício perde valor. Os estudos mais próximos do trilha protegeram o registro **separando-o da nota**. **Certeza:** teoria clássica (Campbell) e evidência empírica de que o *gaming* em tutores se associa a aprender menos (Baker et al.); nenhuma evidência de que dar nota ao registro provoque *gaming*, nem com tutores nem com trilhas de prompts.

## 3. Limites do rastro, equidade e LGPD (checkpoint 3)

### 3.1 Ausência de rastro não é ausência de raciocínio

Os estudos lidos dizem isso sobre os próprios dados:
- Ma et al. (2026, B04): o uso de colegas, professores, web e outras IAs **não foi observado**; o rastro não mede estados de autorregulação diretamente (seção 5.5, lida na releitura). A participação não afetava a nota (seção 3.1.2).
- Os prompts de **reflexão** são 1,6% (Ma et al.): a reflexão acontece, se acontece, fora da ferramenta.
- Em ferramentas agênticas, um prompt curto pode apontar para um plano escrito pelo aluno em arquivo (B06, seção 3).
- Aceitar ajuda pode ser silencioso: examinar e testar o código recebido não gera prompt (Shao et al., 2026, B06).

**Cuidado 3:** o relatório nunca pode ler pouca atividade como pouco raciocínio, nem a falta de um tipo de prompt como falta da habilidade. **Certeza:** limitação declarada pelos próprios autores dos estudos.

### 3.2 Quem pode ser prejudicado

**Não foi achada** evidência empírica específica sobre quem a leitura de prompts prejudica. Hipóteses que o bloco levanta, sem fonte, para o pedagogo:
- quem escreve pouco ou de forma curta por estilo;
- quem escreve em segunda língua, ou mistura idiomas;
- estudantes neurodivergentes, cujo modo de pedir ajuda pode fugir do padrão;
- quem trabalha muito em grupo, fora da ferramenta.

**Decisão provisória (a confirmar com o usuário):** esses grupos entram como risco a perguntar, não como achado.

### 3.3 LGPD

Esta seção descreve o que a lei e o guia dizem e onde tocam o escopo. **Não é parecer jurídico** e não escolhe base legal.

- **Lei nº 13.709/2018 (LGPD).** <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm>. **Institucional (E).** Lidos, no texto compilado do Planalto (releitura de 2026-12-15), os arts. 4º a 11, 15, 16, 18, 20 e 38. O texto compilado já traz a Lei nº 15.352/2026, que renomeou a ANPD para **Agência** Nacional de Proteção de Dados (art. 5º, VIII).
  - **Dado sensível (art. 5º, II):** origem racial ou étnica, religião, opinião política, filiação sindical, saúde, vida sexual, dado genético ou biométrico. O tratamento tem regras mais estritas (art. 11).
  - **Princípios (art. 6º):** finalidade (propósitos "específicos, explícitos e informados ao titular", sem uso posterior incompatível), necessidade (o mínimo necessário), livre acesso, transparência, prevenção, não discriminação.
  - **Bases legais (art. 7º):** entre outras, consentimento, obrigação legal, estudos por órgão de pesquisa, execução de contrato e legítimo interesse. Consentimento genérico é nulo (art. 8º, § 4º) e pode ser revogado a qualquer momento (art. 8º, § 5º).
  - **O que o titular tem de saber (art. 9º):** finalidade, forma e **duração** do tratamento, quem é o controlador, com quem os dados são compartilhados e seus direitos. Se o tratamento é condição para um serviço ou direito, isso tem de ser dito com destaque (art. 9º, § 3º).
  - **Fim do tratamento (arts. 15 e 16):** quando a finalidade é alcançada, os dados são eliminados, salvo exceções (obrigação legal, estudo por órgão de pesquisa, uso exclusivo do controlador com anonimização).
  - **Direitos (art. 18):** acesso, correção, eliminação e, no inciso VIII, "informação sobre a possibilidade de não fornecer consentimento e sobre as consequências da negativa".
  - **Decisão automatizada (art. 20):** o titular pode pedir revisão de decisões tomadas **unicamente** por tratamento automatizado que afetem seus interesses.
- **ANPD (2023).** *Guia orientativo: tratamento de dados pessoais para fins acadêmicos e para a realização de estudos e pesquisas*, versão 1.0. <https://www.gov.br/anpd/pt-br/centrais-de-conteudo/materiais-educativos-e-publicacoes/guia-orientativo-tratamento-de-dados-pessoais-para-fins-academicos-e-para-a-realizacao-de-estudos-e-pesquisas>. **Texto completo** (releitura de 2026-12-15; cito páginas do guia). **Institucional (E).**
  - **A exceção acadêmica é estreita (p. 18–22):** o art. 4º, II, *b* afasta só em parte a LGPD, e só para o que estiver "estritamente vinculado ao exercício da liberdade acadêmica" (expor e debater ideias). Na dúvida, o guia recomenda cumprir a lei.
  - **Nota de avaliação não é exceção (p. 20, exemplo 2):** dados de alunos tratados por instituições de ensino para "registros de presença e notas de avaliação" seguem a LGPD **integralmente**.
  - **Pesquisa (p. 11–13 e 26–29):** usar dados depois para pesquisa tem presunção de compatibilidade com a finalidade original, mas não é autorização irrestrita. Pesam a natureza dos dados, as expectativas legítimas dos titulares e os princípios. Instituições de ensino superior privadas **sem fins lucrativos** podem ser "órgão de pesquisa" se a pesquisa estiver no estatuto.
  - **Ética além da lei (p. 44–48):** pesquisa com seres humanos passa pelo sistema CEP/Conep. O consentimento pode ser dispensável para a LGPD e **necessário** do ponto de vista ético (p. 45).
- **Leitura para o trilha (LGPD e guia da ANPD):**
  1. **Usar a trilha para avaliar não cai na exceção acadêmica.** Na minha leitura, a trilha usada em nota se parece com o exemplo 2 do guia (notas de avaliação) e, por isso, seguiria a LGPD inteira. A base legal (consentimento, contrato ou outra) continua sendo escolha da PUCPR, com parecer jurídico (cuidado 7).
  2. **O art. 9º pede o que os cuidados 1, 8 e 9 já pedem.** Finalidade, duração, quem lê e com quem se compartilha. O escopo cobre parte disso na instalação, ao mostrar o que é gravado e o que não é ([escopo, seção 5](../escopo.md#setup-inicial-o-mínimo)). A duração foi decidida pelo projeto (sem prazo; [B08, seção 6.1](bloco-08-repescagem.md#6-segunda-repescagem-com-a-capes-ativa)), mas o setup não a diz ao aluno. O controlador fica em aberto: o escopo não fala dele.
  3. **O art. 18, VIII dá base legal ao cuidado 10**, se a base escolhida for o consentimento: o aluno tem de saber o que perde se não usar o trilha.
  4. **Gravar só as mensagens da pessoa é coerente com o princípio da necessidade** (art. 6º, III), na mesma linha do item 2 de Drachsler e Greller.
  5. **"Dado sensível" quer dizer coisas diferentes no escopo e na lei.** No escopo, são segredos (chaves, tokens, senhas) e dados pessoais ([escopo, seção 6](../escopo.md#6-entrega-dos-dados-para-acompanhamento)). Na LGPD, "dado pessoal sensível" é uma categoria jurídica própria (saúde, religião, opinião política etc.). A detecção é por expressões regulares, e o projeto já aceita que nomes e endereços em texto livre não sejam detectados ([arquitetura, seção 5](../arquitetura.md#5-dados-sensíveis-detecção-programática)). Na minha leitura, um aluno que conta à IA um problema de saúde para pedir mais prazo escreve dado pessoal sensível em texto livre, que esse tipo de detecção dificilmente pega. O escopo já prevê que o aluno veja tudo antes de entregar, o que cobre parte do risco.
  6. **Pesquisa com trilhas de alunos é outro fim.** Se as trilhas um dia forem usadas em pesquisa (pelo próprio projeto ou pela PUCPR), o guia indica que isso pode ser compatível com a LGPD, mas passa pelo CEP e pode exigir consentimento ético. Na minha leitura, reforça o cuidado 8.
- **Lacuna:** a base legal do uso da trilha em avaliação precisa de parecer jurídico da PUCPR; não é algo que esta pesquisa resolve.

### 3.4 A política de IA da PUCPR

Fonte: PUCPR, Conselho Universitário. **Resolução nº 274/2024 – CONSUN**: aprova, *ad referendum*, as Diretrizes para uso da Inteligência Artificial – IA na PUCPR, a partir do 2º semestre de 2024. Curitiba, 21 ago. 2024. 8 p. <https://static.pucpr.br/pucpr/2024/08/consun_diretrizes-para-uso-da-ia-na-pucpr-docx.pdf> Texto completo lido; resumo no B01, seção 3.3. **Institucional.**

O que pesa para a ética do trilha:
- **O uso indevido de IA é infração disciplinar.** Ele "se caracteriza como utilização de meio ilícito, passível de sanção disciplinar" (seção 3.3, VI, p. 8). Numa disciplina que proíbe IA, a trilha deixa de ser só dado de acompanhamento e pode virar prova num processo disciplinar.
- **As consequências já têm de estar no plano de ensino.** O professor fixa as consequências do uso inadequado e as declara no plano (seção 3.2, V, p. 7). É apoio institucional ao cuidado 5: o uso da trilha também deveria estar declarado ali, antes do semestre.
- **O aluno já tem de declarar o uso.** A declaração é feita à mão (seção 2, IX, p. 6–7; seção 3.3, III, p. 8). A trilha registra sem o aluno escrever nada, o que muda o que o aluno sabe sobre o que fica registrado. Por isso o cuidado 1 pesa mais.
- **Privacidade e centralidade do ser humano** estão entre os critérios para escolher e usar ferramentas de IA (seção 1, VI e VII, p. 6). O trilha não é ferramenta de IA, mas grava o uso de uma. Ler esses critérios como aplicáveis ao trilha é **opinião**.
- **A resolução não trata de registrar ou monitorar o uso de IA dos alunos.** Ela não autoriza nem proíbe o trilha. A base legal continua com a instituição (seção 3.3).

## 4. A tensão com o escopo: "o aluno não deveria nem sentir que está sendo acompanhado"

O [escopo](../escopo.md#4-uso-no-dia-a-dia) quer que o registro seja invisível no dia a dia. A literatura separa duas coisas:
1. **Não atrapalhar o trabalho** (sem passos a mais, sem pedir explicação): compatível com a literatura. A meta-análise de Fox et al. (2011) sugere que registrar sem pedir explicação é o modo menos reativo.
2. **Não saber que há registro:** **incompatível** com os princípios de transparência e agência (Slade e Prinsloo, 2013; Ifenthaler e Schumacher, 2016) e com a prática dos estudos de prompts lidos, todos com alunos avisados e, em geral, com consentimento.

**Cuidado 4:** "invisível" deve querer dizer **sem atrito**, nunca **sem conhecimento**. O aluno sabe que há registro, para que serve e quem lê.

## 5. Uso formativo muda a ética? (Ponto B, subpergunta 4)

Sim, pelo que os estudos mais próximos fizeram:
- **registro só formativo, sem nota** (o diário da HADT) foi o desenho escolhido para ter dados honestos;
- **registro que vale nota** convida ao *gaming* (Campbell, 1979, teoria; Baker et al., 2004, mostram que o *gaming* existe e se associa a aprender menos, mas não testam a nota como causa) e muda a relação do aluno com o registro;
- **registro que prova infração**, nas disciplinas que proíbem IA (B01, seção 3.3), é o caso mais grave, porque o uso indevido é passível de sanção disciplinar pela Resolução CONSUN 274/2024 (seção 3.4): o aluno teria todo incentivo a desligar a gravação ou usar outra conta, e a trilha deixa de servir para qualquer outra coisa.

**Cuidado 5:** decidir e dizer ao aluno, **antes** do semestre, qual dos três usos vale na disciplina: formativo, parte da avaliação, ou prova de uso proibido. Misturar os três destrói o primeiro.

## Lista de cuidados para o desenho do relatório

| # | Cuidado | Fonte | Certeza |
|---|---|---|---|
| 1 | Aluno sabe o que é registrado, para quê e quem lê | Slade e Prinsloo (2013); Ifenthaler e Schumacher (2016) | Consenso teórico; empírico fraco |
| 2 | Não transformar o indício em meta (nota por contagem ou por estilo de prompt) | Campbell (1979); Baker et al. (2004); Corbin et al. (2025) | Teoria clássica; empírico indireto |
| 3 | Ausência de prompt não é ausência de raciocínio; o relatório diz o que não vê | Ma et al. (2026); Shao et al. (2026); B06 | Limitação declarada pelos autores |
| 4 | "Invisível" é sem atrito, nunca sem conhecimento | Fox et al. (2011); Slade e Prinsloo (2013) | Meta-análise (reatividade) + teoria |
| 5 | Uso declarado antes do semestre: formativo, avaliativo ou prova de infração | Shakiba e Chaffey (2026); B01; Resolução CONSUN 274/2024, seção 3.2, V | Prática de pesquisa; sem estudo direto; a resolução já exige que as consequências estejam no plano |
| 6 | Grupos que a leitura pode prejudicar ficam como pergunta ao pedagogo | Nenhuma | Hipótese |
| 7 | Base legal (LGPD) definida pela instituição, com parecer jurídico; uso em nota não cai na exceção acadêmica | Lei 13.709/2018; ANPD (2023), exemplo 2 | Lei e guia oficial; sem parecer |
| 8 | A trilha serve ao fim declarado; outro uso (pesquisa, análise institucional, treino de modelo) pede novo consentimento | Drachsler e Greller (2016); Resolução CNE/CP nº 1/2026 | Consenso de especialistas e norma |
| 9 | Dizer ao aluno que a trilha fica no repositório sem prazo, até ele a apagar (decidido, B08 seção 6.1), e quem a lê, inclusive se o repositório for público | Drachsler e Greller (2016); LGPD, art. 9º | Consenso de especialistas e lei |
| 10 | Se não usar o trilha tiver consequência (nota), dizer qual antes do semestre | Tsai e Gašević (2017), política do Jisc; Drachsler e Greller (2016) | Políticas institucionais; sem estudo de efeito |
| 11 | O relatório apresenta indício como indício: sem semáforo, pontuação-resumo ou ordenação que o leitor tome por medida | Selwyn (2019); Resolução CNE/CP nº 1/2026 (ranqueamento) | Ensaio crítico e norma |

## Lacunas

- Nenhum estudo achado sobre a **percepção dos alunos** de terem os prompts registrados por uma ferramenta de IA.
- Nenhum estudo sobre equidade na leitura de prompts.
- Os grupos possivelmente prejudicados (seção 3.2) são hipótese, sem fonte.
- Nenhum estudo sobre a reatividade de registrar prompts. A leitura da seção 2.1 é **analogia** com a meta-análise de *think-aloud* e com a revisão de McCambridge et al., que vem quase toda da saúde.
- A seção 3.3 descreve a LGPD e o guia da ANPD, mas não é parecer jurídico. A Resolução CNE/CP nº 1/2026 foi lida no [B02, seção 3.4](bloco-02-avaliacao-processo.md#34-normas-brasileiras) (perfilização, monitoramento automatizado, classificação de risco).
- Pardo e Siemens (2014) e Kitto e Knight (2019) foram lidos completos em 2026-12-15, pela CAPES (seção 1). Antes, a cópia da UTS de Kitto e Knight tinha devolvido erro 403.

## Paywall a recuperar

| Trabalho | Por que importa | Prioridade |
|---|---|---|

## Fontes lidas

| Referência | Nível | Acesso | O que serviu |
|---|---|---|---|
| Slade e Prinsloo (2013) | C | Texto completo (no B08) | Seis princípios; acesso do aluno e prazo de guarda já decididos no projeto (sem prazo; o aluno apaga) |
| Drachsler e Greller (2016), LAK | C | Texto completo | DELICATE: fim, prazo e acesso; sair sem consequências; novo consentimento se a análise mudar; fornecedor externo |
| Tsai e Gašević (2017), LAK | B | Texto completo | Oito políticas: painel fora da avaliação; dever de agir divergente; saída da coleta; nenhuma diz o que o professor faz |
| Selwyn (2019), JLA | C | Texto completo | Indicador vira medida; desvio de fim; agradar o indicador; adesão, pausa e curadoria pelo aluno |
| Prinsloo e Slade (2016), JLA | C | Texto completo | Consentir não é prever; integridade de contexto; aluno dá contexto aos próprios dados; guarda depois da saída |
| Prinsloo e Slade (2017), LAK | C | Texto completo | Saber cria dever de agir; responsabilidade dividida; contratos só pedem "acompanhar" |
| Ifenthaler e Schumacher (2016), ETR&D | A | Texto completo (no B08) | Alunos não aceitam compartilhar o rastro de navegação no sistema; não trata de IA |
| Pardo e Siemens (2014), BJET | C | Texto completo (Wiley, pela CAPES) | Quatro princípios; acessar e corrigir, salvo a observação de um evento; ceticismo sobre anonimização |
| Kitto e Knight (2019), BJET | C | Texto completo (Wiley, pela CAPES) | Três tensões; anonimizar e apagar também tiram direitos; caso do grupo; consentimento em sala |
| McCambridge, Witton e Elbourne (2014), J Clin Epidemiol | B | Texto completo (PMC) | Efeito existe, depende da tarefa, costuma passar; quase só saúde |
| Fox, Ericsson e Best (2011), Psychological Bulletin | B | Só resumo | Pensar em voz alta não é reativo; explicar é |
| Baker et al. (2004), CHI | A | Texto completo (no B08) | *Gaming* associado a aprender menos; não testa a nota como causa |
| Campbell (1979) | C | p. 67–68 e 84–87 (ScienceDirect, pela CAPES) | Lei de Campbell, com exemplos; avaliar políticas, não pessoas |
| Lei 13.709/2018 (LGPD) | E | Arts. 4º–11, 15, 16, 18, 20, 38 | Finalidade, necessidade, duração, direito de saber o que se perde |
| ANPD (2023), guia para fins acadêmicos | E | Texto completo | Nota de avaliação segue a LGPD inteira; pesquisa passa pelo CEP |
| PUCPR, Resolução nº 274/2024 – CONSUN (Diretrizes para uso da IA na PUCPR), <https://static.pucpr.br/pucpr/2024/08/consun_diretrizes-para-uso-da-ia-na-pucpr-docx.pdf> | E | Completo | Uso indevido como infração disciplinar; consequências no plano; declaração de uso |

## Perguntas para o pedagogo

1. A PUCPR já tem uma política sobre registro de atividade dos alunos (Canvas, por exemplo)? A trilha entraria nela?
2. Quem decide o uso da trilha numa disciplina: o professor, o NDE ou a coordenação? O aluno pode recusar?
3. A trilha deve poder ser usada como prova de uso proibido de IA? Se sim, como isso conviveria com o uso formativo?
4. Que grupos de alunos o pedagogo acha que seriam prejudicados por uma leitura de prompts?
5. Há na PUCPR um setor jurídico ou de proteção de dados que deveria ver o trilha antes do uso em sala?

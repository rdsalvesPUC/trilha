# Bloco 05: estudos empíricos (a): revisões, estudos com chat e Copilot, categorias

- **Pergunta:** P4, subperguntas 1 a 4 e 8.
- **Data:** 09/12/2026.
- **Situação:** completo, leitura enxuta. As páginas HTML do arXiv foram lidas verbatim até cerca de metade; o resto, por resumo da ferramenta de leitura. Cada item diz o que foi lido verbatim e o que veio de resumo.
- **Atenção:** os estudos do B03 (Shakiba e Chaffey, 2026) e do B04 (Ma et al., 2026; Prather et al., 2024) também são da P4. Entram na tabela da seção 3 sem repetir os detalhes.

## 1. Revisões (checkpoint 1)

- **Elnaffar, S., Rashidi, F. e Abualkishik, A. Z. (2026).** Teaching with AI: a systematic review of chatbots, generative tools, and tutoring systems in programming education. *International Journal of Learning, Teaching and Educational Research*, 25(1), 1–28. <https://doi.org/10.26803/ijlter.25.1.1>. Preprint: arXiv 2510.03884. **Revisão sistemática (B), texto completo na versão publicada** (releitura de 2026-12-14; apêndices com a tabela dos 58 estudos lidos por alto).
  - **Método (seção 3):** PRISMA 2020; Google Scholar, IEEE, Springer, ACM e Scopus; só trabalhos revisados por pares e com dados empíricos; 514 registros, **58 estudos** incluídos (2022 a 2025), seleção feita de forma independente por três revisores. Qualidade pelo MMAT: dos 52 avaliáveis, 18 cumprem os cinco critérios e 34 cumprem quatro (p. 7).
  - **As porcentagens contam estudos que mencionam algo, não efeitos medidos (seção 5.3):** "ganho de aprendizagem" em 32,8% dos estudos (19 de 58), feedback personalizado em 44,8%; **dependência excessiva com aprendizagem superficial em 65,5%** (38 de 58), erros da IA em 32,8%, integridade acadêmica em 15,5% e barreiras de implantação (currículo, avaliação, custo) em 93,1%.
  - **A revisão não informa** quantos estudos são experimentais ou controlados, nem a proporção de iniciantes e avançados, e não trata de ferramentas agênticas.
  - **Sobre avaliação (p. 13):** entre as implicações, os autores dizem que novas rubricas "devem avaliar a qualidade do prompt e a correção do código" e que professores podem usar agentes próprios para registrar e analisar as interações dos alunos, e o único estudo citado no item é Akçapınar e Sidan (2024), que **não propõe rubrica** nem avalia prompts; apoia só o registro das interações (conferido na releitura, seção 2.10). Na conclusão (seção 6.5), dizem que o estudo "demonstra" que a engenharia de prompt revolucionou o ensino de programação; a revisão contou menções, não mediu isso.
- **Leitura para o trilha:**
  1. **A proposta mais próxima do trilha nesta revisão é uma frase:** avaliar a qualidade do prompt ao lado da correção do código, o que lembra os dois níveis do escopo ([escopo, seção 1](../escopo.md#dois-níveis-de-acompanhamento)). Mas é implicação dos autores, sem estudo citado para a rubrica, sem rubrica proposta nem validação.
  2. **A revisão trata o prompt como habilidade a ensinar, não como registro do processo a ler.** Nenhum dos achados resumidos usa o histórico de prompts para avaliar o aluno.
  3. "Dependência excessiva" em dois terços dos estudos é **preocupação relatada**, não medida; não serve de prevalência.
- **Prather, J. et al. (2023).** The robots are here: navigating the generative AI revolution in computing education. *ITiCSE Working Group Reports*. arXiv 2310.00658. Lido na releitura: ver seção 2.8.
- **Nathaniel, J., Oyelere, S. S., Suhonen, J. e Tedre, M. (2025).** Literature review on the integration of generative AI in programming education. *International Journal of Artificial Intelligence in Education*, 35, 2724–2755. <https://doi.org/10.1007/s40593-025-00524-3>. **Revisado (B), texto completo, acesso aberto** (releitura de 2026-12-14). Revisão sistemática (PRISMA e Kitchenham) de 40 estudos, de 2010 a fevereiro de 2024, 33 deles da ACM; 22 vieram da busca e 18 das referências dos selecionados (seções Methods e Results).
  - **Avaliação (seção de métodos de avaliação):** os métodos variam muito, e falta um modo padronizado de medir o efeito da IA na aprendizagem. Entre os 40, o único citado por **analisar conversas** dos alunos é Kazemitabaar et al. (2023).
  - **Quadro GenAI-Ped (proposta dos autores):** inclui, na avaliação formativa, diários de reflexão e **registros de conversa com a IA**, e, na somativa, **registros de interação "selecionados"** (*curated*), ao lado de provas e projetos; e um módulo de treino de prompts no ciclo planejar, monitorar, refletir. Os autores dizem que o quadro **ainda precisa de validação empírica** (conclusão).
  - **Qualidade:** a janela começa em 2010, antes da IA generativa atual, e os resultados da lista de qualidade não aparecem no texto.
- **Leitura para o trilha (Nathaniel et al.):**
  1. **É a única revisão lida que põe o registro de conversa na avaliação**, inclusive na somativa. É proposta, não prática testada, e fala em registros **selecionados**, o que, na minha leitura, é outra coisa que o registro completo e automático do escopo ([escopo, seção 4](../escopo.md#4-uso-no-dia-a-dia)): quem seleciona, o aluno ou o professor, o texto não diz.
  2. **Um estudo em 40 analisou conversas.** Confirma a lacuna que o B09 já aponta: o registro é raro até como dado de pesquisa.

**Leitura:** as revisões confirmam que o campo é grande e recente, mas que a evidência é sobretudo descritiva. "Dependência excessiva" aparece como preocupação na maioria dos estudos, sem medida comum.

## 2. Estudos com chat e Copilot (checkpoint 2)

### 2.1 Kazemitabaar et al. (2023): quatro jeitos de usar o gerador de código

- **Kazemitabaar, M., Chow, J., Ma, C. K. T., Ericson, B. J., Weintrop, D. e Grossman, T. (2023).** Studying the effect of AI code generators on supporting novice learners in introductory programming. *CHI '23*. <https://doi.org/10.1145/3544548.3580919>. arXiv 2302.07427. **Revisado (A), texto completo** na releitura de 2026-12-14 (seções 1–5 com atenção, 6–7 por alto). **Experimento controlado.**
  - 69 jovens de **10 a 17 anos** em acampamentos de programação, dez sessões em três semanas, 45 tarefas de Python num ambiente próprio; metade com o Codex nas tarefas de escrita, ninguém com IA nas de modificação nem nos testes (seção 4).
  - **Resultados (seção 5):** com o Codex, a nota nas tarefas de escrita foi muito maior (80,1% × 44,4%, d = 1,67) e a nota nas tarefas de modificação, sem IA, **não caiu** (66,2% × 58,4%, p = 0,20). No pós-teste imediato os grupos empataram; no de retenção, uma semana depois, o grupo do Codex foi um pouco melhor, **sem significância**. Quem tinha mais conhecimento prévio (pré-teste alto) se saiu significativamente melhor na retenção se teve o Codex; entre os de pré-teste baixo, quase não houve diferença (seção 5.3).
  - Do uso: 32% dos prompts eram **cópia exata do enunciado**; em 49% das tarefas feitas com IA o código gerado foi entregue sem mudança (seção 5.1.3).
- **Kazemitabaar, M., Hou, X., Henley, A., Ericson, B. J., Weintrop, D. e Grossman, T. (2023).** How novices use LLM-based code generators to solve CS1 coding tasks in a self-paced learning environment. *Koli Calling 2023*. arXiv 2309.14049. <https://arxiv.org/abs/2309.14049>. **Revisado (A), texto completo** na releitura (antes, só até a seção 4.4). Reanálise dos **registros** dos 33 jovens do grupo com Codex do estudo acima: edições de código, execuções, pedidos ao Codex (prompt e código gerado) e submissões, todos com hora (seção 3.1). Codificação temática de 1.666 pedidos, concordância de 0,87 entre dois codificadores (seção 3.3).
  - **Quatro abordagens por tarefa (seção 4.6):** **um único prompt** para a solução inteira (46%, n = 628; a tabela 2 dá 630), **passo a passo** (6%), **híbrida**, parte à mão e parte pela IA (19%), e **manual** (29%). O prompt único teve a maior nota na escrita (96%) e uma das menores na modificação sem IA (62%, contra 73% da híbrida e da manual; tabela 2).
  - **Relação com o pós-teste:** nenhuma abordagem se associou **de forma significativa** às notas dos pós-testes; os autores apontam tendência negativa do prompt único e positiva da híbrida e pedem estudos mais aprofundados (seção 4.6.2).
  - **Prompts (seção 4.3):** 52% foram **copiados do enunciado** (n = 864); 28% tinham sinais de vagueza; entre pedidos repetidos na mesma tarefa, 7% eram repetições exatas e 3% reformulações leves, e só 13 acrescentaram detalhe relevante. 86 prompts tinham forma de pseudocódigo, lidos pelos autores como sinal de pensamento algorítmico.
  - **Sinais de autorregulação e de dependência (seções 4.1, 4.5 e 5.1):** tentar à mão antes de pedir; acrescentar código para verificar o que a IA gerou; mexer no código gerado para entendê-lo; usar o código da IA como exemplo para consertar o próprio (26 casos). Do outro lado, pedir código parecido com o que já estava no editor (135 usos) e aceitar sem verificar.
  - **Limites declarados (seção 6):** sem acesso ao que os alunos pensavam; 33 jovens, ambiente informal e online; parte dos comportamentos depende da interface.
- **Leitura para o trilha:**
  1. **Colar o enunciado foi frequente (52% dos prompts) e, neste experimento, a IA não prejudicou o teste sem IA.** Não contradiz Rinja et al. (B06), que acharam associação com nota menor em universitários, mas mostra que a frequência do sinal sozinha não diz se houve dano. Populações diferentes (jovens de 10 a 17 anos, ambiente informal).
  2. **Os sinais de autorregulação estão quase todos fora do prompt:** verificar, mexer no código, usar como exemplo acontecem no editor, que o trilha não grava ([escopo, seção 2](../escopo.md#mvp-010)). O estudo usou quatro registros; o trilha teria um. É o mesmo limite apontado pelo TutorTrace (B06, seção 1.3).
  3. **O que aparece só nos prompts:** cópia do enunciado, vagueza, repetição sem mudança, pseudocódigo. São candidatos a indício do nível 1 com descrição operacional pronta.
  4. **O mesmo uso teve efeito diferente conforme o conhecimento prévio.** **Na minha leitura**, isso aproxima o nível 1 do nível 2 do escopo ([escopo, seção 1](../escopo.md#dois-níveis-de-acompanhamento)): o que um padrão de prompts significa depende do que o aluno já sabe.

### 2.2 Scholl, Schiffner e Kiesler (2024): protocolos de conversa entregues pelos alunos

- **Scholl, A., Schiffner, D. e Kiesler, N. (2024).** Analyzing chat protocols of novice programmers solving introductory programming tasks with ChatGPT. *DELFI 2024*, 63–79. <https://doi.org/10.18420/delfi2024_05>. **Revisado (A), texto completo** (releitura de 2026-12-14, a partir do PDF aberto da GI). **Empírico.**
  - **Contexto (seções 3.1 e 3.2):** disciplina introdutória da Universidade Goethe de Frankfurt (790 alunos), inverno de 2023/24, uma lista de exercícios de recursão. O uso do ChatGPT-3.5 era **voluntário**, com dois pontos extras; a instrução foi usar a versão gratuita e entregar "todos os prompts e respostas" **numa planilha**, sem orientação de como conversar. A segunda tarefa foi escolhida porque o ChatGPT-3.5 nunca a resolveu em dez tentativas.
  - **Quem ficou nos dados (seção 4):** 360 alunos entregaram a lista, 305 usaram o ChatGPT, e os dados de **92 foram descartados** por não seguirem o modelo da planilha ou virem em formato ilegível. Ficaram 213 alunos e 2.335 prompts (mediana de 7 por aluno).
  - **Análise (seção 3.3):** contagens (prompts por aluno, palavras por prompt, continuações) e análise qualitativa (Mayring) por dois autores, com quatro esquemas: pedido de solução; tipo de continuação (pergunta avulsa, continuação do próprio prompt, resposta à IA, correção da IA); passo de resolução de problemas abordado; padrões de interação criados a partir dos dados. **O texto não informa concordância entre os dois autores.**
  - **Três grupos pelo número de prompts (seções 4 e 5):** poucos (0 a 5; 66 alunos), médio (79) e muitos (12 ou mais; 68). Pedidos de solução foram cerca de 81% dos prompts do grupo de poucos (213 de 262) e 41% do grupo de muitos (603 de 1.461); correções subiram de cerca de 3% (8 de 262) para 22% (319 de 1.461). Pedidos de solução somam 1.232 de 2.335 prompts (cerca de 53%); o total é a soma da tabela 1. Os autores leem o grupo de muitos prompts como quem usa a IA como **parceira de aprendizagem**; é interpretação deles, sem medida de aprendizagem.
  - **Dois padrões novos (seção 4, tabelas 3 e 4):** começar **colando o enunciado** e especificar depois; ou escrever **com as próprias palavras**, mais dirigido a um aspecto do problema, às vezes **depois de já ter uma solução própria**, que o aluno cola junto com a pergunta.
  - **Limites (seção 6):** uma turma, uma universidade, e o **paradoxo do observador** (os alunos sabiam do estudo). Não há relação com nota nem com aprendizagem.
- **Leitura para o trilha:**
  1. **É o caso mais próximo do uso pretendido do trilha:** o aluno entrega o registro das conversas. O achado contradiz em parte a intuição de que "muitos prompts = dependência": quem fez mais prompts pediu **menos** soluções prontas e corrigiu mais a IA. **O número de prompts não indica, sozinho, nem dependência nem autonomia.**
  2. **A entrega manual perdeu quase um terço dos dados** (92 de 305), e uma planilha montada pelo aluno pode ser editada antes de entregar; os autores não discutem isso. Na minha leitura, é argumento a favor da captura automática do escopo ([escopo, seção 4](../escopo.md#4-uso-no-dia-a-dia)), não uma prova: o trilha ainda não mediu quantos registros chegam completos.
  3. **"Colar o enunciado" × "com as próprias palavras" se lê só no texto do prompt**, como os pedidos copiados da tarefa em Kazemitabaar et al. (2023, Koli; seção 2.1). É candidato a sinal de nível 1 ([escopo, seção 1](../escopo.md#dois-níveis-de-acompanhamento)). A evidência sobre o que esse sinal diz é mista: Rinja et al. (B06) o ligam a nota menor; em Kazemitabaar et al. (2023, Koli) não houve associação com o pós-teste; Güner e Er (B08, seção 4) mostram quanto é comum (cerca de 19% dos prompts, com cópia parcial), não o efeito.
  4. Mesma ressalva do Rahe e Maalej (seção 2.3): a tarefa foi escolhida para a IA errar, o que empurra para correções e continuações.
- **Scholl, A. e Kiesler, N. (2024).** How novice programmers use and experience ChatGPT when solving programming exercises in an introductory course. *IEEE Frontiers in Education (FIE) 2024*. arXiv 2407.20792. **Revisado (A), texto completo** (releitura de 2026-12-14; lido na versão do arXiv). **Mesma disciplina e mesma lista de exercícios**, agora por questionário respondido por 298 alunos depois da entrega (seções III.C a III.E).
  - **Autorrelato (seção IV.A):** 84% já tinham usado o ChatGPT em trabalhos; 52% dizem usar toda semana e 18% todo dia. Para que usaram nesta lista (várias respostas): entender o problema (223), entender conceitos (178), gerar código (176), depurar (134), documentação e testes (102 cada).
  - **Limites (seção VI):** os do autorrelato (desejabilidade social, exagero, omissão) e o paradoxo do observador. Como trabalho futuro, os autores propõem **cruzar o questionário com os protocolos de conversa** para contornar o autorrelato (seção VII); os dois artigos não fazem esse cruzamento.
- **Leitura para o trilha (os dois juntos):**
  1. **Os dois artigos não se contradizem como parece.** No questionário, "entender o problema" é o uso mais marcado; nos protocolos, cerca de metade dos prompts pede a solução. Mas, no artigo do DELFI, a categoria "entender o problema" **inclui os pedidos de solução** (seção 4, tabela 2), e as unidades e amostras diferem (alunos que marcaram um uso × parcela de prompts; 298 × 213). A diferença pode ser em parte o mesmo comportamento com dois rótulos. O que fica é que os próprios autores tratam o registro como o que corrige o autorrelato, sem ter feito o cruzamento.

### 2.3 Rahe e Maalej (2025): pedir a solução depois de tentar

- **Rahe, C. e Maalej, W. (2025).** How do programming students use generative AI? *Proceedings of the ACM on Software Engineering*, 2(FSE), FSE045. arXiv 2501.10091v2. **Revisado (A), texto completo** (releitura de 2026-12-14). Experimento exploratório presencial na Universidade de Hamburgo (disciplina introdutória de engenharia de software, em alemão), novembro e dezembro de 2023 (seções 2.1.2 e 2.2.2).
  - **Desenho:** 37 alunos, uma tarefa de ler código e provocar um erro de `null`, escolhida **porque o GPT-3.5 não a resolvia bem** (só 8,8% das 80 soluções geradas para o primeiro problema estavam certas). Sem outros materiais nem internet. Foram gravados código, conversas, eventos de copiar e colar e submissões (seções 2.1.2, 2.2.2 e 3.2.4).
  - **Uso:** 23 dos 37 usaram o chat, com 177 prompts. Rótulos: Solve, Fix, Hint, Inform, Explain; dois autores rotularam, com concordância inicial de 72% (κ = 0,65), e as divergências foram resolvidas em discussão (seção 2.1.2). Pedidos de código foram 62% e de apoio 38%; 74% dos que usaram pediram a solução ao menos uma vez; pedidos de explicação foram só 6,8% (seção 3.2.3).
  - **Pedidos sem contexto (seção 3.2.3):** alguns começaram sem dizer qual era a tarefa, como se o chat já soubesse; outros pediram "não funciona, tenta de novo" sem descrever o erro, ou repetiram o enunciado.
  - **Quem diz usar IA com frequência pediu mais código do que apoio** (τ = 0,45, p = 0,03; seção 3.2.3, tabela 4). O uso do chat **não** se associou ao acerto nem, entre quem acertou, ao tempo (seção 3.2.2).
  - **Pedir a solução veio depois de tentar (seções 3.3.2 e 4.1.2):** ninguém submeteu código gerado na primeira tentativa, e a maioria fez pelo menos duas tentativas antes do primeiro pedido de código. O padrão mais comum foi submeter algo próprio, colar o próprio código no chat e pedir código. Os autores não veem intenção prévia de "colar"; leem como delegar o resto depois de falhar.
  - **Alinhamento com a IA (seções 3.3.1 e 4.1.2):** depois de um pedido de código, a submissão seguinte mudou mais e, em 62% dos casos, ficou mais parecida com o código gerado do que com a tentativa anterior; 54% das submissões feitas depois de conversar com o chat eram iguais, no sentido, ao código gerado. Vários ficaram em ciclos de erro, pedido de correção e novo erro (seção 4.1.3).
  - **O resumo conclui** que a preocupação com perda de agência "é justificada". Na minha leitura, é forte para o desenho: uma tarefa feita para o modelo errar produz ciclos de correção, e a análise de agência se apoia em 23 pessoas. Os próprios autores notam que a gravação pode ter influenciado o uso (seção 4.3.1).
- **Leitura para o trilha:**
  1. **"Tentou antes de pedir" foi lido nas submissões, não nos prompts.** O que separou delegar depois de falhar de pedir a solução logo de início foram as tentativas e os eventos de copiar e colar. O trilha, que grava mensagens ([escopo, seção 2](../escopo.md#mvp-010)), veria só uma parte: **na minha leitura**, um prompt que traz o código do próprio aluno é um sinal parcial de que houve tentativa, sem dizer quanto.
  2. **Pedido sem contexto e "tenta de novo" são visíveis na mensagem.** São candidatos a sinal de nível 1 que só dependem do texto ([escopo, seção 1](../escopo.md#dois-níveis-de-acompanhamento)); ninguém validou que digam algo sobre aprendizagem.
  3. **Mais um vocabulário de tipos de pedido**, com concordância moderada (κ = 0,65), parecido com os de Kazemitabaar et al. (2023) e do CodeAid (seções 2.1 e 2.5).

### 2.4 Perfis de interação e efeito de intervenções

- **AI in the classroom: exploring students' interaction with ChatGPT in programming learning.** *Education and Information Technologies* (2025). <https://doi.org/10.1007/s10639-025-13337-7>. **Só resumo** (autores não conferidos). *Lido completo no [B08](bloco-08-repescagem.md#4-güner-e-er-2025-os-perfis-do-b05-agora-conferidos): Güner e Er (2025), 158 alunos; ver lá os números.*
  - Cinco perfis pelo comportamento de prompt, do mais ao menos dependente: geradores de código dependentes da IA; geradores e refinadores dependentes; programadores colaborativos; refinadores assistidos pela IA; programadores independentes. A distribuição dos perfis **mudou com as intervenções** do professor, e houve diferença de pós-teste entre perfis (resumo). **Empírico.**
  - **Leitura para o trilha:** o perfil não é traço fixo do aluno; muda com o desenho da atividade. Combina com o achado da HADT de que a agência depende da fase (B03).

### 2.5 Assistentes com salvaguardas: o professor lê os pedidos (CodeHelp e CodeAid)

- **Liffiton, M., Sheese, B., Savelka, J. e Denny, P. (2023).** CodeHelp: using large language models with guardrails for scalable support in programming classes. *Koli Calling 2023*. arXiv 2308.06921. <https://arxiv.org/abs/2308.06921>. **Revisado (A), texto completo** (releitura de 2026-12-14). Relato de experiência com dados de uso e questionário.
  - Assistente que não entrega a solução, usado por 52 alunos de primeiro ano (Python) durante 12 semanas; cada pedido é avulso, sem conversa (seções 3 e 4).
  - **O professor vê tudo, aluno por aluno (seção 3.3):** uma tela lista os alunos com o número de pedidos e todos os pedidos, filtráveis por aluno, com busca e exportação.
  - **Reflexão do professor (seção 5.3), que é também autor:** os pedidos deram "um tipo inteiramente novo" de visão da aprendizagem, "mais direta e sem filtro" que o trabalho entregue, e levaram a mudar tarefas e aulas no meio do semestre. A recomendação (seção 6) é ler os pedidos com regularidade e **procurar os alunos** cujo uso não é eficaz (pedidos ineficazes repetidos, dependência excessiva).
  - Os autores dizem que ainda faltam medidas de efeito na aprendizagem (seção 7).
- **Kazemitabaar, M., Ye, R., Wang, X., Henley, A. Z., Denny, P., Craig, M. e Grossman, T. (2024).** CodeAid: evaluating a classroom deployment of an LLM-based programming assistant that balances student and educator needs. *CHI '24*. arXiv 2401.11314. **Revisado (A), texto completo** (releitura; seções 1–7 com atenção, 8 por alto). Implantação real com análise de registros, questionários e entrevistas.
  - Disciplina de **segundo ano** (C e sistemas), cerca de 700 alunos, 12 semanas; 8.132 pedidos, dos quais 7.003 de quem consentiu; codificação temática de uma amostra (κ = 0,85 para o tipo de pedido) (seções 4 e 6.1).
  - **Pedidos:** perguntas de programação (36%), depuração (32%), escrever código e explicar código (seção 6.1).
  - **Privacidade (seção 4.2):** uso, questionários e entrevistas eram **confidenciais para os professores da disciplina**; os pesquisadores só informaram, no fim, quem respondeu os questionários (valiam 1% da nota), sem dizer quem consentiu com o uso dos dados.
  - **O canal oficial não pegou todo o uso (seção 6.3.6):** num questionário anônimo, 57% dos 200 que responderam usaram o ChatGPT, embora a disciplina proibisse código gerado por IA (38% usaram os dois, 19% só o ChatGPT).
  - **O que os professores entrevistados disseram sobre ver os pedidos (seção 7.1.6):** vários queriam um painel; um lembrou que o acesso a dados individuais pode ser restrito pela GDPR e sugeriu dados agregados; outra disse que os alunos "não deveriam sentir que alguém os observa".
- **Leitura para o trilha:**
  1. **O professor ler os pedidos já foi feito e foi útil, segundo o próprio professor:** o CodeHelp é o precedente mais direto do que o escopo diz que o professor recebe ([escopo, seção 1](../escopo.md#o-que-o-professor-recebe)). Mas a avaliação é a impressão de um professor que também é autor, e o uso foi para ajustar o ensino e orientar alunos, **não para dar nota**.
  2. **Os dois projetos fizeram escolhas de privacidade opostas.** O CodeHelp mostra tudo ao professor; o CodeAid escondeu os dados dos professores da disciplina. A fala de que o aluno "não deveria sentir que alguém o observa" é quase a frase do escopo ([escopo, seção 4](../escopo.md#4-uso-no-dia-a-dia)), mas lá ela pesa **contra** o professor ver os dados individuais, e no trilha o professor vê. É uma tensão para o B07.
  3. **O registro de um canal não é o registro do uso.** Com a IA oficial disponível, mais da metade dos que responderam usou também o ChatGPT. O trilha tem o mesmo limite: o chat no navegador fica fora ([escopo, seção 2](../escopo.md#restrições-do-uso-real-e-unidade-de-trabalho)).
  4. O CodeAid é de segundo ano, um pouco acima dos outros estudos deste bloco; ainda não é o aluno avançado que falta.

### 2.6 Copilot no modo autocompletar: interação quase sem prompt (Barke et al.; Prather et al.)

- **Barke, S., James, M. B. e Polikarpova, N. (2023).** Grounded Copilot: how programmers interact with code-generating models. *Proceedings of the ACM on Programming Languages*, 7(OOPSLA1), 85–111 (referência conferida na bibliografia de Kazemitabaar et al., 2023, Koli). arXiv 2206.15000v3. **Revisado (A), texto completo** (releitura de 2026-12-14). Teoria fundamentada a partir da observação de 20 programadores (15 da academia, 5 da indústria), uma hora cada, em tarefas dos autores (seção 3).
  - **Dois modos (seção 4):** **aceleração**, quando a pessoa sabe o que fazer e usa a sugestão para ir mais rápido, validando "de olho"; e **exploração**, quando não sabe e usa a IA para ver opções, validando explicitamente (rodando, lendo a documentação).
  - **Comentários como prompt (seção 4.2.3):** quase todos escreveram comentários em linguagem natural para guiar o Copilot, sobretudo ao explorar, e vários disseram que esses comentários não eram os que escreveriam para documentar o código.
  - Quem tinha mais experiência na linguagem passou mais tempo acelerando; quem usava o Copilot pela primeira vez às vezes dependeu demais dele (seções 5.1.1 e 8).
- **Prather, J., Reeves, B. N., Denny, P., Becker, B. A., Leinonen, J., Luxton-Reilly, A., Powell, G., Finnie-Ansley, J. e Santos, E. A. (2023).** "It's weird that it knows what I want": usability and interactions with Copilot for novice programmers. *ACM Transactions on Computer-Human Interaction*. arXiv 2304.02491. **Revisado (A), texto completo** (releitura; versão publicada não conferida). Observação com pensar em voz alta e entrevista curta com 19 alunos de CS1 (C++), 30 minutos numa tarefa, no primeiro contato com o Copilot (seção 3).
  - **Dois padrões novos (seção 4.1):** **pastorear** (passar a maior parte do tempo tentando fazer a ferramenta gerar o código desejado: aceitar devagar, apagar o que acabou de aceitar, adaptar) e **derivar** (ir de uma sugestão à outra sem direção, adaptando código errado).
  - **Limites declarados (seção 5.5):** sem gravação de tela nem áudio, por exigência do comitê de ética; condição parecida com laboratório; primeiro contato, com efeito de novidade.
- **Leitura para o trilha:**
  1. **No modo autocompletar quase não há mensagem da pessoa.** Aceitar, rejeitar, apagar e adaptar sugestões acontece no editor, e os padrões dos dois estudos (aceleração, exploração, pastorear, derivar) só foram vistos por observação. O trilha, que grava mensagens ([escopo, seção 2](../escopo.md#mvp-010)), não veria nada disso; **na minha leitura**, o único rastro seriam comentários escritos para o Copilot, que ficam no código e não no registro.
  2. **O mesmo pedido pode ser aceleração ou exploração** conforme o que a pessoa já sabe. Converge com Kazemitabaar et al. (2023, CHI, seção 2.1): o significado do uso depende do conhecimento prévio.
  3. Os dois são de 2022, antes do chat e dos agentes; o modo de interação dominante mudou desde então (SWE-chat, B06, seção 3).

### 2.7 Hak et al. (2025): a intenção do prompt não é o que acontece depois

- **Hak, J., Johnson, N. L., Amoozadeh, M., Alipour, A. e Chattopadhyay, S. (2025).** Observing without doing: pseudo-apprenticeship patterns in student LLM use. *Koli Calling '25*. <https://doi.org/10.1145/3769994.3770027>. arXiv 2510.04986. **Revisado (A), texto completo** (releitura de 2026-12-14; lido na versão do arXiv). Estudo misto com observação.
  - **Desenho (seções 3.1 a 3.3):** 14 alunos de CS0 e CS1 da University of Southern California, escolhidos por já usarem IA nos trabalhos (20 elegíveis entre 57 que responderam ao convite), pagos, numa sessão de uma hora por Zoom com tela gravada e pensar em voz alta; três atividades em C++ com qualquer recurso permitido; questionários antes e depois, e entrevista.
  - **Pedido de solução nem sempre é explícito (seção 5.2.4):** 79% pediram a solução completa ao menos uma vez, muitas vezes **colando o enunciado sem nenhuma instrução**, o que os autores tratam como equivalente a pedir a solução.
  - **A intenção do prompt não decide o resultado (seções 5.2.2 e 5.3.1):** pedidos de ideias ou de planejamento muitas vezes voltaram com código completo, que o aluno adotou. Um aluno mandou o enunciado inteiro pedindo "não me dê a resposta, me ensine", recebeu o código pronto e passou a só entender a solução.
  - **O que dizem × o que fazem (seções 5.1.2 e 5.4.4):** muitos disseram usar a IA só como "último recurso", mas a tela mostrou uso logo depois do erro de compilação; 43% disseram usar o depurador e ninguém usou.
  - **Pseudoaprendizado (seção 6.1):** o aluno estuda com atenção a solução "de especialista" que a IA deu, mas não passa às etapas em que pratica sozinho; quase não pede refinamentos e cede à IA a condução do problema. Os autores sugerem, entre outras coisas, **mostrar ao aluno quanto do código veio da IA**, porque os alunos tinham pouca noção disso (seção 6.2.1).
  - **Limites (seção 7):** 14 pessoas, uma universidade, atividades que não eram trabalho de verdade, uma sessão, sem medida de aprendizagem.
- **Leitura para o trilha:**
  1. **Ler só a mensagem da pessoa pode dar crédito a uma boa intenção que não se cumpriu.** O pedido "me ensine, não me dê a resposta" é exatamente o tipo de prompt que o nível 1 leria como bom ([escopo, seção 1](../escopo.md#dois-níveis-de-acompanhamento)); o que aconteceu depois (código pronto, adotado) estava na resposta da IA e no editor. O MVP grava só as mensagens da pessoa ([escopo, seção 2](../escopo.md#mvp-010)). Na minha leitura, é o argumento mais direto até aqui de que a resposta da IA importa para o nível 1.
  2. **Colar o enunciado sem instrução aparece pela terceira vez neste bloco** (Kazemitabaar et al., 2023, Koli; Scholl et al., 2024; aqui), sempre lido no texto do prompt. É o candidato a sinal de nível 1 mais repetido. A evidência sobre o que esse sinal diz é mista: Rinja et al. (B06) o ligam a nota menor; em Kazemitabaar et al. (2023, Koli) não houve associação com o pós-teste; Güner e Er (B08, seção 4) mostram quanto é comum (cerca de 19% dos prompts, com cópia parcial), não o efeito.
  3. **O autorrelato diverge do comportamento** ("último recurso" × uso logo depois do erro; depurador declarado e não usado). Reforça o registro como fonte, mas a divergência foi vista na tela, não nos prompts.
  4. **Mostrar ao aluno a própria dependência** converge com o uso do relatório pelo próprio aluno, que o lê antes de entregar ([escopo, seção 5](../escopo.md#adoção-apresentação-e-incentivo)). É sugestão dos autores, não testada.

### 2.8 Textos de posição e o grupo de trabalho do ITiCSE (Becker et al.; Denny et al.; Prather et al.)

- **Becker, B. A., Denny, P., Finnie-Ansley, J., Luxton-Reilly, A., Prather, J. e Santos, E. A. (2023).** Programming is hard – or at least it used to be: educational opportunities and challenges of AI code generation. *SIGCSE 2023*. arXiv 2212.01020. **Revisado (A, texto de posição), texto completo** (releitura de 2026-12-14; seções 4 a 6 com atenção).
  - **Autoria (seção 5.1.2):** é difícil distinguir a sugestão do Copilot do autocompletar comum do editor; se o aluno não consegue distinguir, seria injusto tratar o uso como fraude, e fica em aberto quanto conteúdo pode ser gerado por máquina sem tirar a autoria da pessoa.
  - **Conclusão (seção 6):** a ênfase deve passar de escrever código para ler e avaliar código.
- **Denny, P., Prather, J., Becker, B. A., Finnie-Ansley, J., Hellas, A., Leinonen, J., Luxton-Reilly, A., Reeves, B. N., Santos, E. A. e Sarsa, S. (2024).** Computing education in the era of generative AI. *Communications of the ACM*. arXiv 2306.02608 (versão aceita em junho de 2023). **Revisado (B, ensaio), texto completo.**
  - Soluções geradas por IA "não deixam rastro" de comunicação com outra pessoa, ao contrário de encomendar o trabalho a terceiros (seção 2.2.1).
  - Propõe tarefas de especificação e de descrever passos computacionais em linguagem natural; isso seria uma habilidade nova a ensinar (seções 3.4.2 e 3.4.3). Conclui com "adotar ou perecer" (seção 4).
- **Prather, J., Denny, P., Leinonen, J., Becker, B. A. et al. (2023).** The robots are here: navigating the generative AI revolution in computing education. *ITiCSE Working Group Reports*. arXiv 2310.00658. **Revisado (B, relatório de grupo de trabalho), lido em parte** (seções 4.2, 4.4.5, 5.1, 5.4 e 8.1 com atenção; o resto por alto). Revisão de literatura, questionário com 57 professores e 171 alunos (recrutados por listas e bola de neve), entrevistas com 22 educadores escolhidos por terem planos concretos de mudança, e testes de desempenho de modelos.
  - **Avaliação (seção 5.4):** os entrevistados relatam provas presenciais e orais, menos peso no trabalho de casa e, como alternativa, **avaliar o processo**: entrega em etapas, reflexão, entrevistas, portfólios ou diários, apresentações. Um entrevistado diz que a entrega escrita deixou de ser evidência de que houve trabalho intelectual; outro, que corrigir o processo vai dar muito mais trabalho ao professor.
  - **Alunos (seção 4.4.5):** a maioria acha que a IA deve ser permitida conforme a situação (nível da disciplina, peso da avaliação, objetivo e tamanho da tarefa) ou conforme o **como** (com entendimento, não copiar e colar às cegas) e o **quanto** (partes, não a solução inteira).
  - **Dados (seção 8.1):** poucos conjuntos de dados públicos têm conversas de alunos com a IA.
- **Leitura para o trilha:**
  1. **A falta de rastro é o ponto de partida do trilha.** Denny et al. veem a ausência de rastro como risco de fraude; o escopo cria o rastro, mas com outra premissa: abraçar a IA, não detectar o uso ([escopo, seção 1](../escopo.md#premissa-abraçar-a-ia-não-lutar-contra-ela)). Becker et al. dão um argumento a favor dessa premissa: a fronteira entre sugestão da IA e autocompletar já é difusa.
  2. **Na lista de formas de avaliar o processo do grupo de trabalho não aparece o registro de prompts.** Aparecem diário, entrevista, entrega em etapas. Na minha leitura, o trilha seria mais uma forma nessa lista, que precisa responder à objeção do custo para o professor.
  3. **O critério dos alunos ("como" e "quanto") é parcialmente o que o nível 1 tenta ler**: pedir partes ou a solução inteira aparece na mensagem; copiar com ou sem entendimento, não ([escopo, seção 1](../escopo.md#dois-níveis-de-acompanhamento)).
  4. Os três textos são de 2022–2023 e escritos em grande parte pelo mesmo grupo de autores; contam como uma voz, não três.

### 2.9 Lau e Guo (2023): o que os professores planejavam no começo de 2023

- **Lau, S. e Guo, P. J. (2023).** From "ban it till we understand it" to "resistance is futile": how university programming instructors plan to adapt as more students use AI code generation and explanation tools such as ChatGPT and GitHub Copilot. *ICER '23*. <https://doi.org/10.1145/3568813.3600138>. **Revisado (A), texto completo** (releitura de 2026-12-14; cópia de acesso público da NSF). Entrevistas com 20 professores de programação introdutória de 9 países, no começo de 2023, como exercício de imaginar o futuro (seções 4 e 4.4).
  - **Todos começaram pela fraude** sem que a pergunta tocasse nisso; a preocupação era tirar boa nota sem aprender (seção 5.2).
  - **Uma professora já pedia a conversa entregue:** um exercício opcional em que o aluno resolve um problema com o ChatGPT e entrega a **transcrição anotada com reflexões** (seção 5.2).
  - **Avaliar o processo, como em engenharia de software (seção 5.3):** um professor lembra que nessas disciplinas já se avalia o processo (ramos, pull requests, revisão de código dos colegas) e pergunta se dá para levar isso ao CS1; ele mesmo ressalva que uma IA futura pode inventar explicações convincentes do processo.
  - **Avaliar projetos abertos pela história do trabalho com a IA (seção 5.4):** "me conte o que você tentou fazer com a IA e não deu certo, e por quê"; quem só apertou o botão não tem história para contar.
  - **Cinco professores contrários à IA no início do curso queriam usá-la em disciplinas avançadas**, como laboratórios de engenharia de software (seção 7).
  - **Limites (seção 4.4):** maioria dos Estados Unidos, entrevistas só em inglês, respostas ancoradas nas ferramentas de 2023.
- **Leitura para o trilha:**
  1. **O desenho do trilha já aparece como ideia de professor**, em duas peças: a avaliação do processo pelo pull request, como em engenharia de software, e a conversa entregue com reflexão. O escopo junta as duas: a trajetória vai junto com o PR ([escopo, seção 4](../escopo.md#4-uso-no-dia-a-dia)). Em 2023 era ideia, não prática avaliada.
  2. **A ressalva do próprio professor vale para o trilha:** uma explicação do processo pode ser fabricada. O registro gravado a cada prompt é mais difícil de fabricar do que uma narrativa, mas, na minha leitura, só se o aluno não puder editá-lo antes de entregar, e o escopo também quer que o aluno leia o relatório antes ([escopo, seção 5](../escopo.md#adoção-apresentação-e-incentivo)). As duas coisas precisam conviver.
  3. **Disciplinas avançadas de engenharia de software são onde até os professores resistentes aceitavam a IA.** Aproxima o público do trilha (projetos com PR) do lugar onde a IA era mais aceita em 2023.

### 2.10 Akçapınar e Sidan (2024): o registro mostrou a resposta errada copiada

- **Akçapınar, G. e Sidan, E. (2024).** AI chatbots in programming education: guiding success or encouraging plagiarism. *Discover Artificial Intelligence*, 4, 87. <https://doi.org/10.1007/s44163-024-00203-7>. **Revisado (A), texto completo, acesso aberto** (releitura de 2026-12-14). Quase-experimento de um grupo, com pré e pós-teste.
  - **Contexto (seções 3.1 a 3.3):** 45 alunos de primeiro ano de Tecnologias Educacionais da Universidade Hacettepe (Turquia), introdução à programação em C#. Os autores fizeram um **assistente próprio** (GPT-3.5 Turbo) que grava num banco de dados **prompt, resposta, horário e identificação do aluno**; os alunos foram avisados da gravação e consentiram.
  - **Desenho (seção 3.2):** na prova intermediária, a mesma prova duas vezes em 30 minutos cada, a primeira sem IA e a segunda com o assistente liberado; a nota foi a média das duas. A nota subiu de 48,3 para 74,5 (d = 1,56) (seção 4.1).
  - **Uma questão em que o modelo erra (seções 3.4 e 4.2):** 42 dos 45 usaram o assistente nela; 36 receberam a resposta errada; desses, **22 colaram a resposta errada no campo de resposta**, 11 responderam errado com base nela e só 3 a ignoraram e acertaram. Outros 6 acertaram porque **perguntaram de outro jeito** e o modelo não errou.
  - **Limites:** um grupo só, sem controle; a segunda prova repete as questões da primeira, então a subida da nota mistura a ajuda da IA com o efeito de refazer a mesma prova (os autores não discutem isso). Os próprios autores chamam o trabalho de investigação preliminar com poucos alunos (seção 6).
- **Leitura para o trilha:**
  1. **O achado sobre a resposta errada só existe porque o registro tinha a resposta da IA.** Pelo prompt sozinho, não se sabe que a IA errou nem que o aluno copiou. Converge com Hak et al. (2025, seção 2.7): para julgar o uso, a resposta pesa tanto quanto o pedido. O MVP grava só a mensagem da pessoa ([escopo, seção 2](../escopo.md#mvp-010)).
  2. **A forma de perguntar mudou o que a IA respondeu**: seis acertaram porque o prompt foi outro. Na minha leitura, é um indício pequeno de que a formulação do prompt tem efeito no resultado, que é a premissa do nível 1 ([escopo, seção 1](../escopo.md#dois-níveis-de-acompanhamento)); o estudo não analisa o que diferenciava esses prompts.
  3. **Não sustenta a "rubrica de qualidade do prompt"** do item de Elnaffar et al. em que é o único estudo citado (seção 1): o estudo não propõe rubrica nem avalia prompts.

## 3. Catálogo de métodos e categorias (checkpoint 3)

### 3.1 Tabela comparativa

| Estudo | Amostra e contexto | Ferramenta | Dados | Método | Categorias |
|---|---|---|---|---|---|
| Kazemitabaar et al. (2023) | 33 alunos de 10 a 17 anos, Python | Codex | Logs do ambiente | Análise temática | Prompt único, passo a passo, híbrida, manual |
| Scholl et al. (2024) | 213 alunos de CS1, Alemanha | ChatGPT-3.5 | Prompts e respostas entregues | Codificação qualitativa (Mayring) e contagem | Tipos de pedido (solução, correção…); grupos por volume |
| Prather et al. (2024) | 21 alunos de CS1, C++ | Copilot e ChatGPT | Observação, entrevista, tela, olhar | Qualitativo | Dificuldades metacognitivas (5 antigas, 3 novas) |
| Rahe e Maalej (2025) | 37 alunos (23 usaram o chat) | ChatGPT monitorado | Conversas, código, copiar e colar, submissões | Exploratório | Grau de delegação; pedir depois de tentar |
| EIT (2025) | 158 alunos (conferido no B08) | ChatGPT | Prompts | Perfis | Cinco perfis de dependência |
| CodeAid (Kazemitabaar et al., 2024) | ~700 alunos de 2º ano, C | Assistente próprio | 7.003 pedidos e respostas, questionários, entrevistas | Codificação temática, κ = 0,85 | Tipos de pedido (pergunta, depuração, escrever, explicar) |
| Hak et al. (2025) | 14 alunos de CS0 e CS1, C++ | Qualquer LLM | Tela, voz, prompts, entrevistas | Codificação indutiva conjunta | Intenções do prompt × ações depois; pseudoaprendizado |
| Akçapınar e Sidan (2024) | 45 alunos de 1º ano, C# | Assistente próprio | Prompts, respostas, notas | Pré e pós-teste; leitura dos registros de uma questão | Copiou a resposta errada / usou / ignorou |
| Alves e Cipriano (2025), B02 | 37 logs de grupo (69 alunos), 1º ano, Java, Portugal | ChatGPT | Prompts, respostas e conclusão entregues; código do projeto | Categorias definidas pelos autores, contagem | Tipo de prompt; contexto e restrições; alternativa pedida; decisão e critério |
| Silva et al. (2025), RENOTE | 13 alunos de 2º semestre, C++ (UFSM) | ChatGPT | Conversas exportadas pelos alunos | Análise de conteúdo (Bardin) | Solução pronta, metacomunicação, explicação, código próprio, dicas, ajustes |
| Branco et al. (2025) | 28 alunos de 5º período, eng. de software (UFPI) | Assistente próprio (GPT-4o) | Prompts, respostas, curtidas | Contagens, nuvens de palavras, bigramas | Experiência profissional × estilo do prompt |
| Ma et al. (2026), B04 | 71 alunos, Python, Japão | GPT-4o | Prompts e submissões | Codificação indutiva, kappa 0,88; sequências | 10 códigos em 4 categorias (conceitual, implementação, depuração, reflexiva) |
| Shakiba e Chaffey (2026), B03 | 105 alunos, eng. de software, Austrália | Várias | Prompts dos diários de IA | Codificação dedutiva, kappa ponderado 0,88; modelos mistos | HADT, T0 a T5 |

### 3.2 Categorias que se repetem

1. **Delegação total** aparece em todos: prompt único (Kazemitabaar), pedido de solução (Scholl; Rahe e Maalej), gerador dependente (EIT), T0 (HADT). É o "colou o enunciado e mandou resolver". **Colar o enunciado** sem instrução foi contado em Kazemitabaar et al. (Koli), Scholl et al. e Hak et al.: é o sinal mais repetido que se lê só no texto do prompt. A evidência sobre o que esse sinal diz é mista: Rinja et al. (B06) o ligam a nota menor; em Kazemitabaar et al. (2023, Koli) não houve associação com o pós-teste; Güner e Er (B08, seção 4) mostram quanto é comum (cerca de 19% dos prompts, com cópia parcial), não o efeito.
2. **Divisão do problema pelo aluno**: passo a passo, híbrida (Kazemitabaar); pedir componente, especificar restrições (HADT T2, T3).
3. **Correção e depuração**: correções (Scholl), depuração (Ma), análise do sistema com evidência (HADT T4).
4. **Pedidos de conceito ou explicação**: conceitual (Ma), consultar conhecimento (HADT T1).
5. **Reflexão** é rara onde é medida (1,6% em Ma et al.).

### 3.3 Métodos

- Quase todos usam **codificação qualitativa feita por pessoas**, com concordância entre codificadores quando é relatada: κ de cerca de 0,88 em Ma et al. e na HADT, 0,85 no CodeAid, 0,65 em Rahe e Maalej; Scholl et al. e Hak et al. não relatam concordância. Nenhum dos estudos lidos usou LLM para codificar.
- Os estudos de trajetória (Ma et al.) acrescentam **análise de sequência** e agrupamento.
- A maioria analisa **prompts**. Tinham também as respostas Scholl et al., CodeAid, Akçapınar e Sidan e Branco et al.; Rahe e Maalej tinham código, submissões e copiar e colar; Prather et al. e Hak et al. tinham tela e entrevista.
- **Os achados mais fortes sobre o que o aluno fez com a IA vieram de fora do prompt:** a resposta errada copiada (Akçapınar e Sidan), o pedido "me ensine" que voltou com código pronto (Hak et al.), a tentativa antes de pedir (Rahe e Maalej). Na minha leitura, é o ponto metodológico do bloco que mais pesa para o MVP, que grava só a mensagem da pessoa.

## 4. Relação entre padrão de uso e aprendizagem

- **Delegar tudo ajuda na tarefa e pode atrapalhar a seguinte, feita sem IA** (Kazemitabaar et al., 2023, Koli). **Empírico, mas com jovens de 10 a 17 anos e sem efeito significativo no pós-teste.** No experimento controlado com os mesmos jovens (Kazemitabaar et al., 2023, CHI), ter a IA **não piorou** o desempenho sem IA, e quem sabia mais antes ganhou na retenção.
- **O padrão não se associou à nota da tarefa** em Ma et al. (2026), só ao número de submissões (seção 4.3.3, lida na releitura). Em Rahe e Maalej (2025), usar o chat não se associou ao acerto.
- **Com a IA liberada, a nota de prova sobe** (Akçapınar e Sidan, 2024: 48 → 74), mas a segunda prova repetia a primeira, e isso mede desempenho com ajuda, não aprendizagem.
- **Ilusão de competência** em quem já tinha dificuldade (Prather et al., 2024). **Qualitativo, n = 21.**
- **Experimentos controlados** com IA só foram vistos fora da programação universitária. Bastani et al. (2025), em matemática no ensino médio, acharam **dano** à aprendizagem sem salvaguardas (B08, seção 6.7). Fan et al. (2025), em escrita, acharam nota maior **sem ganho** de conhecimento nem de transferência, o que não é dano medido (B04, lido completo na releitura).

**Conclusão:** a evidência de que padrões de uso **predizem** aprendizagem em programação universitária é **fraca e preliminar**. A evidência de que delegar tudo é um padrão comum e reconhecível é **forte** (aparece em todos os estudos).

## 5. Estudos brasileiros (subpergunta 8)

A primeira busca achou, só por trechos de busca, quatro estudos; dois deles foram lidos na releitura (marcados abaixo):
- um estudo exploratório de 2026 com 88 alunos de ensino **técnico** em lógica de programação, com IA mediada pelo professor;
- um estudo com 37 alunos de Programação e Estrutura de Dados II comparando duplas aluno+IA com aluno+aluno (RENOTE) — **lido**, abaixo;
- um levantamento nacional de 2023 sobre a percepção dos alunos (produtividade, mas medo de dependência);
- um mapeamento sistemático na REIC sobre IA generativa no ensino de programação — **lido**, abaixo.

Na releitura (2026-12-14), uma nova busca na SBC OpenLib achou mais dois estudos. Os quatro abaixo foram lidos inteiros, pelo visualizador de PDF do próprio site:

- **Branco, B. M. C. C., Melo Neto, A. L., Avelino, G. A. e Machado, V. P. (2025).** Avaliando o papel do GPT-4o na aprendizagem de engenharia de software: um relato de experiência. *SBES 2025* (Trilha de Educação), 470–481. <https://doi.org/10.5753/sbes.2025.10716>. **Revisado (A), texto completo.** Relato de experiência estruturado.
  - **Contexto (seção 4):** Engenharia de Software II, **5º período** de Ciência da Computação da UFPI, projeto completo em grupos. Uma ferramenta própria (GPT-4o) foi liberada em duas etapas, requisitos e testes, com aula de treino em padrões de prompt. Cada uso gastava uma de dez "vidas", que voltavam uma a cada cinco minutos, **para incentivar prompts cuidadosos**. O banco guardava **prompt, resposta, matrícula e curtir/não curtir** (seções 4.1 e 4.4).
  - **Dados:** 28 alunos, 168 interações; 7 disseram ter experiência profissional (4 estagiários, 3 profissionais). Só 66 interações foram curtidas e 14 reprovadas; as 88 sem avaliação foram somadas às reprovadas (seções 4.4 e 5).
  - **Achados (seção 5):** tamanho do prompt e da resposta sem correlação com a curtida; nas nuvens de palavras e bigramas, prompts curtidos tinham mais código e mais contexto do domínio. Quem não tinha experiência escreveu prompts **mais longos** e mais genéricos; quem tinha, prompts curtos e cheios de código, com mais curtidas (52% × 36%).
  - **Proposta (seção 6):** usar **o conteúdo dos prompts como métrica de avaliação formativa**: "ao observar a evolução da linguagem de um aluno, o professor pode entender como está a assimilação do conteúdo".
  - **Limites (seção 7, dos autores):** curtida opcional e somada à ausência de avaliação; só 7 com experiência; uso voluntário. Na minha leitura, falta também teste estatístico nas comparações de conteúdo (são nuvens de palavras e contagens), e a curtida mede satisfação, não aprendizagem.
- **Silva Junior, S. M., Freitas, R. A. B., Morais, M. A. C. e Costa, D. L. V. (2023).** ChatGPT no auxílio da aprendizagem de programação: um estudo de caso. *SBIE 2023*, 1375–1384. <https://doi.org/10.5753/sbie.2023.234873>. **Revisado (A), texto completo.** 60 alunos do ensino médio integrado ao técnico (IFPI); pré-teste sem IA e pós-teste de mesmo nível com o ChatGPT liberado, e questionário de percepção (seção 3). Os autores dizem que o acerto subiu de forma "significativa", mas não há teste estatístico, e as conversas não foram gravadas nem analisadas (seções 3.3 e 4).
- **Silva, T. L., Vidotto, K. N. S., Tarouco, L. M. R. e Silva, P. F. (2025).** AI pair programming: estudo sobre o uso do ChatGPT como par de programação. *RENOTE*, 24(2), 231–242. <https://seer.ufrgs.br/index.php/renote/article/view/153547>. **Revisado (A), texto completo**; o PDF não traz DOI.
  - **Contexto (seção 4):** Sistemas de Informação da UFSM, **2º semestre**, C++. 13 alunos usaram o ChatGPT como "navegador" e 24 trabalharam em 12 duplas; os grupos foram equilibrados pela nota da disciplina anterior. Os alunos foram orientados a **não pedir a solução completa**.
  - **Dados:** os próprios alunos **exportaram a conversa e a mandaram por e-mail** ao fim de cada atividade. As mensagens foram classificadas por análise de conteúdo (Bardin), sem concordância entre codificadores relatada.
  - **Achados (seção 5.2):** de 2 a 31 interações por aluno (média 13,1). A categoria mais frequente foi **pedir a solução pronta (37,65%)**, quase sempre colando o enunciado; depois metacomunicação (22,35%), explicação (13,53%), envio de código próprio (9,41%), dicas passo a passo (8,82%) e ajustes no código gerado (8,24%). O artigo não diz quantas mensagens são.
  - **Motivação (seção 5.3):** o grupo com IA deu nota maior à utilidade (U = 33; p = 0,04). Na seção 5.3.7, porém, os autores dizem que não aplicaram testes de significância; o texto se contradiz. Não há medida de aprendizagem.
- **Sousa, J. F. e Silveira, F. R. V. (2026).** Mapeamento sistemático sobre o uso de IAs generativas no ensino de programação. *Revista Eletrônica de Iniciação Científica em Computação*, 24, 1. <https://doi.org/10.5753/reic.2026.7169>. **Revisão (B), texto completo.** 66 estudos de 1.048, em ACM, IEEE, ScienceDirect e SOL SBC, com busca até fevereiro de 2025. As seis perguntas tratam de usos, benefícios, desafios, ferramentas, níveis de ensino e linguagens; **nenhuma trata de registro das conversas nem de avaliação**. Só quatro estudos vêm da SOL SBC: Silva Junior et al. (2023, acima), Lira et al. (2024, EduComp, uso de geradores de código por alunos, não lido), Santos e Pereira (2024, alunos cegos) e o mapeamento de Silva et al. (2024, RENOTE). Os estudos da UFPI e da UFSM saíram depois do fim da busca.

**Leitura para o trilha (estudos brasileiros):**

1. **O estudo da UFPI é o mais próximo do trilha achado no Brasil:** disciplina avançada de engenharia de software, projeto em grupo, prompts gravados e a proposta explícita de ler os prompts para acompanhar o aluno. É também, entre os lidos, o caso que mais se aproxima do aluno avançado que falta na literatura, embora sem ferramenta agêntica.
2. **A evidência para a proposta é fraca:** curtida opcional, nuvens de palavras, sete pessoas no grupo com experiência. Serve de precedente e de contato, não de validação.
3. **Prompt longo não foi prompt melhor:** quem não tinha experiência escrevia mais. Junta-se a Scholl et al. (seção 2.2): contagens simples (número ou tamanho de prompts) não indicam qualidade.
4. **No estudo da UFSM, pedir a solução pronta colando o enunciado foi o uso mais comum mesmo com a orientação contrária.** É a quarta contagem desse sinal neste bloco, com iniciantes; o estudo não o liga à aprendizagem.
5. **A entrega foi manual nos dois estudos de sala de aula sem ferramenta própria** (UFSM por e-mail; Scholl et al., seção 2.2, por planilha). Na UFSM a perda não foi relatada; em Scholl et al. foi grande.
6. **A ferramenta mudou o comportamento de propósito** (as "vidas" para forçar prompts cuidadosos). Na minha leitura, é o oposto do "liso e invisível" do escopo ([escopo, seção 4](../escopo.md#4-uso-no-dia-a-dia)), e lembra que um registro que interfere no uso mede outra coisa.

**Lacuna, revista:** há dois estudos brasileiros que leem as conversas de alunos de graduação com a IA (UFPI, 5º período, e UFSM, 2º semestre, ambos de 2025), com evidência fraca; nenhum liga o padrão à aprendizagem nem usa o registro para avaliar com nota. O mapeamento da REIC não pergunta por registros nem por avaliação e não alcança os dois. Lira et al. (2024, EduComp) não foi lido.

## Lacunas

- Nenhuma revisão separa estudos com iniciantes e com alunos avançados.
- Nenhum estudo lido avalia **ferramentas agênticas**; fica para o B06.
- Ghimire e Edwards (2024, AIED) ficou sem acesso (ver plano de releitura).
- Nenhum estudo compara a leitura só dos prompts com a leitura de prompt e resposta, que é a pergunta que o MVP levanta.

## Paywall a recuperar

| Trabalho | Por que importa | Prioridade |
|---|---|---|
| Ghimire e Edwards (2024), AIED, pp. 259–267 | Uso de ChatGPT em disciplinas introdutórias; sem cópia aberta achada | Baixa |

## Fontes lidas

| Referência | Nível | Acesso | O que serviu |
|---|---|---|---|
| Elnaffar, Rashidi e Abualkishik (2026), *IJLTER* 25(1); arXiv 2510.03884 | B (revisão) | Texto completo, versão publicada (releitura) | Mapa do campo; dependência como preocupação relatada, não medida; avaliar prompt e código aparece só como sugestão |
| Kazemitabaar et al. (2023), Koli Calling | A | Texto completo (releitura) | Quatro abordagens; 52% dos prompts copiados do enunciado; autorregulação visível no editor, não no prompt |
| Liffiton et al. (2023), CodeHelp, Koli Calling | A | Texto completo (releitura) | O professor lê os pedidos de cada aluno; visão "sem filtro", usada para ensinar, não para dar nota |
| Kazemitabaar et al. (2024), CodeAid, CHI | A | Texto completo (releitura) | Dados escondidos dos professores; 57% usaram também o ChatGPT; professores pedem painel, mas citam GDPR e o aluno observado |
| Barke, James e Polikarpova (2023), OOPSLA | A | Texto completo (releitura) | Aceleração × exploração; comentários como prompt; quase nada passa por mensagem |
| Becker et al. (2023), SIGCSE | A | Texto completo (releitura) | Autoria difusa entre sugestão da IA e autocompletar; ler e avaliar código |
| Denny et al. (2024), CACM | B | Texto completo (releitura) | Gerar com IA "não deixa rastro"; especificação como habilidade |
| Prather et al. (2023), *The robots are here*, ITiCSE | B | Em parte (releitura) | Avaliar o processo sem registro de prompts; alunos julgam pelo "como" e "quanto" |
| Scholl e Kiesler (2024), FIE | A | Texto completo (releitura) | Mesma turma do DELFI, por questionário; autorrelato a cruzar com os protocolos |
| Hak et al. (2025), Koli Calling | A | Texto completo (releitura) | Pedido "me ensine" voltou com código pronto; autorrelato × tela; pseudoaprendizado |
| Lau e Guo (2023), ICER | A | Texto completo (releitura) | Professores: fraude primeiro; avaliar o processo pelo PR; transcrição com reflexão; IA aceita em disciplinas avançadas |
| Akçapınar e Sidan (2024), Discover AI | A | Texto completo (aberto) | Assistente próprio grava prompt e resposta; 22 de 36 colaram a resposta errada; não propõe rubrica |
| Nathaniel et al. (2025), IJAIED | B | Texto completo (aberto) | Revisão de 40 estudos; um só analisa conversas; quadro propõe registros de conversa na avaliação, sem validação |
| Branco et al. (2025), SBES | A | Texto completo | UFPI, 5º período, engenharia de software; prompts gravados; propõe o conteúdo dos prompts como avaliação formativa; evidência fraca |
| Silva et al. (2025), RENOTE | A | Texto completo | UFSM, 2º semestre; conversas mandadas por e-mail; solução pronta em 37,65% mesmo com orientação contrária; estatística contraditória |
| Sousa e Silveira (2026), REIC | B | Texto completo | Mapeamento de 66 estudos até fev. 2025; não pergunta por registros nem avaliação |
| Silva Junior et al. (2023), SBIE | A | Texto completo | Ensino técnico; pré e pós-teste sem estatística; conversas não gravadas |
| Rahe e Maalej (2025), FSE | A | Texto completo (releitura) | Pedir a solução veio depois de tentar, visto nas submissões; código converge para o gerado |
| Prather et al. (2023), TOCHI | A | Texto completo (releitura) | Iniciantes com Copilot: pastorear e derivar, vistos só por observação |
| Kazemitabaar et al. (2023), CHI | A | Texto completo (releitura) | Experimento: a IA não piorou o desempenho sem IA; efeito depende do conhecimento prévio |
| Scholl, Schiffner e Kiesler (2024), DELFI | A | Texto completo (releitura) | Protocolos entregues; volume de prompts × pedidos de solução; 92 de 305 descartados na entrega manual |
| EIT (2025), s10639-025-13337-7 | A | Só resumo | Perfis mudam com intervenção |

## Perguntas para o pedagogo

1. O professor da PUCPR já pediu aos alunos que entregassem a conversa com a IA? O que ele leu nela?
2. "Muitos prompts" é visto como bom ou ruim? Os dados de Scholl et al. sugerem que depende do tipo de prompt, não do número.
3. O que pesaria mais numa conversa com o aluno: o padrão de uso (delegar tudo) ou o resultado numa tarefa sem IA?
4. Para o professor, ler o pedido do aluno sem a resposta da IA basta para julgar o uso? Hak et al. e Akçapınar e Sidan sugerem que não.

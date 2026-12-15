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
  - **Sobre avaliação (p. 13):** entre as implicações, os autores dizem que novas rubricas "devem avaliar a qualidade do prompt e a correção do código" e que professores podem usar agentes próprios para registrar e analisar as interações dos alunos, citando **um** estudo (Akçapınar e Sidan, 2024). Na conclusão (seção 6.5), dizem que o estudo "demonstra" que a engenharia de prompt revolucionou o ensino de programação; a revisão contou menções, não mediu isso.
- **Leitura para o trilha:**
  1. **A proposta mais próxima do trilha nesta revisão é uma frase:** avaliar a qualidade do prompt ao lado da correção do código, o que lembra os dois níveis do escopo ([escopo, seção 1](../escopo.md#dois-níveis-de-avaliação)). Mas é implicação dos autores, apoiada num único estudo, sem rubrica nem validação.
  2. **A revisão trata o prompt como habilidade a ensinar, não como registro do processo a ler.** Nenhum dos achados resumidos usa o histórico de prompts para avaliar o aluno.
  3. "Dependência excessiva" em dois terços dos estudos é **preocupação relatada**, não medida; não serve de prevalência.
- **Prather, J. et al. (2023).** The robots are here: navigating the generative AI revolution in computing education. *ITiCSE Working Group Reports*. arXiv 2310.00658. **Não lido** neste bloco (só o registro da calibração).

**Leitura:** as revisões confirmam que o campo é grande e recente, mas que a evidência é sobretudo descritiva. "Dependência excessiva" aparece como preocupação na maioria dos estudos, sem medida comum.

## 2. Estudos com chat e Copilot (checkpoint 2)

### 2.1 Kazemitabaar et al. (2023): quatro jeitos de usar o gerador de código

- **Kazemitabaar, M. et al. (2023).** How novices use LLM-based code generators to solve CS1 coding tasks in a self-paced learning environment. *Koli Calling 2023*. arXiv 2309.14049. <https://arxiv.org/abs/2309.14049>. **Revisado (A)**; lido verbatim até a seção 4.4; o resto por resumo da ferramenta.
  - 33 alunos de **10 a 17 anos** (não universitários; o subconjunto com Codex de um estudo com 69), 45 tarefas de Python com o Codex num ambiente autoguiado; cada tarefa tinha uma parte de modificação feita **sem IA** (seções 3.1 e 3.2). **Empírico.**
  - Quatro abordagens (resumo): **um único prompt** (a IA gera a solução inteira), **passo a passo** (o aluno divide o problema e pede cada parte), **híbrida** (o aluno escreve parte e a IA o resto) e **manual**. Pelo resumo da ferramenta, o prompt único foi a mais frequente (cerca de 46%, n ≈ 628; o texto não nomeia o denominador, que parece ser as 1.379 tarefas entregues; não conferido verbatim).
  - O **prompt único** deu a maior taxa de acerto na tarefa feita com IA e a **menor** na modificação seguinte, feita sem IA (resumo). **Empírico.** Pelo resumo da ferramenta, nenhuma abordagem se associou de forma significativa ao pós-teste; os autores tratam as tendências (híbrida positiva, prompt único negativo) como provisórias.
  - Sinais codificados verbatim: pedir à IA código parecido com o que já estava no editor (135 usos), "o que pode indicar dependência excessiva" (seção 4.2); tentar manualmente antes de pedir, lido como **autorregulação** (seção 4.1.3); comparar a própria solução com a da IA e editar a própria (seção 4.1.5).

### 2.2 Scholl, Schiffner e Kiesler (2024): protocolos de conversa entregues pelos alunos

- **Scholl, A., Schiffner, D. e Kiesler, N. (2024).** Analyzing chat protocols of novice programmers solving introductory programming tasks with ChatGPT. *DELFI 2024*, 63–79. <https://doi.org/10.18420/delfi2024_05>. **Revisado (A)**; lido verbatim até parte da seção 6.
  - Disciplina introdutória da Universidade Goethe de Frankfurt, inverno de 2023/24; uso do ChatGPT-3.5 **voluntário**, com dois pontos extras de incentivo; 213 alunos com dados válidos e 2.335 prompts (mediana de 7 por aluno) (seções 3.1 e 4). Os alunos entregaram **prompts e respostas** (seção 3.1). **Empírico.**
  - Análise qualitativa (Mayring), por dois autores, com contagens (seção 3.3). Pedidos de solução foram **1.232 de 2.335 prompts** (cerca de 53%); o total não aparece no texto, é a soma da tabela 1 (213 + 416 + 603).
  - Os alunos foram divididos pelo número de prompts: entre os que fizeram poucos (0 a 5), cerca de **81%** dos prompts do grupo eram pedidos de solução (213 de 262); entre os que fizeram muitos (12 ou mais), **41%** (603 de 1.461). A parcela de correções, também em prompts do grupo, subiu de cerca de 3% (8 de 262) para 22% (319 de 1.461) (seção 4). Os autores leem o grupo de muitos prompts como quem usa a IA como **parceira de aprendizagem**. **Empírico.**
  - Limitação (seção 6, verbatim): uma turma, uma universidade. Pelo resumo da ferramenta, os autores citam também o **paradoxo do observador**: os alunos sabiam que os protocolos seriam estudados.
  - **Leitura para o trilha:** é o caso mais próximo do uso pretendido do trilha (o aluno entrega o registro). O achado contradiz em parte a intuição de que "muitos prompts = dependência": quem fez mais prompts pediu **menos** soluções prontas e corrigiu mais. **Número de prompts não indica, sozinho, nem dependência nem autonomia.**

### 2.3 Rahe e Maalej (2025)

- **Rahe, C. e Maalej, W. (2025).** How do programming students use generative AI? *Proceedings of the ACM on Software Engineering*, 2(FSE), FSE045. arXiv 2501.10091. **Só resumo.**
  - Experimento exploratório com 37 alunos, com acesso monitorado ao ChatGPT numa tarefa de escrever código. Quem dizia usar IA com frequência pediu mais a **solução inteira**; quem dependia da IA tendia a seguir a sugestão dela **mesmo quando era uma abordagem completamente diferente** da sua. Os autores concluem que a preocupação com perda de **agência** é justificada. **Empírico.**

### 2.4 Perfis de interação e efeito de intervenções

- **AI in the classroom: exploring students' interaction with ChatGPT in programming learning.** *Education and Information Technologies* (2025). <https://doi.org/10.1007/s10639-025-13337-7>. **Só resumo** (autores não conferidos). *Lido completo no [B08](bloco-08-repescagem.md#4-güner-e-er-2025-os-perfis-do-b05-agora-conferidos): Güner e Er (2025), 158 alunos; ver lá os números.*
  - Cinco perfis pelo comportamento de prompt, do mais ao menos dependente: geradores de código dependentes da IA; geradores e refinadores dependentes; programadores colaborativos; refinadores assistidos pela IA; programadores independentes. A distribuição dos perfis **mudou com as intervenções** do professor, e houve diferença de pós-teste entre perfis (resumo). **Empírico.**
  - **Leitura para o trilha:** o perfil não é traço fixo do aluno; muda com o desenho da atividade. Combina com o achado da HADT de que a agência depende da fase (B03).

## 3. Catálogo de métodos e categorias (checkpoint 3)

### 3.1 Tabela comparativa

| Estudo | Amostra e contexto | Ferramenta | Dados | Método | Categorias |
|---|---|---|---|---|---|
| Kazemitabaar et al. (2023) | 33 alunos de 10 a 17 anos, Python | Codex | Logs do ambiente | Análise temática | Prompt único, passo a passo, híbrida, manual |
| Scholl et al. (2024) | 213 alunos de CS1, Alemanha | ChatGPT-3.5 | Prompts e respostas entregues | Codificação qualitativa (Mayring) e contagem | Tipos de pedido (solução, correção…); grupos por volume |
| Prather et al. (2024) | 21 alunos de CS1, C++ | Copilot e ChatGPT | Observação, entrevista, tela, olhar | Qualitativo | Dificuldades metacognitivas (5 antigas, 3 novas) |
| Rahe e Maalej (2025) | 37 alunos | ChatGPT monitorado | Conversas | Exploratório | Grau de delegação |
| EIT (2025) | 158 alunos (conferido no B08) | ChatGPT | Prompts | Perfis | Cinco perfis de dependência |
| Ma et al. (2026), B04 | 71 alunos, Python, Japão | GPT-4o | Prompts e submissões | Codificação indutiva, kappa 0,88; sequências | 10 códigos em 4 categorias (conceitual, implementação, depuração, reflexiva) |
| Shakiba e Chaffey (2026), B03 | 105 alunos, eng. de software, Austrália | Várias | Prompts dos diários de IA | Codificação dedutiva, kappa ponderado 0,88; modelos mistos | HADT, T0 a T5 |

### 3.2 Categorias que se repetem

1. **Delegação total** aparece em todos: prompt único (Kazemitabaar), pedido de solução (Scholl), gerador dependente (EIT), T0 (HADT). É o "colou o enunciado e mandou resolver".
2. **Divisão do problema pelo aluno**: passo a passo, híbrida (Kazemitabaar); pedir componente, especificar restrições (HADT T2, T3).
3. **Correção e depuração**: correções (Scholl), depuração (Ma), análise do sistema com evidência (HADT T4).
4. **Pedidos de conceito ou explicação**: conceitual (Ma), consultar conhecimento (HADT T1).
5. **Reflexão** é rara onde é medida (1,6% em Ma et al.).

### 3.3 Métodos

- Quase todos usam **codificação qualitativa feita por pessoas**, com concordância entre dois codificadores quando é relatada (kappa de cerca de 0,88 em Ma et al. e na HADT). Nenhum dos estudos lidos usou LLM para codificar.
- Os estudos de trajetória (Ma et al.) acrescentam **análise de sequência** e agrupamento.
- A maioria analisa **prompts**; Scholl et al. tinham também as respostas, e Prather et al. tinham tela e entrevista.

## 4. Relação entre padrão de uso e aprendizagem

- **Delegar tudo ajuda na tarefa e pode atrapalhar a seguinte, feita sem IA** (Kazemitabaar et al., 2023). **Empírico, mas com adolescentes e sem efeito significativo no pós-teste.**
- **O padrão não se associou à nota da tarefa** em Ma et al. (2026), só ao número de submissões (seção 4.3.3, lida na releitura).
- **Ilusão de competência** em quem já tinha dificuldade (Prather et al., 2024). **Qualitativo, n = 21.**
- **Experimentos controlados** com IA só foram vistos fora da programação universitária. Bastani et al. (2025), em matemática no ensino médio, acharam **dano** à aprendizagem sem salvaguardas (B08, seção 6.7). Fan et al. (2025), em escrita, acharam nota maior **sem ganho** de conhecimento nem de transferência, o que não é dano medido (B04, lido completo na releitura).

**Conclusão:** a evidência de que padrões de uso **predizem** aprendizagem em programação universitária é **fraca e preliminar**. A evidência de que delegar tudo é um padrão comum e reconhecível é **forte** (aparece em todos os estudos).

## 5. Estudos brasileiros (subpergunta 8)

A busca achou, só por trechos de busca (nenhum foi lido):
- um estudo exploratório de 2026 com 88 alunos de ensino **técnico** em lógica de programação, com IA mediada pelo professor;
- um estudo com 37 alunos de Programação e Estrutura de Dados II comparando duplas aluno+IA com aluno+aluno (RENOTE);
- um levantamento nacional de 2023 sobre a percepção dos alunos (produtividade, mas medo de dependência);
- um mapeamento sistemático na REIC (2025) sobre IA generativa no ensino de programação.

Nenhum analisa registros de prompts de alunos universitários. **Lacuna confirmada:** não há, no que foi achado, estudo brasileiro do tipo que o trilha faria.

## Decisões provisórias (a confirmar com o usuário)

1. Os estudos brasileiros ficaram **só no trecho de busca**, sem leitura e sem referência completa; entram como sinal de lacuna, não como fonte.
2. Prather et al. (2023, *The robots are here*), Becker et al. (2023), Denny et al. (2024), CodeHelp e CodeAid **não foram lidos**: o bloco priorizou estudos com dados de interação dos alunos.

## Lacunas

- Nenhuma revisão separa estudos com iniciantes e com alunos avançados.
- Nenhum estudo lido avalia **ferramentas agênticas**; fica para o B06.
- O artigo da EIT (2025) não teve autores nem números conferidos.

## Paywall a recuperar

| Trabalho | Por que importa | Prioridade |
|---|---|---|
| EIT (2025), <https://doi.org/10.1007/s10639-025-13337-7> | Perfis que mudam com a intervenção do professor | Média |

## Fontes lidas

| Referência | Nível | Acesso | O que serviu |
|---|---|---|---|
| Elnaffar, Rashidi e Abualkishik (2026), *IJLTER* 25(1); arXiv 2510.03884 | B (revisão) | Texto completo, versão publicada (releitura) | Mapa do campo; dependência como preocupação relatada, não medida; avaliar prompt e código aparece só como sugestão |
| Kazemitabaar et al. (2023), Koli Calling | A | Parcial | Quatro abordagens; prompt único e tarefa seguinte |
| Scholl, Schiffner e Kiesler (2024), DELFI | A | Parcial | Protocolos entregues; volume de prompts × pedidos de solução |
| Rahe e Maalej (2025), FSE | A | Só resumo | Perda de agência; seguir a IA |
| EIT (2025), s10639-025-13337-7 | A | Só resumo | Perfis mudam com intervenção |

## Perguntas para o pedagogo

1. O professor da PUCPR já pediu aos alunos que entregassem a conversa com a IA? O que ele leu nela?
2. "Muitos prompts" é visto como bom ou ruim? Os dados de Scholl et al. sugerem que depende do tipo de prompt, não do número.
3. O que pesaria mais numa conversa com o aluno: o padrão de uso (delegar tudo) ou o resultado numa tarefa sem IA?

# Bloco 06: estudos empíricos (b): trajetórias, prompts sem resposta e ferramentas agênticas

- **Pergunta:** P4, subperguntas 5 a 7.
- **Data:** 09/12/2026.
- **Situação:** completo. Dois textos completos (Shao et al., 2026; Rinja et al., 2026); o resto por resumo.

## 1. Trajetórias e agência (checkpoint 1)

### 1.1 Shao et al. (2026): trajetórias de prompt numa tarefa em aula

- **Shao, T., Feijóo-García, M., Zhang, Y., Castellanos, H., Salem, T., Magana, A. e Li, T. (2026).** Tracing prompt-level trajectories to understand student learning with AI in programming education. arXiv 2604.10400. <https://arxiv.org/abs/2604.10400>. **Preprint (D), texto completo.** Uma versão curta saiu como *Tracing prompt-level interaction trajectories to understand student learning with LLMs in programming education*, AIED 2026, LNCS 16585, 260–268 (registro; não lida).
  - **Contexto:** disciplina introdutória de Python numa universidade dos EUA, primavera de 2025, alunos de 1º e 2º ano de Tecnologia da Informação e Cibersegurança; tarefa em aula (um jogo de adivinhar número) com uso **opcional** do ChatGPT; os alunos entregaram o código **e o histórico da conversa** (p. 2 e 5). 146 entregas válidas (p. 9). **Empírico.**
  - Os dados só foram analisados **depois** de as notas finais saírem (p. 7). Cuidado ético que o trilha pode copiar no uso de pesquisa.
  - **Trajetórias** (tabela 3, p. 12–14), entre elas:
    - **delegação simples**: 52 alunos (35,6%) pediram a solução completa num prompt e entregaram sem modificar, sem sinal de que revisaram o código;
    - **adaptação de exemplo resolvido**: 7 alunos também pediram a solução inteira, mas a examinaram, testaram e melhoraram;
    - **uso mínimo**: 10 alunos entregaram código totalmente diferente do da IA;
    - **delegação persistente**: 37 alunos pediram repetidamente a solução completa;
    - **exploração passo a passo**, **andaime de trás para frente** (começa pedindo tudo e passa a pedir partes), **colaboração na depuração** (3 alunos trouxeram o próprio código com erro) e **ciclo de dependência**.
  - **Mais de 80%** dos alunos reaproveitaram o código da IA com pouca ou nenhuma mudança (p. 17).
  - As notas da tarefa diferiram entre trajetórias (p. 16), mas **a nota final da disciplina não variou** entre os tipos de trajetória (p. 17). Quem não usou IA teve nota **menor na tarefa** do que quem delegou tudo, sem diferença na nota final (p. 17). **Empírico.**
  - Limitação (p. 19): uma tarefa, uma disciplina, com código-base fornecido.
- **Leitura para o trilha:**
  1. "Delegou tudo" não é uma categoria só: **delegar e depois examinar, testar e melhorar** (adaptação de exemplo resolvido) é diferente de **delegar e entregar**. A diferença está no que acontece **depois** do pedido. Num registro só de prompts, isso aparece apenas se o aluno fizer novos pedidos (testar, perguntar, corrigir); se ele examinar sozinho, o registro não mostra.
  2. A nota da tarefa premia quem delega; a nota da disciplina não diferencia. O produto de uma tarefa com IA diz pouco sobre o aluno, o que reforça a avaliação do processo.

### 1.2 Rinja et al. (2026): busca de ajuda instrumental e executiva com IA

- **Rinja, D., Oliveira, E. A., López-Pernas, S., Saqr, M., Specht, M. e Misiejuk, K. (2026).** Unpacking vibe coding: help-seeking processes in student-AI interactions while programming. arXiv 2604.27134. <https://arxiv.org/abs/2604.27134>. **Preprint (D), texto completo**; o repositório da Universidade de Melbourne registra como capítulo de livro (versão não conferida).
  - **Dados:** 19.418 turnos de interação (9.709 prompts e 9.709 respostas, em 1.213 conversas) de 110 alunos de graduação numa disciplina de Inteligência Artificial, do conjunto aberto **StudyChat** (McNichols, Ikram e Lan, 2025, arXiv 2503.07928), com notas de tarefas e provas dos alunos que consentiram (p. 1 e 5). **Empírico.**
  - **Usam explicitamente a distinção instrumental × executiva** (citando Karabenick e Berger, 2013, *Help seeking as a self-regulated learning strategy*, capítulo de livro em homenagem a Zimmerman): instrumental é pedir dica ou orientação para construir o conhecimento e depender menos no futuro; executiva é pedir a resposta direta para terminar a tarefa com pouco engajamento (p. 3). Isso confirma, por uma fonte de 2026, o enquadramento que o B04 só tinha por literatura secundária.
  - Codificaram **os prompts e as respostas da IA**: o tipo de pedido do aluno (explorar, depurar, delegar…) e o **papel** que a IA assumiu (por exemplo, "executor", que entrega a solução sem feedback) (p. 5–7).
  - **Achados:**
    - os alunos com as melhores notas faziam mais busca **instrumental** (perguntar e explorar), e a IA respondia como tutora; os de notas mais baixas faziam mais busca **executiva**, e a IA respondia como executora (resumo, p. 1);
    - numa regressão com todos os alunos, **colar texto do enunciado no prompt previu nota menor** (β = −0,56, p = 0,009), e **receber explicações conceituais da IA previu nota maior** (β = 0,46, p = 0,003); R² ajustado de 0,21 (p. 12). A unidade da regressão são os 110 alunos;
    - as **categorias agregadas** de busca de ajuda e de papel da IA **não previram** a nota (p. 12).
  - Os autores concluem que a IA **espelha a intenção do aluno**, produtiva ou passiva, em vez de otimizar a aprendizagem (p. 1). **Interpretação dos autores.**
- **Leitura para o trilha:**
  1. **"Colou o enunciado" é um indício com evidência empírica de associação com nota menor**, e é detectável **só pelo prompt**. É o critério do nível 1 com melhor sustentação achada na pesquisa. Associação não é causa, e a amostra é de uma disciplina.
  2. O rótulo agregado ("instrumental" ou "executivo") não previu nota; o elemento concreto (colar o enunciado) previu. Critérios do nível 1 devem ser **sinais concretos e observáveis**, não rótulos amplos.

### 1.3 Barron et al. (2026): TutorTrace, o que o aluno fez antes de pedir

- **Barron, D., Tang, X., Dwisantika, R., Kim, M., Smith IV, D. H., Cui, J. e Chen, Y. (2026).** TutorTrace: a dataset and taxonomy for classifying learner behavioral states during AI-assisted programming education. arXiv 2608.26184. <https://arxiv.org/abs/2608.26184>. **Texto completo** (releitura de 2026-12-14; p. 1–10 e referências; apêndices não lidos). O preprint diz ter sido aceito no UIST '26 (<https://doi.org/10.1145/3830398.3830712>); a versão publicada não foi conferida. **Revisado por pares (A), segundo o próprio preprint; lido na versão do arXiv. Empírico.**
  - **Dados:** 480 alunos em quatro aplicações em duas disciplinas introdutórias de Python de uma universidade, em tarefas curtas (10 ou 15 minutos) numa plataforma própria com editor, terminal, testes e chat com GPT-4o instruído a não dar a solução. Capturam cerca de 180 mil eventos de interface, 1.386 interações com a IA e classificam o comportamento por regras derivadas de anotação de especialistas (concordância geral de 78% a 87%, κ de 0,73 a 0,83; p. 3–5).
  - **Pedido guiado e pedido dependente (p. 7):** guiado é o que **articula** uma necessidade, pergunta ou dúvida específica; dependente é o que **transfere à IA** identificar o problema ou decidir o próximo passo (pedido vago, ordem de completar, ou código sem pergunta). Os autores ligam a distinção à de busca de ajuda adaptativa e improdutiva (Aleven et al., 2016; Marwan et al., 2020). Rótulos dados pelo GPT-4o a partir do texto do pedido, do código e do histórico do chat; dois avaliadores humanos concordaram entre si com κ = 0,897 em 97 pedidos, e o GPT-4o concordou com eles com κ = 0,709 e 0,690.
  - **Achados (p. 6–8):**
    - quem perguntou sem editar nem rodar código antes ("Cold Start", 20%) fez **96,7%** de primeiros pedidos dependentes, contra cerca de 30% dos que tentaram antes; mesmo assim, completou a tarefa em **97%** das sessões;
    - entre um pedido e outro, 46% dos intervalos foram **passivos** (nenhuma edição nem execução depois da resposta), e em todos os perfis a maioria dos pedidos seguintes foi dependente (64% a 74%);
    - quando o tutor recebeu no prompt o perfil de comportamento do aluno, os intervalos passivos caíram de 50,0% para 20,7%. A comparação foi entre turma da manhã e turma da tarde, **sem sorteio**; a taxa de conclusão não mudou de forma significativa (p = 0,273), e não mediram aprendizagem.
  - **Conclusão dos autores (p. 8):** o pedido sozinho dá um relato **incompleto** do que o aluno precisa; o tutor deve olhar o que ele fez antes. **Limites declarados (p. 9):** uma instituição, tarefas curtas, rótulos guiado/dependente são aproximações e não medida do engajamento cognitivo.
- **Leitura para o trilha:**
  1. **A classificação guiado × dependente é operável a partir do texto**, com boa concordância entre humanos e concordância menor, mas razoável, de um modelo de linguagem. É um precedente para a análise assistida por IA prevista no escopo ([escopo, seção 2](../escopo.md#depois-do-mvp)) e também o seu limite: o próprio artigo chama os rótulos de aproximação.
  2. **O trilha não vê o intervalo entre pedidos.** O sinal mais forte do TutorTrace (o que o aluno fez entre a resposta e o próximo pedido) vem do editor e do terminal, que o trilha não grava; ele grava só as mensagens da pessoa ([escopo, seção 2](../escopo.md#mvp-010)). O horário dos prompts dá só um indício fraco (um pedido 10 segundos depois da resposta). **Na minha leitura**, numa ferramenta agêntica o sinal muda de natureza: quem edita e roda os testes é o agente, então "editou e rodou antes de perguntar" não se aplica como no TutorTrace.
  3. **Concluir a tarefa não diz nada sobre o processo:** o grupo que mais delegou completou 97%. Converge com Fan et al. (2025; B04) e Shao et al. (2026; seção 1.1): o produto de uma tarefa com IA diz pouco.
  4. **O efeito aparece quando o registro volta para o tutor em tempo real**, não quando fica guardado. O trilha registra para leitura posterior; o TutorTrace não diz nada sobre esse uso.

### 1.4 Ma et al. (2026, três anos): o padrão de pedidos muda de turma para turma, a nota não

- **Ma, B., Li, H., Li, G., Chen, L., Tang, C., Shimada, A. e Konomi, S. (2026).** Three years with classroom AI in introductory programming: shifts in student awareness, interaction, and performance. arXiv 2603.22672. <https://arxiv.org/abs/2603.22672>. **Preprint (D), texto completo** (13 p., releitura de 2026-12-14; material suplementar com o livro de códigos não lido). Mesmo grupo da Universidade de Kyushu de Ma et al. (2026) e Ma et al. (2025), lidos no B04. **Empírico, observacional.**
  - **Dados:** a mesma disciplina introdutória de Python, com o mesmo currículo, em três turmas com IA (2023, 2024 e 2025; 248 alunos no total) e uma turma de referência sem IA no início de 2023 (39 alunos). Questionário no início, conversas com um assistente GPT numa interface própria (10.632 interações, das quais 2.782 codificadas por duas pessoas, κ médio de 0,88 para os prompts) e notas (p. 3–5).
  - **Achados:**
    - o uso declarado de IA antes da disciplina subiu de 36,8% (2023) para 91,7% (2025) (p. 6);
    - o tipo de pedido mais comum mudou a cada ano: **implementação** em 2023 (42,67% dos prompts), **verificação** em 2024 (52,25%), **interpretação de mensagem de erro** em 2025 (36,18%) (p. 9). As redes de transição entre tipos de pedido ficaram mais densas a cada ano (p. 10–11);
    - a nota das tarefas semanais e a nota final **não mudaram** entre as turmas, nem em relação à turma sem IA (Kruskal–Wallis H = 3,23, p = 0,357; p. 12). Os autores lembram que a tarefa aceitava várias submissões e media só o acerto final, e que a turma sem IA tinha monitores, colegas e internet.
  - **Interpretação dos autores:** o uso "amadureceu", de gerador de código para parceiro de verificação (p. 12–13). A explicação para 2023 (alunos ainda sem saber escrever prompts) é apresentada como "plausível", não testada (p. 8 e 10). **Limites declarados (p. 13):** uma instituição, desenho observacional sem causalidade (o modelo de IA também melhorou entre os anos), e o registro mostra só o uso dentro da plataforma.
- **Leitura para o trilha:**
  1. **O mesmo curso produziu padrões de pedido muito diferentes em três anos seguidos.** **Na minha leitura**, isso pesa contra fixar critérios do nível 1 como proporções esperadas ("x% de pedidos de implementação é sinal de…"): o que é comum muda com a familiaridade dos alunos e com a ferramenta. Se o nível 1 ([escopo, seção 1](../escopo.md#dois-níveis-de-acompanhamento)) vier a comparar o aluno com uma referência, essa referência envelhece de um ano para outro.
  2. **Pedido de verificação não é, por si, sinal de autonomia.** Aqui ele virou o centro do fluxo e os autores o leem como maturidade; no estudo anterior do mesmo grupo (Ma et al., 2025, B04), a IA respondia a pedidos de verificação entregando código. O tipo do pedido sozinho não diz o que o aluno fez com a resposta, o mesmo limite apontado pelo TutorTrace (seção 1.3).
  3. **Segundo estudo da releitura em que a nota não acompanha o processo** (o outro é Shao et al., seção 1.1); no TutorTrace (seção 1.3), o mesmo vale para a conclusão da tarefa, não para a nota. Nota de tarefa com reenvio livre mede o acerto final, não como se chegou lá.
  4. O próprio estudo reconhece o limite que o trilha também tem: o registro mostra só o canal gravado, não os colegas, os monitores nem outras IAs.

### 1.5 Alfageeh et al. (2025): a evolução entre prompts seguidos, extraída por LLM

- **Alfageeh, A., Kazemi Zarkouei, S. A., Nam, D., Prol, D., Amoozadeh, M., Chattopadhyay, S., Prather, J., Denny, P., Leinonen, J., Hilton, M., Srinivasa Ragavan, S. e Alipour, M. A. (2025).** From prompts to propositions: a logic-based lens on student-LLM interactions. arXiv 2504.18691. <https://arxiv.org/abs/2504.18691>. **Preprint (D), texto completo** (18 p., releitura de 2026-12-14); o texto diz "submetido à ACM", e não conferi se foi publicado. **Empírico, mas metodológico:** propõe um método e o aplica a dados de outro estudo.
  - **Contexto muito específico:** os dados são do Promptly (Denny et al.), 1.872 prompts de 203 alunos de CS1 em três "prompt problems", exercícios em que o aluno **só pode escrever o prompt** e não pode editar o código gerado; o prompt é o produto. As tarefas são funções de poucas linhas (contar zeros numa lista, iniciais de palavras) e a solução é conhecida (p. 7).
  - **Método:** o GPT-4, com dois prompts de exemplo, traduz cada prompt num conjunto de restrições ("é uma função Python", "conta os zeros", "chama-se counter") e classifica a mudança de um prompt para o seguinte em **acrescentar**, **modificar**, **reformular** (texto diferente, mesmas restrições) ou **reenviar** (texto igual). Os autores conferiram à mão 234 prompts: 225 corretos; nos 9 restantes o modelo extraiu menos restrições do que um especialista (p. 9–10). **Não há segundo avaliador nem medida de concordância.**
  - **Achados:**
    - quem mais **acrescentou** restrições teve sessões mais curtas (r = −0,34); modificar, reformular e reenviar tiveram correlação fraca com sessões mais longas (r de 0,16 a 0,18) (p. 10, tabela 5);
    - ao encurtar um prompt que já funcionava, 35 de 41 alunos só reescreveram, sem mudar as restrições (p. 13);
    - **o teste direto não achou diferença** no tamanho das mudanças entre sessões bem e malsucedidas (médias de 0,83 e 0,71, Mann–Whitney p = 0,416; p. 13).
  - **O resumo diz mais do que os resultados sustentam:** afirma que, quando os alunos falham, mudam mais os prompts e trocam de estratégia no meio. O teste da seção 6.3 não achou essa diferença; a ideia de que a mudança brusca sinaliza dificuldade vem de **um exemplo** (figura 5b, p. 12), e os autores dizem que a generalização ainda precisa ser avaliada.
- **Leitura para o trilha:**
  1. **É o estudo mais próximo do que o escopo chama de olhar "como o diálogo evoluiu"** no nível 1 ([escopo, seção 1](../escopo.md#dois-níveis-de-acompanhamento)): compara cada prompt com o anterior, usando só o texto. Reenviar o mesmo prompt e reescrever sem mudar o conteúdo são detectáveis sem a resposta da IA.
  2. **Mas o contexto não transfere direto.** Lá o prompt especifica uma função pequena com solução conhecida, e a distância até essa solução é a medida de progresso (seção 7). Num projeto, não há solução de referência; e, **na minha leitura**, prompts para ferramentas agênticas raramente se decompõem em restrições desse tipo.
  3. **"Mudança brusca de estratégia = dificuldade" não tem sustentação aqui.** Se vier a ser um indício do nível 1, precisa de outra evidência.
  4. A extração por LLM foi conferida só pelos autores, sem concordância entre avaliadores. Comparado ao TutorTrace (seção 1.3), que mediu a concordância do modelo com humanos, é um precedente mais fraco para a análise assistida por IA.

### 1.6 Junus e Brophy (2026): os registros de conversa entregues em aula

- **Junus, F. B. e Brophy, S. P. (2026).** Work-in-progress: investigating novice end-user programmers' problem-solving through student–GenAI interaction patterns. *2026 ASEE Annual Conference & Exposition*, artigo nº 53823. <https://peer.asee.org/61057>. **Texto completo** (PDF do ASEE PEER, 11 páginas; lido em 2026-12-15, depois de duas falhas na releitura). **Trabalho em andamento, estudo piloto (D):** não conferi o tipo de revisão da conferência. **Empírico.**
  - **Contexto (p. 5):** disciplina de primeiro ano de engenharia, 90 alunos, uma tarefa em aula com MicroPython. Cada aluno usou a IA que preferia e entregou o **link da conversa**. Para impedir que colassem o enunciado, o professor deu as instruções **oralmente**.
  - **Quem ficou nos dados (p. 5):** 78 entregas, 61 sem duplicatas, 41 analisáveis; 16 links não abriam.
  - **Análise (p. 5–6):** contagens por aluno e codificação dedutiva de cada episódio em baixo, moderado ou alto, só pelo texto do prompt, olhando os turnos vizinhos quando o prompt era ambíguo. No nível moderado, "pastorear" (dirigir a IA até convergir: voltar atrás, mudar restrições, verificar) × "derivar" (aceitar e pedir outra coisa, sem crítica). O texto não informa concordância entre codificadores.
  - **Achados (p. 6, tabela I):** 40,7% de interação baixa, 53,7% moderada e 5,6% alta; no moderado, 68,3% de derivar.
  - **Conclusão dos autores (p. 8):** o que distingue os alunos "pode não ser" o tamanho ou a especificidade do prompt, e sim se o aluno **externaliza** os movimentos de avaliação (interpretar o erro, conferir o requisito) na conversa. Exemplo de derivar: três pedidos seguidos de "gera o código", sem diagnóstico. Exemplo de pastorear: "vamos voltar ao código abaixo porque...".
  - **Leitura para o trilha:**
    1. **É mais um apoio para ler a sequência, não o tamanho.** Converge com Scholl et al. e com o estudo da UFPI (B05): o prompt longo não é, sozinho, o bom prompt. Os indícios que os autores usam ("testei e ainda falha", "volta à versão anterior", "confere se...") estão no texto da pessoa, que é o que o trilha grava ([escopo, seção 1](../escopo.md#dois-níveis-de-acompanhamento)).
    2. **A entrega manual perdeu dados de novo:** 16 de 61 links não abriam. É o terceiro caso, depois de Blikstein (B02) e Scholl et al. (B05).
    3. **Dar o enunciado oralmente muda o sinal de "colou o enunciado".** Na minha leitura, o indício 1 do B09 depende de como a tarefa chega ao aluno.
    4. **Não transfere direto:** piloto, uma tarefa curta, alunos de engenharia de primeiro ano e chat, sem ferramenta agêntica nem nota.

## 2. Só os prompts × prompt e resposta (checkpoint 2)

| Estudo | O que analisou | O que dependeu da resposta da IA |
|---|---|---|
| Shakiba e Chaffey (2026), B03 | Só prompts | Nada: a HADT foi feita para ser independente da resposta |
| Ma et al. (2026), B04 | Prompts e submissões de código | Pouco (respostas só em exemplos) |
| Scholl et al. (2024), B05 | Prompts e respostas entregues | Códigos de "correção" se referem à resposta anterior |
| Shao et al. (2026) | Prompts, respostas e código final | Comparar o código entregue com o código gerado (reaproveitamento de mais de 80%) |
| Ma et al. (2026, três anos) | Prompts (tipo e sequência) e respostas | Só a qualidade da resposta (correta e útil); os tipos de pedido e as sequências vêm só dos prompts |
| Alfageeh et al. (2025) | Só prompts, mais se a tarefa foi resolvida | Nada: as mudanças entre prompts vêm só do texto |
| Rinja et al. (2026) | Prompts e respostas | O papel da IA; "explicação recebida" como preditor positivo |

**O que se perde sem as respostas:**
1. **Se o aluno copiou o que recebeu.** Shao et al. só mediram reaproveitamento comparando a resposta com o código entregue. O trilha não grava a resposta; o código está no repositório, mas a ligação entre os dois se perde.
2. **O papel que a IA assumiu** (tutora ou executora) e as **explicações que o aluno recebeu**, que em Rinja et al. foram o preditor positivo mais forte.
3. **O contexto dos prompts curtos.** "Tenta de novo" só se entende com a resposta anterior. A HADT resolve isso dando nível baixo ao pedido sem evidência (B03).

**O que se mantém só com os prompts:**
1. Os níveis de agência da HADT (feitos para isso).
2. A função do pedido (conceitual, implementação, depuração, reflexão) de Ma et al.
3. O sinal concreto de **colar o enunciado**, o único com associação empírica à nota encontrado.
4. A **mudança de um prompt para o seguinte** (acrescentar, modificar, reformular, reenviar), extraída por LLM em Alfageeh et al. (2025), seção 1.5, num contexto bem mais simples que um projeto.

**Conclusão para a hipótese em aberto de `decisoes.md`** ("só os prompts bastam"): para **indícios de agência e de tipo de pedido**, os prompts bastam, e há estudos que fizeram exatamente isso. Para **dizer se o aluno usou ou entendeu o que recebeu**, não bastam. O relatório do trilha precisa dizer isso ao professor.

## 3. Ferramentas agênticas e alunos mais avançados (checkpoint 3)

- **Nenhum estudo empírico com alunos usando ferramentas agênticas** (Claude Code, Codex, Cursor em modo agente) foi achado. A busca achou:
  - uma análise de programas de disciplina: Geng, F., Shah, A., Chen, M., Denny, P., Leinonen, J., Griswold, B., Soosai Raj, G. e Porter, L. (2026). Mapping the emerging curriculum for AI-assisted software engineering via syllabus analysis. arXiv 2608.05898. <https://arxiv.org/abs/2608.05898>. **Preprint (D), texto completo** (7 p., releitura de 2026-12-14). Analisaram o material público de 23 disciplinas de graduação avançada nos EUA (2023 a 2026) que exigem IA em tarefas avaliadas de engenharia de software. **Análise documental**, não observa alunos.
    - **Ferramentas:** só 9 das 23 nomeiam ferramentas no material público; o **Claude Code** aparece em 6, o Cursor e o Copilot em 3 cada (p. 5, figura 1). Os autores pedem cautela com a contagem.
    - **Avaliação:** nas 14 disciplinas com nota em percentual, todas avaliam participação e trabalho feito com IA (mediana de 70% da nota no trabalho que exige IA); só 3 têm prova presencial (p. 4, tabelas 3 e 4). Entre os objetivos, o mais comum é colaborar com a IA ("aplicar boas práticas", "gerenciar o contexto"), descrito de forma ampla, sem competências avaliáveis especificadas (p. 4).
    - **Discussão dos autores (p. 6):** há uma tensão entre o fluxo realista com IA e a avaliação da aprendizagem individual; **registros do processo**, revisão de código, defesas orais, reflexões individuais e pontos de controle em aula "podem ajudar". É sugestão, não resultado: o estudo não observou como as disciplinas foram dadas nem o que os alunos aprenderam (p. 5).
    - **Leitura para o trilha:** é o primeiro texto lido que põe o registro do processo **na lista de respostas** à tensão entre projeto com IA e avaliação individual, e é exatamente o contexto do trilha (projetos com ferramentas agênticas, nota baseada em trabalho feito com IA). Mas é proposta dos autores, sem evidência de que funcione. E o objetivo mais comum ("colaborar bem com a IA") é descrito de forma vaga nos próprios programas, então não há, nessas disciplinas, um critério pronto que o trilha pudesse adotar.
    - **Pistas citadas:** o relatório da ACM Task Force (2026), lido logo abaixo; não lidos: Kharrufa et al. (2026), *TOCE* 26(2), uso de LLMs em projetos de equipe de engenharia de software; Kim e Hamdi (2026), *TOCE* 26(4).
  - o relatório citado por Geng et al.: Gordon, S., Denny, P., Keuning, H., Kiesler, N., Kumar, A. N., Kumar, V., Leinonen, J. e Prather, J. (2026). *ACM Task Force on Generative AI and Programming Assessment: final report*. ACM Education Advisory Committee. <https://acm-education-genai-task-force.github.io/ACM_Taskforce_GenAI_Report_16Feb26.pdf>. **Relatório técnico, não revisado por pares (D), texto completo** (releitura de 2026-12-14). **Survey com professores:** 763 respostas (cerca de 500 úteis), de 49 países, maioria dos EUA, coletadas em 2025 (p. 2–3).
    - **Como os temas foram contados:** as respostas abertas foram agrupadas pelo Claude 4.5 Sonnet num único prompt; os autores conferiram à mão e tiraram as respostas classificadas errado em cada tema, mas não procuraram as que ficaram de fora (p. 2–3).
    - **O que os professores mudaram na avaliação (p. 6–7):** 68% dos 459 que responderam mudaram algo. Entre os 276 que descreveram a mudança, as mais citadas foram **controlar o ambiente**: mais provas presenciais ou supervisionadas (56), menos peso para trabalho feito em casa (38), prova oral ou defesa (36), prova em papel (35), projetos (34). **Foco no processo** em vez do produto apareceu em 19, e **exigir a declaração de uso da IA, inclusive a entrega de prompts e transcrições**, em 16. A conclusão do relatório (p. 10) fala de projetos maiores, provas orais e supervisionadas; não cita a avaliação de processo.
    - Entre as barreiras, um professor diz não ter acesso a dados de uso do assistente e não conseguir avaliar o impacto em escala sem ferramenta melhor (p. 4). É **uma fala**, não um resultado.
    - **Leitura para o trilha:**
      1. **Corrige a leitura de Geng et al.:** o relatório mostra a avaliação de processo e a entrega de prompts como respostas **minoritárias** entre professores em 2025, não como a tendência principal. A resposta dominante é tirar a IA da hora da prova, o oposto da premissa do trilha de abraçar a IA ([escopo, seção 1](../escopo.md#premissa-abraçar-a-ia-não-lutar-contra-ela)).
      2. **Já há professores pedindo prompts e transcrições**, sem ferramenta: o trilha automatiza algo que alguns já exigem à mão. O relatório não diz como esses professores leem o que recebem.
      3. Os números são contagens de temas feitas por LLM sem busca de falsos negativos; servem como ordem de grandeza.
  - uma proposta de currículo para ensinar Claude Code: Naboulsi, Z. (2026). Agentic education: using Claude Code to teach Claude Code. arXiv 2604.17460v2. <https://arxiv.org/abs/2604.17460>. **Preprint (D), texto completo** (releitura de 2026-12-14; seções 1–5 e 10–11 lidas com atenção, 6–9 por alto). Artigo de sistema, de um autor da indústria; o público são **desenvolvedores profissionais**, não alunos de graduação.
    - **O que interessa ao trilha é o mecanismo, não o currículo (seção 5, p. 11–13):** um hook `Stop` do Claude Code lê, depois de cada resposta, **a última mensagem da pessoa** e a classifica **por palavras-chave** em seis categorias com nota de 1 a 5: pergunta conceitual ("por que…", "explica"), exploração própria ("eu tentei…"), tentativa de depuração, neutra, **pedido de resposta** ("faz pra mim", "me dá o código") e **aceitação passiva** (resposta com menos de 15 caracteres a uma resposta longa). As notas vão para um arquivo local que **nunca sai da máquina** (p. 23); um hook `SessionStart` injeta no contexto da IA uma nota sobre o padrão do aluno, e a IA muda o nível de apoio **sem avisar a pessoa** (p. 12–13).
    - **Sem validação:** o autor reconhece que a classificação erra (colar uma mensagem de erro para dar contexto vira "depuração") e que os limiares foram fixados "por julgamento do autor", sem calibração empírica (p. 22). A avaliação (p. 18–20) é de **autoeficácia declarada** por 27 engenheiros de uma única empresa cliente, que sabiam que o autor fez o currículo, antes e depois, **sem grupo de controle**. Não mede aprendizagem nem testa o efeito do hook.
    - A frase de que essas ferramentas mudaram o papel do desenvolvedor "de condutor para revisor" (p. 3) é **afirmação do autor**, sem dado.
    - **Leitura para o trilha:**
      1. **É o precedente técnico mais próximo do trilha achado até aqui:** gravar só a mensagem da pessoa por hook, numa ferramenta agêntica, e ler nela sinais de engajamento. Mostra que é viável. Não mostra que os sinais são válidos.
      2. **A escolha de transparência é a oposta.** Aqui o perfil serve para a IA mudar de comportamento sem a pessoa saber; no trilha, o escopo diz que o registro é **também para a pessoa se avaliar**, que lê o relatório antes de entregar ([escopo, seção 5](../escopo.md#adoção-apresentação-e-incentivo)). O artigo não traz argumento a favor do perfil escondido além de evitar desânimo (p. 13).
      3. **Na minha leitura, a "aceitação passiva" não transfere para ferramentas agênticas:** numa sessão com agente, mensagens curtas como "ok" ou "pode seguir" costumam aprovar um plano que a pessoa leu, e contariam como passividade. É o mesmo risco de ler a agência para baixo apontado logo abaixo.
      4. O arquivo local que não sai da máquina é uma escolha de privacidade a comparar com o B07.
  - a página de uma disciplina da Carnegie Mellon (15-113, 2026), **não revisada por pares**: no início do semestre de outono, 19 de 55 alunos já diziam usar um agente no editor ou no terminal como fluxo habitual. **Número não conferido:** veio de um resumo de busca, e a auditoria não o achou nas páginas atuais da disciplina (<https://www.cs.cmu.edu/~113/>, <https://www.cs.cmu.edu/~113/bestPractices.html>). Serve só como sinal de que o uso já é comum.
- **Com desenvolvedores, não alunos, há agora um estudo grande com ferramentas agênticas (achado na releitura):** Baumann, J., Padmakumar, V., Li, X., Yang, J., Yang, D. e Koyejo, S. (2026). SWE-chat: coding agent interactions from real users in the wild. COLM 2026. arXiv 2604.20779v2. <https://arxiv.org/abs/2604.20779>. **Revisado por pares (A), segundo o cabeçalho do próprio PDF; lido na versão do arXiv**, texto principal (p. 1–11) e apêndices A, B, C e F.1 (concordância); os demais apêndices por alto. **Empírico, observacional.**
  - **Como os dados foram coletados:** desenvolvedores de repositórios públicos que **optaram** por instalar o Entire.io, uma ferramenta aberta que usa hooks do git para gravar a sessão inteira do agente (prompts, respostas, chamadas de ferramenta) num ramo próprio do repositório, ligada a cada commit com a autoria de cada linha (pessoa ou agente). Cerca de 18 mil sessões, 229 mil prompts, 589 pessoas, 707 repositórios; 69% das sessões são do Claude Code (p. 3–5). Antes de publicar, os autores removem dados pessoais (Presidio) e credenciais (TruffleHog) (p. 11).
  - **Como classificaram:** rótulos dados por LLM, escolhidos contra 100 rótulos humanos de referência. A concordância entre os dois humanos foi κ = 0,71 para a intenção do prompt, 0,83 para "a pessoa contestou o agente" e 0,66 para o perfil da sessão; para a nota de sucesso da sessão, só ICC = 0,50 (apêndice F.1, tabelas 6 e 7). Os modelos acertaram entre cerca de 0,6 e 0,8 dos rótulos de referência, conforme a tarefa e o modelo (tabela 8). A intenção foi classificada **só pelo texto do prompt**; a contestação, pelo prompt com a conversa anterior (tabela 2).
  - **Achados (p. 6–9):**
    - a intenção mais comum é **entender** código existente (18,2% dos prompts), não escrever; criar código, depurar e operar o git ficam perto de 12% cada; 31,5% caem em "outro";
    - a autoria é bimodal: em **41% das sessões o agente escreveu mais de 99%** do código commitado, e em 25% a pessoa escreveu tudo; a fatia de sessões com o agente escrevendo quase tudo mais que dobrou em oito meses;
    - mesmo nessas sessões, a pessoa **contesta o agente** (corrige, rejeita ou relata falha) em cerca de 46% dos turnos, em todos os modos de autoria (dado só das sessões do Claude Code), e o perfil mais comum é o do "especialista minucioso", que corrige detalhes com o objetivo fixo (36,7% mesmo nas sessões em que o agente escreve tudo);
    - só 59% do código escrito pelo agente chega ao commit; o código das sessões em que o agente escreve tudo introduz cerca de 3,8 vezes mais alertas de segurança por linha (Semgrep) que o escrito só pela pessoa.
  - **Limites declarados (apêndice A):** só quem adotou cedo uma ferramenta nova e trabalha em repositório público; sessões abandonadas sem commit não aparecem, o que superestima o sucesso; cerca de 16% das sessões vêm do próprio repositório do Entire.io.
  - **Leitura para o trilha:**
    1. **"O agente escreveu tudo" não quer dizer "a pessoa não fez nada".** Nas sessões com mais de 99% do código feito pelo agente, a pessoa ainda contesta o agente em quase metade dos turnos. É evidência, com desenvolvedores, do risco de ler a agência para baixo apontado abaixo, e converge com o "delegar e depois examinar" de Shao et al. (seção 1.1).
    2. **A contestação aparece nas mensagens da pessoa** ("você mudou o parâmetro errado de novo"), que é o que o trilha grava ([escopo, seção 2](../escopo.md#mvp-010)). O estudo classificou com a conversa anterior; **na minha leitura**, boa parte das correções se reconhece pelo prompt sozinho, mas isso não foi testado.
    3. **A arquitetura de coleta é muito próxima da do trilha:** gravação por hook ligada ao repositório e aos commits, adesão voluntária, remoção de dados pessoais antes de publicar (compare com a gravação por projeto e a ocultação de dados sensíveis do [escopo, seção 2](../escopo.md#mvp-010)). O Entire.io é um precedente técnico a examinar na fase de solução; a diferença é que ele grava também as respostas e as chamadas de ferramenta.
    4. **Na minha leitura, a autoria linha a linha interessa ao nível 2** ([escopo, seção 1](../escopo.md#dois-níveis-de-acompanhamento)): ler o código "contra o que o aluno já deveria saber" supõe saber quanto do código é do aluno. O trilha não registra isso.
    5. **Não transfere direto:** são desenvolvedores que adotaram cedo e escolheram publicar, não alunos avaliados por nota.
- **Mais dois estudos com desenvolvedores e ferramentas agênticas (lidos em 2026-12-15):**
  - **Murphy-Hill, E., Butler, J. e Savelieva, A. (2026).** Adoption and impact of command-line AI coding agents: a study of Microsoft's early 2026 rollout of Claude Code and GitHub Copilot CLI. arXiv 2607.01418. <https://doi.org/10.48550/arXiv.2607.01418>. **Texto completo** (versão HTML do arXiv). **Preprint (D), empírico.** Os autores são funcionários da Microsoft e declaram o conflito (seção 6).
    - **Dados:** telemetria de dezenas de milhares de engenheiros da Microsoft na adoção do Copilot CLI, mais 609 respostas abertas a uma pesquisa interna (seções 4.2 e 4.6).
    - **Achados:** a primeira experiência se espalhou sobretudo pelos colegas. Quando mais de um quarto dos colegas sob o mesmo gestor do gestor já usava a ferramenta, as chances de experimentar foram 216% maiores, em razão de chances (seção 4.7.1). Quem adotou fez cerca de 24% mais PRs aceitos; os autores dizem que PR aceito não é o mesmo que valor entregue (resumo e seção 6).
    - **Pesquisa aberta (seção 4.7.4):** respondentes acham as ferramentas mais adequadas a quem já sabe quebrar o trabalho em partes e revisar o que o agente entrega, e duvidam que iniciantes, que "não sabem o que não sabem", as usem tão bem. São citações escolhidas por um autor, não medida.
    - **Leitura para o trilha:**
      1. **A adoção pelos colegas apoia um argumento do escopo, por analogia.** O escopo conta que os colegas do grupo vejam como o aluno trabalha ([escopo, seção 5](../escopo.md#adoção-apresentação-e-incentivo)). Aqui, o uso visível pelos colegas foi o maior preditor de experimentar. São engenheiros numa empresa, não alunos, e o estudo não separa influência de semelhança entre colegas (seção 6).
      2. **A dúvida sobre iniciantes é a mesma do nível 1.** Os respondentes descrevem o bom uso como decompor e revisar, que é o que a régua por período tenta ler (B09, seção 4). É opinião de profissionais, não evidência sobre alunos.
  - **Watanabe, M., Li, H., Kashiwa, Y., Reid, B., Iida, H. e Hassan, A. E. (2025).** On the use of agentic coding: an empirical study of pull requests on GitHub. Aceito na *ACM Transactions on Software Engineering and Methodology*; lido na versão 3 do arXiv, 2509.14745. <https://doi.org/10.48550/arXiv.2509.14745>. **Texto completo** (versão HTML do arXiv). **Revisado (A), empírico.**
    - **Dados (seção 3):** 567 PRs de projetos abertos marcados como gerados com o Claude Code, de fevereiro a abril de 2025, comparados com 567 PRs feitos pelas mesmas pessoas sem o agente.
    - **Achados (resumo e seção 4):** 83,8% dos PRs com o agente foram aceitos, e 54,9% dos aceitos entraram sem mudança. Os demais precisaram de ajustes, sobretudo de estilo, refatoração, documentação e testes. PRs rejeitados por desenho ruim muitas vezes não traziam a justificativa da implementação (seção 5.3).
    - **O que os autores pedem (seção 5.1):** registrar o fluxo inteiro, **dos prompts iniciais** e do plano do agente até a revisão e o merge, porque o PR sozinho não mostra onde a pessoa e o agente se revezaram.
    - **Leitura para o trilha:**
      1. **O PR não mostra o processo, e os autores pedem o registro dos prompts.** É apoio de fora da educação ao que o trilha grava junto do PR ([escopo, seção 6](../escopo.md#6-entrega-dos-dados-para-acompanhamento)). O pedido dos autores é mais amplo: inclui o plano do agente, que o trilha não grava (C2 e C19 do B09).
      2. **A justificativa da decisão faltou no PR.** Na minha leitura, isso converge com o B02 (seção 2.3): a escolha entre opções fica fora do registro quando a pessoa não a escreve.
      3. **Não transfere direto:** são contribuições a projetos abertos, não trabalhos avaliados.
- **Alunos de períodos avançados:** todos os estudos lidos são de primeiro ou segundo ano. Rinja et al. (disciplina de IA, nível não conferido) é o único que talvez não seja de iniciantes.
- **Contraste de fora da programação:** Bastani, H. et al. (2025). Generative AI without guardrails can harm learning: evidence from high school mathematics. *PNAS*, 122(26), e2422633122. <https://doi.org/10.1073/pnas.2422633122>. **Texto completo** na segunda repescagem, pelo PubMed Central ([B08, seção 6.7](bloco-08-repescagem.md#6-segunda-repescagem-com-a-capes-ativa)). Experimento de campo com quase mil alunos de ensino médio na Turquia: com um ChatGPT sem restrições, a nota na prática subiu 48%, mas **na prova sem IA a nota caiu 17%** em relação a quem nunca teve acesso (resumo conferido no PubMed, PMID 40560616; a errata, <https://doi.org/10.1073/pnas.2518204122>, só corrige a afiliação de um autor); um tutor com salvaguardas evitou quase todo o dano. Na primeira sessão, 67% das primeiras mensagens de cada problema no ChatGPT sem restrições repetiam o enunciado ou pediam a resposta, contra 37% no tutor com salvaguardas. **Empírico, experimento controlado**, mas outro nível de ensino e outra disciplina.

**O que transfere para o trilha e o que não:**
- **Transfere:** a distinção delegar × decidir, os sinais concretos (colar o enunciado, pedir com evidência), a leitura por fase.
- **Não transfere sem estudo novo:** a ferramenta agêntica lê o repositório, roda comandos e edita arquivos sozinha. Um prompt curto ("implementa a próxima tarefa do plano") pode esconder muito trabalho anterior do aluno (o plano que ele escreveu). A HADT dá nível baixo a esse prompt, embora a decisão possa estar no arquivo de plano. **Risco de ler a agência para baixo em ferramentas agênticas.**

## Síntese do bloco

1. **Trajetórias são visíveis nos prompts e variam muito**, da delegação simples à depuração colaborativa (Shao et al., 2026; Ma et al., 2026, arXiv 2606.22809, no B04).
2. **Colar o enunciado** é o sinal do nível 1 com melhor evidência: associado a nota menor e observável só pelo prompt (Rinja et al., 2026).
3. **Sem as respostas, perde-se** se o aluno copiou, se entendeu e que explicações recebeu. O trilha deve dizer isso no relatório.
4. **Não há estudo com alunos usando ferramentas agênticas nem com alunos avançados.** É a maior lacuna para o trilha, que grava justamente essas ferramentas. Com desenvolvedores, o SWE-chat (seção 3) mostra que delegar a escrita ao agente convive com contestá-lo em quase metade dos turnos.
5. **O pedido sozinho é relato incompleto** (TutorTrace, seção 1.3): o que o aluno fez entre um pedido e outro, no editor e no terminal, o trilha não vê. Tipos de pedido como "verificação" não dizem o que o aluno fez com a resposta (seções 1.3 e 1.4).
6. **O resultado não acompanhou o processo:** a nota, em dois estudos (Shao et al.; Ma et al., três anos, em que uma turma sem IA teve a mesma nota que três turmas com IA), e a conclusão da tarefa no TutorTrace, em que o grupo que mais delegou concluiu 97% das sessões.
7. **Classificar prompts com LLM é viável, com limites conhecidos:** concordância razoável com humanos quando foi medida (TutorTrace; SWE-chat), nenhuma medida em Alfageeh et al. e nenhuma validação no hook de Naboulsi. O padrão de pedidos muda de um ano para outro (Ma et al., três anos), então referências fixas envelhecem.

## Decisões provisórias (a confirmar com o usuário)

1. Os estudos de 2026 (Shao et al.; Rinja et al.) entram como base mesmo sendo preprints, porque são os mais próximos do trilha; a versão AIED de Shao et al. não foi conferida.

## Lacunas

- Nenhum estudo empírico com ferramentas agênticas em sala de aula (com desenvolvedores, só o SWE-chat).
- O trabalho em andamento da ASEE (Junus, 2026) foi localizado, mas o site estava fora do ar na releitura.
- Nenhum estudo testou se a contestação ao agente, ou a evolução entre prompts, se reconhece pelo prompt sozinho, sem a resposta.
- Nenhum estudo com alunos de períodos avançados; a régua do 4º ao 6º período não tem apoio empírico direto.
- Como ler prompts curtos de ferramentas agênticas que apontam para arquivos de plano escritos pelo aluno (o trilha grava os anexos, mas não o conteúdo do repositório).

## Paywall a recuperar

Nenhum: os trabalhos centrais deste bloco são abertos. Bastani et al. (2025) é aberto e foi lido completo no PubMed Central na segunda repescagem (B08, seção 6.7).

## Fontes lidas

| Referência | Nível | Acesso | O que serviu |
|---|---|---|---|
| Shao et al. (2026), arXiv 2604.10400 | D | Texto completo | Tipos de trajetória; reaproveitamento do código da IA |
| Rinja et al. (2026), arXiv 2604.27134 | D | Texto completo | Busca instrumental × executiva com IA; colar o enunciado prevê nota menor |
| Barron et al. (2026), TutorTrace, UIST '26, arXiv 2608.26184 | A | Texto completo (releitura) | Pedido guiado × dependente classificável pelo texto; o pedido sozinho é relato incompleto; quem delega pode concluir a tarefa |
| Ma et al. (2026, três anos), arXiv 2603.22672 | D | Texto completo (releitura) | Tipo de pedido dominante muda a cada turma; nota igual à da turma sem IA |
| Alfageeh et al. (2025), arXiv 2504.18691 | D | Texto completo (releitura) | Mudança entre prompts seguidos extraída por LLM; o resumo afirma mais que o teste sustenta |
| Baumann et al. (2026), SWE-chat, COLM 2026, arXiv 2604.20779 | A | Texto completo (releitura) | Sessões reais com agentes de código: delegar a escrita convive com contestar o agente; coleta por hook ligada aos commits, com remoção de dados pessoais |
| Murphy-Hill, Butler e Savelieva (2026), arXiv 2607.01418 | D | Texto completo | Adoção de agentes de linha de comando pelos colegas; dúvida sobre iniciantes (opinião) |
| Watanabe et al. (2025), TOSEM (aceito), arXiv 2509.14745 | A | Texto completo | PRs feitos com o Claude Code: o PR não mostra a justificativa; os autores pedem registrar desde os prompts |
| Junus e Brophy (2026), ASEE (trabalho em andamento) | D | Texto completo | Distinção pelos movimentos de avaliação escritos na conversa, não pelo tamanho; entrega manual perde dados |
| Bastani et al. (2025), PNAS | A | Texto completo (no B08) | Dano à aprendizagem sem salvaguardas (contraste) |
| Geng et al. (2026), arXiv 2608.05898 (análise de programas de disciplina) | D | Texto completo (releitura) | Claude Code é a ferramenta mais citada; nota apoiada em trabalho com IA e quase sem prova presencial; registro do processo sugerido, não testado |
| Gordon et al. (2026), relatório da ACM Task Force on GenAI and Programming Assessment | D | Texto completo (releitura) | Professores mudam a avaliação mais por controle do ambiente (prova presencial, oral) que por processo; pedir prompts e transcrições é minoria |
| Naboulsi (2026), arXiv 2604.17460 (currículo para Claude Code) | D | Texto completo (releitura) | Hook que grava e classifica por palavras-chave a mensagem da pessoa, sem validação e escondido dela; avaliação só de autoeficácia, sem controle |

## Perguntas para o pedagogo

1. Um aluno que pede a solução inteira e depois a testa e melhora está "delegando"? Como a PUCPR quer que isso seja lido?
2. Para o professor, o relatório do trilha precisa mostrar o que a IA respondeu, ou bastam os pedidos do aluno?
3. Em ferramentas agênticas, o aluno escreve um plano e manda a IA executar. O plano escrito pelo aluno deveria contar como evidência de decisão?

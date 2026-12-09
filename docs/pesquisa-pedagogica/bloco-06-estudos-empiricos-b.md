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

## 2. Só os prompts × prompt e resposta (checkpoint 2)

| Estudo | O que analisou | O que dependeu da resposta da IA |
|---|---|---|
| Shakiba e Chaffey (2026), B03 | Só prompts | Nada: a HADT foi feita para ser independente da resposta |
| Ma et al. (2026), B04 | Prompts e submissões de código | Pouco (respostas só em exemplos) |
| Scholl et al. (2024), B05 | Prompts e respostas entregues | Códigos de "correção" se referem à resposta anterior |
| Shao et al. (2026) | Prompts, respostas e código final | Comparar o código entregue com o código gerado (reaproveitamento de mais de 80%) |
| Rinja et al. (2026) | Prompts e respostas | O papel da IA; "explicação recebida" como preditor positivo |

**O que se perde sem as respostas:**
1. **Se o aluno copiou o que recebeu.** Shao et al. só mediram reaproveitamento comparando a resposta com o código entregue. O trilha não grava a resposta; o código está no repositório, mas a ligação entre os dois se perde.
2. **O papel que a IA assumiu** (tutora ou executora) e as **explicações que o aluno recebeu**, que em Rinja et al. foram o preditor positivo mais forte.
3. **O contexto dos prompts curtos.** "Tenta de novo" só se entende com a resposta anterior. A HADT resolve isso dando nível baixo ao pedido sem evidência (B03).

**O que se mantém só com os prompts:**
1. Os níveis de agência da HADT (feitos para isso).
2. A função do pedido (conceitual, implementação, depuração, reflexão) de Ma et al.
3. O sinal concreto de **colar o enunciado**, o único com associação empírica à nota encontrado.

**Conclusão para a hipótese em aberto de `decisoes.md`** ("só os prompts bastam"): para **indícios de agência e de tipo de pedido**, os prompts bastam, e há estudos que fizeram exatamente isso. Para **dizer se o aluno usou ou entendeu o que recebeu**, não bastam. O relatório do trilha precisa dizer isso ao professor.

## 3. Ferramentas agênticas e alunos mais avançados (checkpoint 3)

- **Nenhum estudo empírico com alunos usando ferramentas agênticas** (Claude Code, Codex, Cursor em modo agente) foi achado. A busca achou:
  - uma análise de programas de disciplina de engenharia de software assistida por IA (arXiv 2608.05898, **preprint, só resumo**): de 23 disciplinas, 9 nomeavam ferramentas em material público, e o **Claude Code** foi a mais citada, seguido do Cursor e do Copilot;
  - uma proposta de currículo para ensinar Claude Code (arXiv 2604.17460, **só resumo**), que diz que essas ferramentas mudaram o papel do desenvolvedor de **escrever para revisar**;
  - a página de uma disciplina da Carnegie Mellon (15-113, 2026), **não revisada por pares**: no início do semestre de outono, 19 de 55 alunos já diziam usar um agente no editor ou no terminal como fluxo habitual. **Número não conferido:** veio de um resumo de busca, e a auditoria não o achou nas páginas atuais da disciplina (<https://www.cs.cmu.edu/~113/>, <https://www.cs.cmu.edu/~113/bestPractices.html>). Serve só como sinal de que o uso já é comum.
- **Alunos de períodos avançados:** todos os estudos lidos são de primeiro ou segundo ano. Rinja et al. (disciplina de IA, nível não conferido) é o único que talvez não seja de iniciantes.
- **Contraste de fora da programação:** Bastani, H. et al. (2025). Generative AI without guardrails can harm learning: evidence from high school mathematics. *PNAS*, 122(26), e2422633122. <https://doi.org/10.1073/pnas.2422633122>. **Texto completo** na segunda repescagem, pelo PubMed Central ([B08, seção 6.7](bloco-08-repescagem.md#6-segunda-repescagem-com-a-capes-ativa)). Experimento de campo com quase mil alunos de ensino médio na Turquia: com um ChatGPT sem restrições, a nota na prática subiu 48%, mas **na prova sem IA a nota caiu 17%** em relação a quem nunca teve acesso (resumo conferido no PubMed, PMID 40560616; a errata, <https://doi.org/10.1073/pnas.2518204122>, só corrige a afiliação de um autor); um tutor com salvaguardas evitou quase todo o dano. Na primeira sessão, 67% das primeiras mensagens de cada problema no ChatGPT sem restrições repetiam o enunciado ou pediam a resposta, contra 37% no tutor com salvaguardas. **Empírico, experimento controlado**, mas outro nível de ensino e outra disciplina.

**O que transfere para o trilha e o que não:**
- **Transfere:** a distinção delegar × decidir, os sinais concretos (colar o enunciado, pedir com evidência), a leitura por fase.
- **Não transfere sem estudo novo:** a ferramenta agêntica lê o repositório, roda comandos e edita arquivos sozinha. Um prompt curto ("implementa a próxima tarefa do plano") pode esconder muito trabalho anterior do aluno (o plano que ele escreveu). A HADT dá nível baixo a esse prompt, embora a decisão possa estar no arquivo de plano. **Risco de ler a agência para baixo em ferramentas agênticas.**

## Síntese do bloco

1. **Trajetórias são visíveis nos prompts e variam muito**, da delegação simples à depuração colaborativa (Shao et al., 2026; Ma et al., 2026).
2. **Colar o enunciado** é o sinal do nível 1 com melhor evidência: associado a nota menor e observável só pelo prompt (Rinja et al., 2026).
3. **Sem as respostas, perde-se** se o aluno copiou, se entendeu e que explicações recebeu. O trilha deve dizer isso no relatório.
4. **Não há estudo com ferramentas agênticas nem com alunos avançados.** É a maior lacuna para o trilha, que grava justamente essas ferramentas.

## Decisões provisórias (a confirmar com o usuário)

1. Os estudos de 2026 (Shao et al.; Rinja et al.) entram como base mesmo sendo preprints, porque são os mais próximos do trilha; a versão AIED de Shao et al. não foi conferida.
2. As sementes TutorTrace (arXiv 2608.26184), *Three years with classroom AI* (arXiv 2603.22672) e *From prompts to propositions* (arXiv 2504.18691) **não foram lidas**.

## Lacunas

- Nenhum estudo empírico com ferramentas agênticas em sala de aula.
- Nenhum estudo com alunos de períodos avançados; a régua do 4º ao 6º período não tem apoio empírico direto.
- Como ler prompts curtos de ferramentas agênticas que apontam para arquivos de plano escritos pelo aluno (o trilha grava os anexos, mas não o conteúdo do repositório).

## Paywall a recuperar

Nenhum: os trabalhos centrais deste bloco são abertos. Bastani et al. (2025) é aberto e foi lido completo no PubMed Central na segunda repescagem (B08, seção 6.7).

## Fontes lidas

| Referência | Nível | Acesso | O que serviu |
|---|---|---|---|
| Shao et al. (2026), arXiv 2604.10400 | D | Texto completo | Tipos de trajetória; reaproveitamento do código da IA |
| Rinja et al. (2026), arXiv 2604.27134 | D | Texto completo | Busca instrumental × executiva com IA; colar o enunciado prevê nota menor |
| Bastani et al. (2025), PNAS | A | Texto completo (no B08) | Dano à aprendizagem sem salvaguardas (contraste) |
| arXiv 2608.05898 (análise de programas de disciplina) | D | Só resumo | Claude Code é a ferramenta mais citada nas disciplinas |
| arXiv 2604.17460 (currículo para Claude Code) | D | Só resumo | Mudança de escrever para revisar |

## Perguntas para o pedagogo

1. Um aluno que pede a solução inteira e depois a testa e melhora está "delegando"? Como a PUCPR quer que isso seja lido?
2. Para o professor, o relatório do trilha precisa mostrar o que a IA respondeu, ou bastam os pedidos do aluno?
3. Em ferramentas agênticas, o aluno escreve um plano e manda a IA executar. O plano escrito pelo aluno deveria contar como evidência de decisão?

# Bloco 09: síntese

- **Data:** 09/12/2026.
- **Base:** só o que os blocos 01 a 08 registraram; nenhuma busca nova. Cada afirmação aponta o bloco onde está a fonte com referência e página.
- **Graus de certeza usados:**
  - **forte**: evidência empírica consistente, em mais de um estudo revisado por pares;
  - **fraca**: evidência empírica preliminar, de um estudo, de preprint ou com amostra pequena;
  - **teoria**: modelo ou argumento conceitual, sem teste direto no caso do trilha;
  - **opinião**: posição de autores ou instituições, ou inferência desta pesquisa.
- **Lembrete do que o trilha grava** ([plano, seção 1](plano.md#o-que-o-trilha-consegue-observar)): o texto do prompt, hora, sessão, autor, branch, modo e arquivos anexados. **A resposta da IA não é gravada.**

## 1. Respostas

### P1. Formas de avaliar o processo e onde a trilha se encaixa

- **A trilha é dado de processo, não portfólio.** O portfólio reúne trabalhos do aluno; a trilha registra os prompts com que um trabalho foi feito, e um prompt não é um trabalho. A trilha pode alimentar um portfólio se o aluno escolher trechos e comentar (B02, seção 2). **Teoria.**
- **Avaliar o processo é uma resposta "estrutural" à IA generativa**, mas só quando o processo é verificado de verdade, por exemplo numa conversa ou defesa (Corbin, Dawson e Liu, 2025; B08, seção 2). Usar a trilha para fiscalizar uma regra é "discursivo": o uso fora da ferramenta não aparece. **Opinião de autores de referência.**
- **Contagens dizem pouco.** A tradição de dados de processo em programação avisa contra métricas simples e contra generalizar de uma turma (Blikstein, 2011; Ihantola et al., 2015; B02). Nos dados de Scholl et al. (2024), quem fez mais prompts pediu **menos** soluções prontas (B05, seção 2.2). **Fraca, mas consistente.**
- **Nenhum estudo achado usa o registro de prompts como instrumento de avaliação com nota.** Todos usam o registro para pesquisa, quase sempre protegido da nota (B02, B07). **Lacuna.**

### P2. Taxonomia para "quem decide, aluno ou IA"

- **Bloom revisada, Fink e SOLO descrevem o que o aluno aprende, não quem decide.** Servem para ler o verbo do RA, não para classificar o prompt (B03, seção 1). **Teoria.**
- **A base do eixo de agência é a HADT** (Shakiba e Chaffey, 2026; B03, seção 2.2):
  - seis níveis por prompt: T0 delegar, T1 consultar, T2 pedir componente, T3 especificar restrições, T4 analisar o próprio sistema com evidência, T5 explorar a arquitetura e guardar a decisão;
  - é a única escala achada que classifica prompts de alunos **sem a resposta da IA**;
  - κw 0,88 entre codificadores;
  - **68% da variação está dentro do mesmo aluno**: a agência acompanha a fase do projeto.

  **Fraca** (preprint, uma turma de 1º semestre).
- **Separar decidir de implementar** (Parasuraman et al., 2000): a IA escrever o código não é, sozinho, falta de autonomia (B03, seção 2.1). **Teoria.**

### P3. O que um registro de prompts mostra sobre autorregulação

- **O prompt é rastro da fase de desempenho** no modelo de Zimmerman. Planejar antes e refletir depois acontecem, em boa parte, fora da ferramenta (Panadero, 2017; Ma et al., 2026, com 1,6% de prompts reflexivos; B04). **Fraca** quanto aos números; **teoria** quanto ao enquadramento.
- **Busca de ajuda instrumental × executiva** dá ao nível 1 um enquadramento citável. Pedir para entender é instrumental; pedir que a IA faça é executiva. Rinja et al. (2026) aplicam a distinção a conversas de alunos com IA (B06, seção 1.2). **Teoria**, com uma aplicação empírica **fraca**.
- **A trilha é indício de autorregulação, nunca medida dela.** Ausência de prompts não distingue autonomia de evitação de ajuda (Aleven et al., 2003; B04). **Teoria**, e limite declarado pelos próprios autores dos estudos.

### P4. O que os estudos empíricos recentes mostram

- **Delegar tudo é um padrão comum e reconhecível em todos os estudos.** Aparece como prompt único, pedido de solução, gerador dependente, T0 ou delegação simples (B05, seção 3.2; B06):
  - Kazemitabaar et al. (2023);
  - Scholl et al. (2024);
  - Güner e Er (2025);
  - HADT;
  - Shao et al. (2026), onde a delegação simples é a trajetória de 52 dos 146 alunos (35,6%).

  **Forte.**
- **Colar o enunciado é o sinal mais bem sustentado.** Ele aparece em dois estudos:
  - Rinja et al. (2026): prevê nota menor (β −0,56, p = 0,009);
  - Güner e Er (2025): a cópia exata é cerca de 5% dos prompts (19% somando cópia parcial e resumo do enunciado) e cai de 65 para 32 e 27 nas aulas seguintes. Mostram quanto é comum, não o efeito na nota; só Rinja et al. ligam colar o enunciado à nota.

  (B06, seção 1.2; B08, seção 4.) **Fraca a moderada:** um preprint e um artigo revisado.
- **A evidência de que o padrão de uso prevê aprendizagem é fraca e misturada.**
  - Em Shao et al. (2026), a nota da disciplina não variou com a trajetória (B06).
  - Em Güner e Er (2025), os independentes e os refinadores tiveram pós-teste melhor que os dependentes na primeira aula, com efeito menor depois (B08).
  - Em Kazemitabaar et al. (2023), o efeito não foi significativo no pós-teste (B05).

  **Fraca.**
- **O padrão é resposta ao desenho da atividade, não traço do aluno.** Os perfis mudam com treino e roteiro (Güner e Er), e a agência muda com a fase (HADT). **Fraca, mas consistente em dois estudos.**
- **O perfil se liga ao conhecimento prévio:** quem chegou com mais base tende a refinar e não a delegar (Güner e Er, 2025, seção 4.3). **Fraca.**
- **Não há estudo com ferramentas agênticas** (Claude Code, Codex) **nem com alunos de períodos avançados** (B06, seção 3). **Lacuna**, e é a maior para o trilha.

### P5. Cuidados éticos

Sete cuidados, cada um com a fonte e o grau de certeza (B07, tabela final):
1. O aluno sabe o que é registrado e quem lê.
2. O indício não vira meta.
3. Ausência de prompt não é ausência de raciocínio.
4. "Invisível" quer dizer sem atrito, nunca sem conhecimento.
5. O uso é declarado antes do semestre: formativo, avaliativo ou prova de infração.
6. Os grupos possivelmente prejudicados são perguntados ao pedagogo.
7. A base legal fica com a instituição.

Slade e Prinsloo (2013) pedem acesso do aluno aos próprios dados e prazo de guarda. O projeto já responde aos dois: o aluno vê a trilha no diff antes de qualquer entrega, e a trilha fica no repositório dele enquanto ele não a apagar (B08, seção 6.1). Ifenthaler e Schumacher (2016) mostram que os alunos recusam compartilhar o rastro de navegação dentro do sistema de aprendizagem. O estudo não trata de IA, e os textos que o aluno escreve, o item mais próximo de uma trilha de prompts, dividiram os alunos ao meio (B08, seção 6.5). **Teoria** e **fraca**, respectivamente.

Os dois achados com mais peso:
- **Os estudos mais próximos do trilha separaram o registro da nota.** O diário da HADT nunca reduzia nota. Güner e Er tornaram os registros inacessíveis ao professor. Shao et al. só leram depois das notas finais. **Fraca** (é prática de pesquisa, não teste), mas unânime.
- **Onde a IA é proibida, a trilha vira prova de infração.** Isso destrói o uso formativo, e o aluno passa a ter todo incentivo para desligar a gravação (B01, seção 3.3; B07, seção 5). Pela Resolução CONSUN 274/2024, o uso indevido de IA é "meio ilícito, passível de sanção disciplinar" (seção 3.3, VI, p. 8). Nessas disciplinas, portanto, a trilha pode virar prova num processo disciplinar (B07, seção 3.4). **Opinião**, apoiada na lei de Campbell. Baker et al. (2004) mostram que o *gaming* se associa a aprender menos, mas não testam a nota como causa (B08, seção 6.8). A sanção é **institucional**.

### Ponto A. Alinhamento construtivo

- **O PPC já avalia processo e já pede alinhamento** entre RA, indicadores e avaliação (B01, seção 1). **Institucional.**
- **Nenhum RA obrigatório até o 6º período ensina a trabalhar com IA.** O que existe é uma política de uso, a Resolução CONSUN 274/2024, lida no PDF público. Ela deixa o professor decidir quando a IA vale, pede declaração do aluno e pede ao professor que repense a avaliação para que o desempenho "não seja mascarado" pela IA (seção 3.2, III, p. 7). Várias disciplinas proíbem a IA (B01, seção 3.3). **Institucional.**
- **Resposta à subpergunta 3:** a trilha só pode cobrar o que os RA da disciplina pedem, lido no registro. Exemplos: delimitar escopo, verificar, selecionar a alternativa adequada, justificar decisões (B01, seção 5). Cobrar "saber usar IA" fere o alinhamento enquanto nenhuma disciplina ensina isso. **Teoria** (Biggs).
- **Autonomia e autorregulação aparecem nos RA desde o 1º período, mas sem indicador** que diga como observá-las (B01, seção 5). É a lacuna que a régua ocuparia, e também um risco de cobrar o que não é ensinado. **Institucional.**

### Ponto B. Uso formativo

- **Formativo é uso, não registro** (Black e Wiliam, 1998; B02). A trilha só é formativa se a leitura voltar ao aluno ou ao professor durante o semestre e mudar algo. **Teoria clássica.**
- **Painéis voltados ao aluno têm evidência fraca de efeito**, e a comparação com colegas prejudica parte dos alunos (Bodily e Verbert, 2017, texto completo: só 15 de 93 estudos mediram efeito no comportamento, com resultados mistos, e cerca de 30% dos alunos usavam os painéis; Jivet et al., 2018, só resumo; B02, B08). **Fraca.**
- **Ensinar a pedir ajuda muda o padrão:** 20 minutos de treino e um roteiro com prompts de exemplo mudaram os perfis de forma significativa (Güner e Er, 2025; B08). É o uso formativo com melhor apoio empírico achado, e não depende do trilha: o trilha só mostra o efeito. **Fraca:** um estudo, quase-experimento sem grupo controle, e cada intervenção veio com tarefa diferente e semana mais tarde, então a mudança pode vir da tarefa ou do tempo.
- **O uso formativo muda a ética, sim** (B07, seção 5). Um registro só formativo permite dados honestos; um registro que vale nota convida a escrever para o leitor. **Teoria e prática de pesquisa.**

## 2. Proposta de critérios do nível 1

Cada critério é um **indício** observável no registro do trilha, não uma prova. A coluna "não prova" vai junto para o relatório do professor.

| # | Indício | Como aparece no registro | Fonte (bloco) | O que **não** prova | Risco ético |
|---|---|---|---|---|---|
| 1 | **Colou o enunciado e mandou resolver** (ajuda executiva, T0) | Prompt com o texto do enunciado, ou de boa parte dele, e pedido de solução completa | Rinja et al. 2026 (B06); Güner e Er 2025 (B08); Kazemitabaar et al. 2023, Scholl et al. 2024 (B05); HADT T0 (B03) | Que o aluno não entendeu, ou que não testou e corrigiu depois. Copiar o enunciado também pode ser só o jeito de dar contexto. | Vira regra fácil de burlar (parafrasear o enunciado). Pesa mais sobre quem chegou com menos base (Güner e Er, seção 4.3). |
| 2 | **Profundidade do debate**: refinar, corrigir e verificar em vez de aceitar a primeira resposta | Sequência de prompts sobre a mesma subtarefa que aponta erro, pede ajuste, traz evidência própria ou pede explicação | Scholl et al. 2024: correções sobem de 3% para 22% dos prompts, do grupo com menos prompts para o com mais (B05); perfis "refinador" e "colaborativo" (Güner e Er); "colaboração na depuração" (Shao et al., B06); passo a passo e híbrido (Kazemitabaar) | Entendimento. O debate pode ser só tentativa e erro. Sem a resposta da IA, o contexto de "tenta de novo" se perde (B06, seção 2). | Se virar meta, o aluno alonga a conversa (lei de Campbell, B07). **Nunca contar turnos**: ler o conteúdo. |
| 3 | **Especificou restrições antes de pedir** (T3) | Prompt com requisitos, limites, tecnologia escolhida ou critério de aceite | HADT (B03) | Que as restrições são boas, ou que foram decididas pelo aluno e não copiadas do enunciado | Favorece quem escreve muito e bem. Escrever em segunda língua pesa (B07, seção 3.2). |
| 4 | **Diagnosticou com evidência do próprio sistema** (T4) | Prompt com mensagem de erro, saída de teste ou trecho do próprio código e uma hipótese | HADT T4 (B03); depuração em Ma et al. 2026 (B04); "depurar o próprio código" em Güner e Er | Que a hipótese era do aluno. Colar o erro sem hipótese é T2, não T4. | Baixo. |
| 5 | **Pediu explicação ou conceito** (ajuda instrumental) | Prompt que pergunta "por que", "o que é", ou pede que a IA explique o código recebido | Rinja et al. 2026: explicações recebidas preveem nota maior (B06); conceitual em Ma et al.; T1 na HADT | Que a explicação foi lida ou entendida. O efeito positivo em Rinja et al. foi medido na **resposta**, que o trilha não grava. | Baixo. É o comportamento que o uso formativo quer estimular. |
| 6 | **Enquadrou alternativas e guardou a decisão** (T5) | Prompt que pede prós e contras de opções, seguido de um prompt que anuncia a escolha do aluno | HADT T5 (B03); Parasuraman et al. 2000; RA de Design Patterns, 6º (B01) | Que a decisão foi boa | Cobrar isso cedo demais, onde o RA não pede (fere o alinhamento). |
| 7 | **Trouxe o material da disciplina para a IA** | Arquivos anexados (PDF do Canvas, enunciado, especificação) | **Nenhuma na literatura**: prática do mantenedor ([escopo](../escopo.md#critérios-de-avaliação-por-nível)) | Que o material foi usado | Baixo. Marcar como critério de prática local, a validar. |
| 8 | **Mudança de padrão ao longo do projeto** | Distribuição dos indícios 1 a 6 por fase ou por semana | HADT: a agência muda com a fase (B03); Güner e Er: os perfis mudam com a intervenção | Aprendizagem. A mudança pode vir da tarefa, não do aluno. | Ler como traço do aluno o que é efeito da fase ou do desenho da aula. |

**O que não usar como critério:**

| Não usar | Por quê | Fonte |
|---|---|---|
| Número de prompts | Não indica nem dependência nem autonomia | Scholl et al. (B05) |
| Ausência de prompts | Não distingue autonomia de evitação, nem de uso fora da ferramenta | B04, B07 |
| Comparação com a turma | Prejudica parte dos alunos | Jivet et al. (B02) |
| Planejamento antes do código (repositório, escopo, arquitetura) como indício obrigatório | O planejamento acontece em boa parte fora da ferramenta | Ma et al. (B04) |

Planejar antes do código pode entrar como indício **positivo** quando aparece, mas nunca como falta quando não aparece. **Opinião desta pesquisa.**

**Decisão provisória (a confirmar com o usuário):** "profundidade do debate" foi operacionalizada como refinar, corrigir, verificar e pedir explicação sobre a mesma subtarefa, lido pelo conteúdo e nunca pela contagem de turnos.

## 3. Proposta de régua por período (rascunho a validar, nunca regra)

Do B03 (seção 4), amarrada aos RA do B01. A régua sai **dos RA de cada disciplina**, não do número do período. Os períodos abaixo só agrupam os RA típicos.

| Período | RA do BSI que ancoram (B01) | O que é esperado no registro | O que acende alerta |
|---|---|---|---|
| 1º ao 3º | Executar e verificar: projetar a solução algorítmica, codificar, verificar requisitos | Perguntas de conhecimento e pedidos de componentes (T1, T2) são normais e bons. Indício 5 bem-vindo. | Indício 1 sobre o exercício cujo verbo é o próprio RA |
| 4º e 5º | Escolher entre alternativas (ciclo de vida, *framework*, ferramenta); verificar e validar | Indícios 3 e 4 nas fases de projeto e teste | Pedir que a IA escolha sem dar critérios; "conserta" sem evidência |
| 6º | Justificar decisões arquiteturais com prós e contras (Design Patterns) | Indício 6; a IA pode implementar | A IA decide a arquitetura e o aluno só aceita |

**Regras de leitura:**
1. Ler por fase, não por aluno.
2. Separar decidir de implementar.
3. Onde a disciplina proíbe IA, a régua não se aplica.

**Apoio:**
- **teoria:** andaime e *fading* (Wood, Bruner e Ross, 1976; Collins, Brown e Newman, 1989) e reversão pela expertise (Kalyuga et al., 2003, B08), todos **por analogia**;
- **sem apoio empírico direto:** todos os estudos com prompts são de 1º ano (B04, B06).

O 7º e o 8º período ficam fora: os planos não foram lidos (B01).

## 4. Uso formativo: recomendação

**Recomendação:** o trilha deve servir **primeiro** ao meio do semestre e **primeiro** ao aluno, com estes cuidados.
1. **Declarar o uso antes do semestre.** Dizer qual dos três vale na disciplina: formativo, parte da avaliação ou prova de uso proibido. Não misturar (B07, cuidado 5).
2. **Devolver ao aluno a leitura da própria trilha**, de preferência com a rubrica da disciplina, como autoavaliação. O PPC já recomenda autoavaliação por rubrica (B01, pergunta 4). A literatura de feedback acrescenta três condições: devolver durante o trabalho, não no fim; sem nota; e com um passo em que o aluno escreve o que vai mudar. Devolver a trilha sem esse passo é só informação (B02, seção 1.2).
3. **Sem comparação com colegas** e sem nota por contagem (B02; B07, cuidado 2).
4. **Combinar com ensino explícito de como pedir ajuda à IA** (Güner e Er, 2025). É o que tem efeito medido, ainda que misturado com a troca de tarefa e o passar do semestre; o trilha mostra o antes e o depois.
5. **Para avaliar, usar a trilha como roteiro de conversa** (defesa, acompanhamento semanal), não como veredito. É a forma "estrutural" (Corbin et al., 2025) e já existe nos projetos integradores (B01, seção 5).
6. **O relatório diz o que não vê:** uso fora da ferramenta, respostas da IA, raciocínio não escrito (B06, seção 2; B07, cuidado 3).

**Grau de certeza:** teoria e prática de pesquisa; nenhum estudo testou o uso formativo de uma trilha de prompts.

## 5. Roteiro de conversa com o pedagogo

### 5.1 O que mostrar (cerca de 10 minutos)

1. Um relatório de exemplo do trilha, com os indícios 1 a 8 marcados e a coluna "não prova".
2. A régua da seção 3, como rascunho.
3. Os três usos possíveis (formativo, avaliativo, prova de infração) e por que a pesquisa recomenda o primeiro.

### 5.2 O que perguntar (todas as perguntas dos blocos, agrupadas)

**Currículo e alinhamento**
- O mapa de competências mostra onde cada elemento é internalizado e onde é só mobilizado? Ele existe fora da imagem do PPC? (B01, 5 e 8)
- "Com autonomia" e "com autorregulação" têm indicador em alguma disciplina? Há orientação do NDE ou do CrEAre? (B01, 2 e 6; B04, 1)
- "Selecionar a alternativa" (4º e 5º) e "justificar decisões arquiteturais" (6º) são uma progressão planejada? (B01, 9; B03, 1)
- Os planos do 7º e 8º período, sobretudo dos Projetos Finais, estão disponíveis? (B01, 10)
- O contínuo da aprendizagem ativa (Figura 10 do PPC) é usado para planejar autonomia? (B01, 1)

**A trilha como evidência**
- A trilha pode ser lida contra os indicadores que o professor já tem, em vez de critérios novos? Em que disciplinas? (B01, 3)
- Um registro que o aluno não escolheu pode entrar como evidência, ou só o que ele entrega? (B02, 1)
- Como hoje são feitos o "acompanhamento semanal" e a "comprovação de autoria" nas Experiências Criativas? A trilha serviria de roteiro? (B01, 7; B08, 2)
- O professor já pediu a conversa com a IA? O que leu nela? (B05, 1)
- O relatório precisa mostrar as respostas da IA, ou bastam os pedidos? (B06, 2)
- Em ferramentas agênticas, o plano escrito pelo aluno conta como evidência de decisão? (B06, 3)

**Leitura dos indícios**
- Uma escala como delegar, consultar, pedir componente, especificar, diagnosticar e decidir é legível para o professor? Que nomes a PUCPR daria? (B03, 2)
- Pedir para entender e pedir que a IA faça é uma distinção que o professor já usa? (B04, 2)
- Pedir a solução inteira e depois testar e melhorar é "delegar"? (B06, 1)
- "Muitos prompts" é bom ou ruim? Pouquíssimos prompts é autonomia ou evitação? Que outra evidência decidiria? (B05, 2; B04, 3)
- O que pesa mais: o padrão de uso ou o resultado numa tarefa sem IA? (B05, 3)
- No 1º período, delegar o exercício avaliado é sempre problema? No 6º, a IA implementar é aceitável? (B03, 3 e 4)

**Política de IA e ética**
- A política de cada disciplina tem níveis, como a AIAS, ou é só "permitido ou proibido"? O NDE pensa em padronizar? (B02, 3)
- Onde a IA é proibida, o trilha faz sentido? A trilha pode ser prova de uso proibido? Como isso conviveria com o uso formativo? (B01, 11; B02, 4; B07, 3)
- A trilha poderia acompanhar ou substituir a declaração de uso da Resolução CONSUN 274/2024? (B01, 12)
- Quem decide o uso da trilha numa disciplina? O aluno pode recusar? (B07, 2)
- Há política sobre registro de atividade (Canvas)? Há setor jurídico ou de proteção de dados que deveria ver o trilha? (B07, 1 e 5)
- Que grupos de alunos seriam prejudicados por uma leitura de prompts? (B07, 4)

**Uso formativo**
- A trilha deveria voltar ao aluno no meio do semestre, antes de qualquer uso pelo professor? Ler a própria trilha com a rubrica seria aceitável? (B02, 2; B01, 4)
- Há treino de "como pedir ajuda à IA" em alguma disciplina? (B08, 1)

### 5.3 Onde a literatura discorda ou não decide

| Ponto | Lado A | Lado B |
|---|---|---|
| Padrão de uso prevê aprendizagem? | Prevê: colar o enunciado prevê nota menor (Rinja et al.); os independentes vão melhor no pós-teste (Güner e Er) | Não prevê: a nota não variou com a trajetória (Shao et al.); não houve efeito no pós-teste (Kazemitabaar et al.) |
| Declarar o uso de IA funciona? | É a base das políticas (AIAS; política da PUCPR) | "Até 74%" dos alunos deixaram a declaração em branco na King's Business School, número de contexto, sem denominador. O medo de punição esteve entre os principais motivos, mesmo com a política prometendo não punir (Gonsalves, 2024; B08, seção 6.4). "Ilusão de fiscalização" (Corbin et al.) |
| Avaliar o processo resolve a validade? | Saída estrutural (Corbin et al.) | Os mesmos autores dizem que isso avalia outros resultados de aprendizagem |

### 5.4 O que só a prática da PUCPR responde

- Se a trilha pode virar evidência formal de avaliação, e quem decide.
- Como a política de IA de cada disciplina convive com o trilha.
- Os nomes e os limites dos níveis da régua para o BSI.
- Os critérios de prática local, como "trazer o material do professor", que a literatura não cobre (escopo).

## 6. Lacunas que a pesquisa não fechou

1. **Nenhum estudo com ferramentas agênticas** em sala, nem com alunos de períodos avançados. É a maior lacuna (B05, B06).
2. **Nenhum estudo usa a trilha de prompts como instrumento de avaliação com nota**, nem estuda a percepção dos alunos de terem os prompts registrados (B02, B07).
3. **Produção brasileira:** só trechos de busca, nada lido (B05).
4. **Documentos institucionais não lidos:**
   - Código Humanitas;
   - Resolução CNE/CP nº 1/2026;
   - guia da ANPD;
   - LGPD.

   (B01, B02, B07.)
5. **Planos do 7º e 8º período** e o mapa de competências em imagem (B01).
6. **Equidade:** nenhum estudo sobre quem a leitura de prompts prejudica (B07).
7. **Clássicos não lidos:**
   - Nelson-Le Gall (1981), p. 231–246 (as definições e o modelo foram lidos);
   - Kalyuga et al. (2003), que a T&F não libera nem pela CAPES;
   - TEQSA;
   - portfólio;
   - feedback: Hattie e Timperley (2007) e Sadler (1989), que aguardam a CAPES;
   - Fink.

   (B02, B03, B04, B07, B08.)

## 7. Decisões provisórias de todos os blocos (a confirmar com o usuário)

A revisão é feita uma decisão por vez, em conversa com o usuário. Cada uma termina **confirmada**, **alterada** ou **descartada**, e o resultado fica na última coluna. Antes da revisão eram 21 decisões. A segunda repescagem acrescentou duas, ambas do B08, e o total passou a 23.

| # | Bloco | Decisão | Resultado da revisão |
|---|---|---|---|
| 1 | B01 | Os planos de DevOps, Governança de Cibersegurança e Forense estão marcados como de outro curso no índice e não servem de evidência do BSI (instrução da sessão principal; nada apagado). | **Alterada** (revisão de 2026-12-09). Os três planos são evidência do BSI. DevOps é obrigatória do 7º período, cursada adiantada numa turma de Ciência da Computação. Governança de Cibersegurança e Forense não estão na grade obrigatória (portal do aluno) e foram cursadas como eletivas do BSI. A ressalva é que os três planos foram escritos para turmas de outros cursos. |
| 2 | B02 | Os clássicos de portfólio e diário de bordo não foram lidos; a distinção trilha × portfólio se apoia no traço comum da literatura e em Biggs (2014). | **Alterada** (revisão de 2026-12-14). A trilha não é portfólio porque o portfólio reúne trabalhos, e a trilha registra o processo de um trabalho: um prompt não é um trabalho. Com isso, a distinção não depende dos clássicos, que seguem não lidos. |
| 3 | B02 | Os clássicos de feedback (Sadler, Hattie e Timperley, Carless e Boud) ficaram fora por orçamento. | **Descartada** (revisão de 2026-12-14). Não era decisão sobre o trilha, era leitura por fazer. Nicol e Macfarlane-Dick e Carless e Boud foram lidos inteiros. Hattie e Timperley e Sadler aguardam a CAPES. |
| 4 | B03 | A HADT é a base do eixo de agência, apesar de ser um preprint com uma turma. | Pendente |
| 5 | B03 | Fink, Dreyfus e Sheridan e Verplank não foram lidos; Bloom e Fink entram só como vocabulário do PPC. | Pendente |
| 6 | B04 | A distinção instrumental × executiva é o enquadramento do nível 1, apoiada em Rinja et al. (2026) e Karabenick e Berger (2013). *Atualização:* conferida em Nelson-Le Gall (1981), p. 227 (B08, seção 6.3). | Pendente |
| 7 | B04 | O esquema de Ma et al. (2026) entra como vocabulário candidato ao lado da HADT, embora seja preprint. | Pendente |
| 8 | B05 | Os estudos brasileiros entram só como sinal de lacuna. | Pendente |
| 9 | B05 | Prather et al. (2023), Becker et al. (2023), Denny et al. (2024), CodeHelp e CodeAid não foram lidos. | Pendente |
| 10 | B06 | Shao et al. e Rinja et al. (2026) entram como base mesmo sendo preprints. | Pendente |
| 11 | B06 | As sementes TutorTrace, *Three years with classroom AI* e *From prompts to propositions* não foram lidas. | Pendente |
| 12 | B07 | Os grupos possivelmente prejudicados entram como hipótese, sem fonte. | Pendente |
| 13 | B07 | A seção de LGPD não interpreta a lei. | Pendente |
| 14 | B07 | "Registrar prompts é pouco reativo" é analogia com a meta-análise de *think-aloud*. | Pendente |
| 15 | B08 | Não tentei entrar pela CAFe; a sessão institucional da CAPES não estava ativa. *Atualização:* o usuário entrou, e a segunda rodada leu o que faltava (B08, seção 6). | Pendente |
| 16 | B08 | Não resolvo CAPTCHA. *Atualização:* na segunda rodada não houve CAPTCHA. | Pendente |
| 17 | B08 | O η² de Güner e Er foi recalculado (≈ 0,08–0,09) em vez do publicado (0,81–0,87). | Pendente |
| 18 | B08 | Gonsalves (2024) entrava como achado de segunda mão, via Corbin et al. *Atualização:* lido; os "até 74%" são número de contexto, sem denominador (B08, seção 6.4). | Pendente |
| 19 | B08 | Nelson-Le Gall (1981) foi lido só nas p. 224–231 (definições e modelo); as p. 231–246 ficaram fora. | Pendente |
| 20 | B08 | Bastani et al. (2025) foi lido no PubMed Central, porque a PNAS pediu verificação contra robôs. | Pendente |
| 21 | B09 | "Profundidade do debate" foi operacionalizada como refinar, corrigir, verificar e pedir explicação, lido pelo conteúdo, nunca pela contagem de turnos. | Pendente |
| 22 | B09 | Planejar antes do código entra como indício positivo quando aparece, nunca como falta quando não aparece. | Pendente |
| 23 | B09 | A recomendação é que o primeiro uso seja formativo e voltado ao aluno, e que a avaliação use a trilha como roteiro de conversa. | Pendente |

## 8. O que ficou sem acesso

| Trabalho | Motivo | Peso para as conclusões |
|---|---|---|
| Nelson-Le Gall (1981), p. 231–246 | Não lidas; as definições e o modelo (p. 224–231) foram | Baixo |
| Kalyuga et al. (2003), <https://doi.org/10.1207/S15326985EP3801_4> | A T&F não libera nem pela CAPES | Baixo: uso por analogia |
| Winne (2010) | A T&F não libera nem pela CAPES | Baixo |
| Hattie e Timperley (2007), Sadler (1989) | A sessão da CAPES expirou; as cópias abertas não são das editoras nem dos autores | Médio |
| TEQSA (Lodge et al., 2023) | Site não respondeu (aberto) | Baixo |

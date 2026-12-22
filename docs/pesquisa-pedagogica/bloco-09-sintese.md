# Bloco 09: síntese

- **Data:** 09/12/2026; refeita em 15/12/2026, depois da releitura ([plano da releitura, seção 6](plano-releitura.md#6-depois-da-leitura-o-confronto)).
- **Base:** só o que os blocos 01 a 08 registraram, incluindo a releitura; nenhuma busca nova. Cada afirmação aponta o bloco onde está a fonte com referência e página.
- **Graus de certeza usados:**
  - **forte**: evidência empírica consistente, em mais de um estudo revisado por pares;
  - **fraca**: evidência empírica preliminar, de um estudo, de preprint ou com amostra pequena;
  - **teoria**: modelo ou argumento conceitual, sem teste direto no caso do trilha;
  - **opinião**: posição de autores ou instituições, ou inferência desta pesquisa.
- **Lacuna de informação, a rever:** os planos de ensino do 7º e do 8º período não estão disponíveis. O usuário só terá acesso a eles a partir de março de 2027. Sem eles, esta pesquisa não conhece os RA nem os indicadores de desempenho de nenhuma disciplina desses dois períodos, exceto DevOps (7º), cujo plano é de uma turma de Ciência da Computação. Tudo o que se diz aqui sobre o 7º e o 8º período vem só do PPC (ementas do Anexo A e seção 1.11, sobre o TCC). Quando os planos chegarem, rever o B01 e os confrontos C16 e C21.
- **Lembrete do que o trilha grava** ([plano, seção 1](plano.md#o-que-o-trilha-consegue-observar)): o texto do prompt, hora, sessão, autor, branch, modo e arquivos anexados. **A resposta da IA não é gravada.**

## 1. Confrontos (pauta da revisão com o usuário)

Cada confronto trata de **um** ponto. Diz o que o trilha propõe hoje, com a âncora no [escopo](../escopo.md), nas [decisões](../decisoes.md) ou na [arquitetura](../arquitetura.md), e o que os autores dizem. O veredito usa quatro rótulos:
- **confirma**: os autores sustentam o que o trilha propõe;
- **contradiz**: os autores apontam no sentido oposto;
- **acrescenta**: os autores tratam de algo que o trilha propõe, mas pedem mais do que ele prevê;
- **escopo silente**: os autores tratam de algo que o trilha ainda não decidiu.

O veredito é a leitura desta pesquisa, não decisão de projeto. Cada item também diz o que ainda está por ler e poderia mudá-lo.

### C1. Ler como o diálogo evoluiu, não contar

- **O trilha hoje:** o nível 1 analisa "quantas sessões abriu, como o diálogo evoluiu, como o trabalho foi escopado [...], executado e revisado" ([escopo, seção 1](../escopo.md#dois-níveis-de-acompanhamento)). O cabeçalho do relatório traz o número de sessões e de prompts ([arquitetura, seção 8](../arquitetura.md#8-relatório-por-pr-e-camada-de-leitura)).
- **Os autores:** nenhum chega a uma conclusão sobre contar, e o mesmo número aponta para lados opostos conforme o estudo.
  - **Contagem como mapa:** Blikstein (2011) usou contagens de caracteres, compilações e erros para achar onde olhar, e depois voltou ao código. Em Blikstein et al. (2014), o tamanho das mudanças entre versões não se relacionou com a nota; o conteúdo das versões separou os grupos (B02, seção 2.2).
  - **Muitos prompts, mais correções:** em Scholl et al., no grupo com mais prompts, os pedidos de solução foram 41% dos prompts, contra 81% no grupo com menos, e as correções à IA subiram de 3% para 22%. Em número absoluto, porém, o grupo com mais prompts fez quase três vezes mais pedidos de solução (603 contra 213). A segunda tarefa foi escolhida porque o ChatGPT nunca a resolvia, o que força mais prompts. "Parceira de aprendizagem" é leitura dos autores, sem medida de aprendizagem (B05, seção 2.2; conferido no original em 2026-12-16).
  - **Muitos prompts, menos experiência:** no estudo da UFPI, o tamanho do prompt e o da resposta tiveram correlação muito fraca com a curtida do próprio aluno, que era opcional. Quem não tinha experiência profissional escreveu mais prompts, e mais longos. Os autores propõem ler a evolução do conteúdo dos prompts (B05, seção 5; conferido no original em 2026-12-16).
  - **Ler a sequência pelo texto:** Alfageeh et al. (2025, preprint) classificaram a mudança entre prompts seguidos só pelo texto, em exercícios curtos com solução conhecida. O teste direto não achou diferença entre sessões bem e malsucedidas (B06, seção 1.5; conferido no original em 2026-12-16). Junus e Brophy (2026, piloto) concluem, com cautela, que o que distingue os alunos pode ser escrever na conversa os movimentos de avaliação, como interpretar o erro e conferir o requisito, e não o tamanho do prompt (B06, seção 1.6).
  - **Por analogia:** Biggs (2014, p. 8) e Sadler (1989, p. 124–125) tratam de julgar um trabalho para a nota, não de contar prompts. Biggs pede julgar o desempenho inteiro contra rubrica, sem somar pontos, na avaliação somativa; na formativa, aceita a avaliação por partes (B01, seção 4; conferido no original em 2026-12-16). Sadler põe o juízo qualitativo antes de qualquer número (B02, seção 1.2).
- **Veredito:** **acrescenta**. Confirma a leitura de como o diálogo evoluiu. Sobre contar, a literatura não conclui: muitos prompts podem ser debate ou inexperiência. Isolado, o número não diz nada; o que distingue os alunos está no conteúdo. O "quantas sessões abriu" do escopo e os números do cabeçalho só servem para orientar a leitura, nunca como indício.
- **Certeza:** fraca para o empírico (uma turma por estudo, um preprint, um piloto); teoria para Biggs e Sadler, usados por analogia; opinião para o limite no relatório.
- **Leitura pendente:** Blikstein (2011), Junus e Brophy (2026) e Sadler (1989) não foram conferidos no original nesta revisão; nenhum muda o ponto.
- **Revisão com o usuário (2026-12-16):** vira decisão de projeto. O trilha apoia o acompanhamento formativo e nunca dá nem tira ponto pelos números do relatório, como a quantidade de prompts ou de sessões. A ideia de atrelar parte da nota ao uso do trilha segue em aberto (C11). As contagens de prompts e de sessões ficam no relatório só como orientação para o professor. A página de apresentação explica isso ao aluno e usa esta pesquisa como fundamento ([decisões](../decisoes.md#2026-12-16--revisão-do-c1-contagens-só-orientam)).

### C2. Só os prompts bastam?

- **O trilha hoje:** grava só as mensagens da pessoa. "Só prompts bastam" é a hipótese 6, a testar ([escopo, seção 3](../escopo.md#3-expectativas-e-critérios-de-sucesso); [seção 6](../escopo.md#6-entrega-dos-dados-para-acompanhamento)).
- **Os autores:** nenhum estudo lido comparou a leitura só dos prompts com a leitura de prompts e respostas. O que há mostra o que cada lado permite ver.
  - **O que os prompts bastam para mostrar:** quanto o aluno decide no pedido (Shakiba e Chaffey, B03, seção 2.2) e que tipo de ajuda ele pede (Ma et al., 2026, B04, seção 2.2). Os dois estudos codificaram só os prompts. Colar o enunciado também se vê no próprio prompt, e previu nota menor em Rinja et al. (B06, seção 1.2).
  - **O que se perde sem a resposta da IA:** o papel que a IA assumiu, as explicações que o aluno recebeu e o contexto de prompts curtos como "tenta de novo" (B06, seção 2). Receber explicações foi o único preditor positivo significativo da nota em Rinja et al. A IA também pode entregar mais do que foi pedido: em Ma et al. (2025), 66,5% das respostas a pedidos de verificação trouxeram o código pronto (B04, seção 2.2). Perde-se também se o aluno copiou o que recebeu: em Akçapınar e Sidan (B05, seção 2.10) e em Shao et al. (B06, seção 2), a cópia apareceu ao comparar a resposta com o que o aluno entregou. No trilha, o código entregue está no repositório, mas falta a resposta para comparar.
  - **O que nem a resposta da IA mostra sozinha:** o que o aluno pensou ou entendeu a partir dela, e por que escolheu. Em Hak et al., um aluno pediu para aprender sem receber a solução, recebeu o código completo e passou a só tentar entendê-lo; isso foi visto na gravação da tela e no pensar em voz alta (B05, seção 2.7). A escolha entre opções ficou na conclusão escrita pelo grupo, fora dos prompts, enquanto a contestação apareceu neles (Alves e Cipriano, B02, seção 2.3).
  - **Casos ambíguos:** Junus e Brophy (2026) codificaram pelo texto do prompt, mas olharam os turnos vizinhos quando ele era ambíguo (B06, seção 1.6).
  - **Privacidade:** gravar só as mensagens da pessoa é coletar menos dados, o que pesa a favor da escolha atual (leitura desta pesquisa, B07, seção 1).
- **Veredito:** **acrescenta**. A hipótese continua **sem resposta**: a literatura não a confirma nem a derruba. Ela indica que os prompts servem para ver o que o aluno pediu e quanto decidiu no pedido, e que não bastam para dizer se ele usou ou entendeu o que recebeu.
- **Certeza:** fraca; nenhum estudo lido testou só prompts contra prompt e resposta.
- **Leitura pendente:** Alves e Cipriano (só o resumo), Junus e Brophy (2026) e Ma et al. (2025) não foram conferidos no original nesta revisão; os demais foram, em 2026-12-21. Nenhuma leitura substitui o teste.
- **Cuidado para o teste (leitura desta pesquisa, a decidir na etapa de uso real):** o mantenedor, ao ler a própria trilha, preenche de memória o que falta. O cenário só com prompts pode parecer mais claro para ele do que seria para um professor.
- **Revisão com o usuário (2026-12-22):** o C2 fecha sem resposta, porque ela ainda não existe na literatura. O trilha segue gravando só os prompts, e a hipótese será testada comparando os dois cenários: só os prompts, e prompts com as respostas da IA ([decisões](../decisoes.md#2026-12-22--revisão-do-c2-hipótese-sem-resposta-até-o-teste)).

### C3. O "mensageiro" é reconhecível no registro

- **O trilha hoje:** o antipadrão é o aluno que só repassa o pedido à IA ([escopo, seção 1](../escopo.md#o-problema-que-o-trilha-ataca)). O exemplo do escopo é jogar o PDF do enunciado e escrever "faz aí".
- **Os autores:** a delegação total aparece em todos os estudos lidos, com nomes diferentes (B05, seção 3.2; HADT T0, B03; Shao et al., B06). Colar o enunciado é o sinal mais repetido:
  - prevê nota menor em Rinja et al. (B06, seção 1.2);
  - foi 52% dos prompts em Kazemitabaar et al. (B05, seção 2.1);
  - foi o uso mais comum na UFSM, mesmo com orientação contrária (B05, seção 5).
  - não teve associação com o pós-teste em Kazemitabaar et al. (B05, seção 2.1).

  Mas o mesmo gesto aparece em alunos que depois entenderam o problema (Prather et al., B04). E "o agente escreveu tudo" não quer dizer que a pessoa não fez nada: no SWE-chat, com desenvolvedores profissionais e não alunos, em sessões com mais de 99% do código feito pelo agente, a pessoa ainda contestava em quase metade dos turnos (B06, seção 3).
- **Veredito:** **confirma** que o antipadrão é visível. **Acrescenta** que ele se lê na sequência, não num prompt isolado.
- **Certeza:** forte para a frequência; fraca a moderada para a ligação com a nota.
- **Leitura pendente:** nenhuma.

### C4. Critérios do nível 1 a partir das práticas do mantenedor

- **O trilha hoje:** os critérios do nível 1 precisam ser construídos e testados, partindo das práticas do mantenedor: repositório antes de tudo, escopo, arquitetura, pirâmide de testes, dar à IA o material do professor ([escopo, seção 3](../escopo.md#critérios-de-acompanhamento-por-nível)).
- **Os autores:**
  - o planejamento acontece em boa parte fora da ferramenta: só 1,6% dos prompts foram reflexivos em Ma et al. (B04);
  - o alinhamento construtivo pede que o critério seja um verbo que já está num RA da disciplina (Biggs; B01, seção 4);
  - "trazer o material do professor" não aparece na literatura (seção 3 deste bloco, indício 7);
  - acrescentar um componente bom não muda um sistema cuja avaliação cobra outra coisa, e somar pontos por item premia listar (Biggs, 1996, p. 350 e 356–357; B01, seção 4).
- **Veredito:** **acrescenta**. O escopo não fala de alinhamento com os RA. Na minha leitura, as práticas do mantenedor viram indício **positivo** quando aparecem, e nunca falta quando não aparecem, salvo onde um RA da disciplina pede aquilo.
- **Certeza:** teoria (Biggs) e fraca (Ma et al., preprint).
- **Leitura pendente:** Biggs e Tang (livro), pela biblioteca. Biggs (1996) foi lido.

### C5. Indícios, nunca nota

- **O trilha hoje:** a análise gera indícios, e a nota é sempre do professor ([escopo, seção 2](../escopo.md#depois-do-mvp)).
- **Os autores:**
  - os estudos mais próximos separaram o registro da nota: o diário da HADT, Güner e Er, Shao et al. (B03, B06, B08);
  - a Resolução CNE/CP nº 1/2026 pede validação humana individual, leitura da produção inteira e canal de contestação, e veda ratificar em bloco (B02, seção 3.4);
  - o *evidence-centered design* dá nome ao que falta entre a trilha e a nota (B02, seção 2.2);
  - Sadler (1989, p. 139) já achava difícil, se não impossível, automatizar o feedback formativo em trabalho com muitos critérios; é teoria anterior aos modelos de linguagem (B02, seção 1.2).
- **Veredito:** **confirma**. **Acrescenta** que a norma pede mais que "indícios": validação, contestação e rastreabilidade.
- **Certeza:** norma e teoria.
- **Leitura pendente:** nenhuma. O Parecer CNE/CP nº 15/2026, lido nas seções 3, 4, 6 e 8, acrescenta que o mesmo instrumento muda de risco conforme o uso: acompanhamento sem efeito na nota é risco moderado; se influir na nota, alto (B02, seção 3.4).

### C6. O relatório não ranqueia nem dá pontuação

- **O trilha hoje:** o relatório do MVP organiza, sem análise ([arquitetura, seção 8](../arquitetura.md#8-relatório-por-pr-e-camada-de-leitura)). Na fase de acompanhamento, a análise consolidada é "nunca nota" ([escopo, seção 6](../escopo.md#6-entrega-dos-dados-para-acompanhamento)).
- **Os autores:** o indicador vira medida, e o aluno passa a "agradar o indicador" (Selwyn, B07, seção 1). Um relatório que ordena ou classifica alunos se aproxima de "triagem e ranqueamento" na Resolução CNE/CP nº 1/2026 (B02, seção 3.4). A comparação com colegas prejudica sobretudo quem está abaixo da média (Jivet et al., B02, seção 3.3). Teasley (2017, p. 382) propõe mostrar a quem está abaixo do esperado como melhorar, em vez de compará-lo com quem está acima. Sadler (1989, p. 127) considera irrelevante para o formativo todo método que compara alunos entre si, e Wiliam (2011, p. 8) relata que alunos aprendem mais quando o professor compara cada um consigo mesmo (B02, seção 1.2).
- **Veredito:** **confirma** para o MVP. Para a fase de acompanhamento, **escopo silente** sobre a forma de apresentar a análise. Na minha leitura, o risco está em semáforos, notas-resumo e ordenação (B07, cuidado 11).
- **Certeza:** ensaio, norma e revisão.
- **Leitura pendente:** nenhuma. Teasley (2017) foi lido.

### C7. "Liso e invisível"

- **O trilha hoje:** "O aluno não deveria nem sentir que está sendo acompanhado" ([escopo, seção 4](../escopo.md#4-uso-no-dia-a-dia)).
- **Os autores:** os princípios de transparência e agência pedem que o aluno saiba que há registro (Slade e Prinsloo, B08, seção 6.1; B07, seção 1). Todos os estudos de prompts lidos avisaram os alunos. O efeito de ser observado existe, mas é pequeno e de curto prazo, e a evidência vem quase toda da saúde (McCambridge et al., B07, seção 2.1). Na UFSM, uma ferramenta que mudava o uso de propósito mediu outra coisa (B05, seção 5).
- **Veredito:** **confirma** "sem atrito" e **contradiz** "sem saber". Na minha leitura, a arquitetura já deixa o aluno ver a trilha no diff antes de cada commit ([arquitetura, seção 4](../arquitetura.md#4-o-registro-onde-fica-e-o-que-guarda)), então a frase fala de atrito, não de segredo. Mostrar isso no setup ainda é sugestão a avaliar (C12).
- **Certeza:** consenso teórico; empírico indireto.
- **Leitura pendente:** Fox, Ericsson e Best (2011), meta-análise sobre registrar sem pedir explicação: sem acesso, porque o APA PsycNET pede compra mesmo pela CAPES (2026-12-15).

### C8. A trilha volta ao aluno

- **O trilha hoje:** "O trilha é para você se avaliar": o aluno lê o relatório antes de entregar ([escopo, seção 5](../escopo.md#adoção-apresentação-e-incentivo)). O pre-commit gera o relatório a cada commit ([arquitetura, seção 3](../arquitetura.md#3-como-a-trilha-entra-no-pr-hook-pre-commit-do-git)).
- **Os autores:**
  - o feedback ajuda no meio do trabalho, não no fim, e só se o aluno agir sobre ele (Nicol e Macfarlane-Dick; Carless e Boud; B02, seção 1.2);
  - quem mais precisa é quem pior se avalia (Carless e Boud, B02, seção 1.2);
  - o efeito do TutorTrace apareceu quando o registro voltou ao tutor em tempo real (B06, seção 1.3);
  - ensinar a pedir ajuda mudou os perfis (Güner e Er, B08, seção 4);
  - informação só registrada, ou passada a quem não pode agir, é "dado pendurado", não feedback (Sadler, p. 121; B02, seção 1.2);
  - o feedback sobre processo e autorregulação é o que mais ajuda, e o feedback sobre a pessoa, o que menos (Hattie e Timperley, p. 90–91; B02, seção 1.2).
- **Veredito:** **confirma** a direção e **acrescenta** duas condições: um passo em que o aluno escreve o que vai mudar, e leitura com o professor ou colegas para quem se avalia mal. Na minha leitura, o relatório a cada commit já permite ler no meio do trabalho; o escopo não diz se alguém leva o aluno a isso.
- **Certeza:** teoria clássica e um quase-experimento.
- **Leitura pendente:** Black e Wiliam (1998, extração ruim) e Boud (2000): a T&F não liberou pela CAPES (2026-12-15). Hattie e Timperley, Sadler e Wiliam foram lidos.

### C9. Quando o professor lê a trilha

- **O trilha hoje:** a trilha é entregue no PR ([escopo, seção 6](../escopo.md#6-entrega-dos-dados-para-acompanhamento)). Como o pre-commit a commita a cada commit, quem tem acesso ao repositório pode lê-la durante o semestre ([arquitetura, seção 3](../arquitetura.md#3-como-a-trilha-entra-no-pr-hook-pre-commit-do-git)).
- **Os autores:** saber cria o dever de agir (Prinsloo e Slade, 2017, B07, seção 1). Uma universidade deixou o dever de agir explícito, e outra disse que não há obrigação (Tsai e Gašević, B07, seção 1). Dar o dado não garante que alguém o leia: no piloto da OU, o engajamento semanal dos tutores ficou em até 25% (Prinsloo e Slade, 2017). O Parecer CNE/CP nº 15/2026 pede formação e tempo institucional para a revisão humana (seção 4.4; B02, seção 3.4). Numa metanálise com alunos da educação básica, o efeito quase dobrou quando havia regra combinada para revisar os dados e agir (Fuchs e Fuchs, por Wiliam, 2011, p. 4–5; B02, seção 1.2). Professores tendem a ler a avaliação como algo sobre os alunos, não sobre o próprio ensino (Hattie e Timperley, p. 101). Pardo e Siemens (2014, p. 447) pedem que os relatórios para tutores sejam confidenciais, mas não tratam de quando ler (B07, seção 1).
- **Veredito:** **escopo silente**. Na minha leitura, se o professor ler só na entrega, a questão não aparece; se ler durante o semestre e vir um aluno travado, aparece.
- **Certeza:** estudo de caso e políticas.
- **Leitura pendente:** nenhuma. Pardo e Siemens (2014) foram lidos.

### C10. Gravação por projeto e pausa

- **O trilha hoje:** a gravação é ligada por projeto, por comando do aluno ([escopo, seção 5](../escopo.md#gravação-por-projeto-decidido)). O `desligar` para a gravação só para quem o rodou; o que já foi gravado fica ([arquitetura, seção 7](../arquitetura.md#7-comandos); [decisões, sessão 6](../decisoes.md#2026-12-08--sessão-6-adaptadores-e-empacotamento)).
- **Os autores:** Selwyn pede adesão ativa e direito de pausar (B07, seção 1). A Resolução CNE/CP nº 1/2026 veda o monitoramento permanente, e gravar só onde o aluno ligou pesa a favor (B02, seção 3.4). Seis de oito políticas institucionais permitem sair da coleta (Tsai e Gašević, B07, seção 1).
- **Ressalva do próprio projeto:** o marcador é commitado, então um colega que clona o repositório com o trilha instalado passa a gravar sem rodar o `ligar` ([arquitetura, seção 6](../arquitetura.md#6-captura-núcleo-adaptador-e-ligar-por-projeto)). Para ele, a gravação é o padrão, e o `desligar` é a saída.
- **Veredito:** **confirma** para quem liga. Para os colegas do grupo, na minha leitura, é saída, não adesão. Fica aberto se desligar tem consequência na avaliação (ver C11).
- **Certeza:** ensaio, norma e políticas.
- **Leitura pendente:** nenhuma.

### C11. Nota atrelada ao uso

- **O trilha hoje:** atrelar parte da nota ao uso é ideia registrada, fora do escopo de desenvolvimento, no máximo 30%, decisão dos professores ([escopo, seção 5](../escopo.md#adoção-apresentação-e-incentivo)).
- **Os autores:**
  - DELICATE pede que se possa sair sem consequências (Drachsler e Greller, B07, seção 1);
  - o Jisc aceita consequência, desde que dita antes (Tsai e Gašević, B07, seção 1);
  - a LGPD dá ao titular o direito de saber o que perde ao não consentir (art. 18, VIII; B07, seção 3.3);
  - se o professor exigir o trilha, é uso institucional, e os deveres passam à PUCPR (Resolução CNE/CP nº 1/2026, B02, seção 3.4);
  - com nota, pedir ajuda fica mais caro, e o aluno pode pedir menos (Nelson-Le Gall, B04, seção 2.1);
  - dois estudos deram pontos pela **entrega** do registro, não pelo conteúdo (B02, seção 2.3; Scholl et al., B05);
  - quando cada trabalho vale ponto e os pontos se somam, o aluno passa a achar que o que não conta não vale a pena fazer, e a avaliação deixa de ser formativa (Sadler, p. 141–142; B02, seção 1.2);
  - recompensa externa e feedback controlador reduzem a motivação intrínseca (Deci et al., por Hattie e Timperley, p. 84);
  - quanto mais um indicador quantitativo pesa numa decisão, mais é corrompido e mais distorce o processo que mede; quando a nota da prova vira meta, o ensino se volta para a prova (Campbell, 1979, p. 85; B07, seção 2.2). Ele mesmo chama sua evidência de sobretudo anedótica.
- **Veredito:** **acrescenta**. O escopo já trata a ideia com cautela. Na minha leitura, se ela for levada aos professores, a pergunta é o que o aluno perde ao não usar, dito antes do semestre (B07, cuidado 10).
- **Certeza:** políticas, lei e teoria.
- **Leitura pendente:** nenhuma. Campbell (1979) foi lido nas p. 67–68 e 84–87.

### C12. Transparência na instalação

- **O trilha hoje:** sugestão a avaliar: mostrar no setup o que é gravado e o que não é, e que o aluno vê tudo antes de entregar ([escopo, seção 5](../escopo.md#setup-inicial-o-mínimo)).
- **Os autores:** o aluno deve saber que dados, para que fim, por quanto tempo e quem tem acesso (DELICATE, *Explain*, B07, seção 1; Slade e Prinsloo, B08, seção 6.1). A LGPD pede finalidade, forma, duração, controlador e compartilhamento (art. 9º, B07, seção 3.3). Consentir não é prever o que se fará com os dados (Prinsloo e Slade, 2016, B07, seção 1). O Parecer CNE/CP nº 15/2026 pede comunicar o uso com clareza aos estudantes e, sempre que aplicável, reter os dados só pelo tempo necessário (seção 4.4; princípio III, p. 7; B02, seção 3.4).
- **Veredito:** **confirma** a sugestão e **acrescenta** o que ela não diz: que a trilha fica sem prazo, até o aluno apagar (decidido, B08, seção 6.1), quem lê e quem é o controlador. Na minha leitura, o parecer tensiona a decisão de não ter prazo se a PUCPR tratar a trilha como dado institucional.
- **Certeza:** consenso teórico e lei.
- **Leitura pendente:** nenhuma.

### C13. Quem lê a trilha no repositório

- **O trilha hoje:** a trilha sobe no repositório do trabalho ([escopo, seção 6](../escopo.md#6-entrega-dos-dados-para-acompanhamento)). Os colegas do grupo podem ver como o aluno trabalha, e o escopo usa isso como argumento ([escopo, seção 5](../escopo.md#adoção-apresentação-e-incentivo)).
- **Os autores:** o aluno deve saber quem tem acesso (Slade e Prinsloo, B08, seção 6.1). A integridade contextual: ler para acompanhar está no contexto declarado; usar em outra disciplina, em pesquisa ou depois que o aluno sai não está (Prinsloo e Slade, 2016, B07, seção 1).
- **Veredito:** **escopo silente** sobre repositório público de aluno. O escopo pensa nisso para o repositório do próprio trilha.
- **Certeza:** consenso teórico.
- **Leitura pendente:** nenhuma.

### C14. "Dado sensível": escopo e lei

- **O trilha hoje:** dados sensíveis são detectados e ocultados com marcação visível ([escopo, seção 6](../escopo.md#6-entrega-dos-dados-para-acompanhamento)). A detecção é por expressões regulares; nomes e endereços em texto livre ficam de fora, com ocultação manual registrada ([arquitetura, seção 5](../arquitetura.md#5-dados-sensíveis-detecção-programática)).
- **Os autores:** na LGPD, "dado pessoal sensível" é uma categoria jurídica (saúde, religião, opinião política, entre outros), mais estreita que os "dados pessoais" e diferente dos segredos que o escopo oculta (B07, seção 3.3).
- **Veredito:** **acrescenta**. Na minha leitura, um aluno que conta à IA um problema de saúde escreve dado pessoal sensível em texto livre, que expressões regulares dificilmente pegam. O aluno ver tudo antes de entregar cobre parte do risco.
- **Certeza:** lei; sem parecer jurídico.
- **Leitura pendente:** nenhuma.

### C15. Integridade e voz do aluno

- **O trilha hoje:** alteração do log precisa ser detectável ([escopo, seção 2](../escopo.md#mvp-010)). O aluno só pode ocultar um trecho, e a ocultação fica registrada ([arquitetura, seção 5](../arquitetura.md#5-dados-sensíveis-detecção-programática)).
- **Os autores:** em Scholl et al., a entrega manual por planilha perdeu quase um terço dos dados, e a planilha podia ser editada antes de entregar (B05, seção 2.2). Selwyn pede curadoria pelo aluno do que o sistema diz sobre ele (B07, seção 1). Prinsloo e Slade (2016) querem que o aluno possa acrescentar contexto ao que se lê dele (B07, seção 1). Biggs sugere que o aluno aponte a própria evidência (B01, seção 4). Quase nenhum painel perguntou ao aluno se concordava com a leitura (B02, seção 3.3). Pardo e Siemens acham que o aluno deve poder corrigir os dados, salvo os que vêm da simples observação de um evento (2014, p. 446). Kitto e Knight lembram que apagar ou anonimizar tira do aluno o meio de contestar uma decisão (2019, p. 2859 e 2865; B07, seção 1).
- **Veredito:** **confirma** a integridade. **Escopo silente** sobre a voz do aluno. Na minha leitura, a pergunta é se o aluno pode comentar ao lado da trilha sem editar o registro.
- **Certeza:** empírico fraco e ensaios.
- **Leitura pendente:** nenhuma. Kitto e Knight (2019) foram lidos.

### C16. Autoria no grupo

- **O trilha hoje:** cada aluno escreve na própria pasta, e o autor sai da conta do GitHub ([arquitetura, seção 4](../arquitetura.md#4-o-registro-onde-fica-e-o-que-guarda)). O relatório final traz a contribuição de cada aluno ([escopo, seção 6](../escopo.md#6-entrega-dos-dados-para-acompanhamento)).
- **Os autores:** o log único do grupo não diz quem fez o quê (B02, seção 2.3). Kitto e Knight (2019, p. 2864) descrevem o conflito de um aluno que quer os registros da interação com o grupo e outro que pede para apagá-los. Na leitura deles, a lei europeia daria prioridade ao apagamento, mas os juízes devem decidir caso a caso (B07, seção 1). Na PUCPR, o TCC já tem prova de autoria feita individualmente com cada membro da equipe (PPC, seção 1.11; B01, seção 1.8).
- **Veredito:** **confirma** a gravação por aluno e **acrescenta** um caso que o escopo não trata: um colega pedir que se apague o que aparece na trilha de outro. Na minha leitura, a gravação por pasta evita boa parte do conflito, mas a conversa de um aluno com a IA pode citar o colega. Também na minha leitura, a gravação por aluno daria evidência à prova de autoria do TCC, que hoje se apoia na defesa.
- **Certeza:** um estudo, um ensaio e documento institucional.
- **Leitura pendente:** o Manual do TCC do BSI, que traz as regras da prova de autoria (B01, seção 1.8). **Lacuna a rever a partir de março de 2027:** os planos de Desenvolvimento Ágil de Produto I e II (7º e 8º).

### C17. "Não é detector de uso de IA"

- **O trilha hoje:** parte do princípio de que a IA foi usada; não é detector nem vigilância ([escopo, seção 1](../escopo.md#o-que-o-trilha-não-é)).
- **Os autores:** na PUCPR, o professor libera, limita ou proíbe a IA por disciplina, e várias disciplinas proíbem (B01, seção 3.3). O uso indevido é passível de sanção disciplinar (Resolução CONSUN 274/2024; B07, seção 3.4). Nessas disciplinas, a trilha vira prova de infração, e o aluno tem todo incentivo a desligar a gravação (B07, seção 5).
- **Veredito:** **escopo silente** sobre disciplinas que proíbem a IA. Na minha leitura, a premissa do escopo vale onde a IA é permitida; onde é proibida, o uso da trilha é outro, e cabe dizer qual antes do semestre (B07, cuidado 5).
- **Certeza:** documento institucional.
- **Leitura pendente:** o Código Humanitas da PUCPR. O texto integral exige cadastro e aceite de termo; a parte pública é um texto para o aluno colar numa IA, não uma política de avaliação (B02, seção 3.4).

### C18. A declaração de uso

- **O trilha hoje:** o escopo não menciona a declaração de uso.
- **Os autores:** a Resolução CONSUN 274/2024 pede ao aluno que declare ferramenta, motivo e revisão (B01, seção 3.3). Os alunos descreveram o próprio uso de um jeito que a observação desmentiu (Prather et al., B04). Na King's Business School, "até 74%" deixaram a declaração em branco; é número de contexto, sem denominador (Gonsalves, B08, seção 6.4).
- **Veredito:** **escopo silente**. Na minha leitura, a trilha registra automaticamente parte do que a declaração pede à mão. Se a trilha poderia acompanhar a declaração é pergunta ao pedagogo.
- **Certeza:** documento institucional e empírico fraco.
- **Leitura pendente:** nenhuma.

### C19. Ferramentas agênticas

- **O trilha hoje:** MVP com Claude Code e Codex ([escopo, seção 2](../escopo.md#mvp-010)).
- **Os autores:** nenhum estudo lido tem alunos usando ferramentas agênticas (B06, seção 3). Com desenvolvedores, a contestação aparece nas mensagens da pessoa, e a coleta por hook é muito próxima da do trilha (B06, seção 3). Com um agente que decompõe a tarefa sozinho, o prompt mostra menos da decisão (B03, seção 2.3). Num estudo de PRs feitos com o Claude Code, o PR não trazia a justificativa da implementação, e os autores pedem registrar o fluxo desde os prompts (Watanabe et al., B06, seção 3).
- **Veredito:** **acrescenta**. O trilha grava o terreno que a literatura ainda não estudou. Na minha leitura, isso pesa a favor de testar a hipótese 6 (C2) justamente com ferramentas agênticas.
- **Certeza:** lacuna.
- **Leitura pendente:** nenhuma acessível sem login.

### C20. Alunos de todos os períodos

- **O trilha hoje:** recorte inicial é Computação na PUCPR, sem limite de período ([escopo, seção 1](../escopo.md#público)).
- **Os autores:** quase todos os estudos com prompts são de 1º ano (B04, B06). O estudo da UFPI, com disciplina avançada de engenharia de software, é o mais próximo, mas com evidência fraca e sem ferramenta agêntica (B05, seção 5). Quem chegou com mais base tende a refinar e não a delegar (Güner e Er, B08, seção 4). Engenheiros da Microsoft acham os agentes mais adequados a quem sabe decompor e revisar, e duvidam dos iniciantes; é opinião, não medida (Murphy-Hill et al., B06, seção 3).
- **Veredito:** **acrescenta**. Na minha leitura, os padrões achados em iniciantes não transferem direto para o 6º período.
- **Certeza:** lacuna.
- **Leitura pendente:** nenhuma.

### C21. Nível 2: patamar por período

- **O trilha hoje:** o curso é uma escada; um trabalho do período N tem um patamar mínimo, a soma do que foi ensinado do 1º ao N−1 ([escopo, seção 1](../escopo.md#dois-níveis-de-acompanhamento)).
- **Os autores:** a progressão existe por disciplina, não por período, e não é contínua: disciplinas do mesmo período variam muito (B01, seção 3.1). Os autores da SOLO recusam usar os níveis como sequência (B03, seção 1.1). O nível 2 precisaria saber quanto do código é do aluno (B06, seção 3).
- **Veredito:** **contradiz em parte**. Na minha leitura, a escada vale para conteúdos, como lógica booleana no 1º, e não para a autonomia esperada, que depende do RA de cada disciplina. Esta pesquisa não estudou o nível 2 a fundo.
- **Certeza:** documento institucional.
- **Leitura pendente:** Biggs e Collis (1982). **Lacuna a rever a partir de março de 2027:** os planos do 7º e do 8º período, a que o usuário só terá acesso nessa data. Até lá, este confronto não cobre esses dois períodos.

### C22. Pontos de virada

- **O trilha hoje:** marcar onde houve correção de rumo; a discutir em sessão dedicada ([escopo, seção 2](../escopo.md#a-discutir-em-sessão-dedicada)).
- **Os autores:** em Alfageeh et al. (2025), "mudança brusca de estratégia = dificuldade" não tem sustentação (B06, seção 1.5). A agência muda com a fase do projeto (HADT, B03, seção 2.2).
- **Veredito:** **acrescenta**. Na minha leitura, um ponto de virada precisa de outra evidência além da mudança no prompt.
- **Certeza:** fraca.
- **Leitura pendente:** nenhuma.

### C23. O intervalo entre prompts

- **O trilha hoje:** cada linha guarda a hora do prompt, e o relatório mostra o intervalo desde o anterior, para ver se o aluno parou para ler ou disparou em sequência ([arquitetura, seção 4](../arquitetura.md#4-o-registro-onde-fica-e-o-que-guarda)).
- **Os autores:** o silêncio entre prompts não é ausência de trabalho (B02, seção 2.2). O sinal mais forte do TutorTrace é o que o aluno fez entre a resposta e o próximo pedido, e vem do editor e do terminal, que o trilha não grava (B06, seção 1.3).
- **Veredito:** **acrescenta**. Na minha leitura, o intervalo é indício fraco; numa ferramenta agêntica, quem edita e roda os testes é o agente.
- **Certeza:** fraca.
- **Leitura pendente:** nenhuma.

### C24. Pesquisa com as trilhas

- **O trilha hoje:** o escopo não trata de pesquisa com as trilhas.
- **Os autores:** reusar a trilha em pesquisa muda de fim e pede novo consentimento (Drachsler e Greller, B07, seção 1; B07, cuidado 8). Pela ANPD, pesquisa tem regras próprias, e o comitê de ética pode exigir consentimento mesmo onde a LGPD não exige (B07, seção 3.3). Campbell (1979, p. 84) recomenda que a pesquisa de avaliação avalie políticas, não alunos (B07, seção 2.2). Kitto e Knight (2019, p. 2861) apontam a linha borrada entre pesquisa e prática de ensino: a aprovação ética de um piloto não garante que seja ético levá-lo adiante (B07, seção 1).
- **Veredito:** **escopo silente**.
- **Certeza:** lei e guia oficial; ensaios.
- **Leitura pendente:** nenhuma.

## 2. Respostas

### P1. Formas de avaliar o processo e onde a trilha se encaixa

- **A trilha é dado de processo, não portfólio.** O portfólio reúne trabalhos do aluno; a trilha registra os prompts com que um trabalho foi feito, e um prompt não é um trabalho. A trilha pode alimentar um portfólio se o aluno escolher trechos e comentar (B02, seção 2). **Teoria.**
- **Avaliar o processo é uma resposta "estrutural" à IA generativa**, mas só quando o processo é verificado de verdade, por exemplo numa conversa ou defesa (Corbin, Dawson e Liu, 2025; B08, seção 2). Usar a trilha para fiscalizar uma regra é "discursivo": o uso fora da ferramenta não aparece. **Opinião de autores de referência.**
- **Contagens dizem pouco.** A tradição de dados de processo em programação avisa contra métricas simples e contra generalizar de uma turma (Blikstein, 2011; Ihantola et al., 2015; B02). Nos dados de Scholl et al. (2024), quem fez mais prompts pediu **menos** soluções prontas (B05, seção 2.2). **Fraca, mas consistente.**
- **Nenhum estudo achado avalia o conteúdo do registro de prompts com nota.** Em dois, a entrega do registro valeu pontos, para pesquisa (B02, seção 2.3; B05, seção 2.2). No CodeHelp, o professor leu os pedidos dos alunos para ajustar as aulas, não para dar nota (B05, seção 2.5). **Lacuna.**

### P2. Taxonomia para "quem decide, aluno ou IA"

- **Bloom revisada, Fink e SOLO descrevem o que o aluno aprende, não quem decide.** Servem para ler o verbo do RA, não para classificar o prompt (B03, seção 1). **Teoria.**
- **A base do eixo de agência é a HADT** (Shakiba e Chaffey, 2026; B03, seção 2.2):
  - seis níveis por prompt: T0 delegar, T1 consultar, T2 pedir componente, T3 especificar restrições, T4 analisar o próprio sistema com evidência, T5 explorar a arquitetura e guardar a decisão;
  - é a única escala achada que classifica prompts de alunos **sem a resposta da IA**;
  - κw 0,88 entre codificadores;
  - **68% da variação está dentro do mesmo aluno**: a agência acompanha a fase do projeto.

  **Fraca** (preprint, uma turma de 1º semestre).
- **Separar decidir de implementar** (Parasuraman et al., 2000, p. 287–289): a IA escrever o código não é, sozinho, falta de autonomia (B03, seção 2.1). **Teoria**, de sistemas automatizados, não de aprendizes.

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
- **Não há estudo com alunos usando ferramentas agênticas** (Claude Code, Codex), e quase nenhum com alunos de períodos avançados (B05, seção 5; B06, seção 3). **Lacuna**, e é a maior para o trilha.

### P5. Cuidados éticos

Onze cuidados, cada um com a fonte e o grau de certeza (B07, tabela final):
1. O aluno sabe o que é registrado, para quê e quem lê.
2. O indício não vira meta.
3. Ausência de prompt não é ausência de raciocínio.
4. "Invisível" quer dizer sem atrito, nunca sem conhecimento.
5. O uso é declarado antes do semestre: formativo, avaliativo ou prova de infração.
6. Os grupos possivelmente prejudicados são perguntados ao pedagogo.
7. A base legal fica com a instituição; usar a trilha na nota não cai na exceção acadêmica da LGPD.
8. A trilha serve ao fim declarado; outro uso pede novo consentimento.
9. O aluno sabe que a trilha fica no repositório sem prazo, até ele a apagar, e quem a lê.
10. Se não usar o trilha tiver consequência, ela é dita antes do semestre.
11. O relatório apresenta indício como indício, sem pontuação-resumo nem ordenação.

Slade e Prinsloo (2013) pedem acesso do aluno aos próprios dados e prazo de guarda. O projeto já responde aos dois: o aluno vê a trilha no diff antes de qualquer entrega, e a trilha fica no repositório dele enquanto ele não a apagar (B08, seção 6.1). Ifenthaler e Schumacher (2016) mostram que os alunos recusam compartilhar o rastro de navegação dentro do sistema de aprendizagem. O estudo não trata de IA, e os textos que o aluno escreve, o item mais próximo de uma trilha de prompts, dividiram os alunos ao meio (B08, seção 6.5). **Teoria** e **fraca**, respectivamente.

Os dois achados com mais peso:
- **Os estudos mais próximos do trilha separaram o registro da nota.** O diário da HADT nunca reduzia nota. Güner e Er tornaram os registros inacessíveis ao professor. Shao et al. só leram depois das notas finais. Em dois estudos, a **entrega** do registro valeu pontos, mas o conteúdo não entrou na nota (B02, seção 2.3; Scholl et al., B05). **Fraca:** é prática de pesquisa, não teste.
- **Onde a IA é proibida, a trilha vira prova de infração.** Isso destrói o uso formativo, e o aluno passa a ter todo incentivo para desligar a gravação (B01, seção 3.3; B07, seção 5). Pela Resolução CONSUN 274/2024, o uso indevido de IA é "meio ilícito, passível de sanção disciplinar" (seção 3.3, VI, p. 8). Nessas disciplinas, portanto, a trilha pode virar prova num processo disciplinar (B07, seção 3.4). **Opinião**, apoiada na lei de Campbell. Baker et al. (2004) mostram que o *gaming* se associa a aprender menos, mas não testam a nota como causa (B08, seção 6.8). A sanção é **institucional**.

### Ponto A. Alinhamento construtivo

- **O PPC já avalia processo e já pede alinhamento** entre RA, indicadores e avaliação (B01, seção 1). **Institucional.**
- **Nenhum RA obrigatório até o 6º período ensina a trabalhar com IA.** O que existe é uma política de uso, a Resolução CONSUN 274/2024, lida no PDF público. Ela deixa o professor decidir quando a IA vale, pede declaração do aluno e pede ao professor que repense a avaliação para que o desempenho "não seja mascarado" pela IA (seção 3.2, III, p. 7). Várias disciplinas proíbem a IA (B01, seção 3.3). **Institucional.**
- **Resposta à subpergunta 3:** a trilha só pode cobrar o que os RA da disciplina pedem, lido no registro. Exemplos: delimitar escopo, verificar, selecionar a alternativa adequada, justificar decisões (B01, seção 5). Cobrar "saber usar IA" fere o alinhamento enquanto nenhuma disciplina ensina isso. **Teoria** (Biggs).
- **Autonomia e autorregulação aparecem nos RA desde o 1º período, mas sem indicador** que diga como observá-las (B01, seção 5). É a lacuna que a régua ocuparia, e também um risco de cobrar o que não é ensinado. **Institucional.**

### Ponto B. Uso formativo

- **Formativo é uso, não registro** (Black e Wiliam, 1998; B02). A trilha só é formativa se a leitura voltar ao aluno ou ao professor durante o semestre e mudar algo. **Teoria clássica.**
- **Painéis voltados ao aluno têm evidência fraca de efeito**, e a comparação com colegas prejudica parte dos alunos (Bodily e Verbert, 2017, texto completo: só 15 de 93 estudos mediram efeito no comportamento, com resultados mistos, e cerca de 30% dos alunos usavam os painéis; Jivet et al., 2018; B02, B08). **Fraca.**
- **Ensinar a pedir ajuda muda o padrão:** 20 minutos de treino e um roteiro com prompts de exemplo mudaram os perfis de forma significativa (Güner e Er, 2025; B08). É o uso formativo com melhor apoio empírico achado, e não depende do trilha: o trilha só mostra o efeito. **Fraca:** um estudo, quase-experimento sem grupo controle, e cada intervenção veio com tarefa diferente e semana mais tarde, então a mudança pode vir da tarefa ou do tempo.
- **O uso formativo muda a ética, sim** (B07, seção 5). Um registro só formativo permite dados honestos; um registro que vale nota convida a escrever para o leitor. **Teoria e prática de pesquisa.**

## 3. Proposta de critérios do nível 1

Cada critério é um **indício** observável no registro do trilha, não uma prova. A coluna "não prova" vai junto para o relatório do professor.

| # | Indício | Como aparece no registro | Fonte (bloco) | O que **não** prova | Risco ético |
|---|---|---|---|---|---|
| 1 | **Colou o enunciado e mandou resolver** (ajuda executiva, T0) | Prompt com o texto do enunciado, ou de boa parte dele, e pedido de solução completa | Rinja et al. 2026 (B06); Güner e Er 2025 (B08); Kazemitabaar et al. 2023, Scholl et al. 2024 (B05); HADT T0 (B03) | Que o aluno não entendeu, ou que não testou e corrigiu depois. Copiar o enunciado também pode ser só o jeito de dar contexto. | Vira regra fácil de burlar (parafrasear o enunciado). Pesa mais sobre quem chegou com menos base (Güner e Er, seção 4.3). |
| 2 | **Profundidade do debate**: refinar, corrigir e verificar em vez de aceitar a primeira resposta | Sequência de prompts sobre a mesma subtarefa que aponta erro, pede ajuste, traz evidência própria ou pede explicação | Scholl et al. 2024: correções sobem de 3% para 22% dos prompts, do grupo com menos prompts para o com mais (B05); perfis "refinador" e "colaborativo" (Güner e Er); "colaboração na depuração" (Shao et al., B06); passo a passo e híbrido (Kazemitabaar) | Entendimento. O debate pode ser só tentativa e erro. Sem a resposta da IA, o contexto de "tenta de novo" se perde (B06, seção 2). | Se virar meta, o aluno alonga a conversa (lei de Campbell, B07). **Nunca contar turnos**: ler o conteúdo. |
| 3 | **Especificou restrições antes de pedir** (T3) | Prompt com requisitos, limites, tecnologia escolhida ou critério de aceite | HADT (B03) | Que as restrições são boas, ou que foram decididas pelo aluno e não copiadas do enunciado | Favorece quem escreve muito e bem. Escrever em segunda língua pesa (B07, seção 3.2). |
| 4 | **Diagnosticou com evidência do próprio sistema** (T4) | Prompt com mensagem de erro, saída de teste ou trecho do próprio código e uma hipótese | HADT T4 (B03); depuração em Ma et al. 2026 (B04); "depurar o próprio código" em Güner e Er | Que a hipótese era do aluno. Colar o erro sem hipótese é T2, não T4. | Baixo. |
| 5 | **Pediu explicação ou conceito** (ajuda instrumental) | Prompt que pergunta "por que", "o que é", ou pede que a IA explique o código recebido | Rinja et al. 2026: explicações recebidas preveem nota maior (B06); conceitual em Ma et al.; T1 na HADT | Que a explicação foi lida ou entendida. O efeito positivo em Rinja et al. foi medido na **resposta**, que o trilha não grava. | Baixo. É o comportamento que o uso formativo quer estimular. |
| 6 | **Enquadrou alternativas e guardou a decisão** (T5) | Prompt que pede prós e contras de opções, seguido de um prompt que anuncia a escolha do aluno | HADT T5 (B03); Parasuraman et al. 2000; RA de Design Patterns, 6º (B01) | Que a decisão foi boa | Cobrar isso cedo demais, onde o RA não pede (fere o alinhamento). |
| 7 | **Trouxe o material da disciplina para a IA** | Arquivos anexados (PDF do Canvas, enunciado, especificação) | **Nenhuma na literatura**: prática do mantenedor ([escopo](../escopo.md#critérios-de-acompanhamento-por-nível)) | Que o material foi usado | Baixo. Marcar como critério de prática local, a validar. |
| 8 | **Mudança de padrão ao longo do projeto** | Distribuição dos indícios 1 a 6 por fase ou por semana | HADT: a agência muda com a fase (B03); Güner e Er: os perfis mudam com a intervenção | Aprendizagem. A mudança pode vir da tarefa, não do aluno. | Ler como traço do aluno o que é efeito da fase ou do desenho da aula. |

**O que não usar como critério:**

| Não usar | Por quê | Fonte |
|---|---|---|
| Número de prompts | Não indica nem dependência nem autonomia | Scholl et al. (B05) |
| Ausência de prompts | Não distingue autonomia de evitação, nem de uso fora da ferramenta | B04, B07 |
| Comparação com a turma | Prejudica parte dos alunos | Jivet et al. (B02) |
| Planejamento antes do código (repositório, escopo, arquitetura) como indício obrigatório | O planejamento acontece em boa parte fora da ferramenta | Ma et al. (B04) |

Planejar antes do código pode entrar como indício **positivo** quando aparece, mas nunca como falta quando não aparece. **Opinião desta pesquisa.**

"Profundidade do debate" foi operacionalizada como refinar, corrigir, verificar e pedir explicação sobre a mesma subtarefa, lido pelo conteúdo e nunca pela contagem de turnos (registro de método, seção 8, item 21).

## 4. Proposta de régua por período (rascunho a validar, nunca regra)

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
- **teoria:** andaime e *fading* (Wood, Bruner e Ross, 1976, que observaram crianças de 3 a 5 anos, p. 91 e 95–96; Collins, Brown e Newman, 1989) e reversão pela expertise (Kalyuga et al., 2003, B08), todos **por analogia**;
- **sem apoio empírico direto:** todos os estudos com prompts são de 1º ano (B04, B06).

**O 7º e o 8º período ficam fora, por falta de informação.** Dos planos, só o de DevOps (7º) foi lido; o Anexo A do PPC traz as ementas, e a seção 1.11 descreve o TCC, sem RA nem indicadores (B01, seções 1.7 e 1.8). Os planos só estarão acessíveis a partir de março de 2027; esta régua precisa ser revista então.

## 5. Uso formativo: recomendação

**Recomendação:** o trilha deve servir **primeiro** ao meio do semestre e **primeiro** ao aluno, com estes cuidados.
1. **Declarar o uso antes do semestre.** Dizer qual dos três vale na disciplina: formativo, parte da avaliação ou prova de uso proibido. Não misturar (B07, cuidado 5).
2. **Devolver ao aluno a leitura da própria trilha**, de preferência com a rubrica da disciplina, como autoavaliação. O PPC já recomenda autoavaliação por rubrica (B01, pergunta 4). A literatura de feedback acrescenta três condições: devolver durante o trabalho, não no fim; sem nota; e com um passo em que o aluno escreve o que vai mudar. Devolver a trilha sem esse passo é só informação (B02, seção 1.2).
3. **Sem comparação com colegas** e sem nota por contagem (B02; B07, cuidado 2).
4. **Combinar com ensino explícito de como pedir ajuda à IA** (Güner e Er, 2025). É o que tem efeito medido, ainda que misturado com a troca de tarefa e o passar do semestre; o trilha mostra o antes e o depois.
5. **Para avaliar, usar a trilha como roteiro de conversa** (defesa, acompanhamento semanal), não como veredito. É a forma "estrutural" (Corbin et al., 2025) e já existe nos projetos integradores (B01, seção 5) e no TCC, com encontro semanal registrado pelo orientador e prova de autoria individual (B01, seção 1.8).
6. **O relatório diz o que não vê:** uso fora da ferramenta, respostas da IA, raciocínio não escrito (B06, seção 2; B07, cuidado 3).

**Grau de certeza:** teoria e prática de pesquisa; nenhum estudo testou o uso formativo de uma trilha de prompts.

## 6. Roteiro de conversa com o pedagogo

### 6.1 O que mostrar (cerca de 10 minutos)

1. Um relatório de exemplo do trilha, com os indícios 1 a 8 marcados e a coluna "não prova".
2. A régua da seção 4, como rascunho.
3. Os três usos possíveis (formativo, avaliativo, prova de infração) e por que a pesquisa recomenda o primeiro.

### 6.2 O que perguntar (todas as perguntas dos blocos, agrupadas)

**Currículo e alinhamento**
- O mapa de competências mostra onde cada elemento é internalizado e onde é só mobilizado? Ele existe fora da imagem do PPC? (B01, 5 e 8)
- "Com autonomia" e "com autorregulação" têm indicador em alguma disciplina? Há orientação do NDE ou do CrEAre? (B01, 2 e 6; B04, 1)
- "Selecionar a alternativa" (4º e 5º) e "justificar decisões arquiteturais" (6º) são uma progressão planejada? (B01, 9; B03, 1)
- Os planos do 7º e 8º período, sobretudo dos Projetos Finais, têm RA sobre decisão e autonomia? (B01, 10; o usuário só terá acesso a eles a partir de março de 2027)
- O contínuo da aprendizagem ativa (Figura 10 do PPC) é usado para planejar autonomia? (B01, 1)

**A trilha como evidência**
- A trilha pode ser lida contra os indicadores que o professor já tem, em vez de critérios novos? Em que disciplinas? (B01, 3)
- Um registro que o aluno não escolheu pode entrar como evidência, ou só o que ele entrega? (B02, 1)
- Como hoje são feitos o "acompanhamento semanal" e a "comprovação de autoria" nas Experiências Criativas? A trilha serviria de roteiro? (B01, 7; B08, 2)
- No TCC, como é feita a prova de autoria individual, e o que o orientador registra no encontro semanal? O Manual do TCC pode ser compartilhado? (B01, 13)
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

### 6.3 Onde a literatura discorda ou não decide

| Ponto | Lado A | Lado B |
|---|---|---|
| Padrão de uso prevê aprendizagem? | Prevê: colar o enunciado prevê nota menor (Rinja et al.); os independentes vão melhor no pós-teste (Güner e Er) | Não prevê: a nota não variou com a trajetória (Shao et al.); não houve efeito no pós-teste (Kazemitabaar et al.) |
| Declarar o uso de IA funciona? | É a base das políticas (AIAS; política da PUCPR) | "Até 74%" dos alunos deixaram a declaração em branco na King's Business School, número de contexto, sem denominador. O medo de punição esteve entre os principais motivos, mesmo com a política prometendo não punir (Gonsalves, 2024; B08, seção 6.4). "Ilusão de fiscalização" (Corbin et al.) |
| Avaliar o processo resolve a validade? | Saída estrutural (Corbin et al.) | Os mesmos autores dizem que isso avalia outros resultados de aprendizagem |

### 6.4 O que só a prática da PUCPR responde

- Se a trilha pode virar evidência formal de avaliação, e quem decide.
- Como a política de IA de cada disciplina convive com o trilha.
- Os nomes e os limites dos níveis da régua para o BSI.
- Os critérios de prática local, como "trazer o material do professor", que a literatura não cobre (escopo).

## 7. Lacunas que a pesquisa não fechou

1. **Nenhum estudo com alunos usando ferramentas agênticas**, e quase nenhum com alunos de períodos avançados. É a maior lacuna (B05, B06; C19 e C20).
2. **Nenhum estudo avalia o conteúdo do registro de prompts com nota.** Em dois, a **entrega** do registro valeu pontos, para pesquisa (B02, seção 2.3; B05, seção 2.2). Nenhum estuda a percepção dos alunos de terem os prompts registrados por uma ferramenta (B07).
3. **Produção brasileira:** quatro estudos lidos (B05, seção 5), nenhum com registro automático nem com nota.
4. **Documento institucional não lido:** o Código Humanitas da PUCPR, cujo texto integral exige cadastro e aceite de termo (B02, seção 3.4).
5. **Planos do 7º e 8º período (lacuna de informação, a rever a partir de março de 2027).** Salvo DevOps, nenhum foi lido, porque o usuário só terá acesso a eles nessa data. Sem eles, não se conhecem os RA nem os indicadores dos Projetos Finais, o caso mais provável de uso do trilha. Rever então o B01 (seções 1.8 e Lacunas) e os confrontos C16 e C21. Também não lidos: o Manual do TCC do BSI e o mapa de competências em imagem (B01).
6. **Equidade:** nenhum estudo sobre quem a leitura de prompts prejudica (B07, seção 3.2).
7. **Textos não lidos que dependem da CAPES ou da biblioteca** (seção 9).

## 8. Registro de método

Esta seção registra escolhas de método feitas durante a pesquisa. **Não é pauta de revisão:** a pauta são os confrontos da seção 1. A tabela vem da antiga lista de "decisões provisórias". Só os itens 1 a 3 foram revistos com o usuário, antes da releitura. Nos demais, a situação é a desta pesquisa, não decisão do usuário.

| # | Bloco | Escolha de método | Situação |
|---|---|---|---|
| 1 | B01 | Os planos de DevOps, Governança de Cibersegurança e Forense estavam marcados como de outro curso. | **Alterada** (revisão de 2026-12-09). Os três planos são evidência do BSI. DevOps é obrigatória do 7º período, cursada adiantada numa turma de Ciência da Computação. Governança de Cibersegurança e Forense não estão na grade obrigatória (portal do aluno) e foram cursadas como eletivas do BSI. A ressalva é que os três planos foram escritos para turmas de outros cursos. |
| 2 | B02 | A distinção trilha × portfólio se apoiava no traço comum da literatura e em Biggs (2014). | **Alterada** (revisão de 2026-12-14): a trilha registra o processo de um trabalho, e um prompt não é um trabalho. Paulson, Paulson e Meyer (1991), lidos depois, confirmam (B02, seção 2.1). |
| 3 | B02 | Os clássicos de feedback ficaram fora por orçamento. | **Descartada** (revisão de 2026-12-14): era leitura por fazer. Nicol e Macfarlane-Dick e Carless e Boud foram lidos inteiros; Hattie e Timperley e Sadler aguardam a CAPES. |
| 4 | B03 | A HADT é a base do eixo de agência, apesar de ser um preprint com uma turma. | Sem revisão; mantida nesta pesquisa; é a única escala achada que classifica prompts sem a resposta da IA. |
| 5 | B03 | Bloom e Fink entram só como vocabulário do PPC. | Sem revisão; mantida nesta pesquisa. Fink foi lido por fontes secundárias; Dreyfus e Sheridan e Verplank seguem sem acesso (DTIC em manutenção em 2026-12-14 e 2026-12-15). |
| 6 | B04 | A distinção instrumental × executiva enquadra o nível 1. | Sem revisão; mantida nesta pesquisa; conferida no original (Nelson-Le Gall, 1981, p. 227). |
| 7 | B04 | O esquema de Ma et al. (2026) entra como vocabulário candidato ao lado da HADT, embora seja preprint. | Sem revisão; mantida nesta pesquisa. |
| 8 | B05 | Os estudos brasileiros entravam só como sinal de lacuna. | Superada: quatro foram lidos inteiros na releitura (B05, seção 5). |
| 9 | B05 | Prather et al. (2023), Becker et al. (2023), Denny et al. (2024), CodeHelp e CodeAid não tinham sido lidos. | Superada: lidos na releitura; Prather et al. (2023, ITiCSE) em parte (B05, seções 2.5 e 2.8). |
| 10 | B06 | Shao et al. e Rinja et al. (2026) entram como base mesmo sendo preprints. | Sem revisão; mantida nesta pesquisa, com o nível D marcado. |
| 11 | B06 | As sementes TutorTrace, *Three years with classroom AI* e *From prompts to propositions* não tinham sido lidas. | Superada: as três foram lidas na releitura (B06, seções 1.3 a 1.5). |
| 12 | B07 | Os grupos possivelmente prejudicados entram como hipótese, sem fonte. | Sem revisão; mantida nesta pesquisa (B07, cuidado 6). |
| 13 | B07 | A seção de LGPD não interpretava a lei. | Superada: a LGPD e o guia da ANPD foram lidos; a seção confronta a lei com o escopo, sem ser parecer jurídico (B07, seção 3.3). |
| 14 | B07 | "Registrar prompts é pouco reativo" era analogia com a meta-análise de *think-aloud*. | Em parte superada: McCambridge et al. (2014) foi lido (B07, seção 2.1). Fox et al. (2011) ficou sem acesso (APA, 2026-12-15). |
| 15 | B08 | Não houve tentativa de entrar pela CAFe. | Sem revisão; mantida nesta pesquisa: quem entra é o usuário. |
| 16 | B08 | CAPTCHA não é resolvido. | Sem revisão; mantida nesta pesquisa. |
| 17 | B08 | O η² de Güner e Er foi recalculado (≈ 0,08–0,09) em vez do publicado (0,81–0,87). | Sem revisão; mantida nesta pesquisa. |
| 18 | B08 | Gonsalves (2024) entrava como achado de segunda mão. | Superada: lido; os "até 74%" são número de contexto, sem denominador (B08, seção 6.4). |
| 19 | B08 | Nelson-Le Gall (1981) foi lido só nas p. 224–231. | Superada: p. 231–242 lidas na releitura; o resto são referências (B04). |
| 20 | B08 | Bastani et al. (2025) foi lido no PubMed Central, porque a PNAS pediu verificação contra robôs. | Sem revisão; mantida nesta pesquisa. |
| 21 | B09 | "Profundidade do debate" é lida pelo conteúdo, nunca pela contagem de turnos (seção 3, indício 2). | **Mantida** (revisão do C1 com o usuário, 2026-12-16): as contagens só orientam o professor; a leitura é pelo conteúdo ([decisões](../decisoes.md#2026-12-16--revisão-do-c1-contagens-só-orientam)). |
| 22 | B09 | Planejar antes do código é indício positivo quando aparece, nunca falta quando não aparece. | Sem revisão; mantida nesta pesquisa (C4). |
| 23 | B09 | A recomendação é que o primeiro uso seja formativo e voltado ao aluno, e que a avaliação use a trilha como roteiro de conversa (seção 5). | Recomendação desta pesquisa, não decisão do projeto (C8). |

## 9. O que ficou sem acesso

Situação em 2026-12-15. O usuário entrou na CAPES pela CAFe nesse dia. SAGE, Springer, Elsevier, Wiley e IEEE abriram. Mostraram a tela de compra: a Taylor & Francis, para todos os DOI tentados; o APA PsycNET; os capítulos de anais da Springer (AIED, EC-TEL); e, no SAGE, a *Review of Research in Education*. O DTIC seguia em manutenção. A busca de livros no portal da CAPES devolveu resenhas, não os livros.

| Trabalho | Motivo | Peso para as conclusões | Confronto |
|---|---|---|---|
| Black e Wiliam (1998), extração ruim em quase todas as páginas; Boud (2000) | A T&F não liberou pela CAPES (2026-12-15) | Médio | C8 |
| Fox, Ericsson e Best (2011) | O APA PsycNET pede compra mesmo pela CAPES (2026-12-15) | Baixo | C7 |
| Kalyuga et al. (2003); Krathwohl (2002) | A T&F não liberou pela CAPES (2026-12-15) | Baixo | Seção 4; C4 |
| Winne (2010) | A T&F não libera nem pela CAPES | Baixo | — |
| Dreyfus e Dreyfus (1980); Sheridan e Verplank (1978) | DTIC em manutenção (2026-12-14 e duas vezes em 2026-12-15) | Baixo | Seção 4 |
| Livros: Biggs e Tang; Wiggins e McTighe; Fink; Anderson e Krathwohl; Biggs e Collis; Moon; Perrenoud; Hoffmann; Luckesi; Villas Boas; Scriven (capítulo) | A busca no portal da CAPES devolveu resenhas, não os livros (2026-12-15); resta a biblioteca da PUCPR, com login do usuário | Baixo a médio | C4, C21 |
| Nelson-Le Gall (1985); Karabenick (2004); Veenman (2005); estudo de Utrecht (2025); Ghimire e Edwards (2024) | Pela CAPES, com acesso CAFe, SAGE, APA e Springer (capítulos AIED) mostraram compra em 2026-12-15; Veenman não tem cópia (B04, B05) | Baixo | — |
| Código Humanitas da PUCPR | Texto integral só com cadastro (nome e e-mail) e aceite de termo, que esta pesquisa não faz | Baixo: não trata de avaliação | C17 |

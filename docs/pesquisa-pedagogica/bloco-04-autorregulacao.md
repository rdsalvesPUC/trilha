# Bloco 04: o que um registro de prompts mostra sobre autorregulação

- **Pergunta:** P3.
- **Data:** 09/12/2026.
- **Situação:** completo, leitura enxuta. Textos lidos em parte (as páginas longas foram lidas até cerca de um terço, e o resto por resumo da ferramenta de leitura; cada item diz o que foi lido verbatim).

## 1. Modelos de autorregulação e validade dos dados de rastro (checkpoint 1)

### 1.1 Os modelos

- **Panadero, E. (2017).** A review of self-regulated learning: six models and four directions for research. *Frontiers in Psychology*, 8, 422. <https://doi.org/10.3389/fpsyg.2017.00422>. **Texto completo** até a discussão (acesso aberto, PMC). Revisão **narrativa**, sem protocolo sistemático.
  - Compara seis modelos: Zimmerman; Boekaerts; Winne e Hadwin; Pintrich; Efklides; Hadwin, Järvelä e Miller. **Teórico (revisão).**
  - **Zimmerman:** o modelo cíclico tem três fases, **antecipação** (*forethought*: planejar, fixar metas), **desempenho** (*performance*: executar e monitorar) e **autorreflexão** (*self-reflection*: avaliar e atribuir causas) (seção "Zimmerman's cyclical phases model", tabela 2). **Teórico.**
  - **Winne e Hadwin:** acrescentam as facetas da tarefa que voltam em todas as fases, chamadas COPES: condições, operações, produtos, avaliações e padrões (seção "Winne and Hadwin's model of SRL"). **Teórico.**
  - **Medida:** os dados de rastro abriram espaço para analisar a autorregulação **no tempo e em sequência** (seção "Instruments and measurement methods"). Winne (2011), citado ali, avisa que, sem o próprio aluno registrar os produtos do seu pensamento, o acompanhamento dos eventos cognitivos ao longo do tempo pode não ser confiável. **Teórico.**
  - **Evidência das intervenções:** pelas meta-análises que a revisão retoma (Dignath e Büttner, 2008), intervenções de autorregulação têm efeito positivo, maior quando incluem estratégias metacognitivas e de reflexão (seção "Meta-analytical empirical evidence"). **Empírico de segunda mão.**
- **Winne, P. H. (2010).** Improving measurements of self-regulated learning. *Educational Psychologist*, 45(4), 267–276. <https://doi.org/10.1080/00461520.2010.517150>. **Só resumo.** Defende que os **rastros** de cognição e metacognição dão informação sobre autorregulação que outras medidas não dão. **Opinião do autor** (comentário de número especial).

### 1.2 O que um prompt é, nesse vocabulário

Um prompt é um **rastro**: é registrado enquanto o aluno trabalha, não relatado depois. Mas é um rastro **parcial**:
- mostra o que o aluno **pediu** à IA, não o que ele pensou, leu, testou ou decidiu fora do pedido;
- por isso evidencia melhor a fase de **desempenho** (pedir, corrigir, verificar) do que as fases de **antecipação** e de **autorreflexão**, que costumam acontecer fora da ferramenta. Esta leitura é uma inferência do bloco, sustentada pelo estudo da seção 2.2.

## 2. Busca de ajuda: para aprender ou para que outro faça (checkpoint 2)

### 2.1 O enquadramento clássico

- **Nelson-Le Gall, S. (1981).** Help-seeking: an understudied problem-solving skill in children. *Developmental Review*, 1(3), 224–246. <https://doi.org/10.1016/0273-2297(81)90019-8>. **Lidas as p. 224–231** na segunda repescagem ([B08, seção 6.3](bloco-08-repescagem.md#6-segunda-repescagem-com-a-capes-ativa)). Trata pedir ajuda como **habilidade de resolução de problemas**, não como dependência. A distinção está no original, na p. 227. A ajuda **executiva** é quando a intenção é que outra pessoa resolva o problema pelo aluno. A ajuda **instrumental** é pedir só o necessário para resolver **por conta própria**. Na p. 230 está um modelo de cinco etapas: perceber a necessidade, decidir pedir, escolher a quem pedir, pedir e avaliar a ajuda. **Teórico**, sobre crianças.
- **Aleven, V., Stahl, E., Schworm, S., Fischer, F. e Wallace, R. (2003).** Help seeking and help design in interactive learning environments. *Review of Educational Research*, 73(3), 277–320. <https://doi.org/10.3102/00346543073003277>. **Texto completo** na segunda repescagem ([B08, seção 6.2](bloco-08-repescagem.md#6-segunda-repescagem-com-a-capes-ativa)). Revisão: pedir ajuda de forma eficaz se associa a aprender melhor, mas os alunos usam mal a ajuda. Num tutor de geometria, concentravam-se na última dica, a que quase dá a resposta (p. 289–290). A orientação para o desempenho leva ao **uso excessivo de ajuda executiva** e, em sala, a **evitar ajuda** (p. 309–310). O termo *help abuse* **não aparece** no texto (busca nas p. 277–320); a revisão fala em subuso e uso excessivo de ajuda (p. 308). **Revisão (B).**
- **Leitura para o trilha:** "colou o enunciado e mandou resolver" é **ajuda executiva** (Nelson-Le Gall, 1981, p. 227), ou uso excessivo dela (Aleven et al., 2003, p. 310). Isso dá ao critério do nível 1 um nome citável. O contrário também vale: o aluno que **nunca** pergunta nada não é, por isso, autônomo; pode estar evitando ajuda de que precisa.

### 2.2 Busca de ajuda com IA em programação

- **Ma, B., Li, H., Li, G., Chen, L., Shimada, A. e Konomi, S. (2026).** AI-assisted help-seeking trajectories in programming education from an SRL-informed perspective. arXiv 2606.22809. <https://arxiv.org/abs/2606.22809>. **Preprint (D).** Lidos verbatim: resumo, seções 1 a 3 e parte da 4.1; o resto, por resumo da ferramenta.
  - **Contexto:** disciplina introdutória de Python numa universidade do Japão, duas ofertas (2024 e 2025); GPT-4o numa interface própria que gravava as conversas; 1.290 prompts **ligados a tarefas** (de 3.649 prompts brutos em 744 conversas), de 71 alunos com pelo menos cinco prompts (de 166 matriculados), ligados a 17.190 submissões de código (seção 3). **Empírico.**
  - **Codificação dos prompts:** 10 códigos em 4 categorias, lidas pela ótica de Zimmerman (seção 3.3.1, tabela 2):
    - **conceitual** (pergunta de conceito, entender o problema, pedir exemplo), ligada à fase de antecipação;
    - **implementação** (pergunta de implementação, gerar código), ligada ao desempenho;
    - **depuração** (interpretar erro, corrigir código, **verificar código**), ligada ao desempenho;
    - **reflexiva** (explicar código, otimizar), ligada à autorreflexão.
  - A camada de autorregulação é uma **lente de interpretação**, não uma dimensão codificada (seção 3.3.1). Concordância de 92,7%, kappa de 0,88, em cerca de 10% dos prompts (seção 3.3.2).
  - **Achados:** 67,0% dos prompts eram de depuração, 16,8% de implementação, 14,6% conceituais e **só 1,6% reflexivos** (seção 4.1, verbatim). Os autores concluem que muitos alunos usaram a IA para **consertar o que deu errado**, e não para resolver problemas de forma planejada e autorregulada (resumo). **Empírico.**
  - Pelo resumo da ferramenta (não verbatim): metade das tentativas foi resolvida com um único prompt; o padrão de uso **não se associou à nota** da tarefa, só ao número de submissões; e os autores dizem que o rastro **não mede diretamente** estados de autorregulação, e que o uso de colegas, professores, web e outras IAs não foi observado.
- **Leitura para o trilha:**
  1. Já há um esquema de codificação de prompts por função, com boa concordância, ligado às fases de Zimmerman. É candidato a vocabulário do nível 1, ao lado da HADT (B03): a HADT diz **quanto o aluno contribuiu**; o esquema de Ma et al. diz **para que ele pediu**.
  2. **A fase de reflexão quase não aparece nos prompts** (1,6%). Ausência de prompt reflexivo não é ausência de reflexão: ela pode acontecer fora da ferramenta. Ponte com o B07.
  3. Pedidos de **verificação** ("isso está certo?") existem como código próprio. É o mesmo verbo do RA "verifica se a solução atende" do 1º período (B01), e um bom candidato a indício positivo.

## 3. Metacognição em programação e *offloading* (checkpoint 3)

- **Prather, J. et al. (2024).** The widening gap: the benefits and harms of generative AI for novice programmers. *ICER 2024*. arXiv 2405.17739. <https://arxiv.org/abs/2405.17739>. **Revisado (A)**; lido o HTML do arXiv até cerca de um terço, o resto por resumo da ferramenta. O DOI da versão do ICER não aparece no preprint.
  - **Contexto:** 21 alunos de CS1 (C++), de 27 matriculados, que aceitaram participar, em sessões de laboratório, com Copilot no VS Code e ChatGPT no navegador; observação, entrevista, rastreamento do olhar e gravação de tela (seções 3.2 e 3.3). **Não** analisaram só prompts.
  - **Achados:** cerca de metade dos alunos teve alguma dificuldade metacognitiva (10 de 21, tabela 3). Os que **aceleraram** usavam a IA para escrever o código que já pretendiam escrever e ignoravam sugestões erradas; os que **tiveram dificuldade** viram as dificuldades conhecidas continuarem e até piorarem (resumo e seção 4.1). **Empírico, qualitativo, amostra pequena.**
  - Três dificuldades novas, ligadas à IA (tabela 2): **progressão** (estar atrasado no conteúdo sem perceber, por falsa confiança), **interrupção** (não conseguir se concentrar por causa das sugestões frequentes) e **desvio** (a ferramenta leva o aluno pelo caminho errado). Os alunos com dificuldade terminaram com uma **ilusão de competência**: achavam que tinham se saído melhor do que se saíram (resumo).
- **Fan, Y. et al. (2025).** Beware of metacognitive laziness: effects of generative artificial intelligence on learning motivation, processes, and performance. *British Journal of Educational Technology*, 56(2), 489–530. <https://doi.org/10.1111/bjet.13544>. **Só resumo** (preprint arXiv 2412.09315).
  - Experimento com quatro condições de apoio numa tarefa de escrita (ChatGPT, especialista humano, *checklist*, nenhum). O grupo com ChatGPT **melhorou a nota da redação**, mas não diferiu em motivação nem em **transferência** de conhecimento, e mostrou **menos processos metacognitivos** (avaliação, orientação). Os autores chamam isso de "preguiça metacognitiva": depender da IA e transferir a ela a carga metacognitiva. **Empírico**; o contexto é escrita, não programação.

**Leitura para o trilha:**
1. **Produto bom não prova aprendizagem** (Fan et al.) e o aluno pode achar que aprendeu sem ter aprendido (Prather et al.). É o argumento mais forte para olhar o **processo**, que é a premissa do trilha.
2. Os sinais de dificuldade de Prather et al. vieram de **observação e entrevista**, não do registro de prompts. Uma trilha não mostra "ilusão de competência"; no máximo mostra padrões compatíveis com ela (aceitar sem verificar). A trilha não substitui a conversa com o aluno.

## Síntese do bloco

| O que o registro de prompts **pode** indicar | O que ele **não** mostra |
|---|---|
| Fase de **desempenho**: pedir, corrigir, verificar (Ma et al., 2026) | Antecipação e reflexão feitas fora da ferramenta (no papel, com o grupo, de cabeça) |
| Ajuda **executiva**, ou uso excessivo dela: colar o enunciado e pedir a solução (Nelson-Le Gall; Aleven et al.; HADT T0) | Se o aluno entendeu o que recebeu |
| Pedidos de **verificação** e de diagnóstico com evidência (Ma et al.; HADT T4) | Ilusão de competência e falsa confiança (Prather et al., só por observação e entrevista) |
| Mudança de padrão ao longo das semanas e por fase do projeto | Evitar ajuda: a ausência de prompts não distingue autonomia de evitação |

**Regra de leitura:** o prompt é rastro da fase de desempenho. A trilha é **indício** de autorregulação, nunca medida dela; os próprios autores dos estudos de rastro dizem isso.

## Decisões provisórias (a confirmar com o usuário)

1. A distinção **instrumental × executiva** é usada como enquadramento do nível 1, atribuída a Nelson-Le Gall (1981) pela literatura secundária, **sem conferência no original**. **Atualização do B06:** Rinja et al. (2026) usam a mesma distinção com as mesmas definições, citando Karabenick e Berger (2013), e a aplicam a conversas de alunos com IA ([bloco 06, seção 1.2](bloco-06-estudos-empiricos-b.md#12-rinja-et-al-2026-busca-de-ajuda-instrumental-e-executiva-com-ia)). Se o pedagogo preferir, usar "uso excessivo de ajuda executiva" (Aleven et al., 2003, p. 310). O termo "abuso de ajuda" não está nesse texto. **Atualização da segunda repescagem:** a distinção foi conferida no original (Nelson-Le Gall, 1981, p. 227; [B08, seção 6.3](bloco-08-repescagem.md#6-segunda-repescagem-com-a-capes-ativa)).
2. O esquema de Ma et al. (2026) entra como vocabulário candidato ao lado da HADT, embora seja um preprint.

## Lacunas

- Zimmerman (2000, 2002), Pintrich, Veenman, Karabenick, Loksa e Ko, Margulieux et al.: não lidos. Panadero (2017) cobre os modelos.
- O estudo de Utrecht (364 prompts codificados por estratégia de autorregulação) e o arXiv 2511.04144 (10 mil diálogos) não foram lidos.
- Nenhum estudo achado tem alunos de períodos avançados; todos são de primeiro ano.

## Paywall a recuperar

| Trabalho | Por que importa | Prioridade |
|---|---|---|
| Fan et al. (2025), BJET, <https://doi.org/10.1111/bjet.13544> | Preguiça metacognitiva (há preprint aberto) | Baixa |

## Fontes lidas

| Referência | Nível | Acesso | O que serviu |
|---|---|---|---|
| Panadero (2017), Frontiers in Psychology | B | Texto completo (até a discussão) | Modelos e fases; dados de rastro |
| Winne (2010), Educational Psychologist | C | Só resumo | Rastros como medida |
| Nelson-Le Gall (1981), Developmental Review | C | Parcial (p. 224–231, no B08) | Ajuda instrumental × executiva; modelo de cinco etapas |
| Aleven et al. (2003), Review of Educational Research | B | Texto completo (no B08) | Uso excessivo de ajuda executiva; evitação |
| Ma et al. (2026), arXiv 2606.22809 | D | Parcial (métodos verbatim) | Codificação de prompts por função e fase |
| Prather et al. (2024), ICER | A | Parcial | Dificuldades metacognitivas com IA; ilusão de competência |
| Fan et al. (2025), BJET | A | Só resumo | Preguiça metacognitiva |

## Perguntas para o pedagogo

1. A PUCPR usa algum modelo de autorregulação (Zimmerman, por exemplo) no desenho das disciplinas? Os RA com "de forma autorregulada" pensam em quais fases?
2. Pedir ajuda à IA para entender (instrumental) e pedir que a IA faça (executiva) é uma distinção que o professor já usa ao avaliar?
3. Como o professor veria um aluno que quase não faz prompts: autônomo ou evitando ajuda? Que outra evidência ele usaria para decidir?

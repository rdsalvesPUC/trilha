# Pesquisa pedagógica: plano de releitura

## 1. Por que este plano existe

A primeira rodada (B01 a B09) leu pouco. Muitas fontes entraram **só pelo resumo**, pelo registro bibliográfico ou por fontes secundárias, e várias sementes do [plano](plano.md#5-perguntas-termos-bases-e-sementes) nem foram abertas. O usuário tinha pedido uma pesquisa profunda, sem economizar leitura. Na revisão de 2026-12-14 ficou claro que as "decisões provisórias" eram, na maior parte, anotações de leituras não feitas, e não confrontos entre os autores e o trilha.

Este plano corrige isso. Cada fonte abaixo é lida **inteira**, com página, antes de qualquer nova revisão com o usuário. Só depois vem o confronto de verdade (seção 6).

## 2. Regras da releitura

- **Texto completo ou nada.** O resumo não conta como leitura. Se não houver acesso legítimo depois de tentar a CAPES e as cópias abertas da editora ou dos autores, o bloco registra **o que foi tentado e por que falhou**.
- **Só cópias legítimas:** editora, repositório institucional dos autores, arXiv, PubMed Central, SciELO, SBC OpenLib. Cópias de terceiros, como páginas de disciplina e Scribd, não são usadas.
- **Não contornar nada:** nenhum CAPTCHA, verificação contra robôs ou paywall. Quando aparecer um, a leitura para e o caso vai para o usuário.
- **CAPES:** só leitura, numa aba própria do Claude in Chrome. Não mexer na conta, não sair do login, não aceitar termos e não baixar arquivos sem pedir. A citação usa a referência e o DOI, nunca o link do proxy.
- **PDFs abertos:** pelo leitor da web, que guarda o arquivo na pasta da sessão, mais `pdftotext` para o scratchpad. Nada de PDF no repositório.
- **Registro:** cada leitura entra no bloco de origem, com página, tipo (empírico, teórico, opinião, institucional) e o que muda para o trilha. O que a leitura completa corrigir no texto antigo é corrigido no mesmo commit.
- **Commit e push** ao fim de cada grupo da seção 5, na branch `docs/pedagogical-research`.

## 3. Rotas de acesso

| Rota | Editoras e bases | Depende de |
|---|---|---|
| CAPES pelo Chrome | SAGE, Springer, Wiley, Taylor & Francis, ACM, IEEE, APA, Elsevier | O usuário entrar pela CAFe. A sessão expira, então ele confere antes de cada grupo |
| Acesso aberto | arXiv, PubMed Central, Frontiers, SciELO, SBC OpenLib, Journal of Learning Analytics, repositórios dos autores | Nada |
| Livros | Fink, Biggs e Collis, Biggs e Tang, Wiggins e McTighe, Moon, Perrenoud, Hoffmann, Luckesi, Villas Boas, Anderson e Krathwohl | Verificar e-books pela CAPES e pela biblioteca da PUCPR. Sem acesso, o livro fica registrado como não lido, com o que foi tentado |
| Arquivos locais da PUCPR | Figuras do PPC (em imagem) | Só consulta, nunca copiar nem commitar |

## 4. O que falta, por bloco

Status: **R** só resumo ou registro; **P** leitura parcial; **N** nunca aberto; **S** fonte secundária.

### B01: currículo e alinhamento
- Biggs (1996), *Higher Education* 32 (Springer): **Lido** (B01, seção 4; PDF da Springer pela CAPES).
- Biggs e Tang, *Teaching for quality learning at university* (livro). N: a busca no portal da CAPES devolveu resenhas, não o livro (2026-12-15).
- Wiggins e McTighe, *Understanding by design* (livro). N: a busca no portal da CAPES devolveu citações e um caderno de exercícios, não o livro (2026-12-15).
- Krathwohl (2002), *Theory Into Practice* 41(4) (T&F). R: **Sem acesso** (a T&F não liberou pela CAPES em 2026-12-15).
- Figuras do PPC em imagem: mapa de competências, matriz por competência, contínuo da aprendizagem ativa, relação de eletivas (arquivo local): **Lido** (B01, seções 1.1, 1.3, 1.5 e 1.6; consulta sem cópia).
- Planos do 7º e 8º período: não estão na pasta. **Pedir ao usuário.**

### B02: avaliação de processo e uso formativo
- Hattie e Timperley (2007), *RER* 77(1) (SAGE): **Lido** (B02, seção 1.2; PDF da SAGE pela CAPES).
- Sadler (1989), *Instructional Science* 18(2) (Springer): **Lido** (B02, seção 1.2; PDF da Springer pela CAPES).
- Black e Wiliam (1998): reler as páginas com extração ruim (T&F). P: **Sem acesso** (a T&F não liberou pela CAPES em 2026-12-15; a cópia de Glasgow tem extração ruim em quase todas as páginas).
- Wiliam (2011), *Studies in Educational Evaluation* (Elsevier): **Lido** (B02, seção 1.2; ScienceDirect pela CAPES).
- Boud (2000), *Studies in Continuing Education* (T&F). N: **Sem acesso** (a T&F não liberou pela CAPES em 2026-12-15).
- Scriven (1967), capítulo de livro. N
- Paulson, Paulson e Meyer (1991), *Educational Leadership*: **Lido** (B02, seção 2.1; aberto no site da ASCD).
- Moon (2006); Perrenoud (1999); Hoffmann; Luckesi; Villas Boas (livros). N
- Blikstein (2011), LAK (ACM): **Lido** (B02, seção 2.2).
- Blikstein et al. (2014), *Journal of the Learning Sciences* (T&F): **Lido** (cópia no site de um dos autores; B02, seção 2.2).
- Ihantola et al. (2015), ITiCSE WG (ACM): **Lido** (B02, seção 2.2).
- Jivet et al. (2018), LAK: **Lido** (versão dos autores; B02, seção 3.3). Jivet et al. (2017), EC-TEL (Springer): N. **Sem acesso** (capítulo à venda na Springer; a CAPES não cobre, 2026-12-15).
- Teasley (2017), painéis e comparação social (Springer): **Lido** (B02, seção 3.3; PDF da Springer pela CAPES).
- Lodge et al. (2023), TEQSA (aberto): **Lido** (B02, seção 3.2).
- Cheng, Lyons et al. (2024), arXiv 2401.08964: **Lido** (publicado no LAK '24; B02, seção 2.2).
- Lopes, Lemos e Toledo Jr. (2025), SciELO Preprints 13645: **Lido** (B02, seção 2.1).
- Tessaro (2026), *Revista Docência do Ensino Superior* (aberta): **Lido** (B02, seção 2.1).
- *Give me the code*, arXiv 2411.17855: **Lido** (publicado no CSEDU 2025; B02, seção 2.3).
- Resolução CNE/CP nº 1/2026 (aberta): **Lido** (B02, seção 3.4; Parecer CNE/CP nº 15/2026 não lido).

### B03: taxonomias e autonomia
- Fink (2003) (livro). S
- Anderson e Krathwohl (2001) (livro). N
- Biggs e Collis (1982), SOLO (livro). R
- Lister et al. (2006), novatos e SOLO (ACM): **Lido** (B03, seção 1.1; acesso livre na ACM).
- Parasuraman, Sheridan e Wickens (2000), *IEEE SMC-A* (IEEE): **Lido** em 2026-12-15, pela CAPES (B03, seção 2.1).
- Sheridan e Verplank (1978), relatório do MIT. N. **Sem acesso por ora:** DTIC em manutenção em 2026-12-14 e de novo em 2026-12-15.
- Wood, Bruner e Ross (1976), *J Child Psychol Psychiatry* (Wiley): **Lido** em 2026-12-15, pela CAPES (B03, seção 3).
- Collins, Brown e Newman (1989), aprendizagem cognitiva (capítulo; há relatório técnico): **Lido** o relatório técnico 403 (1987), no IDEALS (B03, seção 3).
- Kalyuga et al. (2003), *Educational Psychologist* (T&F; tentar de novo). R: **Sem acesso** (a T&F não liberou pela CAPES em 2026-12-15).
- Dreyfus e Dreyfus (1980), relatório (aberto no DTIC). N. **Sem acesso por ora:** DTIC em manutenção em 2026-12-14 e de novo em 2026-12-15.
- Framework APCP, arXiv 2508.14825: **Lido** (B03, seção 2.3; Yan, 2025).
- Metamodelo de autonomia, arXiv 2609.06720: **Lido** (B03, seção 2.3; Hasan et al., 2026).

### B04: autorregulação
- Nelson-Le Gall (1981), p. 231–246 (Elsevier). **Lido** na releitura.
- Nelson-Le Gall (1985), *Review of Research in Education* (SAGE). **Sem acesso** (SAGE restrito; JSTOR pede login de biblioteca). Com acesso CAFe, em 2026-12-15, o SAGE ainda mostrou "Get access".
- Karabenick (2004), *Journal of Educational Psychology* (APA); Karabenick (1998) (livro). N. **Sem acesso** ao artigo de 2004 (APA PsycNET pela CAPES pede compra; de novo em 2026-12-15, com acesso CAFe).
- Karabenick e Berger (2013): conferido; **nunca foi lido**, só citado por Rinja et al. (2026). S
- Winne (2010), *Educational Psychologist* (T&F). R. **Sem acesso** pela CAPES (T&F mostra "Get access").
- Winne e Hadwin (1998) (capítulo). N. Descrição secundária em Loksa et al. (2022), seção 6.2, e descrição do próprio Winne em Winne e Perry (2000), capítulo do *Handbook of Self-Regulation*, **lido** na releitura (CAPES, ScienceDirect; acréscimo ao plano).
- Zimmerman (2000) (capítulo): **lido** na releitura (CAPES, ScienceDirect). Zimmerman (2002), *Theory Into Practice* (T&F). N. **Sem acesso** pela CAPES (T&F mostra "Get access").
- Pintrich (2000) (capítulo): **lido** na releitura (CAPES, ScienceDirect).
- Veenman (2005), "The assessment of metacognitive skills: what can be learned from multi-method designs?", em Artelt e Moschner (Orgs.), *Lernstrategien und Metakognition*, Waxmann, p. 77–99. N. **Sem acesso**: o registro no repositório da Universidade de Amsterdã (<https://hdl.handle.net/11245/1.252255>) não tem arquivo, e o livro não está na CAPES. O tema (medidas durante × antes ou depois da tarefa) é coberto em parte por Winne e Perry (2000).
- Panadero (2017): discussão **lida** na releitura.
- Ma et al. (2026), arXiv 2606.22809. **Lido** na releitura.
- Prather et al. (2024), ICER. **Lido** na releitura.
- Prather et al. (2020), ICER (ACM). **Sem acesso** (cópia da Georgia State recusou; leitor da ACM não carregou). Coberto pela versão ampliada, Loksa et al. (2022), *TOCE*, **lida** na releitura (repositório da NSF).
- Loksa e Ko (2016), ICER; Loksa et al. (2016), CHI (ACM). **Lidos** na releitura (cópias na página da autora).
- Margulieux et al. (2024), ITiCSE (ACM). **Lido** na releitura (cópia no repositório da NSF).
- Fan et al. (2025), *BJET* (Wiley). **Lido** na releitura (CAPES).
- Pôster do EDM 2024 sobre ações epistêmicas (aberto). **Lido** na releitura (Majumdar et al., 2024).
- Estudo de Utrecht (Springer, 2025), 364 prompts por estratégia de autorregulação. **Sem acesso** (Springer pela CAPES pede compra; portal da Utrecht com verificação da Cloudflare). Viberg et al., AIED 2025, doi 10.1007/978-3-031-98465-5_57. Com acesso CAFe, em 2026-12-15, a Springer ainda mostrou "Buy Chapter".
- *Scaffolding metacognition*, arXiv 2511.04144. **Lido** na releitura.

### B05: estudos empíricos (parte A)
- Elnaffar et al. (2025), arXiv 2510.03884: **lido** inteiro, na versão publicada no *IJLTER* (B05, seção 1).
- Akçapınar e Sidan (2024), agente próprio que registra e analisa as interações dos alunos (único estudo citado no item de Elnaffar et al. sobre avaliar a qualidade do prompt): **Lido** (B05, seção 2.10; *Discover Artificial Intelligence*, 4, 87, acesso aberto). Não sustenta a rubrica.
- Kazemitabaar et al. (2023), Koli Calling, e Kazemitabaar et al. (2023), CHI: **lidos** inteiros (B05, seção 2.1).
- Kazemitabaar et al. (2024), CodeAid, CHI (ACM). **Lido** (B05, seção 2.5).
- *Observing without doing: pseudo-apprenticeship patterns in student LLM use*, arXiv 2510.04986 (achado na releitura do B06; divisão do trabalho cognitivo e posse da solução). **Lido**: Hak et al. (2025), Koli Calling (B05, seção 2.7).
- Liffiton et al. (2023), CodeHelp, Koli Calling (ACM). **Lido** (B05, seção 2.5).
- Prather et al. (2023), *The robots are here*, arXiv 2310.00658. **Lido em parte** (B05, seção 2.8).
- Prather et al. (2023), *It's weird that it knows what I want*, TOCHI (ACM). **Lido** (B05, seção 2.6).
- Becker et al. (2023), SIGCSE (ACM). **Lido** (B05, seção 2.8).
- Denny et al. (2024), *Communications of the ACM*. **Lido** (B05, seção 2.8).
- Scholl, Schiffner e Kiesler (2024): **Lido** inteiro (B05, seção 2.2); Scholl e Kiesler (2024), FIE (IEEE): **Lido** (B05, seção 2.2; versão do arXiv 2407.20792).
- Rahe e Maalej (2025), arXiv 2501.10091. **Lido** (B05, seção 2.3).
- *AI in the classroom*, EIT (2025), s10639-025-13337-7 (Springer). **Lido** no B08 (seção 4, Güner e Er); o B05, seção 2.4, aponta para lá.
- Revisão na IJAIED, s40593-025-00524-3 (Springer). **Lido**: Nathaniel et al. (2025), acesso aberto (B05, seção 1).
- Barke, James e Polikarpova (2023), OOPSLA (ACM, aberto). **Lido** (B05, seção 2.6).
- Lau e Guo (2023), ICER (ACM). **Lido** (B05, seção 2.9; cópia de acesso público da NSF).
- Ghimire e Edwards (2024), AIED (Springer), pp. 259–267. **Sem acesso** (2026-12-14): sem cópia aberta achada; o dblp pediu verificação anti-robô (não contornada) e o proxy da CAPES para a Springer voltou à página inicial do portal. Em 2026-12-15, com acesso CAFe, a busca da Springer achou o capítulo (*Coding with AI: how are tools like ChatGPT being used by students in foundational programming courses*, doi 10.1007/978-3-031-64299-9_20), e a página mostrou "Buy Chapter".
- Estudos brasileiros: localizar e ler na SBC OpenLib (SBIE, WEI, RBIE, SBES), com referência completa. **Lidos dois** (B05, seção 5): Branco et al. (2025), SBES; Silva Junior et al. (2023), SBIE. Na revisão, lidos também Silva et al. (2025), RENOTE, e Sousa e Silveira (2026), REIC. Os outros dois do trecho de busca original (88 alunos de ensino técnico, 2026; levantamento nacional, 2023) seguem sem referência completa; Lira et al. (2024, EduComp), achado pelo mapeamento, não foi lido.

### B06: estudos empíricos (parte B)
- TutorTrace, arXiv 2608.26184. **Lido** na releitura (B06, seção 1.3).
- Três anos de IA em sala, arXiv 2603.22672. **Lido** na releitura (B06, seção 1.4).
- *From prompts to propositions*, arXiv 2504.18691. **Lido** na releitura (B06, seção 1.5).
- Trabalho em andamento da ASEE sobre padrões de interação: localizado pela busca (autoria e título vêm do resultado da busca, não conferidos: Junus, Purdue, ASEE 2026, *Work in progress: investigating novice end-user programmers' problem-solving through student-GenAI interaction patterns*), sem acesso na releitura (erros 503 e 403); **lido** em 2026-12-15 pelo ASEE PEER (B06, seção 1.6). Autoria conferida: Junus e Brophy.
- Estudos com desenvolvedores profissionais e ferramentas agênticas (2025–2026): **SWE-chat lido** (B06, seção 3), e o relatório da ACM Task Force (2026), citado por Geng et al. Estudo da adoção de Claude Code e Copilot CLI na Microsoft (arXiv 2607.01418) e estudo de PRs feitos com Claude Code (arXiv 2509.14745): **lidos** em 2026-12-15 (B06, seção 3).
- arXiv 2608.05898 (programas de disciplina) e arXiv 2604.17460 (currículo para Claude Code). **Lidos** em texto completo na releitura (B06, seção 3).

### B07: ética
- Prinsloo e Slade (2016/2017), vulnerabilidade, agência e consentimento: **Lidos** os dois (B07, seção 1).
- Pardo e Siemens (2014), *BJET* (Wiley): **Lido** em 2026-12-15, pela CAPES (B07, seção 1).
- Kitto e Knight (2019), *BJET* (Wiley): **Lido** em 2026-12-15, pela CAPES (B07, seção 1).
- Tsai e Gašević (2017), SHEILA, LAK (ACM): **Lido** (B07, seção 1).
- Selwyn (2019), *Journal of Learning Analytics* (aberto): **Lido** (B07, seção 1).
- Drachsler e Greller (2016), LAK (ACM): **Lido** (B07, seção 1).
- McCambridge, Witton e Elbourne (2014), *J Clin Epidemiol* (Elsevier; há versão no PMC): **Lido** (B07, seção 2.1).
- Fox, Ericsson e Best (2011), *Psychological Bulletin* (APA). R: **Sem acesso** (o APA PsycNET pede compra mesmo pela CAPES, 2026-12-15).
- Campbell (1979), *Evaluation and Program Planning* (Elsevier): **Lido** nas p. 67–68 e 84–87 (B07, seção 2.2; ScienceDirect pela CAPES).
- Lei 13.709/2018 (LGPD) e guia da ANPD para fins acadêmicos (abertos): **Lidos** (B07, seção 3.3).

## 5. Ordem de execução

A ordem segue o peso de cada fonte nas propostas do trilha: critérios do nível 1, régua por período, uso formativo e ética.

1. **Base do nível 1:** B04 e B06, mais os estudos com registro de prompts do B05.
2. **Régua por período:** B03 e B01.
3. **Uso formativo e avaliação:** B02.
4. **Ética:** B07.
5. **Livros:** primeiro se verifica o acesso, depois se lê o que abrir.

Antes de cada grupo que dependa da CAPES, o usuário confere o login. Cada grupo termina com commit e push.

## 6. Depois da leitura: o confronto

Com tudo lido, a síntese (B09) é refeita, e a revisão com o usuário passa a ser uma lista de **confrontos**. Cada item diz o que o trilha propõe hoje ([escopo](../escopo.md), [decisões](../decisoes.md), [arquitetura](../arquitetura.md)) e o que os autores dizem: se confirmam, contradizem ou acrescentam. A tabela antiga de "decisões provisórias" do B09 vira um registro de método e sai da pauta.

**Feito em 2026-12-15:** a síntese foi refeita com 24 confrontos ([B09, seção 1](bloco-09-sintese.md#1-confrontos-pauta-da-revisão-com-o-usuário)); a antiga lista de decisões provisórias virou o registro de método (B09, seção 8). Os textos que ficaram sem leitura estão na seção 9 do B09, com o motivo e o confronto que podem mudar. Os que não exigiam login foram tentados até 2026-12-15.

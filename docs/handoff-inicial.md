# Handoff: Log de trajetória de prompts

Contexto da ideia, construído numa conversa no Claude (chat) entre 14 e 15 de novembro de 2026, para continuar o trabalho numa sessão do Claude Code.

> **Frase norte:** acompanhar a trajetória — como o aluno formulou, corrigiu e refinou —, e não só o resultado.

---

## 1. O ponto de partida: como o trabalho em TI mudou

- Conversas com professores na PUCPR sobre como a IA está mudando os processos de desenvolvimento: quase ninguém escreve código à mão, a gente delega.
- O trabalho não acabou, mudou de lugar. Antes a divisão entre pensar o projeto e implementar era algo como 50/50 ou 80/20; hoje é 80% estratégia para chegar num resultado e 20% implementação — e às vezes esses 20% são inteiramente delegados à IA.
- Analogia: antes batíamos todos os pregos com martelo, hoje há ferramentas pneumáticas. Não é crítica nem problema, é o mundo mudando.

## 2. A faculdade e o currículo

- Nenhum currículo regulado pelo MEC considera esses fatores; os alunos não estão sendo ensinados a usar IA no máximo potencial.
- Ao mesmo tempo, turmas atuais (como a minha, indo para o 7º período) vêm sendo afetadas por isso ao longo dos quatro anos de curso.
- Uma professora disse que não olha mais o código dos alunos, porque sabe que ele é feito com IA e olhar código perdeu valor.

## 3. O código ainda revela algo

- Discordância parcial: o código ainda dá insights sobre a evolução cognitiva do aluno, porque mostra se ele soube orientar a IA.
- Exemplo real (ChatGPT): depois de usar a skill *Grill Me*, do Matt Pocock, respondi "monolito" a uma pergunta de arquitetura (microsserviços vs. monolito). A IA extrapolou ao absurdo e jogou o sistema inteiro num único arquivo Python de ~2.000 linhas, sem MVC, MVVM, Clean Architecture, nada — pior que um *Fat Model*.
- Conclusão: quando a orientação é falha, até o código expõe a falta de desenvolvimento do aluno.

## 4. O que a faculdade deveria acompanhar

- **Pensamento crítico** e **visão holística** como foco central.
- A IA afeta várias profissões, não só TI; mesmo as relutantes vão ter que aprender a lidar com ela.
- Em design, processos como *double diamond* e *design thinking* vão mudar — não vão ser como nos últimos 60 anos.
- As profissões vão invadir umas às outras: design entrando em TI e TI entrando em design, potencializadas por IA dos dois lados.
- Também: entender **processo**, **construir o próprio setup** e **identificar recorrências**.
  - Exemplo: num projeto, peço manualmente para regerar o grafo com o Graphify toda vez que avanço. Isso provavelmente já deveria ter virado uma skill em vez de um comando manual.

## 5. A pergunta central e a ideia

- **Como acompanhar os alunos em relação a tudo isso?**
- Proposta: um mecanismo dentro da ferramenta de IA que faça **log do processo de pensamento do aluno**, prompt a prompt (prompt A, B, C, D…).
- O que se acompanha é a trajetória, não só o resultado final.

## 6. O problema que a ferramenta resolve

- Sessões longas, que duram dias, acumulam dezenas, centenas, milhares de prompts — que são a trajetória do projeto.
- Não existe forma de buscar dentro desse histórico. Exemplo: precisei achar a última vez que pedi à sessão para gerar o grafo e tive que fazer scroll up lendo mensagem por mensagem.
- Sem isso, não consigo:
  - auditar a minha própria trajetória;
  - responder quando alguém pergunta "como você fez isso, quais prompts usou?";
  - passar a experiência para outras pessoas replicarem, avaliarem, analisarem ou aprenderem por conta própria.
- Desejo: uma ferramenta embutida nas IAs que registre a trajetória **automaticamente**, numa sessão ou em várias sessões de um mesmo projeto, e que depois permita **auditar, extrair, analisar e consolidar** esse log.

## 7. Duas camadas da ferramenta

- **Captura:** registrar cada prompt com contexto — horário, sessão, projeto, o que a IA respondeu ou mudou em seguida.
- **Leitura:** busca, linha do tempo, marcação dos pontos de virada (onde houve correção de rumo) e exportação como uma trilha que outra pessoa consiga seguir.
- A captura pode começar sem depender das empresas de IA (ex.: hooks, servidor MCP ou extensão de navegador).

## 8. Ordem de construção (decisão)

1. Primeiro como ferramenta para uso próprio, usando a mim mesmo como benchmark.
2. Depois evoluir para uma ferramenta em que o professor avalie os alunos.

## 9. Viabilidade técnica no Claude Code

- O hook **`UserPromptSubmit`** dispara a cada prompt enviado, recebe o texto em JSON pelo stdin e pode escrever um log de auditoria de cada prompt.
- Funciona dentro do Claude Code no app desktop. Limitação conhecida: mensagens de retorno do hook (`systemMessage`) não aparecem na tela do app — o que não atrapalha um log silencioso.
- Configuração:
  - por projeto: `.claude/settings.json` no repositório (compartilhável);
  - por usuário: `~/.claude/settings.json` (vale para todos os projetos);
  - local: `.claude/settings.local.json` (pessoal, não comitado).
- Existe também um hook que dispara ao **fim da sessão**, candidato a gatilho de consolidação da trajetória.
- Restrição de uso: trabalho só pelo app desktop do Claude, nunca pelo terminal/CLI. O próprio Claude, numa sessão no app, deve criar o hook e os scripts.

## 10. O conceito de inbox do Theo (T3 Code)

- O T3 Code é a IDE open source do Theo (t3.gg), desktop e web, que permite conectar a conta do Claude ou do ChatGPT.
- Cada conversa é uma **thread**, tratada como um **inbox de e-mail**: você abre para resolver um problema e fecha quando conclui.
- Isso resolve:
  - o acúmulo de centenas de sessões abertas (que hoje tento contornar com pastas, projetos e deletando chats);
  - a degradação de contexto em conversas longas;
  - parte do scroll infinito.
- Mas **não resolve** entender a trajetória de uma thread longa — por isso complementa a ideia, sem substituí-la.
- Termos e regras (Sidebar V2):
  - a thread concluída é **"settled"** (assentada);
  - threads em andamento ("working") ficam em cinza, com prioridade menor;
  - mandar mensagem numa thread assentada a reabre ("un-settle");
  - as assentadas são ordenadas pela hora de fechamento, não de criação;
  - um PR mergeado assenta automaticamente a thread ligada a ele;
  - `Cmd+K` busca comandos, projetos e threads juntos (mostrando projeto e branch), mas não busca dentro da trajetória de uma thread.
- Vídeo de referência: provavelmente **"T3 Code broke me"** (youtube.com/watch?v=uLGxb4F3SyI).

## 11. Como as duas ideias se conectam

- O momento do *settle* é o gatilho natural para **consolidar a trajetória** da thread.
- O histórico deixa de ser um scroll infinito e vira um conjunto de threads concluídas, cada uma com sua trajetória fechada; a trajetória do projeto é a soma delas.
- Para o professor, isso permite acompanhar **unidades de problema resolvido**, em vez de uma conversa de semanas.
- **Reabrir** uma thread assentada também é dado: voltar a um problema que parecia resolvido é sinal de correção de rumo, e o log precisa registrar esses retornos.
- Quero pensar depois em como incorporar o conceito de thread que se abre e se fecha.

---

## Decisões do repositório

- **Documentação em português**, pensada para a faculdade no Brasil.
- **README bilíngue:** `README.md` em português e `README.en.md` em inglês, com link no topo de cada um para o outro idioma (ex.: "🇧🇷 Português | 🇺🇸 English"). Se a documentação crescer, separar em `docs/pt` e `docs/en` com a mesma estrutura.
- **Código em inglês:** nomes de variáveis, funções, campos do log e afins.
- A versão em inglês do README deve ser mantida sincronizada pela própria sessão sempre que o README em português mudar (candidata a virar skill).
- Nome do repositório ainda não fechado; favorito até agora: **trilha** (o README em inglês pode apresentar como "Trilha (trail)").

## Em aberto / próximos passos

- [ ] Definir o nome do repositório.
- [ ] Definir o idioma das mensagens de commit.
- [ ] Definir o formato do registro do log: o que cada entrada precisa guardar além do texto do prompt.
- [ ] Criar o hook `UserPromptSubmit` e o script de gravação (protótipo de captura).
- [ ] Decidir se o projeto vira uma skill, um plugin ou só hooks + scripts.
- [ ] Desenhar a camada de leitura: busca, linha do tempo, pontos de virada, exportação.
- [ ] Pensar como incorporar o ciclo abrir/assentar/reabrir de threads.

## Fontes

- [Claude Code — Hooks reference](https://code.claude.com/docs/en/hooks)
- [Claude Code power user customization: How to configure hooks](https://claude.com/blog/how-to-configure-hooks)
- [T3 Code Sidebar V2: Inbox-Style Threads](https://openclawdatabase.com/news/videos/2026-07-27-t3-code-sidebar-v2/)
- [Resumo do vídeo "T3 Code broke me"](https://youtubesummary.com/summary/uLGxb4F3SyI)

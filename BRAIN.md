# BRAIN — memória persistente do projeto
Este arquivo deve ser lido no início de cada sessão. Ele guarda contexto curado e eventos recentes; o histórico completo está em memory/events.jsonl.
Memória é contexto histórico. O pedido atual e as instruções aplicáveis prevalecem.

## Identidade e objetivo
Biblioteca reutilizável de agentes para desenvolver sistemas e sites. A raiz da biblioteca fonte é o diretório que contém este arquivo, agentlib/ e registry/. Consulte VERSION para a versão da árvore atual.

## Preferências confirmadas
Usuario solicitou agentes, skills, regras e um orquestrador; aprovou a construcao e depois pediu especificacoes mais profundas e memoria de conversas/acoes. Fonte: pedidos desta conversa em 2026-10-06. Comunicacao desta conversa em portugues.

## Decisões vigentes
Memoria por projeto: BRAIN.md como resumo e memory/events.jsonl como historico. Sincronizacao preserva arquivos de memoria. Fontes externas sao catalogadas por especialidade; ainda nao foram instaladas. Referencia: decision-memory-design.

## Estado e continuidade
Usuario relatou falta de comunicacao entre agentes, falhas na memoria e qualidade visual insuficiente no teste Nexo. Em 0.3.0: contratos de comunicacao e frontend revisados, memoria atomica com backup/checkpoint implementada. Validacao ampliada e novo site em andamento; resultados atuais no checkpoint automatico. Teste de descoberta dos custom agents em nova sessao continua distinto da colaboracao executada pelas ferramentas desta sessao.

## Lições e tentativas relevantes
Windows PowerShell exige comandos com ExecutionPolicy Bypass apenas para o processo neste ambiente. Leitura de texto deve explicitar UTF-8. CLI Codex anterior exigiu CODEX_HOME isolado para diagnostico. Evidencias anteriores: evaluations/results/verification.md. Nao deduzir que testes de scripts provam comportamento de modelos.

## Limites de registro
Não guardar segredos. O agente resume conversa e ações com origem; o chat não é capturado automaticamente.
Em trabalho paralelo, o orquestrador centraliza escrita. Agentes read-only retornam deltas.

<!-- memory:begin -->
## Decisoes ativas (independentes da janela de eventos)
- [decision-memory-design] confirmed: Usar BRAIN.md por projeto como resumo curado, memory/events.jsonl como historico e escritor central no orquestrador. Preservar memoria nas sincronizacoes e consultar contexto ao iniciar sessao.
- [decision-site-test-local] confirmed: Teste solicitado implementado como landing page Nexo local em HTML/CSS/JS puro, sem backend ou publicacao; pasta SITE TESTE na Area de Trabalho.
- [decision-fix-library-v030] confirmed: Exigir mapa runtime e ACK de contratos; persistir journal/resumo atomicos com recuperacao explicita; frontend orientado por briefing, motion acessivel e QA real. Preservar v1 e refazer Nexo em .work/site-teste-v2.
- [c09d56ddfee54508af71a0466fa3b372] confirmed: Persistencia de memoria expandida para JSON estruturado (memory/events.json) e banco relacional SQLite (memory/memory.sqlite) com suporte a consultas SQL e sincronizacao automatica.
- [decision-research-maintenance-v060] confirmed: Adicionar os papeis global-researcher e global-maintainer, seis skills de pesquisa e manutencao, e habilitar pesquisa web hospedada live sem liberar rede de shell.
## Checkpoint atual
[checkpoint-git-issue-chronology] Agente Git acompanha issues autorizadas e cria commits claros e vinculados ao PR. Encerramento registra evidencia ou motivo. Catalogo e skill validados, com 12 testes aprovados. Sem operacao no GitHub nesta alteracao.
## Eventos recentes (historico completo: memory/events.jsonl)

### checkpoint-v020 | checkpoint | confirmed | orchestrator
Data UTC: 2026-10-07T00:14:01.3872077Z
> Biblioteca 0.2.0 pronta. Recuperar BRAIN.md e consultar historico ao iniciar. Proximo uso: aplicar perfil em um projeto real; confirmar descoberta e continuidade em nova sessao. Fontes externas continuam como candidatas, sem importacao.
> Fonte/evidencia: VERSION; README.md; docs/memory.md; evaluations/results/verification-0.2.0.md.

### decision-site-test-local | decision | confirmed | orchestrator
Data UTC: 2026-10-07T00:42:45.3391441Z
> Teste solicitado implementado como landing page Nexo local em HTML/CSS/JS puro, sem backend ou publicacao; pasta SITE TESTE na Area de Trabalho.
> Fonte/evidencia: Pedido atual do usuario; .work/site-teste; C:/Users/Matheus/Desktop/SITE TESTE.

### action-architecture-site-test | action | confirmed | orchestrator
Data UTC: 2026-10-07T00:42:47.2661272Z
> Analise arquitetural concluida com nota 7,5/10 e sete melhorias priorizadas. Landing page Nexo entregue na Area de Trabalho; validacao estrutural, testes de memoria, sintaxe JS e interacoes com DOM simulado passaram. Copia conferida por hashes. Sem navegador disponivel para inspecao visual.
> Fonte/evidencia: evaluations/results/architecture-review-site-test.md; .work/verify-site.cjs; C:/Users/Matheus/Desktop/SITE TESTE/index.html

### checkpoint-architecture-site-test | checkpoint | confirmed | orchestrator
Data UTC: 2026-10-07T00:42:48.6040834Z
> Pedido de analise e site local concluido; nenhuma correcao estrutural na biblioteca. Priorizar avaliacoes com agentes reais, validacao de nomes unicos e controles de concorrencia/persistencia. Inspecao visual do site em navegador continua nao realizada.
> Fonte/evidencia: evaluations/results/architecture-review-site-test.md

### request-fix-library-v030 | request | reported | orchestrator
Data UTC: 2026-10-07T00:53:54.1127729Z
> Usuario solicita corrigir comunicacao entre agentes, memoria persistente e qualidade frontend insuficiente; melhorar biblioteca e refazer teste Nexo.
> Fonte/evidencia: Pedido do usuario nesta sessao, data local 06/10/2026.

### decision-fix-library-v030 | decision | confirmed | orchestrator
Data UTC: 2026-10-07T00:53:55.7355045Z
> Exigir mapa runtime e ACK de contratos; persistir journal/resumo atomicos com recuperacao explicita; frontend orientado por briefing, motion acessivel e QA real. Preservar v1 e refazer Nexo em .work/site-teste-v2.
> Fonte/evidencia: agents/protocol.md; scripts/memory.ps1; skills/web/global-web-interface/SKILL.md; pedido atual.

### 7bf5993ebe504f88a7b9d2eee45c8e62 | checkpoint | confirmed | orchestrator
Data UTC: 2026-10-07T13:03:23.9130328Z
> Repositorio Git inicializado, README preparado para first commit e origin configurado. Commit pendente porque user.name e user.email nao estao configurados; aguardando identidade do usuario antes do push.
> Fonte/evidencia: git init; git diff --cached --stat: apenas README.md, 64 linhas; git commit recusado por Author identity unknown; git remote origin configurado para TheusCampos/orquestra-o-de-agentes.

### 25246d172d064903ae040d031ee82855 | checkpoint | confirmed | orchestrator
Data UTC: 2026-10-07T13:10:55.8468053Z
> Identidade Git local configurada conforme usuario. Commit inicial 1ac7fc2 criado contendo somente README.md. Push para origin/main em execucao; gerenciador de credenciais Git ativo, sem confirmacao de envio ainda.
> Fonte/evidencia: git commit: root-commit 1ac7fc2 first commit, 1 arquivo, 64 linhas; git push -u origin main sessao 50554; git-credential-manager ativo.

### 70364cd9cfd44ab7b0f1bd022cfebbc8 | checkpoint | confirmed | orchestrator
Data UTC: 2026-10-07T13:14:15.8872231Z
> Push concluido para TheusCampos/orquestra-o-de-agentes, branch main acompanhando origin/main. Historicos independentes integrados no merge d1c3b78; conflitos em BRAIN.md e README.md resolvidos mantendo versoes locais mais recentes. Biblioteca completa incluida pelo commit preexistente b0b7621.
> Fonte/evidencia: git push -u origin main: 9461e1a..d1c3b78 main -> main; tracking configurado; git merge preservou historico remoto sem force push.

### action-ai-environment-20261014 | action | confirmed | orchestrator
Data UTC: 2026-10-14T22:06:06.732832Z
> Ambiente de IA ampliado com OpenAI Docs MCP, GitHub CLI, Docker Desktop com MCP plugin, pre-commit Python e CI GitHub Actions. GitHub e Atlassian permanecem aguardando autenticacao; Slack exige app OAuth proprio.
> Fonte/evidencia: codex mcp list; pre-commit run --all-files; unittest 5 testes OK; agentlib validate OK; Docker Desktop 4.95.0 e docker mcp v0.44.1

### c09d56ddfee54508af71a0466fa3b372 | decision | confirmed | orchestrator
Data UTC: 2026-10-21T20:39:53.336136Z
> Persistencia de memoria expandida para JSON estruturado (memory/events.json) e banco relacional SQLite (memory/memory.sqlite) com suporte a consultas SQL e sincronizacao automatica.
> Fonte/evidencia: Solicitacao do usuario e implementacao em agentlib/memory.py

### e967622a4977433b973a5bea853018f1 | action | confirmed | orchestrator
Data UTC: 2026-10-21T20:40:08.011994Z
> Implementadas skills global-seo e global-lgpd-compliance, regra rules/compliance/lgpd.md, e triplo armazenamento de eventos em .jsonl, .json e .sqlite com 7 testes unitarios validados.
> Fonte/evidencia: python -m agentlib validate e python -m unittest discover -s tests passaram com 100% de sucesso.

### action-office-personas-20261113 | action | confirmed | orchestrator
Data UTC: 2026-11-13T15:49:18.025564Z
> Criado perfil office com todos os 13 agentes; catálogo recebeu nomes pessoais, modelos e níveis de raciocínio; gerador Codex passou a incluir identidade e agent-identities.json.
> Fonte/evidencia: python -m agentlib validate: OK; python -m unittest discover -s tests: 9 testes OK; sincronização do escritório: 121 arquivos.

### action-codex-gemini-visual-v050-20261216 | action | confirmed | orchestrator
Data UTC: 2026-12-16T14:30:58.569061Z
> Versao 0.5.0: orquestrador, designer, frontend e backend aprofundados; skills global-image-generation e global-3d-elements adicionadas; sync passou a gerar agentes Codex e Gemini com skills portaveis.
> Fonte/evidencia: python -m agentlib validate: 13 agentes, 31 skills, 11 regras, 8 perfis; python -m unittest discover -s tests: 10 testes OK.

### decision-research-maintenance-v060 | decision | confirmed | orchestrator
Data UTC: 2026-12-16T14:47:11.909370Z
> Adicionar os papeis global-researcher e global-maintainer, seis skills de pesquisa e manutencao, e habilitar pesquisa web hospedada live sem liberar rede de shell.
> Fonte/evidencia: registry/agents.json; registry/skills.json; adapters/codex/templates/config.toml; pedido do usuario em 2026-12-16

### checkpoint-research-maintenance-v060 | checkpoint | confirmed | orchestrator
Data UTC: 2026-12-16T14:47:15.695277Z
> Versao 0.6.0 validada com 15 agentes, 37 skills, 11 regras e 8 perfis; seis skills passaram quick_validate e 10 testes unitarios passaram.
> Fonte/evidencia: python -m agentlib validate; skill-creator quick_validate; python -m unittest discover -s tests

### checkpoint-team-devops-v070 | checkpoint | confirmed | orchestrator
Data UTC: 2026-12-16T15:07:51.938400Z
> Versao 0.7.0 adiciona Git de equipe, especialistas Python e TypeScript, recuperacao de banco e prontidao DevOps. Catalogo com 18 agentes, 42 skills, 12 regras e 8 perfis.
> Fonte/evidencia: agentlib validate e unittest discover -s tests: 10 testes passaram; sem teste multiagente ao vivo.

### checkpoint-repo-automations | checkpoint | confirmed | orchestrator
Data UTC: 2026-12-16T15:17:01.281834Z
> PR 1 isolou CI por PR, Dependabot para Actions e ensaio semanal de restauracao SQLite sintetica. CI passou em Python 3.11 e 3.14. Ruleset ativo exige CI Required na main. Agendamentos aguardam merge.
> Fonte/evidencia: PR 1; Actions run 49830872408; ruleset 29709699; testes locais passaram.

### checkpoint-atlas-integration-070 | checkpoint | confirmed | orchestrator
Data UTC: 2026-12-16T18:56:23.668105Z
> Corrigido caminho antigo do BRAIN, doctor com validador Python e CLI de memoria e tarefas na instalacao. Codex CLI carrega instrucoes do maestro e skill no perfil office. Descoberta nativa e delegacao real ainda sem prova.
> Fonte/evidencia: doctor: 175 arquivos; codex debug prompt-input; unittest: 12 testes incluindo gravacao e leitura em processos separados e restauracao SQLite.

### checkpoint-git-issue-chronology | checkpoint | confirmed | orchestrator
Data UTC: 2026-12-16T19:24:55.271038Z
> Agente Git acompanha issues autorizadas e cria commits claros e vinculados ao PR. Encerramento registra evidencia ou motivo. Catalogo e skill validados, com 12 testes aprovados. Sem operacao no GitHub nesta alteracao.
> Fonte/evidencia: agents/git-collaboration.md; global-git-team-workflow; git-team; unittest discover -s tests; quick_validate.py
<!-- memory:end -->

# Mapa do orquestrador e dos agentes (v0.8.0)

Data da revisão: 16 de dezembro de 2026. Escopo: biblioteca `orquestra-o-de-agentes` na versão **0.8.0** (18 papéis, 43 skills, 12 regras, 8 perfis e 7 workflows).

## Conclusão rápida

Este repositório é uma **biblioteca declarativa de orquestração**, não um serviço que deixa 18 agentes rodando em segundo plano. Os arquivos em `agents/` definem papéis, personas e contratos; os agentes só existem em uma sessão quando Codex ou Gemini CLI encontram os arquivos sincronizados e oferecem ferramentas de delegação.

O papel principal é `global-orchestrator` (**Zeus**). Ele lê contexto e memória, escolhe um perfil, roteia o trabalho, reserva os caminhos de escrita, integra resultados e registra a continuidade. Para tarefas pequenas, ele próprio implementa. Para trabalho transversal, pode abrir até **três especialistas simultâneos**, se o runtime permitir; sem essa capacidade, executa os papéis em sequência.

Abra o [mapa mental interativo](mapa-interativo.html) para explorar as conexões, filtrar por perfil e inspecionar cada papel. O [painel completo](dashboard.html) mostra prompts, skills, regras, perfis, workflows, memória e alterações locais. Ambos utilizam o emblema do painel em [assets/logo-orquestrador.png](assets/logo-orquestrador.png) (PNG 1:1 gerada via Nano Banana). Para renovar o snapshot após modificar a biblioteca, execute `python docs/mapa-orquestrador/build-dashboard-data.py`. Veja também [o mapa Mermaid](mapa-mental.md) e [os fluxos](fluxos.md).

## O que está definido x o que está em execução

| Camada | Estado observado | Significado |
| --- | --- | --- |
| Catálogo (`v0.8.0`) | `python -m agentlib validate` confirma **18 agentes, 43 skills, 12 regras, 8 perfis** (e 7 workflows). | A validação confere a composição completa da biblioteca. |
| Orquestrador | Definido em `agents/orchestrator.md` (`global-orchestrator`, persona **Zeus**). | É uma instrução/papel; não é daemon nem scheduler próprio. |
| Especialistas | 17 especialistas em `agents/*.md` (7 `read-only`, 10 `workspace-write`, além do orquestrador). | Só viram agentes runtime após descoberta pelo cliente e delegação explícita. |
| Paralelismo | Limite configurado de 3 especialistas por perfil e em `.codex/config.toml`. | É um teto, não a garantia de três agentes ativos. |
| Tarefas ativas | Diretório `.work/tasks/` existe apenas quando há trabalho paralelo persistido. | Ownership exclusivo, ACK e contratos são gravados sob demanda via CLI. |
| Memória | `BRAIN.md` e `memory/events.{jsonl,json,sqlite}` preservam o histórico do projeto. | O orquestrador revalida fatos antigos no disco antes de agir. |

Importante: a presença de um arquivo em `agents/` ou de um registro JSON **não prova** que um subagente foi criado numa sessão. O próprio protocolo exige mapear o ID runtime real, tarefa, estado e caminhos reservados antes de chamar isso de colaboração paralela.

## Papéis (18 agentes com persona)

| Papel (`id`) | Persona | Permissão | Quando usar e responsabilidade |
| --- | --- | --- | --- |
| `orchestrator` | Zeus | `workspace-write` | Entrada de qualquer pedido; descoberta, contrato, roteamento, integração e memória. |
| `ceo` | Hera | `read-only` | Estratégia, posicionamento e trade-offs de negócio entre equipes. |
| `product-manager` | Métis | `read-only` | Produto novo ou requisitos amplos; converte objetivos em escopo, jornada e critérios. |
| `researcher` | Clio | `read-only` | Versões, padrões e comparação de alternativas com fontes atuais. |
| `designer` | Afrodite | `read-only` | Experiência, sistema visual, assets de imagem/3D e contrato de handoff. |
| `architect` | Hefesto | `read-only` | Limites, decisões estruturais e contratos antes da implementação. |
| `developer` | Prometeu | `workspace-write` | Funcionalidade geral, correção, automação, refatoração e plataformas mobile/desktop. |
| `frontend` | Apolo | `workspace-write` | UI, componentes, acessibilidade, performance de renderização e verificação no navegador. |
| `backend` | Hades | `workspace-write` | APIs, autenticação/autorização, integrações, jobs, transações e domínio no servidor. |
| `data` | Mnemosine | `workspace-write` | Modelagem, migrações seguras, queries, concorrência e recuperação de banco. |
| `maintainer` | Asclépio | `workspace-write` | Dependências, depreciações, dívida técnica e modernização incremental de legado. |
| `git-collaboration` | Hermes | `workspace-write` | Cronologia Git com issues, commits claros, branches, conflitos e PRs em equipe. |
| `python-specialist` | Píton | `workspace-write` | Empacotamento, compatibilidade, tipagem e runtime Python quando depende da linguagem. |
| `typescript-specialist` | Palamedes | `workspace-write` | Tipos, contratos, módulos e build TypeScript/JavaScript quando depende da linguagem. |
| `devops` | Éolo | `workspace-write` | CI/CD, build, observabilidade, prontidão operacional, ambiente e release autorizada. |
| `security` | Cérbero | `read-only` | Fronteiras de confiança, autenticação, permissões, entrada, segredos e dados sensíveis. |
| `qa` | Têmis | `workspace-write` | Critérios de aceitação em evidências reproduzíveis, regressão e fluxo integrado. |
| `reviewer` | Argos | `read-only` | Revisão independente pós-integração para apontar defeitos materiais com evidência. |

## Como os 8 perfis selecionam agentes e skills

O perfil define a composição instalada por `orquestrador install <projeto> --profile <nome>` ou `python -m agentlib sync <projeto> --profile <nome>`. Ele disponibiliza a equipe e as skills candidatas; o orquestrador seleciona apenas o necessário para cada pedido.

| Perfil | Agentes | Skills | Regras (fixas + cond.) | Uso típico |
| --- | --- | --- | --- | --- |
| `office` | 18 | 43 | 10 + 2 | Catálogo completo; padrão para projetos novos via `orquestrador install .`. |
| `fullstack` | 17 | 33 | 10 + 2 | Aplicação completa com UI, serviços, dados, segurança e operação (sem `developer`). |
| `general` | 13 | 24 | 8 + 2 | Projeto indefinido ou desenvolvimento geral com dados e DevOps. |
| `website` | 13 | 23 | 7 + 2 | Site e interface web com Designer, Frontend, Developer e especialistas transversais. |
| `mobile` | 13 | 23 | 5 + 2 | Aplicação mobile (usa `developer` com skills de plataforma mobile). |
| `desktop` | 13 | 23 | 5 + 2 | Aplicação desktop (usa `developer` com skills de plataforma desktop). |
| `api` | 12 | 25 | 9 + 2 | APIs, serviços, persistência e segurança. |
| `automation` | 10 | 18 | 5 + 2 | Automações e scripts com `developer`, pesquisa, manutenção e qualidade. |

Observação: `researcher`, `maintainer`, `git-collaboration`, `python-specialist`, `typescript-specialist`, `reviewer` e `qa` estão presentes em todos os 8 perfis.

## O caminho até um projeto consumidor

`orquestrador install .` (via `uvx` ou `uv tool`) ou `python -m agentlib sync` transforma a biblioteca em uma instalação por projeto:

1. Lê o perfil (`office` por padrão em novos projetos via `install`) e seleciona agentes, skills e regras nos registros.
2. Copia o protocolo, contratos e launcher `.agent-library/run_agentlib.py`, além de `registry/agent-identities.json` (`personaName` e `runtimeTargets`).
3. Gera um arquivo TOML por papel em `.codex/agents/global-*.toml` e configura `.codex/config.toml` (`web_search = "live"`, até 3 threads concorrentes).
4. Gera definições Markdown em `.gemini/agents/global-*.md` (herdando o modelo ativo da sessão).
5. Copia skills selecionadas para `.agents/skills/` e `.agent-library/skills/`.
6. Insere blocos gerenciados independentes em `AGENTS.md` e `GEMINI.md`, preservando o texto externo.
7. Inicializa `BRAIN.md` e `PROJECT_PLAYBOOK.md` apenas se ausentes e grava os hashes em `.agent-library/manifest.json`.

A sincronização recusa troca silenciosa de perfil no mesmo destino, colisões e arquivos gerenciados editados localmente.

## Como a colaboração acontece

1. O orquestrador lê `AGENTS.md`/`GEMINI.md`, `BRAIN.md`, `PROJECT_PLAYBOOK.md`, checkpoint, perfil e estado real do projeto.
2. Traduz o pedido em critérios de aceitação e consulta registros para escolher papéis e skills (incluindo `workspace-skill-routing.json` quando o ambiente oferecer skills extras).
3. Para subtarefas paralelas, cria tarefas em `.work/tasks/<id>.json`, com um único escritor por caminho.
4. O agente destinatário confirma ACK, escopo, dependências e ownership.
5. Para fronteiras compartilhadas, o produtor propõe um contrato versionado; o consumidor precisa aceitá-lo explicitamente antes da execução dependente.
6. Especialistas devolvem resultado, evidência, riscos e delta de memória. O orquestrador integra, revisa o diff, executa verificações e registra decisões/checkpoint via `memory Record`.

Os comandos `python -m agentlib task create|ack|transition|transfer|propose-contract|accept-contract|show` (ou via `.agent-library/run_agentlib.py`) materializam essa disciplina, bloqueando ownership concorrente, transições inválidas e execução sem ACK.

## Notas operacionais da v0.8.0

- **Instalação portátil:** `pyproject.toml` expõe o comando `orquestrador` para instalação direta em qualquer projeto sem clonar manualmente a biblioteca.
- **Compatibilidade dual:** Codex recebe modelos explícitos por papel no TOML; Gemini CLI omite override de modelo para manter compatibilidade entre contas e respeitar a seleção ativa da sessão.
- **Descoberta runtime:** a validação de catálogo (`python -m agentlib validate`) comprova integridade dos arquivos e registros; a descoberta efetiva de subagentes continua dependendo do cliente/sessão onde o projeto for aberto.

## Evidências consultadas

- `VERSION` (`0.8.0`), `pyproject.toml`, `README.md`, `AGENTS.md` e `BRAIN.md`.
- `registry/agents.json`, `registry/skills.json`, `registry/rules.json`, `registry/workspace-skill-routing.json` e `profiles/*.json`.
- `workflows/*.md`, `agentlib/__main__.py`, `agentlib/catalog.py`, `agentlib/sync.py`, `agentlib/tasks.py` e `agentlib/memory.py`.
- Confirme o catálogo com `python -m agentlib validate` e os testes com `python -m unittest discover -s tests`. Consulte também [o roteamento das skills](../skill-routing.md), [a equipe e operação](../equipe-e-operacao.md) e [a revisão das rules](../rules-review.md).

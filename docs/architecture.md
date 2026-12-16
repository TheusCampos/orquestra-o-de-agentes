# Arquitetura — 0.8.0

A biblioteca é a fonte de autoria. Cada projeto consumidor recebe uma instalação por perfil (ou o perfil completo `office` por padrão via instalador portátil), preservando personalizações locais e memória própria.

## Escala e catálogo atual

- **18 agentes** com personas nomeadas em `registry/agents.json` e contratos em `agents/*.md`, compartilhando `agents/protocol.md` (recuperação, evidência, colaboração e retorno).
- **43 skills** catalogadas em `registry/skills.json` e implementadas em `skills/**/SKILL.md`, além do roteamento opcional de skills do ambiente em `registry/workspace-skill-routing.json`.
- **12 regras** em `registry/rules.json` e `rules/**/*.md` (núcleo, execução, frameworks, linguagens e conformidade).
- **8 perfis** em `profiles/*.json`: `general`, `website`, `fullstack`, `api`, `automation`, `mobile`, `desktop` e `office` (catálogo completo).
- **7 workflows** em `workflows/*.md`: `bug-fix`, `library-update`, `new-feature`, `new-project`, `operational-readiness`, `refactoring` e `release`.

O registro liga cada agente às suas `preferredSkills` e referências externas. Os perfis compõem equipes, skills e regras; o validador (`python -m agentlib validate`) garante consistência completa entre disco, registros e perfis.

## Distribuição portátil e CLI

A biblioteca é empacotada via `pyproject.toml` como `orquestrador-de-agentes`, incluindo `agentlib` e os recursos declarativos em `agentlib_assets` (`VERSION`, `adapters/`, `agents/`, `profiles/`, `registry/`, `rules/`, `scripts/`, `skills/`, `templates/`, `workflows/`).

- **Instalação portátil:** `uvx --from git+https://github.com/TheusCampos/orquestra-o-de-agentes.git@main orquestrador install .` (ou via `uv tool install`) instala o perfil `office` completo em projetos novos, ou atualiza os arquivos gerenciados conservando o perfil já registrado.
- **Execução a partir da fonte:** `python -m agentlib validate|sync|install|memory|task`.
- **Execução em projeto instalado:** `python .agent-library/run_agentlib.py memory|task ...`.

## Orquestração e runtimes (Codex e Gemini CLI)

- O orquestrador é o comportamento do agente principal (`global-orchestrator`, persona **Atlas**) via `AGENTS.md` / `GEMINI.md`; não há daemon ou scheduler próprio.
- Delegação paralela (limite configurado de até 3 especialistas por perfil e em `.codex/config.toml`) depende das ferramentas disponíveis na sessão. Sem esse suporte, os papéis são executados sequencialmente.
- O sincronizador gera:
  - `.agent-library/`: fontes selecionadas, `run_agentlib.py`, `manifest.json` (hashes de integridade) e `registry/agent-identities.json` (`personaName` e `runtimeTargets`).
  - `.agents/skills/`: skills portáveis do perfil.
  - `.codex/agents/global-*.toml` e `.codex/config.toml`: definições TOML com protocolo embutido, modelo catalogado por papel, `web_search = "live"` e `max_concurrent_threads_per_session = 3`.
  - `.gemini/agents/global-*.md` e `GEMINI.md`: definições Markdown locais herdando o modelo ativo da sessão (sem override fixo de modelo).
  - `AGENTS.md` e `GEMINI.md`: blocos gerenciados delimitados e independentes; texto externo aos blocos é preservado e a comparação tolera conversão LF/CRLF.
  - `BRAIN.md` e `PROJECT_PLAYBOOK.md`: inicializados somente se ausentes e excluídos dos hashes do manifesto.

Configurações pessoais fora do projeto (`~/.codex`, `~/.agents`) não são alteradas automaticamente.

## Memória e tarefas persistentes

- **Memória por projeto:** nunca é copiada da biblioteca fonte; cada projeto recebe apenas os templates iniciais e mantém sua memória isolada em três formatos sincronizados atomicamente (`memory/events.jsonl`, `memory/events.json` e `memory/memory.sqlite`), além do resumo `BRAIN.md` e backup `memory/BRAIN.previous.md`.
- **Tarefas persistentes:** gerenciadas em `.work/tasks/` com ownership exclusivo por caminho de escrita, ACK obrigatório e contratos versionados com aceite explícito.
- **Fontes externas:** `registry/external-skills.json` e `registry/sources.lock.json` mantêm apenas referências `catalog-only` mapeadas por especialidade, sem execução automática.

Consulte [docs/memory.md](memory.md) para recuperação e concorrência, [docs/tasks.md](tasks.md) para fluxo de tarefas e [docs/equipe-e-operacao.md](equipe-e-operacao.md) para colaboração em equipe.

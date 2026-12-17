# Roadmap

## Histórico de entregas

### 0.8.0
- Empacotamento portátil em `pyproject.toml` (`orquestrador-de-agentes`) com entrada `orquestrador install` via `uvx` ou `uv tool install`.
- Skill `global-orchestrator-install` para orientar instalação e atualização por projeto.
- Perfil `office` atualizado para incluir todo o catálogo (18 agentes, 43 skills, 12 regras) e usado como padrão em novas instalações portáteis.
- Verificação da instalação em Windows, macOS e Linux.

### 0.7.0
- Novos papéis para trabalho em equipe e stack: `git-collaboration` (Hermes), `python-specialist` (Píton) e `typescript-specialist` (Palamedes).
- Novas skills e regras: `global-git-team-workflow`, `global-python-engineering`, `global-typescript-engineering`, `global-database-recovery`, `global-operational-readiness`, regra `git-team` e workflow `operational-readiness.md`.
- Introdução do perfil `office`, gate de CI (`.github/workflows/ci.yml`), Dependabot e drill automatizado de restauração SQLite (`.github/workflows/sqlite-restore.yml` e `tests/test_sqlite_restore.py`).

### 0.6.0
- Adição de `global-researcher` (Clio) e `global-maintainer` (Asclépio) em todos os 8 perfis.
- Seis novas skills cobrindo pesquisa técnica, planejamento de manutenção, dependências, modernização de legado, observabilidade e acessibilidade.
- Configuração Codex atualizada com pesquisa hospedada `live` (`web_search = "live"`), separada de comandos e downloads não autorizados.

### 0.5.0
- Contratos mais explícitos para handoff visual, contratos de API, gates de integração e roteamento independente de provedor.
- Skills visuais `global-image-generation` e `global-3d-elements` nos perfis visuais.
- Adaptador dual para Codex (`.codex/agents`) e Gemini CLI (`.gemini/agents`, bloco gerenciado em `GEMINI.md`), personas nomeadas em `agent-identities.json` e aprendizado local via `PROJECT_PLAYBOOK.md` (`learning`).

### 0.4.0
- Migração do núcleo de validação, sincronização, memória e tarefas para Python cross-platform (`agentlib`), mantendo PowerShell como compatibilidade legada.
- Tarefas persistentes com ownership exclusivo por caminho, ACK obrigatório, contratos versionados e sincronizações serializadas com substituição atômica.
- Catálogo validado com 27 skills.

### 0.3.0
- Comunicação com IDs runtime reais, ACK, ownership e contratos aceitos; fallback sequencial quando sem suporte a subagentes.
- Persistência em três formatos sincronizados (`events.jsonl`, `events.json`, `memory.sqlite`) com backup `BRAIN.previous.md` e recuperação.
- Direção visual e verificação desktop/mobile para frontend.

### 0.2.0
- Base inicial: 10 agentes, protocolo compartilhado, 20 skills próprias, 8 regras e 7 perfis.
- Cérebro por projeto, busca e correções na memória, pesquisa de referências externas e testes iniciais.

## Próximas evoluções

1. Exercitar cenários de produto em sessões reais (Codex e Gemini CLI) e registrar evidências comportamentais.
2. Revisar a rule `lgpd` com referência normativa atual e orientação jurídica proporcional ao tratamento real de dados.
3. Importar skills externas concretas apenas após revisão de licença, conteúdo, scripts, fixação de commit/hash e teste isolado.
4. Adicionar novos especialistas de linguagem (como Go, Rust, Java/Kotlin, C# ou Swift) quando houver trabalho recorrente e verificações próprias de stack.
5. Ampliar testes e automações de manutenção para pacotes portáteis e projetos consumidores.

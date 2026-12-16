# Verificação 0.5.0

Data: 2026-12-16.

## Escopo
- Contratos de orchestrator, designer, frontend e backend.
- Skills globais de geração de imagem e elementos 3D.
- Geração de subagentes para Codex e Gemini CLI.
- Preservação dos blocos gerenciados em AGENTS.md e GEMINI.md.

## Evidência
- `python -m agentlib validate` → `OK: 13 agentes, 31 skills, 11 regras, 8 perfis.`
- `python -m unittest discover -s tests` → 10 testes, todos aprovados.
- O teste office confirma 13 arquivos `.codex/agents/global-*.toml`, 13 arquivos `.gemini/agents/global-*.md`, identidade Atlas e política Gemini de herdar o modelo ativo.
- O teste de continuidade confirma que conteúdo local fora do bloco gerenciado de GEMINI.md sobrevive à sincronização, inclusive após normalização de quebras de linha.

## Limites
Os testes comprovam arquivos e sincronização, não a descoberta em uma sessão já aberta. Após sincronizar, abra uma nova sessão Codex; no Gemini CLI execute `/agents reload` e `/skills reload`.

# Integração Codex
Referências verificadas em 2026-12-16:
- [AGENTS.md](https://developers.openai.com/codex/guides/agents-md)
- [Skills](https://developers.openai.com/codex/skills)
- [Subagentes](https://developers.openai.com/codex/multi-agent)

O adaptador gera .codex/agents/global-*.toml com name, description, modelo, raciocínio e developer_instructions.
Custom agents herdam permissões, sandbox, provedor e MCPs da sessão principal. Os valores `sandbox` do catálogo expressam o contrato operacional do papel; o cliente não permite ampliá-los ou reduzi-los pelo TOML individual. O catálogo usa modelos disponíveis no momento da versão; disponibilidade ainda depende da conta.
Configurações novas usam pesquisa hospedada `web_search = "live"` com contexto alto. Isso permite ao pesquisador, arquiteto, mantenedor, segurança, DevOps e orquestrador consultar fontes públicas; não libera rede para comandos de shell, downloads ou instalações.
Não cria regras permissivas de shell. Para rede em comandos, mantenha o fluxo normal de sandbox e aprovação; não confunda `[sandbox_workspace_write].network_access` com pesquisa hospedada.
Skills vão para .agents/skills/global-*; instruções do agente principal são referenciadas por bloco no AGENTS.md.
Config nova usa [agents] enabled=true e max_concurrent_threads_per_session=3. Config existente não gerenciada é preservada; se agentes ou web search estiverem desativados por configuração superior ou política administrada, ajuste a camada competente.
Não substitui built-ins. Custom agents dependem da versão do cliente e da descoberta de configuração.
Execute `scripts/doctor.ps1 -ProjectPath <projeto instalado>` a partir da biblioteca fonte e abra a nova sessão na raiz do projeto instalado. Essa raiz contém `AGENTS.md`, `.agent-library/profiles/active.json`, `.agents/skills` e `.codex/agents`.

O agente principal recebe o papel de Atlas pelo `AGENTS.md`. `global-orchestrator` é a definição nativa disponível para seleção explícita quando o cliente a descobrir. No Codex CLI, `codex debug prompt-input` ajuda a verificar o carregamento das instruções da raiz. Confirme o agente nativo e a delegação em uma sessão que mostre os eventos dos subagentes.

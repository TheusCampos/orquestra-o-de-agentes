# Integracao Gemini CLI

O sincronizador gera subagentes de projeto em `.gemini/agents/global-*.md`. Cada arquivo reutiliza o protocolo e o contrato do mesmo papel usado pelo Codex.

O modelo fica sem override por padrao para herdar a selecao ativa do Gemini CLI. Isso evita fixar um identificador indisponivel para a conta ou obsoleto. Ajustes por agente podem ser feitos no `settings.json` com `agents.overrides` ou no frontmatter gerado quando houver uma decisao explicita do projeto.

As skills continuam em `.agents/skills`, alias de workspace reconhecido pelo Gemini CLI e pelo Codex. Depois de sincronizar em uma sessao Gemini ja aberta, execute `/agents reload` e `/skills reload` para atualizar a descoberta.

O arquivo `GEMINI.md` recebe um bloco gerenciado com o mesmo ponto de entrada do `AGENTS.md`; texto externo ao bloco deve ser preservado.

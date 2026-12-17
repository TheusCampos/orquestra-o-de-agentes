# Cérebro e memória persistente

`BRAIN.md` é o ponto de recuperação de contexto de cada projeto. As seções curadas preservam objetivo, preferências, decisões e estado. O bloco automático mostra as decisões ativas, o último checkpoint e os últimos eventos.

O histórico completo é persistido e sincronizado em três formatos integrados:
- `memory/events.jsonl`: histórico linha a linha em streaming/append atômico (fonte primária).
- `memory/events.json`: histórico completo em array JSON estruturado, indentado e legível.
- `memory/memory.sqlite`: banco de dados relacional SQLite com índices otimizados para consultas SQL (`kind`, `actor`, `supersedes`).

## Uso

Na fonte da biblioteca, execute via módulo `agentlib` (ou `orquestrador` quando instalado via `uv tool`). Em um projeto instalado, use o launcher distribuído `.agent-library/run_agentlib.py`. Scripts PowerShell permanecem apenas como compatibilidade legada.

```powershell
# Na biblioteca fonte
python -m agentlib memory Read --project-path .
python -m agentlib memory Record --project-path . --kind decision --actor orchestrator --content "Usar a stack existente." --confidence reported --evidence "Pedido do usuário"
python -m agentlib memory Read --project-path . --search "stack"
python -m agentlib memory Query --project-path . --query-sql "SELECT id, kind, actor, content FROM events ORDER BY timestampUtc DESC LIMIT 10"
python -m agentlib memory Sync --project-path .
python -m agentlib memory Recover --project-path .

# Em um projeto consumidor instalado
python .agent-library/run_agentlib.py memory Read --project-path .
```

Para checkpoint, registre tarefa, evidência, pendência e próximo passo. Para correção, use `--kind correction --supersedes ID-do-evento`.
Um ID repetido com conteúdo idêntico é idempotente; conteúdo diferente com mesmo ID é rejeitado.

`Record` atualiza somente o bloco automático; texto curado externo é preservado. O bloco fixa decisões ativas e o último checkpoint além dos 20 eventos recentes. `Read` retorna também `decisions` e `checkpoint` independentemente de `--search`/`--limit`; os eventos consultados continuam filtrados.

Sincronização inicializa `BRAIN.md` apenas quando ausente. A memória não entra nos hashes de arquivos gerenciados, portanto mudanças nela não bloqueiam atualizações da biblioteca.

## Integridade, fallback e recuperação

- Uma trava exclusiva serializa escritas. Durante trabalho paralelo, somente o orquestrador registra eventos na memória.
- O journal é gravado em arquivo temporário no mesmo diretório, descarregado em disco e substituído atomicamente antes do resumo. `BRAIN.md` recebe o mesmo tratamento e mantém a versão anterior em `memory/BRAIN.previous.md`.
- Se `events.jsonl` estiver ausente, a leitura realiza fallback automático para `events.json` e, em seguida, `memory.sqlite`.
- Se o resumo `BRAIN.md` estiver danificado, preserve uma cópia e execute `python -m agentlib memory Recover --project-path .` (ou `python .agent-library/run_agentlib.py memory Recover --project-path .`, ou o legado `memory.ps1 -Action Recover`). A operação lê o backup, valida o histórico e recompõe os eventos atuais sem sobrescrever o backup bom.
- O repositório inclui o drill automatizado de restauração SQLite (`.github/workflows/sqlite-restore.yml` e `tests/test_sqlite_restore.py`) para validar recuperação periódica.
- Registro parcial ou JSON inválido é rejeitado explicitamente, sem ignorar evidência corrompida.
- Correção mantém o evento original no histórico e indica `supersedes`; nas projeções, `effectiveKind` herda o tipo original pela cadeia de correções.
- Se `BRAIN.md` contém eventos mas o histórico está ausente ou vazio, `Read`/`Init`/`Record`/`Recover` falham sem descartar o resumo.
- O gravador não detecta todos os segredos: agentes devem omitir credenciais e dados sensíveis antes de registrar.

## Continuidade entre sessões

- `AGENTS.md` e `GEMINI.md` instruem a leitura de `BRAIN.md` no início da sessão. O protocolo compartilhado exige recuperação e delta de memória.
- Especialistas recebem o contexto necessário na delegação e devolvem deltas propostos ao orquestrador.
- Sem acesso aos arquivos ou se o cliente não carregar as instruções, não existe garantia de lembrança automática.
- Dados históricos continuam sujeitos a verificação no disco: não deduza autorização de deploy ou acesso a serviço externo a partir de evento passado.
- Versione `BRAIN.md` e o histórico conforme a prática do projeto; exclua `memory/.writer.lock` do Git.

# Fluxos importantes

## Roteamento por tipo de mudança

| Mudança observada | Papel primário | Apoios prováveis |
| --- | --- | --- |
| Estratégia e prioridades de produto | ceo (Hera) | product-manager, researcher |
| Escopo amplo, jornada ou requisitos abertos | product-manager (Métis) | researcher, designer, architect |
| Versões atuais, documentação ou alternativas | researcher (Clio) | architect, maintainer |
| Identidade visual, layout, protótipo ou motion | designer (Afrodite) | frontend, qa |
| Correção local, automação, mobile ou desktop | developer (Prometeu) | reviewer, qa, especialista de linguagem |
| Tela, navegação, acessibilidade ou design system | frontend (Apolo) | designer, qa, reviewer |
| Endpoint, domínio ou integração de servidor | backend (Hades) | security, qa, data |
| Esquema, migração, query ou recuperação de banco | data (Mnemosine) | backend, devops, qa |
| Limite de módulo ou mudança incompatível | architect (Hefesto) | backend/frontend/data, reviewer |
| Dependências, legado ou dívida técnica | maintainer (Asclépio) | researcher, reviewer, qa |
| Tipagem, empacotamento ou runtime Python | python-specialist (Píton) | backend, developer, qa |
| Tipos, módulos ou build TypeScript/JS | typescript-specialist (Palamedes) | frontend, backend, qa |
| Issues, commits, branches, conflitos e PRs | git-collaboration (Hermes) | orchestrator, reviewer |
| Login, autorização ou dados sensíveis | security (Cérbero) | backend, reviewer, qa |
| Pipeline, observabilidade, ambiente ou release | devops (Éolo) | data, developer, qa |
| Validação integrada e regressão | qa (Têmis) | reviewer |

O orquestrador (`Zeus`) deve usar essa tabela como orientação, não como checklist fixo: só delega quando o ganho de especialização ou de paralelismo justifica a coordenação extra.

## Exemplo: feature full-stack

```mermaid
sequenceDiagram
    participant O as Orquestrador (Zeus)
    participant A as Arquitetura (Hefesto)
    participant B as Backend (Hades)
    participant F as Frontend (Apolo)
    participant Q as QA (Têmis)
    participant M as Memória

    O->>O: Recupera contexto e define critérios
    O->>A: Pede decisão ou contrato quando há fronteira nova
    A-->>O: Retorna contrato e riscos
    O->>B: Reserva serviço e propõe contrato
    O->>F: Reserva UI; aguarda aceite do contrato
    B-->>F: Contrato versionado aceito
    B-->>O: Implementação e evidência
    F-->>O: Implementação e evidência
    O->>Q: Pede validação integrada
    Q-->>O: Resultado e regressões
    O->>M: Registra decisão, ações comprovadas e checkpoint
```

## Estado de uma subtarefa persistida

```mermaid
stateDiagram-v2
    [*] --> planned
    planned --> ready: dependências e contrato inicial prontos
    ready --> running: owner confirmou ACK e contratos aceitos
    running --> review: implementação entregue para verificação
    review --> done: critérios e dependências concluídos
    planned --> blocked
    ready --> blocked
    running --> blocked
    blocked --> ready: impedimento resolvido ou nova transferência/ACK
    done --> [*]
```

Os detalhes ficam em `.work/tasks/<id>.json` e são manipulados via `python -m agentlib task` (ou `python .agent-library/run_agentlib.py task`). Uma transferência (`task transfer`) invalida o ACK anterior; um segundo escritor não pode assumir um caminho sem a transferência explícita.

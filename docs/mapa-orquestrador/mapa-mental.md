# Mapa mental — orquestrador e agentes (v0.8.0)

```mermaid
mindmap
  root((Biblioteca de orquestração 0.8.0))
    Fonte da verdade
      agents
        18 papéis com persona
        protocolo compartilhado
      registry
        agentes e skills
        12 regras
        roteamento de ambiente
      profiles
        8 composições
        office completo
      workflows
        7 fluxos operacionais
      agentlib e CLI
        orquestrador install
        sync e validate
        tasks e memory
    Orquestrador Zeus
      entrada de todo pedido
      lê contexto e memória
      define contrato de entrega
      seleciona perfil e especialistas
      integra e valida
      único escritor de memória no paralelo
    Especialistas 17
      Estratégia e Produto
        Hera CEO
        Métis Product Manager
        Clio Researcher
        Afrodite Designer
      Arquitetura e Engenharia
        Hefesto Architect
        Prometeu Developer
        Apolo Frontend
        Hades Backend
      Dados, Stack e Manutenção
        Mnemosine Data
        Asclépio Maintainer
        Píton Python
        Palamedes TypeScript
      Qualidade, Segurança, Git e Operação
        Têmis QA
        Argos Reviewer
        Cérbero Security
        Hermes Git Collaboration
        Éolo DevOps
    Execução real
      depende do runtime
        Codex TOML ou Gemini Markdown
        ferramenta de criar agentes
        canal de mensagens
      sem subagentes
        papéis em sequência
      com subagentes
        até 3 especialistas
        tarefas persistentes
        ownership exclusivo
        ACK obrigatório
        contratos versionados
    Persistência e aprendizado
      BRAIN.md e BRAIN.previous.md
        resumo e checkpoint
      PROJECT_PLAYBOOK.md
        práticas candidatas e ativas
      events.jsonl
        journal canônico
      events.json
        leitura estruturada
      memory.sqlite
        consultas SQL
    Instalação por projeto
      uvx orquestrador install
      AGENTS.md e GEMINI.md gerenciados
      .codex agents e config.toml
      .gemini agents Markdown
      .agents skills
      .agent-library fontes e manifesto
```

## Legenda operacional

```mermaid
flowchart TD
    U[Pedido do usuário] --> O[global-orchestrator / Zeus]
    O --> C[Recupera contexto\nAGENTS/GEMINI + BRAIN + PROJECT_PLAYBOOK]
    C --> R[Define critérios e roteia\nperfil, papéis e skills]
    R --> D{Há delegação\nno runtime?}
    D -- Não --> S[Executa papéis em sequência]
    D -- Sim --> T[Cria tarefas e reserva caminhos\nvia agentlib task]
    T --> A[Especialistas dão ACK]
    A --> K{Contrato compartilhado?}
    K -- Sim --> P[Propõe e aceita\nversão do contrato]
    K -- Não --> E[Executa subtarefas]
    P --> E
    S --> I[Integra, revisa e verifica]
    E --> I
    I --> M[Registra decisão, ação, aprendizado\ne checkpoint em memory Record]
    M --> F[Entrega resultado verificável]
```

Os losangos são controles reais do protocolo: não são apenas recomendações. Sem ferramenta de delegação, nenhuma subtarefa deve ser apresentada como trabalho paralelo. Sem ACK, ownership válido e contratos aceitos quando necessários, a tarefa não deve avançar para execução dependente.

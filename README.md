# Biblioteca global de agentes — 0.8.0
Base reutilizável para desenvolver sistemas e sites com Codex e Gemini CLI. Agentes e skills em português, sem stack obrigatória.
A fonte central fica nesta pasta; cada projeto recebe uma instalação por perfil.

## Instalar pelo terminal

Com [uv](https://docs.astral.sh/uv/getting-started/installation/) instalado, execute na raiz do projeto:

```sh
uvx --from git+https://github.com/TheusCampos/orquestra-o-de-agentes.git@main orquestrador install .
```

O comando baixa a biblioteca e instala o perfil `office` completo em um projeto novo. Em uma instalação existente, conserva o perfil registrado e atualiza os arquivos gerenciados. Substitua `.` por outro caminho para escolher o destino ou passe `--profile` para selecionar um perfil na primeira instalação. Para reproduzir a mesma versão, use um SHA no lugar de `main`.

Se quiser manter o executável no terminal, instale com `uv tool install git+https://github.com/TheusCampos/orquestra-o-de-agentes.git@main` e use `orquestrador install .` em cada projeto. A skill `global-orchestrator-install` aciona o mesmo fluxo em sessões que a carregarem.

O pacote inclui os agentes, skills, regras, perfis, workflows e comandos de memória e tarefas da biblioteca. Codex e Gemini CLI recebem as respectivas definições nativas. Em outros clientes, use `AGENTS.md` e as skills conforme os formatos que o cliente suportar. Colaboração, pesquisa, modelos e conectores dependem da sessão e das permissões disponíveis. As automações de GitHub do próprio repositório da biblioteca ficam no repositório fonte.

## Começar a partir do código fonte
Na raiz da biblioteca, use Python 3.9+:
```powershell
python -m agentlib validate
python -m agentlib sync .\exemplos\meu-site --profile website
python -m agentlib memory Read --project-path .\exemplos\meu-site
```
Abra uma nova sessão Codex na pasta do projeto e peça:
> Examine o projeto, use o orquestrador da biblioteca e implemente o pedido. Delegue as partes independentes quando houver suporte, integre e valide.

## Perfis
general, website, fullstack, api, automation, mobile, desktop e office.
Mobile e desktop usam especialistas gerais com skills locais para ciclo de vida, integração nativa e limites de verificação.

## Sincronizar
```powershell
python -m agentlib sync .\exemplos\meu-site --profile website
python -m unittest discover -s tests
```
WhatIf faz planejamento sem escrever. Sincronização recusa arquivos gerenciados alterados localmente e colisões antes de escrever.
Mantenha personalizações no conteúdo externo ao bloco do AGENTS.md, PROJECT_CONTEXT.md ou instruções locais específicas.
Esta versão recusa troca de perfil no mesmo destino; use uma instalação nova para outro perfil. Não remove componentes silenciosamente.
Destinos devem ser pastas normais, sem links/junctions no caminho gerenciado. Permissões do ambiente continuam aplicáveis.
Não há instalação automática em ~/.codex ou ~/.agents. Para reutilizar em outro projeto, execute install/sync no destino autorizado.

## Organização
- agents/: contratos de dezoito papéis e protocolo compartilhado.
- BRAIN.md e memory/events.jsonl: contexto curado e histórico persistente do projeto.
- skills/: quarenta e dois procedimentos catalogados em SKILL.md.
- rules/: regras gerais, de tecnologia e de execução.
- profiles/ e registry/: composição e catálogos JSON.
- workflows/ e templates/: etapas e estado de trabalho.
- scripts/: validação, instalação, sincronização, diagnóstico e teste.
- docs/: arquitetura, fontes e roadmap.
- evaluations/: cenários e evidências; testes comportamentais precisam de sessão real.

## Fontes externas e compatibilidade
Links pesquisados estão em docs/skill-sources.md; nenhuma skill remota é executada ou instalada automaticamente.
Os adaptadores seguem a documentação de [subagentes Codex](https://learn.chatgpt.com/docs/agent-configuration/subagents), [subagentes Gemini CLI](https://github.com/google-gemini/gemini-cli/blob/main/docs/core/subagents.md) e [skills Gemini CLI](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/creating-skills.md).
A existência dos arquivos não prova que o cliente os carregou. Execute doctor e confira em uma nova sessão.

Não execute duas sincronizações simultâneas no mesmo destino. O rollback restaura arquivos se houver falha de escrita; pode deixar diretórios vazios. Interrupção abrupta do processo exige conferir integridade com doctor.

## Memória entre sessões
Cada projeto sincronizado recebe `PROJECT_PLAYBOOK.md` uma única vez. O orquestrador usa a rule `learning` para registrar lições com evidência, manter hipóteses separadas de práticas ativas e revisar práticas que envelheceram. Veja [revisão das rules](docs/rules-review.md).

Leia [BRAIN.md](BRAIN.md) ao iniciar. O orquestrador resume pedidos, decisões, ações e checkpoints; especialistas retornam deltas.
A sincronização inicializa o cérebro de cada projeto quando ausente e preserva a memória existente.
```powershell
python -m agentlib memory Read --project-path .
python -m agentlib task show --project-path . --id TASK-001
```
Na raiz de um projeto instalado, use `python .agent-library/run_agentlib.py memory Read --project-path .` ou o subcomando `task` pelo mesmo launcher. Os comandos acima com `-m agentlib` partem da biblioteca fonte.
Veja [protocolo de memória](docs/memory.md), [fontes por especialidade](docs/skill-sources.md) e [verificação da versão](evaluations/results/verification-0.5.0.md).
O arquivo é durável, mas nenhuma ferramenta pode lembrar conteúdo que não foi registrado ou que não consegue ler.

## Melhorias da versão 0.7.0

Git Collaboration atende repositórios de equipe. Especialistas de Python e TypeScript/JavaScript atendem mudanças que dependem da linguagem, runtime ou tooling. Data cobre recuperação de banco e DevOps ganhou um fluxo de prontidão operacional. Veja [desenvolvimento em equipe e operação](docs/equipe-e-operacao.md).

## Melhorias da versão 0.6.0
Foram adicionados `global-researcher` (Clio) e `global-maintainer` (Asclépio), presentes nos oito perfis.
Seis skills novas cobrem pesquisa técnica, planejamento de manutenção, dependências, modernização de legado, observabilidade e acessibilidade.
Novas configurações Codex usam pesquisa hospedada live com contexto alto. Pesquisa continua separada de rede para comandos, downloads, instalações e ações externas.

## Melhorias da versão 0.5.0
Designer, frontend, backend e orquestrador agora têm contratos mais explícitos para handoff visual, contratos de API, gates de integração, observabilidade e roteamento independente de provedor.
Os perfis visuais incluem `global-image-generation` e `global-3d-elements`, com briefing, formatos, performance, acessibilidade e fallback.
O sincronizador gera os mesmos papéis em `.codex/agents` e `.gemini/agents`, compartilha skills por `.agents/skills` e preserva blocos gerenciados separados em `AGENTS.md` e `GEMINI.md`.
Modelos Codex usam identificadores atuais no catálogo; Gemini herda o modelo ativo por padrão para não fixar uma opção indisponível na conta.

## Melhorias da versão 0.4.0
Python é a implementação principal para validação, sincronização, memória e tarefas; scripts PowerShell permanecem como compatibilidade legada.
Tarefas persistentes recusam ownership conflitante, exigem ACK, contratos versionados e transições válidas. Sincronizações são serializadas e usam substituição atômica.
As 27 skills presentes no disco estão registradas; a validação recusa qualquer nova divergência.

## Correções da versão 0.3.0
Comunicação usa IDs runtime reais, ACK, ownership e contratos aceitos; sem ferramentas disponíveis, o orquestrador faz relay ou executa os papéis sequencialmente. Evidência de uma troca real: [collaboration-0.3.0.md](evaluations/results/collaboration-0.3.0.md).
Memória grava journal e resumo atomicamente, mantém backup do resumo e fixa decisões/checkpoint além da janela recente. `memory.ps1 -Action Recover` recupera resumo danificado de um backup válido; não corrige histórico inválido silenciosamente.
Frontend inclui direção visual, arte, movimento acessível e matriz de inspeção real desktop/mobile. Assets e referências da skill seguem na instalação; novos projetos usam o perfil website como antes. Atualize instalações existentes com sync-project, respeitando personalizações e permissões do destino.
# orquestra-o-de-agentes

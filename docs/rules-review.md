# Revisão das rules e aprendizado por projeto

## Diagnóstico

As rules de `engineering`, `quality` e `permissions` eram curtas, mas repetiam partes do protocolo; foram reduzidas a princípios que valem para qualquer tarefa. `web` misturava direção visual, teste no navegador e detalhes de framework; ficou restrita a invariantes da experiência web. As rules de API, dados, Python e TypeScript já são específicas e compactas. A rule LGPD contém afirmações legais e técnicas prescritivas; deve receber uma revisão jurídica/técnica própria antes de ser alterada ou aplicada como checklist universal.

## Catálogo atual de 12 rules

| Rule | Arquivo | Escopo e papel |
| --- | --- | --- |
| `engineering` | `rules/core/engineering.md` | Princípios de implementação e preservação do projeto (todos os perfis). |
| `quality` | `rules/core/quality.md` | Critérios de qualidade, verificação e conclusão (todos os perfis). |
| `learning` | `rules/core/learning.md` | Aprender com evidências e manter práticas locais revisáveis em `PROJECT_PLAYBOOK.md` (todos os perfis). |
| `permissions` | `rules/execution/permissions.md` | Limites de execução e uso de ferramentas (todos os perfis). |
| `git-team` | `rules/execution/git-team.md` | Rastreabilidade entre issues, commits e PRs e coordenação de integração em repositórios compartilhados (todos os perfis). |
| `web` | `rules/frameworks/web.md` | Invariantes de interfaces web para sites e aplicações web. |
| `api` | `rules/frameworks/api.md` | Contratos HTTP e serviços. |
| `data` | `rules/frameworks/data.md` | Integridade, consultas e evolução segura de dados. |
| `operability` | `rules/frameworks/operability.md` | Diagnóstico e recuperação de mudanças operacionais em serviços e releases. |
| `typescript` | `rules/languages/typescript.md` | Regras condicionais para projetos TypeScript/JavaScript. |
| `python` | `rules/languages/python.md` | Regras condicionais para projetos Python. |
| `lgpd` | `rules/compliance/lgpd.md` | Diretrizes e conformidade com a LGPD (condicional ao tratamento real de dados pessoais). |

## Ciclo de melhoria

1. Especialistas retornam observação, evidência, efeito e ajuste proposto quando houver lição relevante.
2. O orquestrador registra fatos e correções no journal do projeto (`memory/events.jsonl`) e mantém o checkpoint em `BRAIN.md`.
3. Hipóteses ficam em **Candidatas a verificar** em `PROJECT_PLAYBOOK.md`. Uma prática entra em **Práticas ativas** quando determinada pelo usuário ou apoiada por repetição verificável neste projeto.
4. Cada prática ativa registra quando aplicar, fonte, data e condição de revisão. Se contradita, o orquestrador a retira, preserva o motivo e registra uma correção na memória.
5. Na próxima sessão, o orquestrador lê o playbook e revalida a prática antes de usá-la.

`PROJECT_PLAYBOOK.md` é criado apenas na primeira sincronização e pertence ao projeto; o `sync` não o sobrescreve nem o inclui no manifesto gerenciado. Essa melhoria depende da leitura e da escrita explícitas do agente em cada sessão. Não há treinamento de modelo, observador em segundo plano ou alteração automática da biblioteca global.

## Próximas melhorias recomendadas

- Medir, em avaliações com sessões reais, se os agentes retornam deltas úteis e se o orquestrador corrige práticas obsoletas; validação de arquivos não prova esse comportamento.
- Revisar a rule LGPD com fonte normativa atual e orientação jurídica do contexto do produto, mantendo-a condicional ao tratamento real de dados pessoais.
- Quando houver projetos suficientes, comparar práticas locais recorrentes antes de propor uma rule global; exigir evidência de mais de um projeto e revisão humana da mudança de escopo.

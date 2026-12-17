# Roteamento de skills e papéis (v0.8.0)

A biblioteca instala as 43 skills de `registry/skills.json` conforme o perfil selecionado (`office` inclui todos os 18 agentes e todas as 43 skills por padrão em instalações portáteis). As skills pessoais de `.agents/skills` são descobertas na sessão e distribuídas pelo mapa `registry/workspace-skill-routing.json`. A presença no mapa indica que o papel pode usá-la; o agente lê o `SKILL.md` completo quando a tarefa corresponder à descrição e o runtime realmente oferecer a skill.

| Papel (Persona) | Responsabilidade | Skills da biblioteca / extras típicas |
| --- | --- | --- |
| Orquestrador (`Zeus`) | Entrada, contrato, delegação, integração e memória | `global-persistent-memory`, `global-requirements`, `global-project-discovery`, `global-task-planning`, `global-library-maintenance`, `global-technical-research`; `full-output-enforcement` do ambiente. |
| CEO (`Hera`) | Estratégia, opções e prioridades | `global-requirements`, `global-task-planning`, `global-persistent-memory`. |
| Product Manager (`Métis`) | Jornada, escopo e aceitação | `global-requirements`, `global-project-discovery`, `global-task-planning`; `prototype` por invocação explícita. |
| Researcher (`Clio`) | Evidência técnica atual e comparação de alternativas | `global-technical-research`, `global-project-discovery`, `global-requirements`; `research` quando disponível. |
| Designer (`Afrodite`) | Identidade, experiência, protótipo, imagem/3D e motion planejado | `global-web-interface`, `global-image-generation`, `global-3d-elements`, `global-requirements`, `global-testing`; `brandkit`, `design-taste-frontend`, `imagegen-frontend-*`, `apple-design`, `improve-animations`. |
| Architect (`Hefesto`) | Decisões técnicas e fronteiras | `global-architecture`, `global-requirements`, `global-api-contracts`, `global-technical-research`; `pick-ui-library` apenas quando invocada. |
| Developer (`Prometeu`) | Implementação geral e plataformas | `global-feature-delivery`, `global-debugging`, `global-testing`; `write-swift`, `animate-expo`, `ask-sonner`, `mobile-native`, `full-output-enforcement`. |
| Frontend (`Apolo`) | Implementação e verificação de UI | `global-web-interface`, `global-image-generation`, `global-3d-elements`, `global-performance`, `global-testing`; `image-to-code`, `animate`, `animation-performance`, `mobile-native`, `break-ui`. |
| Backend (`Hades`) | Serviços, domínio e contratos de API | `global-api-contracts`, `global-security-assessment`, `global-performance`, `global-testing`; `full-output-enforcement` quando necessário. |
| Data (`Mnemosine`) | Modelagem, migrações, queries e recuperação | `global-data-migrations`, `global-query-optimization`, `global-database-recovery`; `full-output-enforcement`. |
| Maintainer (`Asclépio`) | Dependências, legado e manutenção incremental | `global-maintenance-planning`, `global-dependency-maintenance`, `global-legacy-modernization`, `global-testing`; `code-review`, `diagnosing-bugs`, `request-refactor-plan`. |
| Git Collaboration (`Hermes`) | Issues, commits, branches, conflitos e PRs | `global-git-team-workflow`. |
| Python Specialist (`Píton`) | Empacotamento, compatibilidade, tipagem e runtime Python | `global-python-engineering`. |
| TypeScript Specialist (`Palamedes`) | Tipos, contratos, módulos e build TS/JS | `global-typescript-engineering`. |
| DevOps (`Éolo`) | CI/CD, build, observabilidade, prontidão operacional e release | `global-release-preparation`, `global-incident-triage`, `global-technical-research`, `global-observability`, `global-operational-readiness`. |
| Security (`Cérbero`) | Fronteiras de confiança, autenticação e dados sensíveis | `global-security-assessment`, `global-code-review`, `global-technical-research`. |
| QA (`Têmis`) | Testes integrados, regressão e evidência | `global-testing`, `global-debugging`; `break-ui`, `review-animations`, `mobile-native`. |
| Reviewer (`Argos`) | Revisão independente pós-integração | `global-code-review`, `global-testing`; `break-ui`, `review-animations`, `write-swift`. |

O mapa JSON contém a atribuição completa por nome. Algumas skills aparecem em mais de um papel porque concepção, implementação e revisão são trabalhos diferentes. `design-taste-frontend-v1` e `design-taste-frontend-v2-experimental` ficam somente para compatibilidade explicitamente solicitada. `pick-ui-library` e `prototype` requerem invocação explícita. Skills pessoais não são copiadas por `sync`; um projeto em outra máquina precisa instalá-las separadamente.

A skill `global-orchestrator-install` (adicionada na versão `0.8.0` no perfil `office`) orienta a instalação portátil via `orquestrador install` em sessões que a carregarem.

Os papéis `global-researcher`, `global-maintainer`, `global-git-collaboration`, `global-python-specialist` e `global-typescript-specialist` entram em todos os 8 perfis porque pesquisa de versão, manutenção, Git em equipe e suporte às linguagens atravessam stacks. O orquestrador mantém o limite de três especialistas simultâneos e só chama cada papel quando a tarefa justifica. Pesquisa hospedada não autoriza instalação, download ou execução de conteúdo remoto.

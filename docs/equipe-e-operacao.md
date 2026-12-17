# Desenvolvimento em equipe e operação

O maestro (`Zeus` / `global-orchestrator`) usa Git Collaboration (`Hermes`) para coordenar integração, commits e PRs em equipe, mantendo o trabalho na branch atual por padrão e criando novas branches apenas quando solicitado ou autorizado pelo usuário (inclusive quando uma proteção de branch bloquear push direto). Python Specialist (`Píton`) e TypeScript Specialist (`Palamedes`) entram quando o risco está na linguagem ou no ecossistema. O especialista de domínio continua responsável pelo contrato de produto, UI ou API. Quando dois papéis convergem sobre os mesmos arquivos, o maestro designa um escritor.

Para preservar a cronologia do projeto, peça ao agente Git para acompanhar a entrega desde a issue, seguindo `rules/execution/git-team.md`. Cada commit registra uma mudança coerente e pode referenciar a issue com `Refs #42`. O PR registra os checks e pode encerrar a issue ao integrar a solução completa na branch padrão, usando `Closes #42`. A issue também pode ser encerrada diretamente quando o trabalho estiver validado no destino acordado ou houver uma decisão de cancelamento ou duplicidade.

Data (`Mnemosine`) lidera decisões de esquema, migração, compatibilidade e recuperação de dados (`global-database-recovery`). Backend (`Hades`) confirma o contrato da aplicação, DevOps (`Éolo`) coordena a execução operacional autorizada e QA (`Têmis`) verifica o fluxo integrado. O motor do banco e a estratégia de recuperação pertencem ao projeto.

## Instalação portátil para projetos da equipe

Em novos repositórios da equipe, execute `uvx --from git+https://github.com/TheusCampos/orquestra-o-de-agentes.git@main orquestrador install .` para aplicar o perfil `office` completo (18 papéis e 43 skills), ou passe `--profile <nome>` para um recorte menor. Em instalações existentes, o comando preserva o perfil registrado e atualiza apenas os arquivos gerenciados.

## Plataforma de entrega e operação

Para um ambiente DevOps completo, use `workflows/operational-readiness.md` (no projeto instalado, `.agent-library/workflows/operational-readiness.md`) para definir CI, build reproduzível, evidência de staging, promoção, observabilidade e recuperação. Documente os checks com os quais a equipe pode aceitar ou bloquear uma release. A biblioteca oferece o fluxo e os especialistas; pipeline, ambiente e credenciais dependem do projeto consumidor.

Se o produto for literalmente um sistema operacional, projeto e build de kernel ou imagem, boot, drivers e testes em VM representam um escopo próprio. Defina distribuição ou base, arquitetura de hardware, requisitos de boot e matriz de testes antes de atribuir esse trabalho.

## Automações candidatas

- Em cada PR, executar checks da stack, testar contratos afetados e revisar responsabilidades nos caminhos alterados.
- Em atualizações de dependências, abrir PRs em lotes com changelog, compatibilidade e checks.
- Em releases, vincular o artefato ao commit, validar staging e registrar smoke test e decisão de promoção.
- Para armazenamento persistente, testar a restauração em ambiente isolado e registrar RPO, RTO e o resultado observado.

Para ampliar cobertura de linguagens, confirme os repositórios e as versões usadas. Go, Rust, Java/Kotlin, C# ou Swift justificam um papel dedicado quando houver trabalho recorrente, ferramentas conhecidas e verificações próprias da stack.

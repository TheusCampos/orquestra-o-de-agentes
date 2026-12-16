# Desenvolvimento em equipe e operação

O maestro usa Git Collaboration para coordenar branches, integração e PRs em equipe. Python Specialist e TypeScript Specialist entram quando o risco está na linguagem ou no ecossistema. O especialista de domínio continua responsável pelo contrato de produto, UI ou API. Quando dois papéis convergem sobre os mesmos arquivos, o maestro designa um escritor.

Para preservar a cronologia do projeto, peça ao agente Git para acompanhar a entrega desde a issue. Cada commit registra uma mudança coerente e pode referenciar a issue com `Refs #42`. O PR registra os checks e pode encerrar a issue ao integrar a solução completa na branch padrão, usando `Closes #42`. A issue também pode ser encerrada diretamente quando o trabalho estiver validado no destino acordado ou houver uma decisão de cancelamento ou duplicidade.

Data lidera decisões de esquema, migração, compatibilidade e recuperação de dados. Backend confirma o contrato da aplicação, DevOps coordena a execução operacional autorizada e QA verifica o fluxo integrado. O motor do banco e a estratégia de recuperação pertencem ao projeto.

## Plataforma de entrega e operação

Para um ambiente DevOps completo, use o fluxo de operação para definir CI, build reproduzível, evidência de staging, promoção, observabilidade e recuperação. Documente os checks com os quais a equipe pode aceitar ou bloquear uma release. A biblioteca oferece o fluxo e os especialistas. Pipeline, ambiente e credenciais dependem do projeto consumidor.

Se o produto for literalmente um sistema operacional, projeto e build de kernel ou imagem, boot, drivers e testes em VM representam um escopo próprio. Defina distribuição ou base, arquitetura de hardware, requisitos de boot e matriz de testes antes de atribuir esse trabalho.

## Automações candidatas

- Em cada PR, executar checks da stack, testar contratos afetados e revisar responsabilidades nos caminhos alterados.
- Em atualizações de dependências, abrir PRs em lotes com changelog, compatibilidade e checks.
- Em releases, vincular o artefato ao commit, validar staging e registrar smoke test e decisão de promoção.
- Para armazenamento persistente, testar a restauração em ambiente isolado e registrar RPO, RTO e o resultado observado.

Para ampliar cobertura de linguagens, confirme os repositórios e as versões usadas. Go, Rust, Java/Kotlin, C# ou Swift justificam um papel dedicado quando houver trabalho recorrente, ferramentas conhecidas e verificações próprias da stack.

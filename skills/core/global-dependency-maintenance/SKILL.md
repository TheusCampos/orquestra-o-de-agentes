---
name: global-dependency-maintenance
description: Avaliar e atualizar dependências, runtimes e ferramentas com compatibilidade, segurança e regressão controladas.
---

# global-dependency-maintenance

Inventarie manifesto, lockfile, runtime, plugins e consumidores antes de alterar versões.
Pesquise changelog, guia de migração, política de suporte e avisos oficiais para o intervalo real de versões. Confirme que a fonte corresponde ao pacote e registry corretos.
Distinga patch de segurança, correção necessária, compatibilidade de runtime e atualização oportunista. Não agrupe saltos independentes sem benefício claro.
Preserve o gerenciador e a estratégia de lockfile do projeto. Examine mudanças transitivas e scripts de instalação antes de executar.
Valide build, testes e fluxos afetados; quando houver alteração incompatível, registre adaptação, rollout e rollback.
Não instale pacote ou execute script remoto apenas porque a pesquisa o recomenda; use as permissões e autorizações normais da sessão.

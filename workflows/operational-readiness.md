# operational-readiness

1. Inventarie ambientes, responsáveis, caminho de build, dependências e critérios de serviço. DevOps propõe checks de promoção e recuperação.
2. Defina em CI os checks de PR e produza um artefato ligado ao commit. Promova o mesmo artefato entre ambientes compatíveis.
3. Quando houver dados persistentes, Data verifica compatibilidade entre versões, restauração isolada e ordem de migração. QA verifica os fluxos afetados.
4. Em staging, valide configuração, sinais operacionais e smoke tests. Registre evidência e responsável por decidir a promoção.
5. Execute release dentro do destino autorizado, monitore os sinais definidos e aplique o plano de recuperação se os limites forem ultrapassados.

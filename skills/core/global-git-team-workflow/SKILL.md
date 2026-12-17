---
name: global-git-team-workflow
description: Acompanhar entregas por issues, commits e pull requests, coordenando branches, conflitos e integração em repositórios compartilhados.
---

# global-git-team-workflow

Confirme árvore de trabalho, branch, upstream e convenções locais. Trabalhe por padrão na branch atual e não crie uma nova branch sem pedido ou autorização explícita do usuário. Se uma regra de proteção de branch bloquear push direto, pare, informe o motivo exato e peça autorização antes de criar branch ou abrir PR. Identifique se commits já foram compartilhados antes de propor merge ou rebase. Explique qual histórico e diff entrarão no PR e quem resolve conflitos semânticos.
Combine a ordem de integração e assegure um escritor por caminho. Revise o diff resultante e execute checks do comportamento afetado. Para recuperação, registre o commit de referência e a operação adequada ao estado local ou publicado.

## Cronologia de trabalho

1. Confirme o repositório remoto e a ferramenta autenticada disponível, como o conector GitHub ou `gh`. Antes de abrir uma issue, procure pelo número informado e por títulos ou sintomas equivalentes. Se já existir uma issue para o mesmo trabalho, use-a. Ao abrir uma nova, registre contexto, escopo e critérios verificáveis. Guarde o número e o link retornados.
2. Atualize a issue em marcos úteis, como uma decisão que mudou o plano, um bloqueio, um PR aberto ou a validação final. Inclua evidência concreta e o próximo estado. Use as convenções de labels, responsáveis e status do projeto quando existirem.
3. Faça um commit por mudança coerente. Confira o diff preparado, preserve alterações fora do escopo e siga a convenção do repositório. Use um assunto claro, como `Preserva sessão ao renovar token`. Se o motivo ou as consequências exigirem contexto, explique no corpo. Use `Refs #42` para ligar o commit à issue no GitHub e verifique o hash e os arquivos incluídos.
4. No GitHub, use `Closes #42` na descrição do PR para encerrar automaticamente apenas se o PR resolver toda a issue e tiver como destino a branch padrão. Use uma referência simples para trabalho parcial ou dependente de outro PR. Quando o encerramento manual for autorizado, registre a evidência de conclusão ou o motivo real do encerramento e confira o estado final da issue.

Se uma escrita externa falhar ou a resposta for ambígua, consulte o estado remoto antes de repetir a operação. Registre o que ficou pendente quando a sessão não tiver acesso de escrita. Consulte a regra `git-team` no catálogo ativo e o [guia de vínculos do GitHub](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue).

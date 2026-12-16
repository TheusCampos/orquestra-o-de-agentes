---
name: global-orchestrator-install
description: Instalar ou atualizar a biblioteca do orquestrador em um projeto, preservando o perfil e as configurações existentes.
---

# Instalar o orquestrador em um projeto

Quando o usuário pedir instalação ou atualização, confirme a pasta de destino e use o comando de terminal na raiz dela. O instalador usa `office` em projetos novos e preserva o perfil de projetos já sincronizados.

```sh
uvx --from git+https://github.com/TheusCampos/orquestra-o-de-agentes.git@main orquestrador install .
```

Use um SHA ou uma tag no lugar de `main` quando o usuário precisar de uma versão reproduzível. Em um checkout local da biblioteca, uma versão em desenvolvimento pode executar `python -m agentlib install <projeto>`. Use `--profile` apenas quando o projeto ainda não tiver uma instalação e o usuário quiser um perfil específico.

Se houver colisão com arquivos locais, mostre os caminhos que o instalador recusou. Após o sucesso, confira `.agent-library/manifest.json`, o perfil ativo e os diretórios de agentes e skills. A descoberta pelo cliente pode exigir uma nova sessão. Ferramentas de colaboração, pesquisa e conectores dependem do runtime e das permissões do projeto.

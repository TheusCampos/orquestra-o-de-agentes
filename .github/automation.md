# Automações do repositório

- **CI Required** reúne a validação do catálogo e os testes da matriz Python. Use esse nome na proteção da branch padrão para exigir que a matriz inteira passe antes do merge.
- **Dependabot** verifica as referências dos GitHub Actions semanalmente. Agrupa atualizações menores e de correção em um PR e mantém novas versões principais separadas. O limite é de três PRs de atualização de versão abertos.
- **SQLite Restore Drill** roda às segundas-feiras, às 12h23 UTC, e pode ser disparado em Actions. O teste cria dados sintéticos, faz o backup, remove a origem temporária e restaura em outro diretório. Confere a integridade, os eventos e uma consulta pelo módulo de memória. Para um banco real, execute um ensaio separado com o backup e os objetivos de recuperação daquele ambiente.

Para executar o ensaio localmente, use `python -m unittest discover -s tests -p test_sqlite_restore.py -v` na raiz.

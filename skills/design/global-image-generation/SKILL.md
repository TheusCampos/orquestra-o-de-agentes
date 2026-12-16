---
name: global-image-generation
description: Criar ou editar imagens para produtos digitais com briefing visual, escolha consciente da ferramenta, consistencia de marca, formatos de entrega e validacao no contexto final. Usar em ilustracoes, hero images, concept art, texturas, icones rasterizados e edicao generativa.
---

# global-image-generation

## Contrato visual
Defina antes de gerar: objetivo, publico, local de uso, proporcao, resolucao minima, direcao de arte, elementos obrigatorios, elementos proibidos e restricoes de marca. Para edicao, preserve explicitamente o que nao pode mudar. Separe texto que deve estar na imagem de texto que deve permanecer em HTML ou na camada de interface.

Use a ferramenta de imagem realmente disponivel no runtime. Codex, Gemini ou outro provedor sao meios de execucao; nao invente uma geracao quando nenhuma ferramenta estiver acessivel. Se a imagem de referencia nao estiver disponivel para a ferramenta, solicite o arquivo necessario em vez de reconstruir detalhes criticos por memoria.

## Geracao e selecao
1. Converta o briefing em um prompt que descreva composicao, sujeito, camera, luz, material, paleta e espaco negativo.
2. Gere poucas variacoes com uma diferenca deliberada entre elas; nao varie tudo ao mesmo tempo.
3. Selecione pela funcao no produto, nao apenas por beleza isolada. Confira leitura no recorte real, contraste com a interface e coerencia com assets vizinhos.
4. Refine a opcao escolhida preservando identidade, enquadramento e restricoes. Evite ciclos de regeneracao sem criterio observavel.
5. Para serie de assets, fixe uma biblia curta de estilo: paleta, lente, iluminacao, acabamento, nivel de detalhe e regras de exclusao.

## Preparacao para uso
Escolha formato conforme o destino: SVG para vetor editavel quando apropriado; WebP/AVIF para fotografia e arte web; PNG quando transparencia ou compatibilidade justificar. Preserve uma fonte editavel quando a ferramenta oferecer camadas ou vetor. Nao converta automaticamente uma imagem raster complexa em SVG inchado.

Defina crop por breakpoint quando uma unica composicao nao funcionar em todas as telas. Comprima sem destruir detalhes importantes e registre dimensoes, proporcao, perfil de cor e uso de transparencia. Para imagens de conteudo, forneca texto alternativo baseado na funcao; para decoracao, marque-a como decorativa na implementacao.

## Verificacao e entrega
Inspecione o arquivo em tamanho natural e no componente final. Verifique artefatos, anatomia, bordas, repeticoes, marcas indevidas, texto corrompido, contraste, crop mobile e peso do arquivo. Nao declare fidelidade de marca sem comparar com as referencias fornecidas.

Entregue prompt final, ferramenta/modelo quando conhecido, arquivos, dimensoes, formato, destino de uso e limites de licenca ou proveniencia conhecidos. Nao afirme exclusividade autoral, permissao de uso de pessoa real ou origem de dados sem evidencia.

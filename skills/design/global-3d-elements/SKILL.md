---
name: global-3d-elements
description: Projetar, gerar, otimizar e integrar elementos 3D em sites e aplicativos, incluindo modelos, cenas, materiais, iluminacao e interacao. Usar quando o pedido mencionar 3D, Three.js, WebGL, React Three Fiber, GLTF, GLB, concept art para 3D ou assets tridimensionais.
---

# global-3d-elements

## Escolha do meio
Confirme primeiro se 3D melhora compreensao, exploracao ou identidade. Para profundidade apenas decorativa, considere imagem, video curto ou SVG antes de adicionar runtime 3D. Quando 3D for adequado, defina plataforma, enquadramento, interacao, qualidade alvo, dispositivos prioritarios e fallback.

Escolha a rota conforme o artefato:
- Geometria simples, grafico ou efeito procedural: gere por codigo na stack existente.
- Objeto editavel ou reutilizavel: produza GLB/GLTF com escala, origem, nomes e materiais consistentes.
- Cena rica guiada por arte: crie primeiro concept art com global-image-generation e traduza apenas os detalhes que sobrevivem no enquadramento final.
- Forma organica complexa: use ferramenta de modelagem ou geracao 3D disponivel e planeje limpeza de malha; nao prometa fidelidade a partir de texto quando a referencia visual for essencial.

## Contrato do asset
Registre unidades e escala, orientacao dos eixos, origem/pivo, limite de triangulos, materiais, texturas, animacoes, estados, licenca e formato de exportacao. Para web, prefira GLB/GLTF e texturas dimensionadas ao uso. Comprima geometria e texturas somente quando o pipeline do projeto conseguir decodifica-las.

Separe asset, cena e integracao. O asset nao deve embutir luzes, cameras ou fundos que impeçam reutilizacao, salvo quando isso fizer parte do contrato. Nomeie nos e bones que a aplicacao precisa controlar.

## Integracao
Use a biblioteca ja adotada pelo projeto; nao adicione Three.js ou React Three Fiber por reflexo. Carregue a cena sob demanda quando estiver fora da primeira dobra. Defina camera, iluminacao e materiais pelo contexto real. Limite pixel ratio, sombras, draw calls, pos-processamento e atualizacoes por frame de acordo com o dispositivo alvo.

Interacoes precisam funcionar com ponteiro, toque e teclado quando controlam conteudo. Respeite `prefers-reduced-motion`, pausa fora da viewport e perda de foco. Ofereca poster ou representacao 2D quando WebGL falhar, o dispositivo for limitado ou movimento reduzido exigir uma experiencia mais calma.

## Verificacao
Meça tamanho transferido, tempo de carregamento, uso de memoria/GPU quando a ferramenta permitir e estabilidade de frames nos dispositivos prioritarios. Verifique enquadramento, escala, recorte, iluminacao, materiais, resize, navegacao e descarte de recursos. Build aprovado nao comprova qualidade da cena.

Entregue arquivos fonte/exportados, versao do contrato, dependencias, controles expostos, fallback, evidencias visuais e limites nao verificados. Se o asset veio de geracao, registre a ferramenta e qualquer incerteza de licenca ou topologia.

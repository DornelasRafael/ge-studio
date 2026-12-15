# GLB e FBX

- **GLB é o formato de execução** (Remotion e HyperFrames carregam GLB). FBX é só para importar/editar.
- FBX recebido → `inspecionar_fbx.py x.fbx` para inspecionar (validado). A conversão `--salvar-glb` passa pelo Blender e **pode mudar escala, eixos e pose de repouso** (no teste de ida e volta GLB→FBX→GLB o modelo voltou com escala/eixos trocados): use o GLB convertido como personagem inteiro (modelo + clipes juntos), nunca misture clipes convertidos com um esqueleto original, e confira uma prévia. Do Meshy, baixe sempre em GLB.
- Convenções glTF: metros, +Y para cima, frente +Z. Modelo fora disso → corrija pelo contrato (`scale`, `rotation`) e anote em `escala.fator_para_metros` / `orientacao` no manifesto; não reexporte à toa.
- Caixa do inspetor é da pose de repouso, aproximada (malhas com skin ignoram a transformação do nó).
- Origem "nos pes" é a ideal (o personagem pisa em y=0). Se for "no centro", compense em `position[1]`.
- Leia GLB só pelos scripts. Não abra binário como texto nem imprima listas inteiras (`--ossos` só quando precisar).
- Movimentos em GLB separados (sem malha ou com a mesma malha) entram como `clipesExtras`; precisam do mesmo esqueleto (`compat_esqueletos.py`).

# Rigging

- Já tem esqueleto? `inspecionar_glb.py` → `esqueleto.tipo` e `pronto_para_animar`. Se sim, **reutilize**; não refaça.
- Meshy `meshy_rig` (5 créditos): só **humanoide** (bípede), modelo texturizado, ≤ 300 mil faces, GLB virado para +Z, de preferência T-pose. `input_task_id` = tarefa do modelo (não precisa subir arquivo). `height_meters` ajuda a escala.
- O rig devolve: modelo com esqueleto + andar + correr (grátis), em URLs. Baixe na hora:
  - `02-biblioteca/personagens/<id>/<id>_rig_v01.glb` (modelo com rig)
  - `02-biblioteca/movimentos/clips/meshy-biped/walk.glb`, `run.glb` (se ainda não existirem: são do mesmo esqueleto para todos os personagens do Meshy)
- Depois: `inspecionar_glb.py` no rig → anote `rig.tipo`, `osso_raiz`, `ossos`, `esqueleto: "meshy-biped"` no manifesto; `personagens.py verificar <id>`.
- Validar: prévia de 3 quadros (parado, andar, braço levantado) procurando dobras erradas, pele "esticando" e pés atravessando o chão.
- Não humanoide (animal, objeto): o Meshy não faz rig. Opções: animação por transformação (posição/rotação/escala no contrato), morph targets do próprio arquivo, ou rig manual em ferramenta externa (fora desta skill por enquanto).
- O rig do Meshy **não tem rosto** (sem mandíbula, olhos ou blendshapes): ver `facial-animation.md`.

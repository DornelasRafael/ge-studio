# Do desenho ao 3D (texto, imagem, turnaround, model sheet)

## 0. Antes de tudo
`personagens.py procurar <nome>` — se existir e estiver `aprovado`, **não gere de novo**.

## 1. Analisar a entrada (sem gastar)
- Texto → sugira primeiro uma imagem de referência aprovada (text_to_image 3–12 créditos) e só depois o 3D.
- Imagem única → `image_to_3d`.
- Turnaround / model sheet (várias vistas numa folha) → **separe as vistas** em PNGs próprios (frente, lado, costas, 3/4), recortando pela grade/espaços vazios com Python (Pillow se houver, senão ffmpeg `crop`). Mesma altura e mesma linha do chão em todas; fundo liso; sem textos, setas ou medidas.
- Vistas já separadas → normalize (mesma altura e mesma linha do chão, grátis): `<python do motion-edit-yt> scripts/normalizar_vistas.py <personagem>/refs/meshy <vistas...>`.

## 2. Validar (olhe as imagens)
- Proporções iguais entre vistas (altura da cabeça, ombros, cintura, pés na mesma linha).
- Pose: **T-pose ou A-pose** ideal; braços colados ao corpo atrapalham o rig. Se a pose for ruim, avise e proponha corrigir a referência antes de gastar.
- Rosto, cores, acessórios e silhueta iguais nas vistas. Anote as diferenças.

## 3. Gerar (mostrar custo e esperar OK)
- 2 a 4 vistas: `meshy_multi_image_to_3d` com `file_paths` (frente primeiro), `ai_model: "meshy-7.1"`, `texture_model: "meshy-7"` ou `"meshy-n1"`, `pose_mode: "t-pose"` (≈ 30 créditos). Smart topology NÃO existe aqui.
- 1 vista: `meshy_image_to_3d` (`meshy-7.1` + `meshy-7` ≈ 30; ou `model_type: "smart-topology"` + `meshy-t2.5` + `target_polycount` ≈ 15 para malha leve).
- O multi-image devolve malha enorme (teste real: 1,33 milhão de triângulos, 44 MB) e o rig só aceita até 300 mil: faça `meshy_remesh` (5, `input_task_id` do modelo, `target_polycount` ~60000) e depois o rig com `input_task_id` do remesh.
- Depois: rig (5). Total típico por personagem: ≈ 40 créditos (30 + remesh 5 + rig 5).
- Baixe GLB para `02-biblioteca/personagens/<id>/<id>_v01.glb` + referências em `refs/`.

## 4. Conferir e registrar
- `inspecionar_glb.py` (triângulos, caixa, origem, texturas). Prévia de poucos quadros contra as referências: proporção, rosto, cores, identidade.
- `personagens.py novo <id> --nome ... --canal <nome>` e preencha `modelo`, `escala`, `referencias_visuais`, `meshy.tarefa_modelo`.
- Só depois do OK da pessoa: `personagens.py aprovar <id>` → a partir daí, nunca regenerar sem autorização.
- Se não ficou bom: ajuste a referência (não o prompt às cegas) e gere `v02`; nunca sobrescreva `v01`.

## Mãos e dedos (padrão desde 03/12/2026, pedido do usuário)
O rig do Meshy só tem a mão inteira, sem ossos de dedo. Para dar para criar ossos de dedo depois (`scripts/dedos.py`, ainda experimental), os dedos precisam vir **separados na malha**.
- **Texto (Text to 3D):** inclua "A-pose, open hands, spread fingers, separated fingers, clear hand topology".
- **Imagem (Image/Multi-Image to 3D):** nas vistas, a mão deve estar bem iluminada, de frente ou de lado, com os dedos claramente afastados e sem sombra escura entre eles. Peça isso nas vistas em T-pose do ChatGPT.
- **Personagem complexo:** pode gerar o corpo e uma mão detalhada separada no Meshy e uni-la ao pulso no Blender (com o OK do custo).
- **Se os dedos vierem grudados**, separe no Blender antes do rig:
  - malha densa: Sculpt Mode, máscara num dedo, Inflate negativo ou Crease no vão, Dyntopo se esticar, Smooth no fim;
  - malha leve: Edit Mode, Knife/Bisect entre os dedos, apagar as faces da ligação, fechar cada lado com F ou Grid Fill.
- Personagem que já vem com os dedos separados na malha só precisa de ossos e pesos, não da separação.

## REGRA OBRIGATÓRIA: cabeças de expressão
Ao gerar várias cabeças, mude **somente a expressão facial**. Nunca mexa em traços, cabelo ou acessórios. Gere cada expressão a partir da imagem da cabeça Neutra aprovada. O texto e a conferência estão em `references/fluxo-modular.md`.
Depois de virar 3D, as cabeças passam pela **casca única** (boné/chapéu, cabelo, orelhas e pescoço de uma doadora em todas; só o rosto muda): `references/fluxo-modular.md` → "Cabeças com casca única".

## O que pedir ao usuário para um personagem novo (padrão desde 04/12/2026)
1. **Turnaround em T-pose**: frente, lado e costas (3/4 ajuda), fundo liso, corpo inteiro, mesma escala e altura nas vistas.
2. **Mãos abertas com os dedos afastados**, bem iluminadas, sem sombra entre os dedos.
3. **Rosto neutro, boca fechada**, olhando para a frente (a Neutra é a base de todas as expressões).
4. **Acessórios simples e em cores lisas** (boné, óculos, colar): poucos detalhes pequenos, sem estampa; cabelo que não esconda os olhos.
5. Roupa sem pontas soltas (capuz, cordão, cachecol longo) se possível: atrapalham o rig e as juntas de brinquedo.
Custos de referência (mostrar e esperar OK): corpo multi-image 30 + remesh 5 + rig 5; cada expressão ≈ imagem 6–12 + 3D 30.

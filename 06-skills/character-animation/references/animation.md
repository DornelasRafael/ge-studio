# Movimentos: biblioteca, reaproveitamento e núcleo

## Ids padronizados
Use os ids do `catalogo.json` (ex.: idle, walk, run, jump, wave, talk, think, celebrate, point_left, thumbs_up, sit, stand_up, turn_left). O manifesto de cada personagem liga id → clipe real: `"movimentos": {"wave": {"clipe": "Wave"}, "walk": {"clipe": "Walking", "no_lugar": true}}`. Nunca chame um clipe pelo nome que você imagina: confira em `personagens.py verificar <id>`.

## Ordem para conseguir um movimento (para no primeiro que der)
1. Clipe do próprio personagem (`clipes_sem_id` do verificar → mapear).
2. Biblioteca local: `movimentos.py buscar <termo>` com `status: local` e o mesmo `esqueleto`.
3. Outro personagem/arquivo: `compat_esqueletos.py origem destino` → `direto` (usar), `renomear` (`renomearClipe(clipe, mapa)`), `retarget` (SkeletonUtils.retargetClip, conferir prévia), `incompativel`.
4. Preset do Meshy: `movimentos.py faltando a,b,c` → custo (3/movimento, até 10 por `meshy_animate` num arquivo) → OK → `meshy_animate { rig_task_id, action_ids:[...] }` → baixar → `movimentos.py registrar <id> --arquivo clips/meshy-biped/<arquivo>.glb --clipe <nome> --esqueleto meshy-biped --fonte meshy_preset --action_id N`.
5. `meshy_text_to_motion` (10 prime / 3 swift, + 3 do animate) para o que não tem preset.
6. Procedural: `articulacoes` no contrato (giros de ossos com entrada/saída suave) — bom para apontar, inclinar a cabeça, olhar.

Obter cada movimento **uma vez** no esqueleto `meshy-biped`: serve para todo personagem com rig do Meshy (via `clipesExtras`). Rode `movimentos.py duplicados` depois de registrar.

## Núcleo (`templates/nucleo/personagem.js`)
`criarPersonagem(gltf, manifesto, {clonar, clipesExtras})` → `{ raiz, poseEm(t, roteiro), clipes(), morphs(), liberar() }`.
- `poseEm(t)` é função pura de t: volta à pose de repouso, define tempo e peso de cada ação, `mixer.update(0)` e regrava tudo (`forcarGravacao`: o three pula valores "iguais ao anterior"). Testado: mesmo quadro = mesma pose em qualquer ordem.
- Transição: peso suave (smoothstep) entre o bloco anterior e o atual durante `transition`.
- `loop: true` repete; `loop: N` repete N vezes e segura; `false` toca uma vez e segura o último quadro.
- `"pausa"` congela o movimento anterior onde ele estava.
- `camadas`: um movimento só em alguns ossos (ex.: acenar andando) com `ossos:[...]` ou `a_partir_de:"Spine"`.
- `articulacoes`: giro extra de um osso em graus.
- Andar pelo cenário: `position` → `to` no bloco, `face_direction: true` vira o corpo; use clipes `no_lugar` (o núcleo tira o X/Z do quadril com `"no_lugar": true` no manifesto) para não andar em dobro.
- Vários do mesmo modelo: `clonar: true` (SkeletonUtils.clone).
- Nunca use `crossFadeTo`, `fadeIn`, `warp`, `mixer.update(delta)` nem relógio.

## Cuidados testados
- Nomes de ossos: o GLTFLoader tira `. : / [ ]` dos nomes (`Shoulder.R` → `ShoulderR`). O núcleo aceita os dois em `ossos`, `articulacoes`, `fala.osso` e mapas.
- Mesmo esqueleto do Meshy em personagens de proporções diferentes: os giros servem, mas o quadril pode flutuar ou afundar (altura de perna diferente). Confira 1 quadro com os pés; ajuste `position[1]` do bloco. (Ainda não testado com personagens reais do Meshy.)
- Retarget entre esqueletos diferentes (`SkeletonUtils.retargetClip`): previsto, ainda não testado.

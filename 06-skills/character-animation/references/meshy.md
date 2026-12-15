# Meshy (MCP local `meshy`, @meshy-ai/meshy-mcp-server)

Instalado no escopo do usuário (`claude mcp add -s user meshy ...`). A chave fica só na configuração do MCP: **nunca peça, leia ou mostre a chave**. Se as ferramentas `mcp__meshy__*` não aparecerem, peça para fechar e abrir o Claude Code.

## Custos (créditos; conferir em https://docs.meshy.ai/en/api/pricing)
| Ferramenta | Créditos |
|---|---|
| check_balance, list_animations, get_task_status, list_tasks/models, download_model | 0 |
| text_to_3d prévia | 20 (meshy-7.1/6) · 5 (meshy-6-lite, meshy-t2, meshy-t2.5) |
| text_to_3d_refine (textura) / retexture | 10 (15 em 8K) |
| image_to_3d / multi_image_to_3d | 20 malha, 30 com textura (meshy-7.1); 5/15 (meshy-t2.5, meshy-6-lite) |
| rig | 5 (inclui andar + correr grátis) |
| animate | 3 por movimento (até 10 por chamada, num arquivo só) |
| text_to_motion | 10 (prime, FBX) · 3 (swift, BVH) + 3 do animate |
| remesh / uv_unwrap | 5 · convert / resize 1 |
| text_to_image / image_to_image | 3 a 12 |

Antes de gastar: diga o que vai gerar, qual modelo e quanto custa, e espere o OK.

## Modelos por uso (parâmetros conferidos nos schemas em 03/12/2026)
- **Turnaround / várias vistas (2 a 4):** `meshy_multi_image_to_3d` com `file_paths` (frente primeiro), `ai_model: "meshy-7.1"`, `texture_model: "meshy-7"` (ou `meshy-n1`, que pinta a partir das próprias vistas), `pose_mode: "t-pose"`. ≈ 30 créditos. **Sem smart topology aqui**; malha mais leve só com `should_remesh: true` + `target_polycount`.
- **Uma imagem:** `meshy_image_to_3d` com `file_path`; para malha limpa e leve: `model_type: "smart-topology"`, `ai_model: "meshy-t2.5"`, `target_polycount` 15–30 mil, `texture_model: "meshy-n1"` (≈ 15 créditos); qualidade máxima: `meshy-7.1` + `meshy-7` (≈ 30).
- `pose_mode` existe nos dois: use `"t-pose"` quando for fazer rig.
- Rascunho barato: `meshy-6-lite` (≈ 15 com textura).
- Arquivos locais vão por `file_path(s)` (caminho absoluto; o servidor codifica; nunca base64 à mão).

## Fluxo seguro
1. Criar tarefa → `get_task_status` (espera) → `download_model` com `save_to` ABSOLUTO em `02-biblioteca/personagens/<id>/` (GLB; FBX só se pedirem).
2. Anote no manifesto: `meshy.tarefa_modelo`, `tarefa_rig`, `expira_em` (3 dias).
3. Rig e animate **não salvam arquivo**: o download devolve URLs → baixe na hora com `curl -o` para a pasta do personagem (rig) ou `02-biblioteca/movimentos/clips/meshy-biped/` (movimentos).
4. **Movimentos precisam do rig vivo:** `meshy_animate` usa o `rig_task_id`, que expira em 3 dias. Faça os lotes de movimentos (até 10 por chamada) dentro desse prazo, ou será preciso pagar um rig novo (5).
5. Timeout/erro 5xx num create: **não repita**; procure a tarefa em `list_tasks` (pode ter sido cobrada).

## Movimentos prontos
`meshy_presets.json` (678 itens, consulta grátis feita em 03/12/2026) evita chamar `list_animations` de novo. Procure com `python scripts/movimentos.py meshy <termo>`. Só atualize o cache se um id não for encontrado (o catálogo do Meshy cresce). Ids terminados em `_inplace` são a versão que anda no lugar (melhor para vídeo: o deslocamento vem do contrato).

## Redundância
O Blender MCP também gera 3D com Meshy (`generate_3d`), mas não faz rig nem animação: use o MCP `meshy` para personagens. Não instale o servidor remoto do Meshy junto.

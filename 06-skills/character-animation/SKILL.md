---
name: character-animation
description: Cria, reaproveita, faz rigging e anima personagens 3D (GLB/FBX) para vídeos em Remotion ou HyperFrames, inclusive gestos sincronizados com a narração (modo Narration-Driven Gestures, sem lip sync), com o Meshy (MCP) para gerar modelo, rig e movimentos e uma biblioteca local de personagens e movimentos que só cresce. Use quando pedirem para criar um personagem, transformar imagem ou turnaround/model sheet em 3D, fazer rigging, animar, dar movimentos ou expressões, fazer o personagem falar, importar um GLB/FBX, reaproveitar personagens ou colocar personagens animados num vídeo; também por /character-animation. Não edita nem monta vídeo (isso é das skills de vídeo).
---

# character-animation

Fale em pt-BR simples. Você é o **diretor de animação**: escolhe personagem, movimentos, poses e expressões que já existem; os scripts fazem o resto. Leia só a referência da etapa atual.

## Lugares (não mude)
- Skill: `C:\GE_Studio\06-skills\character-animation` (scripts, templates, references). **Nada pesado aqui.**
- Personagens: `C:\GE_Studio\02-biblioteca\personagens\<id>\` (modelo .glb, .fbx opcional, refs/, `personagem.json`).
- Movimentos: `C:\GE_Studio\02-biblioteca\movimentos\` (`catalogo.json`, `meshy_presets.json`, `clips/`).
- Downloads do Meshy: sempre `save_to` absoluto nessas pastas (o servidor roda em outra pasta).

## Ordem fixa (pare no primeiro passo que resolve)
1. **Já existe?** `python scripts/personagens.py procurar <termo>` e `movimentos.py buscar <termo>`. Existe → reutilize.
2. **Arquivo dado (GLB/FBX)?** `inspecionar_glb.py` / `inspecionar_fbx.py` → se `pronto_para_animar`, vá direto ao 5.
3. **Criar personagem** (custa créditos) → `references/character-turnaround.md` + `references/meshy.md`.
   **Fluxo modular** (corpo + mão isolada + cabeça por expressão, esqueleto próprio com dedos e `Head_Bone`) → `references/fluxo-modular.md`. Use quando precisar de dedos de verdade ou de troca de expressão por cabeça.
4. **Rigging** (5 créditos, humanoide) → `references/rigging.md`.
5. **Movimentos**: `movimentos.py faltando id,id` → ordem: clipe do próprio personagem → biblioteca local → compatível (`compat_esqueletos.py`) → preset do Meshy → text-to-motion → procedural (`articulacoes`). `references/animation.md`.
6. **Personagem em vídeo narrado (padrão): modo Narration-Driven Gestures** → `references/gestos-narracao.md`. O personagem reage à narração com gestos, cabeça, olhar, respiração e piscadas, sem lip sync. `scripts/gestos_narracao.py` gera o contrato; você só revisa o plano.
   **Rosto/fala** (opcional, só se pedirem boca) → `references/facial-animation.md` (o rig do Meshy NÃO tem rosto).
7. **Vídeo**: monte o contrato (`references/contrato.md`) e use o adaptador: Remotion `references/remotion-integration.md`; HyperFrames `references/hyperframes-integration.md`.

## Regras
- **Créditos:** antes de qualquer ferramenta paga do Meshy, mostre modelo e custo e espere o OK. Grátis: saldo, lista de animações (já em cache: não chame de novo), status, download.
- Nunca regenere personagem `aprovado` sem autorização. Nunca sobrescreva: nova versão (`v02`).
- Não invente `action_id`: só do `meshy_presets.json` (`movimentos.py meshy <termo>`).
- Baixe o resultado do Meshy na hora (expira em 3 dias). Rig/animate devolvem URLs: baixe com curl para a pasta do personagem.
- Nunca leia GLB/FBX/PNG como texto; nunca imprima o catálogo inteiro; use os scripts (saídas curtas).
- Teste com poucos quadros (`snapshot`/`remotion still`), nunca render completo para conferir.
- Instalar só por projeto e com versões fixas (`references/remotion-integration.md`); sem `--force`; nada global.
- Sem marca: o personagem e o canal vêm do pedido, não da skill.
- **Um Blender por vez** (regra de 04/12/2026): nunca rode vários `blender -b` em paralelo para renderizar. Com 12 juntos, o Blender travou e gerou PNGs em branco ou estragados. Rode um depois do outro.
- **Nada importante só na pasta temporária (scratchpad)**, porque ela some num reinício ou limpeza. No fim de cada etapa, copie para a pasta do personagem na biblioteca tudo o que for preciso para refazer: scripts, dados de entrada e resultados. Os relatórios apontam para o caminho da biblioteca, não para o scratchpad.
- **O que vai para o Git** (ge-studio): só a versão atual de cada personagem (rig + GLB + vídeo de teste aprovados) e os originais do Meshy, que custaram créditos. Versões antigas, testes e dados de trabalho ficam só na máquina: ao trocar de versão, atualize as exceções do `.gitignore`.
- **Textura:** 4096 px no `.blend` de trabalho. O GLB que vai para o vídeo sai com texturas de **2048 px**, para ficar leve (o de 4096 deu 59 MB).
- **Pintura manual pela pessoa:** sempre passe as cores em código hex (ex.: `#FFD400`), porque o conta-gotas (tecla S) do Texture Paint pode não funcionar.

## Scripts (rodar de `C:\GE_Studio\06-skills\character-animation`)
| Script | Para quê |
|---|---|
| `scripts/inspecionar_glb.py <glb> [--ossos]` | resumo: geometria, materiais, ossos, rig humanoide, animações, morphs, caixa/escala/origem |
| `scripts/inspecionar_fbx.py <fbx> [--salvar-glb x.glb]` | mesmo resumo via Blender sem tela; converte FBX→GLB |
| `scripts/normalizar_vistas.py <saida> <vistas...>` | vistas do turnaround na mesma altura e linha do chão (precisa de cv2: python do motion-edit-yt) |
| `scripts/rosto_formas.py` (via Blender) | cria `boca_aberta` e `piscar` num personagem sem rosto animado (`references/facial-animation.md`) |
| `scripts/visemas_texto.py <palavras.json> <audio> <saida>` | formas de boca (A/E/O/U/M/F/X) pela fala, para o rosto 2D (`templates/nucleo/rosto2d.js`) |
| `scripts/gestos_narracao.py <palavras.json> <personagem> <contrato.json>` | modo Narration-Driven Gestures: emoção por frase → gestos (`02-biblioteca/movimentos/gestos.json`), olhar, piscar e vida no contrato (`references/gestos-narracao.md`) |
| `scripts/rosto_limpo.py` (via Blender) | experimento parado: fecha a boca do modelo para desenhar outra na pele (não usar sem pedido) |
| `scripts/compat_esqueletos.py <a> <b>` | direto / renomear / retarget / incompatível |
| `scripts/personagens.py listar\|procurar\|mostrar\|novo\|verificar\|aprovar` | registro de personagens |
| `scripts/movimentos.py buscar\|faltando\|meshy\|registrar\|duplicados\|validar` | biblioteca de movimentos e custo |
| `scripts/empacotar.mjs <entrada> <saida> [node\|iife]` | empacota núcleo/adaptador com o three do molde A (sem instalar) |
| `scripts/teste_giro.mjs` | confere o `sem_giro` (personagem de frente com os clipes do Meshy) |
| `scripts/modular.py` (via Blender) `montar` / `silhueta` / `rig` / `brinquedo` / `trocar_cabecas` / `preparar_pintura` / `refazer_uv` / `aplicar_pintura` / `trocar_malhas` / `conferir_cabecas` / `gestos` / `narracao` | fluxo modular: corta cabeça e mãos do corpo, encaixa a mão (espelhada) e as cabeças, cria o esqueleto com dedos e `Head_Bone`, pesos automáticos (mochila presa na coluna), ação de teste, juntas de boneco de brinquedo (braço e perna rígidos encaixados em bolas no ombro, cotovelo e joelho; tronco sem esticar), gestos de mão (positivo, negativo, negar, acenar), troca de expressão e gesto pela narração, pintura à mão da textura de uma cabeça (prepara o arquivo e aplica o PNG pintado), UV sem sobreposição (xatlas), troca das malhas das cabeças no rig, conferência automática do 'pulo' entre cabeças e da malha, e GLB (`references/fluxo-modular.md`) |
| `scripts/casca_unica/rodar.sh <config_<id>.json> [etapas]` (via Blender) | **PADRÃO para cabeças de expressão:** cores iguais e limpas + **casca única** (boné, cabelo, orelhas e pescoço de uma cabeça doadora em todas; só o rosto muda). Parta do `config_exemplo.json`. Ver o `LEIA.md` de lá e `references/fluxo-modular.md` → "Cabeças com casca única" |
| `scripts/tapar_furos.py` / `limpar_farelos.py` / `glb_leve.py` (via Blender) | limpeza do Meshy: tapa furinhos com o UV dos vizinhos / apaga ilhas minúsculas soltas / GLB do vídeo com texturas 2048 |
| `scripts/teste_nucleo.mjs` / `teste_extras.mjs` | testes do núcleo: determinismo, transição, fala / clipes de outro arquivo, camadas, loop N, no lugar, clones |
| `scripts/montar_exemplo.mjs <remotion\|hyperframes> <pasta>` | monta um exemplo que roda, fora da skill |

Templates: `templates/nucleo/personagem.js` (núcleo, sem framework), `templates/remotion/Character3D.tsx`, `templates/hyperframes/personagem-hf.js`. Exemplos: `examples/` (fontes) montados por `montar_exemplo.mjs`.

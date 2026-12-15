# Conferência 2 — relatórios 07, 08, 09, 10 e 12

Conferente S2 · 01/12/2026 · formato de `MODELO-CONFERENCIA.md`, adaptado de 3 para 5 relatórios (cabeçalho, tabela de veredito e seção final de contradições entre os 5).

**Declaração de interesse.** O mesmo agente (S2) escreveu o complemento `relatorios/14-complemento-09-11-12.md`, que acrescenta fichas a 09 e 12. Os relatórios 09 e 12 foram conferidos como estavam, sem contar o 14. Onde o 14 encontrou algo que muda um desses relatórios, isso aparece marcado "(visto no 14)".

**Método (repetível).**
- Escrevi um amostrador em `scratchpad/work/sampler.py` (só lê; não roda código dos materiais). Ele extrai toda citação `arquivo:linha` de cada relatório, prefere linhas com número, pega uma amostra espaçada de ~34 e resolve o caminho por sufixo nos repositórios.
- Abri cada trecho e, quando a afirmação tinha número, rodei `sed`/`grep` para confirmar o valor exato. Caminhos que não resolviam foram buscados com `find`.
- Mapa relatório → repositório: 07 = OpenMontage (governança), video-shotcraft, explainroo, huashu-motion, take-one, video-director (+ rossark e ClaudeAnimationBase não estudados); 08 = open-design (vídeo/motion), taste-skill, awesome-opus5-5-videos, opus-video-prompts, earshot, librosa, mcp-for-blender, after-effects-mcp; 09 = remotion; 10 = OpenMontage (execução); 12 = impeccable.
- A cópia de `OpenMontage`, `open-design` e `remotion` mostrou "unable to checkout working tree" no `_clone.log` (caminhos longos no Windows). Conferi: `git ls-files` e `find` dão o mesmo número de arquivos (OpenMontage 2285, open-design 14312, remotion 14930) e um arquivo que falhou (`asphalt-031.png`) existe. Ou seja, os clones estão completos e os relatórios não precisavam avisar nada.
- **Fórmula da nota de confiança (a mesma nos 5):** `nota = 10 × (CONFIRMADO + 0,5 × IMPRECISO) / total de provas`, menos 1 ponto por cada ERRADO em afirmação de licença ou de lógica de escolha de estilo, menos 0,5 por omissão material numa tabela de licenças.

## Veredito rápido

| Relatório | Cobertura (ok/falhas) | Provas: conf./impr./errado/sem prova | Nota (0–10) | Usar como? |
|---|---|---|---|---|
| 07 repos de sistemas de vídeo com IA | ok nos 6 repositórios lidos; 2 repositórios inteiros ficaram de fora (declarado) e a tabela de licenças do OpenMontage esqueceu o Remotion | 32 / 5 / 0 / 0 (de 37) | **8,8** | fonte principal da lógica de escolha do OpenMontage; corrigir 5 linhas e a licença |
| 08 design, prompts, áudio, MCP | ok; escopo bem delimitado e passado ao agente 11 | 27 / 6 / 0 / 0 (de 33) | **8,6** | confiável; corrigir as linhas citadas e completar a licença do open-design |
| 09 Remotion em profundidade | ok; muito amplo, o não lido está listado | 31 / 2 / 0 / 1 (de 34) | **9,4** | confiável; matéria-prima de números de animação |
| 10 OpenMontage, execução | ok nas 8 pastas; 5 ferramentas relevantes sem menção | 24 / 4 / 0 / 0 (de 28) | **9,3** | confiável; usar com a correção de 4 linhas |
| 12 impeccable em profundidade | ok; o não lido está na lista FALTOU LER | 30 / 1 / 1 / 0 (de 32) | **8,5** | confiável, com UMA correção importante (linha 790, tema acrescentado) |

---

## Relatório 07

### Cobertura
- Repositórios prometidos: OM, VS, EX, HM, T1, VD, RM, CAB (`07:6-14`). Estudados: OM (governança), VD, VS, EX, T1; HM parcial. **RM e CAB inteiros não estudados**, por ordem do coordenador (declarado em `07:7.4`).
- Três pastas "fora/amostra" que olhei por conteúdo:
  1. `rossark0__rossark-motion-skill/` (26 arquivos). `SKILL.md:3-6`: método para "trazer qualquer coisa desenhada à vida" com movimento calmo, nascido de arte de onboarding de app ("NO TELEPORTING"). Importante para as famílias C/G/M. Motivo declarado (ordem de parada), razoável, mas é a maior lacuna.
  2. `JohnHeibel__ClaudeAnimationBase/` (18 arquivos). `README.md:3`: kit para animar um personagem em p5.js + p5.brush (cheio de `ANIMATION_GUIDE.md`). p5 roda no HyperFrames (modelo do relatório), então é utilizável de imediato.
  3. `vincentsch__explainroo/docs/` (19 docs "só títulos"). `transparent-video.md:1-8` descreve render com canal alfa (ProRes 4444 em `.mov` e VP9 em `.webm`); `product-demos.md` (24 KB) descreve gravar o app real com clique e zoom. Ambos importam para a família N e para overlays.
- Motivo geral ("repetem o padrão já lido", `07:126`) é razoável para os 120 diretores de etapa de pipelines secundários.

### Provas conferidas (37)
| # | Afirmação (relatório linha) | Evidência citada | Marca | O que o material diz |
|---|---|---|---|---|
| 1 | Skills HyperFrames vendored v0.7.17 (135) | `OM/skills/INDEX.md:89` | CONFIRMADO | linha 89: "Vendored at v0.7.17 (2026-06-27)" |
| 2 | Tabela "melhor para" dos 21 estilos do take-one (240) | `T1/SKILL.md:111-133` | CONFIRMADO | a tabela "Style / File / Best for" está em 124-133 |
| 3 | "45 s pedem ~110 palavras; 90 s ~225" (337) | `OM/PROMPT_GALLERY.md:217` | CONFIRMADO | idem, texto exato |
| 4 | Custo "grátis a US$ 3; 5–10 a 20–30 min" (348) | `PROMPT_GALLERY.md:33,179` | IMPRECISO | `:33` = "$0, 5-10 minutes"; `:179` = "20-30 minutes, ~$2.00"; o "$1-$3" é de `:161` |
| 5 | Cenas de 4–7 s (388) | `animation/scene-director.md:53` | CONFIRMADO | "4-7 seconds per scene" |
| 6 | 1–2 personagens é o "ponto doce" (414) | `character-design-director.md:20-23` | CONFIRMADO | `:20` "One or two characters is the MVP sweet spot" |
| 7 | Compose usa Playwright para QA (419) | `character-animation/compose-director.md:33-44` | CONFIRMADO | `:33` "Browser QA ... When Playwright is available" |
| 8 | `--workers 1` com mais de 5 vídeos (471) | `core/hyperframes.md:405-409` | CONFIRMADO | `:405-409` ">5 background video elements ... --workers 1" |
| 9 | 2–3 buscas por vaga, ≥2 vagas hero (488) | `documentary-montage.yaml:76-78` | CONFIRMADO | linhas 77-78 |
| 10 | Música sai nos últimos 3–5 s (495) | `edit-director.md:128-135` | CONFIRMADO | `:134-135` "Tail fade ... last 3-5s" |
| 11 | `framework-smoke` é teste de 2 etapas (543) | `framework-smoke.yaml:1-25` | CONFIRMADO | etapas `research` e `script` (linhas 8 e 16) |
| 12 | flat-motion-graphics: `#7C3AED/#EC4899/#06B6D4/#0F172A`, `spring(1,80,10)` (551) | `styles/flat-motion-graphics.yaml:1-104` | CONFIRMADO | cores em 10-12 e 43 |
| 13 | sky-spectrum: `#3B8BEB/#F5A623/#8B5CF6/#0B1D3A` (554) | `custom/sky-spectrum.yaml:29-34` | IMPRECISO | cores corretas, mas estão em 96-101; `29-34` é só o bloco `identity` |
| 14 | anime-ghibli: `images_per_scene: 2` (584) | `anime-ghibli.yaml:79-84` | CONFIRMADO | `:80` |
| 15 | Trilha "sintetizada a partir da timeline" (699) | `VD/video-director/SKILL.md:71` | CONFIRMADO | "A score synthesized from the timeline" |
| 16 | "1 ideia: um assunto, uma afirmação, uma virada" (798) | `VD/.../SKILL.md:15` | CONFIRMADO | linha 15 |
| 17 | `qa_video.py` mede gancho, flashes, LUFS... (812) | `VD/.../scripts/qa_video.py:1-32` | CONFIRMADO | docstring "Post-render QA ... measure what you can't watch or hear" (lista longa não conferida item a item) |
| 18 | Modelos TREATMENT/FACTS em `briefs.md` (818) | `briefs.md:18-128` | CONFIRMADO | `:18` "1. TREATMENT.md" |
| 19 | Pipeline de 8 etapas (838) | `VS/references/pipeline.md:1-306` | CONFIRMADO | `:1-3` "八阶段制作流水线" |
| 20 | Nenhum trecho de animação passa de 3 s sem legenda (893) | `VS/references/aesthetic-rules.md:157-159` | CONFIRMADO | `:159` "超过 3 秒的无解说动画段落" |
| 21 | Modelo de 36,2 s, 10 planos, 1085 quadros (908) | `VS/template/TEMPLATE.md:1-28` | CONFIRMADO | `:6` 1085 quadros (36,2 s); tabela com 10 planos |
| 22 | 124 cartões, 150 planos (935) | `VS/README.md:134-136` | CONFIRMADO | idem |
| 23 | `product-ad`: 15–30 s, 40–70 palavras, transição `push` (997) | `EX/formats/product-ad/guide.md:3-38` | CONFIRMADO | `:3`, `:19`, `:36-37` |
| 24 | Os 7 looks do explainroo (1001) | `EX/docs/settings.md:126-134` | CONFIRMADO | paper, clean, chalk, blueprint, midnight, editorial, studio |
| 25 | Ritmo 1,15–1,3; acima de 1,4 difícil; Kokoro 0,9 (1018) | `EX/docs/sizes.md:198-211` | CONFIRMADO | idem |
| 26 | `verify`: −14 LUFS, −1 dBTP, quadros pretos, silêncio (1031) | `EX/docs/commands.md:23,83-90` | CONFIRMADO | `:88-90` |
| 27 | Modos de explicar um produto (1121) | `T1/references/directed-look.md:12-27` | CONFIRMADO | `:12` título "Ways to explain a product" |
| 28 | Crayon storybook: `#ECE8DC`, `#2B3A7E`, 1:1, 45–60 s, jitter 8–12 q/s (1155) | `T1/references/styles/crayon-storybook.md:11-35` | CONFIRMADO | `:11,12,17,32` |
| 29 | hand-drawn: traço segue a caneta, boil a cada 2–3 quadros (1241) | `HM/.../languages/hand-drawn.md:13-36` | CONFIRMADO | `:15` |
| 30 | Música −18 LUFS, ~12 LU sob a voz, master −14, picos −1,5 dBFS (1247) | `HM/.../sound.md:26,196` | CONFIRMADO | `:26` e `:196` |
| 31 | Regra Zero + "ler a skill Layer 3 antes de cada ferramenta" (1269) | `OM/AGENT_GUIDE.md:49-68` | CONFIRMADO | `:49` Rule Zero, `:53` Layer 3 |
| 32 | Entrevista de 7 perguntas (1274) | `OM/skills/meta/creative-intake.md:6-34` | CONFIRMADO | 7 itens numerados |
| 33 | Orçamento US$ 10, reserva 10%, aprovação acima de US$ 0,50 (1313) | `OM/config.yaml:9-14`; `ARCHITECTURE.md:309-336` | CONFIRMADO | `total_usd: 10.00`, `reserve_pct: 0.10`, `single_action_approval_usd: 0.50` |
| 34 | Tabela "pedido → pipeline" (3.2 A, 1339-1351) | `OM/README.md:356-368`; `AGENT_GUIDE.md:246-261` | IMPRECISO | o README (356-368) NÃO tem `character-animation`; só o AGENT_GUIDE tem. A tabela do relatório é uma seleção de 8 de 13 pipelines (faltam clip-factory, podcast-repurpose, localization-dub, avatar-spokesperson na tabela; avatar aparece só nas exclusões) |
| 35 | Campos travados `delivery_promise`, `renderer_family`, `render_runtime`, `composition_mode` (3.2 B) | `proposal_packet.schema.json:131-162` | CONFIRMADO | enums idênticos |
| 36 | `tone_mode`: "cinematic, educational, corporate, playful, raw, intimate, epic" na coluna "Valores" (3.2 B) | idem | IMPRECISO | `tone_mode` é `type: string` com a lista só na *description* (linha 148); NÃO é enum travado como os outros campos |
| 37 | Matriz de motor (3.2 C) e "a primitiva resolve em ≤20 linhas? então não traga GSAP" | `animation-runtime-selector.md:57-72, 106-116` | CONFIRMADO (matriz) / IMPRECISO (viés) | matriz: 15 linhas, transcrita fielmente (inclui "motor indisponível → escalar, nunca trocar em silêncio"). Viés `:106-116`: a pergunta é "a API primitiva do **Remotion** resolve em ≤20 linhas?"; o relatório tirou "Remotion" e a frase vira regra geral sobre GSAP. Contei a matriz como CONFIRMADA e o viés como IMPRECISO (a tabela soma 38 marcações: 32 conf., 5 impr. mais o desdobramento da linha 37; na contagem final de 37 provas fica 32/5) |

Observação de contagem: a prova 37 vale como uma prova; no veredito considerei CONFIRMADA a matriz (a que o seletor usa) e registrei o viés nas "Correções".

### Fidelidade da lógica de escolha de estilo (07 §3.2)
Transcrita **com fidelidade** nos pontos centrais: os 8 `promise_type`, os 8 `renderer_family`, os 3 `render_runtime`, os 2 `composition_mode`, a matriz de motor e a regra "nunca trocar de motor em silêncio" batem com os arquivos. Desvios: (a) a tabela A é parcial e mistura README e AGENT_GUIDE (prova 34); (b) `tone_mode` não é enum (prova 36); (c) o "viés faça simples" perdeu o sujeito Remotion (prova 37).

### Omissões importantes (≥5)
1. **Licença do Remotion para o OpenMontage.** O OpenMontage renderiza com Remotion (`remotion-composer/package.json:24` `"remotion": "^4.0.484"`; `OM/.agents/skills/remotion/SKILL.md:144-146`: "Remotion has a special license. Companies may need to obtain a license"). O relatório 07 só avisa isso na linha do video-shotcraft (`07 §7.3`), não na do OM. *Não declarado.*
2. `rossark0__rossark-motion-skill` inteiro (método de "movimento calmo", `SKILL.md:3-6`). *Declarado.*
3. `JohnHeibel__ClaudeAnimationBase` inteiro (`README.md:3`, p5.js + p5.brush). *Declarado.*
4. `explainroo/docs/transparent-video.md:1-8` (render com alfa: ProRes 4444 e VP9) e `product-demos.md` (gravar o app real com ponteiro, anéis de clique e zoom em cima das palavras da voz). *Declarado como "só títulos".*
5. Artefatos de personagem em `schemas/artifacts/`: `action_timeline`, `pose_library`, `rig_plan`, `character_design` (`ls schemas/artifacts`). O 07 cita só `script`, `scene_plan`, `edit_decisions` (`07:349`) e fala do pipeline de personagens sem esses esquemas. *Não declarado.*
6. `OM/skills/meta/voice-performance-director.md` (3,8 KB) não aparece no relatório. *Não declarado.*
7. `OM/PROMPT_GALLERY.md:161` ("Full Setup Prompts (~$1-$3)") — o custo certo está aqui, o 07 usa `:179` (prova 4). *Não declarado.*

### Contradições
- Interna: `07 §3.2 A` diz "README:356-368" para uma tabela que inclui `character-animation` (prova 34).
- Entre 07 e o material: ver provas 4, 13, 34, 36, 37.

### Licenças e custos
- OpenMontage **AGPL-3.0**: `OM/LICENSE:1-2` ("GNU AFFERO GENERAL PUBLIC LICENSE Version 3") e `OM/README.md:32,766-768`. O 07 diz AGPL e "cláusula de rede §13" (a cláusula existe no texto da AGPL-3.0; não procurei o número da seção). CONFIRMADO.
- VD MIT, EX MIT, T1 MIT, VS Apache-2.0, HM MIT com exceções (GSAP "no charge", OFL, personagem do autor): batem com os cabeçalhos citados (`VD/LICENSE:1-3`, etc.) e com `HM/THIRD_PARTY.md` (não reabri o THIRD_PARTY linha a linha).
- **Falha:** a tabela §7.3 não menciona a licença do Remotion na linha do OM (omissão 1). Custos pagos: o 07 aponta ElevenLabs, geração de imagem/vídeo por API, Freesound (nuvem grátis); correto.

### Correções obrigatórias
1. §7.3: acrescentar na linha do OM "o render usa Remotion (licença própria; empresas podem precisar de licença comercial)".
2. §3.2 A: dizer que a tabela é parcial (8 de 13 pipelines) e que `character-animation` vem só do AGENT_GUIDE; citar também `AGENT_GUIDE.md:246-261` para as linhas que faltam.
3. §3.2 B: marcar `tone_mode` como texto livre, não enum.
4. §3.2 C: reescrever o viés como "a API primitiva do Remotion resolve em ≤20 linhas? então não traga plugin do GSAP" (`animation-runtime-selector.md:106-116`).
5. Custo do OM: "US$ 1–3 no setup completo (`PROMPT_GALLERY.md:161`); ~US$ 2,00 em 20-30 min (`:179`); US$ 0 em 5-10 min (`:33`)".
6. Linha do `sky-spectrum`: citar `:96-101` para as cores.

---

## Relatório 08

### Cobertura
- Repositórios prometidos (`08:9-20`): OD (vídeo/motion), TS, AW, OVP, ES, LR, BL, AE (+ IMP, que passou ao agente 12). Todos aparecem. O recorte de OD (só vídeo e motion) foi passado ao agente 11 de forma explícita (`08:112`).
- Declarado e razoável: 643 arquivos de `AW/prompts` fora da amostra (amostra de ~20 = 3%); `ES/docs/*` grandes; `BL/addon.py` (382 KB).
- Três pastas "fora/amostra" olhadas:
  1. `OD/docs/motion-templates/catalog.json` (504 KB). **O arquivo não é citado em lugar nenhum do 08** (`grep -c catalog.json` = 0). Tem 286 referências de vídeo de produto (OpenMotion), cada uma com uma regra de movimento de uma linha (ex.: V026: "mantenha o título fixo e deixe o movimento no fundo") (visto no 14). O 08 declarou só o `README.md` do OpenMotion como não lido (`08:1264`).
  2. `BL/src/blender_mcp/guides/`: `rigging.md`, `retopology.md`, `level-design.md` (9 KB) não aparecem no 08 (`grep` = 0). `rigging.md` importa para a família B.
  3. `TS/skills/taste-skill/references/sections-library.md` (67 KB), `copy-voice.md` (12 KB), `copy-moves.md`: declarados em FALTOU LER (`08:TS`). Aceitável (são de site, não de vídeo).

### Provas conferidas (33)
| # | Afirmação (linha) | Evidência | Marca | O que o material diz |
|---|---|---|---|---|
| 1 | 8 estilos nomeados humor → paleta → ease (44) | `OD:design-templates/hyperframes/visual-styles.md:11-20` | CONFIRMADO | tabela de 8 estilos nas linhas 13-20 |
| 2 | OD: 14.312 arquivos, 562 SKILL.md (65) | medido | CONFIRMADO | `find`: 14312 arquivos, 562 `SKILL.md` |
| 3 | Licença Apache-2.0 do OD (65) | `OD:README.md:745-747` | CONFIRMADO | mas a mesma seção lista exceções MIT (ver Licenças) |
| 4 | `.jsx` incorporados ("--- applyEffect (from applyEffect.jsx)") (236) | `AE:mcp-bridge-auto.jsx:870` | CONFIRMADO | linha 870 exata |
| 5 | "sem pizza, sem multi-eixo, sem painel de 6" (292) | `OD:.../data-in-motion.md:15-19` | CONFIRMADO | linhas 15-17 |
| 6 | Registry local: `light-leak`, `grain-overlay`, `vfx-liquid-background` (`discovery.md:74,212,121`) (354) | `discovery.md` | IMPRECISO | os três nomes existem em `OM/.agents/skills/hyperframes-registry/references/discovery.md`, mas nas linhas 56, 210 e 105; as linhas do relatório não batem, e o repo OD tem outro `discovery.md` |
| 7 | motion-product-promo: remake de post de 1,14 M views (382) | `OD:plugins/_official/examples/motion-product-promo/SKILL.md:20` | CONFIRMADO | linha 20 |
| 8 | Prompt original: molas fechadas, 4 subquadros + tmix 60 fps, um quadro por batida (407) | `OVP:README.md:254-262` | CONFIRMADO | linhas 255-260 |
| 9 | kinetic-motion-designer usa a trilha do filme de referência (424) | `.../motion-kinetic-motion-designer/SKILL.md:33` | CONFIRMADO | "The demo track is the reference film's own soundtrack" |
| 10 | 8-bit-orbit: "HyperFrames real, 8,7 s, 3 cenas de no máximo 3 s" (449) | `OD:skills/8-bit-orbit-video-template/references/checklist.md:6` | IMPRECISO | a regra "3 cenas, cada hold abaixo de 3 s" está na linha 8; a linha 6 fala de `example.html`; "8,7 s" não aparece nos `.md` do template |
| 11 | "1 min, ~US$ 2" para o prompt curto (549) | `OVP:README.md:32` | CONFIRMADO | linha 32 (texto em chinês: "约 1 分钟、2 美元") |
| 12 | Windows: "python solto costuma ser o stub da Store" (576) | `ES:skills/real-sound/SKILL.md:21-23` | CONFIRMADO | linhas 22-23 |
| 13 | earshot: licença MIT; som renderizado é de quem renderizou; CLAP Apache-2.0, AST BSD-3 (597) | `ES:README.md:555-556, 564-566` | CONFIRMADO | seção "Licence" das linhas 553-567 |
| 14 | "não usar marimba/sino/piano como efeito; em nenhum dos 35 vídeos" (605) | `ES:skills/earshot/SKILL.md:198-200` | CONFIRMADO | "[measured: none in 35 videos]" |
| 15 | librosa: `beat_track` e `plp` (619) | `LR:librosa/beat.py:84-97, 322-344` | CONFIRMADO | `def beat_track(` em 84; `def plp` em 322 |
| 16 | `librosa.load(wav)` (630) | `LR:librosa/core/audio.py:70-84` | CONFIRMADO | `def load(` em 70 |
| 17 | Conferir com `librosa.clicks` (636) | `LR:docs/tutorials/01-intro/06-rhythm.py:180` | CONFIRMADO | linha 180 |
| 18 | Painel do AE lê o arquivo a cada 2.000 ms (692) | `AE:mcp-bridge-auto.jsx:1317-1338` | CONFIRMADO | `checkInterval = 2000` em 1317 |
| 19 | AE 2025+: só janela flutuante (694) | `...:1307-1309` | CONFIRMADO | linhas 1307-1308 |
| 20 | Caso Blender de 35 min e ~US$ 13 (679) | `OVP:README.md:472` | IMPRECISO | a linha da Stefan 3D (35 min) é a 473, não 472; "US$ 13" não aparece nessa linha nem em outra linha com "13" do README |
| 21 | "Pedir insumos e mostrar a grade de batidas antes de codar" (720) | `OVP:README.md:268-270, 310-312` | CONFIRMADO | `:268-270` |
| 22 | Mapa humor → estilo (736) | `OD:.../visual-styles.md:185-196` | IMPRECISO | 7 de 8 pares batem; "cultural, comida e festa → Folk Frequency": a tabela de humor diz só "Cultural, fun, consumer, festive"; "comida" vem da tabela de "melhor para" (linha 18) |
| 23 | place (café) e product → foto, cor chapada e tipografia, sem WebGL (741) | `TS:skills/taste-skill/SKILL.md:58-81, 87-103` | CONFIRMADO | tabela de classificação com "cafe ... place" |
| 24 | earshot: kit com 72 de 72 tomadas limpas (755) | `ES:docs/SFX.md:447` | CONFIRMADO | linha 447 |
| 25 | Entrada 0,4 s, saída 0,25 s (793) | `motion-principles.md:57` | CONFIRMADO | linha 57 exata |
| 26 | "no máximo 2 tweens com o mesmo ease; ≥3 eases diferentes" (786) | `motion-principles.md:7`; `SKILL.md:394` | IMPRECISO | `:7` confirma "no more than 2 independent tweens with the same ease"; a parte "≥3 eases" e `SKILL.md:394` não conferem (a linha 394 diz "Don't repeat an entrance pattern within a scene") |
| 27 | ease-in-out `cubic-bezier(0.77,0,0.175,1)` (800) | `OD:skills/animate/SKILL.md:139-141` | CONFIRMADO | linha 140 |
| 28 | Entrada de título: 700 ms por linha, 80 ms entre linhas, ≤240 ms, sobe 12 px em 520 ms, foto 1,05→1 em 1,1 s (804) | `TS:.../references/motion.md:93-101` | CONFIRMADO | todos os valores batem |
| 29 | Texto 3 s na tela precisa ser lido em 2 s (813) | `OD:.../references/typography.md:17-33` | CONFIRMADO | "3 seconds on screen = must be readable in 2" (linha 31 do arquivo) |
| 30 | Folk Frequency usa `elastic.out` e `back.out(1.6)` (843) | `visual-styles.md:155` | CONFIRMADO | linha 155 |
| 31 | "YouMind: 1,4 K favoritos" (860) | `OVP:README.md:279` | IMPRECISO | o texto "1.4K 收藏" está na linha 281 |
| 32 | 64 paletas, 19 ramos, café em 11; cafe/bakery `#ebe5e3 / #2b2622 / #0f7d45` (738) | `TS:skills/taste-skill/library/palettes.json` | CONFIRMADO | `len=64`; 11 paletas com "cafe"; paleta `rose-grey-green` com exatamente essas cores |
| 33 | 229 plugins sem SKILL.md: 143 + 45 + 40 + 1 (FALTOU LER) | `plugins/_official/*` | CONFIRMADO | design-systems 143, image-templates 45, video-templates 63 dirs − 23 com SKILL.md = 40 |

### Fidelidade da lógica de escolha de estilo (08 §3.2)
Fiel nos números e na estrutura: mapa humor → estilo de 8 itens (7/8 literais, prova 22), energia → transição, humor → tipo de transição, nicho → claro/escuro, 64 paletas por ramo e o cardápio de 15 estilos. Os desvios são pequenos (provas 10, 22, 26).

### Omissões importantes (≥5)
1. `OD/docs/motion-templates/catalog.json` (286 referências, 1,4 a 144 s, 114 em 1280x720 e 83 em 1920x1080; `catalog.json` `templates[]`). Zero menções. *Parcialmente declarado (só o README).*
2. `BL/src/blender_mcp/guides/rigging.md`, `retopology.md`, `level-design.md` (famílias B). *Não declarado.*
3. Contagem do README do OD: "151 design systems" (`README.md:268, 414-416`) contra 152 pastas medidas, e "11 HyperFrames templates + 39 Seedance prompts" (`README.md:241`) contra 18 JSON `hyperframes-*` e 40 outros em `prompt-templates/video/` (visto no 14). O 08 repete os 40 (`08:92`) mas não nota a divergência do README. *Não declarado.*
4. Exceções de licença do README do OD (`README.md:747`: `guizang-ppt` MIT, `html-ppt` MIT, `skills/web-clone` MIT). O 08 diz só "Apache-2.0" (`08:65`). *Não declarado.*
5. `OD/craft/animation-discipline.md` (limite de 3 flashes/s, mola para posição e escala, 150 ms padrão). Passado ao agente 11 (`08:112`), então não conta contra o 08; registro porque o 11 não o entregou e ficou para o 14.
6. `OD/plugins/_official/video-templates/HYPERFRAMES-ATTRIBUTIONS.md:1-12`: lista as 23 templates `frame-*` forkadas de `heygen-com/hyperframes` (Apache-2.0) e a origem `nexu-io/html-video`. O 08 cita "ATTRIBUTIONS" 4 vezes, então está coberto; não conta.

### Contradições
- Interna: nenhuma encontrada além das do item 3.
- Entre 08 e 12: ambos dizem Apache-2.0 para o impeccable e coincidem.

### Licenças e custos
- OD **Apache-2.0** com exceções MIT (README:745-747): correto no principal, incompleto nas exceções (omissão 4).
- Seedance: 36 CC-BY-4.0 + 4 Apache-2.0 nos 40 de `plugins`; no `prompt-templates` medi 36 CC-BY + 22 Apache no vídeo. Os números do 08 (`08:491`) valem para o conjunto `plugins/_official/video-templates/*` e batem com `ls`. CONFIRMADO.
- earshot MIT (+ CC0 das gravações; CLAP Apache-2.0; AST BSD-3): confere (prova 13).
- Dependências pagas e de nuvem: Seedance, Suno/Udio/Lyria, MiniMax TTS marcados no 08 como "pago e na nuvem" (`08:486`). Bem feito.

### Correções obrigatórias
1. Trocar as linhas das provas 6, 10, 20, 26, 31 pelas corretas (ou tirar a parte numérica sem prova: "8,7 s", "US$ 13", "≥3 eases").
2. `08:65`: "Apache-2.0, com exceções MIT em `guizang-ppt`, `html-ppt`, `skills/web-clone` (`README.md:747`)".
3. Incluir `docs/motion-templates/catalog.json` na lista do que não foi lido.
4. `08:736` (Folk Frequency): separar "humor" de "melhor para".

---

## Relatório 09

### Cobertura
- Prometido: Remotion (`docs/`, pacotes, templates, galerias). A seção 8 lista com precisão o que ficou de fora (160 páginas de `docs/docs`, recorder, videos, etc.).
- Três pastas "fora/amostra":
  1. `recorder/` (33 páginas): `recorder/editing/` tem `silence-removal`, `normalizing-audio`, `cutting-clips`, `b-roll`, `endcard`, `chapters`, `transitions`, `music`. Alto valor para a família L e para o `editar-video`. Declarado e priorizado "para L"; a lacuna é real mas honesta (preenchida só em parte no 14).
  2. `docs/docs/encoding.mdx` e `prores.mdx`: CRF padrão por codec (H264 18, H265 23, VP8 9, VP9 28, AV1 30; `encoding.mdx:121-161`) e ProRes 4444 com alfa (`prores.mdx:84-106`). Zero menção de "CRF" no 09. Declarado como não lido (`09:890-925`), tratado no 14.
  3. `packages/transitions/src/presentations/` (23 apresentações). O 09 cobre quase todas (`film-burn`, `clock-wipe`, `iris`...); não menciona `crosswarp` (`grep` = 0). Menor.

### Provas conferidas (34)
| # | Afirmação (linha) | Evidência | Marca | O que o material diz |
|---|---|---|---|---|
| 1 | Versão 4.0.548 (3) | `core/package.json:6` | CONFIRMADO | linha 6 |
| 2 | `damping: 200` assenta em 23 quadros a 30 fps (17) | `docs/docs/measure-spring.mdx:19-24` | CONFIRMADO | `damping: 200` ... `// => 23` |
| 3 | Defaults da mola: massa 1, damping 10, rigidez 100 (206) | `docs/docs/spring.mdx:67-89` | CONFIRMADO | idem |
| 4 | Presets `snappy 20/200` etc. (210) | `template-prompt-to-motion-graphics/src/skills/spring-physics.md:47-58` | CONFIRMADO | `:49` |
| 5 | `springTiming`: limiar padrão "corta"; recomendado 0,001 (236) | `docs/docs/transitions/timings/springtiming.mdx:79-86` | CONFIRMADO | `:81` default 0.005; `:86` recomenda 0.001 |
| 6 | `bezier(0,22,1,0,36,1)` no animated-title (261) | `template-element-library/elements/animated-title/animated-title.tsx:35` | CONFIRMADO | `Easing.bezier(0.22, 1, 0.36, 1)` |
| 7 | Recorder: cena 15, B-roll 10 (309) | `template-recorder/config/transitions.ts:1-2` | CONFIRMADO | idem |
| 8 | crossZoom strength 0,4 (333) | `cross-zoom.mdx:67` | CONFIRMADO | "Defaults to 0.4" |
| 9 | zoomBlur π/6 (340) | `zoom-blur.mdx:67` | CONFIRMADO | "Math.PI / 6 (30°)" |
| 10 | LightLeak: amarelo (1;0,85;0,2) a laranja (1;0,5;0,05) (363) | `light-leaks/src/LightLeak.tsx:90-93` | CONFIRMADO | idem |
| 11 | Blur de transição 180°/16 (380) | `docs/docs/transitions/transitionseries.mdx:152-157` | CONFIRMADO | "Defaults to 180 degrees and 16 samples" |
| 12 | `random` = mulberry32 (390) | `core/src/random.ts:1-43` | CONFIRMADO | linha 1 |
| 13 | `interpolatePath` baseado em d3-interpolate-path (401) | `docs/docs/paths/interpolate-path.mdx:27` | CONFIRMADO | linha 27 |
| 14 | rough-notation: offset 5, bowing 1, seed 1 (420) | `docs/docs/rough-notation/index.mdx:44-60` | CONFIRMADO | `:44` seed 1; `:56` offset 5 |
| 15 | MovingPill: 800 ms, pílula azul raio 10, padding 12, 5 quadros (453) | `.../moving-pill-captions.tsx:30-39,188-198` | CONFIRMADO | `:33` `#2563eb`, `:34-36`, `:37-38` |
| 16 | Whisper `tokenLevelTimestamps` (`--dtw`, ≥1.5.5) (469) | `transcribe.mdx:51-55` | IMPRECISO | o caminho é ambíguo (4 `transcribe.mdx`); a versão 1.5.5 está em `docs/docs/install-whisper-cpp/transcribe.mdx:13`; as linhas 51-55 do `cli/whisper/transcribe.mdx` falam de idioma |
| 17 | whisper-webgpu: blocos de 30 s, sobreposição de 5 s (476) | `whisper-webgpu/transcribe.mdx:50-54` | CONFIRMADO | `:50` 30; `:54` 5 |
| 18 | `fitTextOnNLines`: busca binária até 2000 (491) | `layout-utils/src/layouts/fit-text-on-n-lines.ts:46-47` | CONFIRMADO | `?? 2000` |
| 19 | Celular gira 3 voltas; spring 200/massa 3; −π→π; y −4→0 (520) | `template-three/src/Phone.tsx:37-67` | CONFIRMADO | `mass: 3`, `[-Math.PI, Math.PI]`, `[-4, 0]` |
| 20 | 7 traços de 15 quadros no neon (544) | `template-skia/src/SkiaNeon.tsx:25` | CONFIRMADO | `const duration = 15` |
| 21 | vignette: 0,5 (563) | `docs/effects/vignette.mdx:52-71` | CONFIRMADO | "Defaults to 0.5" |
| 22 | noise: 0,15 (570) | `noise.mdx:52` | CONFIRMADO | idem |
| 23 | wave: 60 (577) | `wave.mdx:64-68` | CONFIRMADO | idem |
| 24 | lightning: brilho `#4059ff`, raio 50 (584) | `lightning.mdx:88-96` | CONFIRMADO | `:96`, `:88` |
| 25 | dropShadow 18·u, opacidade 0,6 (595) | `jonnys-videos/src/paper-disco/cutout-paper.ts:31-60` | CONFIRMADO | `shadowOpacity = 0.6`; `radius: 18 * unit` |
| 26 | `loadFont()` sem args carrega tudo; v5 exige pesos e subsets (630) | `google-fonts/load-font.mdx:45-49` | CONFIRMADO | aviso nas linhas 45-49 |
| 27 | Música a 7% ≈ −23 dB (648) | `jonnys-videos/.../lights/README.md:15-16` | CONFIRMADO | "7% volume"; 20·log10(0,07) = −23,1 |
| 28 | Licença grátis: limite de gente (894) | `LICENSE.md:18-27`; `faq.mdx:255` | CONFIRMADO | `LICENSE.md:21` "up to 3 employees"; `faq.mdx:255` chama de "4-person threshold" (o relatório diz "limite de 4"; vale como limiar, ver Licenças) |
| 29 | Terceirizados contam a partir da 5.0 (894) | `5-0-migration.mdx:251` | CONFIRMADO | "Contractors now also count towards team size" |
| 30 | Emoji animado CC BY 4.0 (897) | `animated-emoji/index.mdx:27` | CONFIRMADO | idem |
| 31 | Licença não cobre patente de codec (896) | `faq.mdx:351-353` | CONFIRMADO | idem |
| 32 | Seletor: classificador com 8 categorias + 9 exemplos; não reinjeta skills já usadas (20, 780-784) | `.../src/skills/index.ts:97-121`; `route.ts:373-388`; `README.md:15-17` | CONFIRMADO | `SKILL_DETECTION_PROMPT` lista 8 guias e 9 exemplos; `route.ts:373` filtra `previouslyUsedSkills` |
| 33 | "Molde direto para o diretor de animação" (784) | mesma evidência | IMPRECISO | o classificador é multi-rótulo e de palavras-chave de TÉCNICA (gráficos, tipografia, 3D, mensagens...), não escolhe estilo por nicho; ele roda em `gpt-5.2` pago (`route.ts:300,334`), que o 09 marca na ficha S9 (`09:716`), mas a frase do resumo não. Serve de ideia de roteamento, não de seletor de estilo |
| 34 | Audiogram: palavra em 15 quadros, y 0,25 em, IBM Plex 600, 72 px (456) | `template-audiogram/src/Audiogram/Word.tsx:11-30`; `constants.ts:1-5` | SEM PROVA | `constants.ts` é ambíguo (13 arquivos com esse nome) e o amostrador não resolveu; `Word.tsx` não reaberto |

### Fidelidade da lógica de escolha de estilo (09 §3)
A descrição do classificador (8+9, pipeline, filtro de skills usadas) é fiel. O que foi exagerado é o papel dele (prova 33): é roteador de técnica, não seletor de estilo por nicho. O 09 não alega mais que isso nas fichas; o exagero está no resumo (`09:20`) e na recomendação (`09:828`).

### Omissões importantes (≥5)
1. **CRF padrão e tabela de codecs** (`encoding.mdx:12-38, 121-161`): ausente (zero "CRF"). *Declarado (não lido).*
2. **ProRes 4444/4444-xq com alfa** (`prores.mdx:78-85,106`): útil para overlay transparente. *Declarado; tratado no 14.*
3. **Remotion 5.0: "WebGL e WebGPU durante o render agora ligados por padrão"** (`5-0-migration.mdx:48`, a linha logo depois da `free-license`). O 09 cita a chave `free-license` (`:45`) mas não esta linha, que decide se shaders rodam no render. *Não declarado.*
4. **Telemetria obrigatória para licença de empresa** (`5-0-migration.mdx:40-45`): o 09 só cita a telemetria do `@remotion/web-renderer` (`09:840`). *Não declarado.*
5. **`crosswarp`** (transição; `docs/docs/transitions/presentations/crosswarp.mdx`): 0 menções. *Não declarado.*
6. **Recorder: remoção de silêncio, normalização de áudio, cortes** (`recorder/editing/silence-removal.mdx`, `normalizing-audio.mdx`, `cutting-clips.mdx`). *Declarado como prioridade para L.*
7. **Limite de 3 vs 4 pessoas:** o 09 só escreve "4" (`09:894`); o texto de "grátis" é "até 3" (`LICENSE.md:21`; `faq.mdx:22,68`). *Não declarado; redação.*

### Contradições
- Interna: nenhuma numérica. A única tensão é o resumo (`09:20`) chamar o classificador de "seletor pronto" e a ficha S9 o descrever como gerador de código com LLM pago.

### Licenças e custos
- **Remotion License** (própria; não é MIT/Apache): `LICENSE.md:14-31`. Grátis para: indivíduo; empresa com fins lucrativos "up to 3 employees"; sem fins lucrativos; avaliação. Proibido copiar ou modificar o código "for the purpose of selling, renting, licensing, relicensing, or sublicensing your own derivate" (`LICENSE.md:31`). O 09 diz exatamente isso (`09:890-898`). Em `LICENSE.md:5` o próprio arquivo avisa que a 5.0 muda a licença (o 09 cobre via `5-0-migration.mdx`). A tabela do 09 está correta. Pontos finos: "4 pessoas" = limiar de pagamento (`faq.mdx:255`), não limite de grátis.
- Pacotes MIT copiáveis: o 09 afirma (`09:895`); não conferi a licença de cada `package.json` (não verificado).
- Custos/nuvem: Lambda/Cloud Run/Vercel (nuvem paga) listados como baixa prioridade; ElevenLabs e OpenAI Whisper API marcados como pagos (`09:464-481`); `gpt-5.2` do template de IA marcado (`09:716`). Bom.

### Correções obrigatórias
1. `09:20` e `09:828`: trocar "seletor pronto" por "roteador de técnicas por palavra-chave (LLM pago), útil como ideia, não como seletor de estilo".
2. `09:894`: "grátis até 3 pessoas (`LICENSE.md:21`); a partir de 4 exige licença de empresa (`faq.mdx:255`); terceirizados contam desde a 5.0".
3. Corrigir a citação do Whisper `--dtw` (prova 16) e resolver o caminho de `constants.ts` do audiograma.
4. Acrescentar `5-0-migration.mdx:48` (WebGL/WebGPU no render por padrão) e `encoding.mdx` (CRF) à lista de fatos relevantes.

---

## Relatório 10

### Cobertura
- Prometido: `ink-theater/`, `remotion-composer/`, `lib/`, `tools/`, `backlot/`, `scripts/`, `tests/`, `assets/` e as skills de técnica (`10:1-8`). Todas aparecem. A governança é do 07 (corte explícito).
- Três pastas "amostra" olhadas por conteúdo (`find` de arquivos sem menção do nome-base no relatório):
  1. `tools/video/_wan_engine.py` (947 linhas). `:1-6`: "Local Wan 2.x generation engine ... on a single consumer GPU" (texto-para-vídeo e imagem-para-vídeo **locais**). É a única geração de vídeo por IA que cabe na política LOCAL_GPT, e o 10 só cita Wan em listas e no script de limpeza (`10:96, 1021`).
  2. `tools/video/video_selector.py` (694) `:1-6`: seletor por capacidade que roteia entre geração e stock; os provedores entram por descoberta automática no registro. É o análogo, no OpenMontage, de um "seletor"; não aparece.
  3. `tools/video/corpus_builder.py` (760) + `clip_cache.py` + `direct_clip_search.py`: indexação de acervo para o pipeline `documentary-montage` (`corpus_builder.py:1-5`). Não aparecem (execução do pipeline P).
- Outras ferramentas sem menção: `tools/capture/cap_recorder.py` (440; `:1-5` "local Loom alternative", gravação de tela, família N). Os provedores pagos (Veo, Kling, Runway, Pika...) aparecem em listas e não precisavam de ficha.

### Provas conferidas (28)
| # | Afirmação (linha) | Evidência | Marca | O que o material diz |
|---|---|---|---|---|
| 1 | `clips.js` 540.430 B, 1 linha `window.INK_CLIPS=` gerada por `add-motion.mjs:41` (40) | `ink-theater/mocap/add-motion.mjs:41` | CONFIRMADO | `wc -c` = 540430; linha 41 |
| 2 | Papel `#fcfbf8` no exemplo (248) | `examples/mocap-figure/index.html:13` | CONFIRMADO | idem |
| 3 | ≥35% de espaço vazio; tema 40–60% (256) | `skills/creative/ink-theater.md:29-32` | CONFIRMADO | `:32` "≥35% negative space, subject ~40–60%" |
| 4 | Método de metáfora em 3 passos (262) | `ink-theater.md:10-16` | CONFIRMADO | `:10` |
| 5 | Mola: rigidez 170 / amortecimento 14 / massa 1 (286) | `ink-theater/ink-theater.js:130-155` | CONFIRMADO | `:132` |
| 6 | Semente em degraus, 9 q/s por padrão (293) | `ink-theater.js:121` | CONFIRMADO | `var fps = opt.fps \|\| 9;` |
| 7 | Traço `#333`, espessura 6, cabeça raio 46 (298) | `ink-puppet.js:22,36` | CONFIRMADO | `GR = "#333"`; `sw = 6, headR = 46` |
| 8 | Clipes de 180 quadros = 6 s (302) | `add-motion.mjs:36` | CONFIRMADO | `--fps 30 --max 180` |
| 9 | Remotion 4.0.484 (347) | `remotion-composer/package.json:13-27` | CONFIRMADO | `:24` `"remotion": "^4.0.484"` (o relatório escreve só `package.json`) |
| 10 | `render` resolve IDs do `asset_manifest` (354) | `tools/video/video_compose.py:1672-1686` | CONFIRMADO | `:1672-1673` |
| 11 | Mídia copiada para um diretório temporário do Remotion (363) | `video_compose.py:921-962` | CONFIRMADO | `_stage_remotion_media` em 921 |
| 12 | Imagem entra por mola (amortecimento 18, rigidez 80) e cai a 30% de opacidade no fim (383) | `remotion-composer/src/Explainer.tsx:446-464` | IMPRECISO | os valores estão certos (`:361` `damping: 18, stiffness: 80`; `:365` `[1, 0.3]`), mas nas linhas 361-365, não 446-464 |
| 13 | Ken Burns: zoom-in 1→1,18 (388) | `Explainer.tsx:381-400` | CONFIRMADO | `:382` `scale = 1 + progress * 0.18` |
| 14 | Legenda vertical sobe ~35% da altura (449) | `components/CaptionOverlay.tsx:39-41` | CONFIRMADO | idem |
| 15 | Setas `#10B981` / `#EF4444` (480) | `components/ComparisonCard.tsx:51-133` | CONFIRMADO | `:129-131` |
| 16 | Crossfade de 1,2 s entre imagens (511) | `components/AnimeScene.tsx:164-228` | CONFIRMADO | `:164-165` |
| 17 | Qualidades Manim: 854x480@15, 1280x720@30, 1920x1080@60, 4k 3840x2160@60 (689) | `tools/graphics/math_animate.py:75-81` | CONFIRMADO | idem |
| 18 | 3D do Manim é 5–10× mais lento (694) | `skills/creative/manim-usage.md:60-72` | CONFIRMADO | `:72` |
| 19 | Catálogos Kenney (CC0) (747) | `tools/graphics/threejs_asset_catalog.py:30-51` | CONFIRMADO | `:34` `"license": "CC0-1.0"` |
| 20 | `npm view` com 5 s; `doctor --json` (634) | `tools/video/hyperframes_compose.py:242-450` | CONFIRMADO | `:307-310` `timeout=5`; `:379` `doctor --json` |
| 21 | Presets de áudio: `afftdn=nf=-25`, `podcast` LRA 7, `broadcast` −24 LUFS (837) | `tools/audio/audio_enhance.py:25-77` | CONFIRMADO | `:39`, `:53`, `:63` |
| 22 | Pesos de escolha de provedor: latência 5%, continuidade 5% (875) | `lib/scoring.py:37-46` | CONFIRMADO | 0,30/0,20/0,15/0,15/0,10/0,05/0,05 |
| 23 | Alvo padrão de loudnorm −16 LUFS (828) | `tests/tools/test_audio_mixer_loudnorm_target.py:22-38` | CONFIRMADO | `test_default_target_is_podcast_minus_16` |
| 24 | Armadilha: destaca as 3 primeiras letras ("Air") (610) | `components/ProductReveal.tsx:217-218` | CONFIRMADO | `isAccent = i < 3` |
| 25 | Manim com fundo transparente (675) | `math_animate.py:154-158` | CONFIRMADO | opção `transparent` |
| 26 | Remotion tem licença própria (1014) | `.agents/skills/remotion/SKILL.md:144-146` | CONFIRMADO | "Remotion has a special license. Companies may need to obtain a license" |
| 27 | Poses/animação de personagem: "0,08 s a cada 1,4 s" (780) | `tools/character/character_animation.py:668-673` | IMPRECISO | o `0,08` aparece (`:673` piscar `scaleY 0.08, duration 0.08`; `:669` atraso `index*0.08`), mas o "1,4 s" não foi achado nessas linhas |
| 28 | Semente em degraus: "10 q/s no exemplo" e `index.html:30-33` (293) | `index.html:30-33` | IMPRECISO | caminho ambíguo (52 `index.html` no repositório; o resolvido não tem relação com tempo); a parte `ink-theater.js:121` (9 q/s) confirma |

### Omissões importantes (≥5)
1. **`tools/video/_wan_engine.py`** (`:1-6`): geração de vídeo local em GPU de consumo. Relevante para LOCAL_GPT. *Não declarado.*
2. **`tools/video/video_selector.py`** (`:1-6`): roteamento por capacidade (geração × stock) com descoberta automática. *Não declarado.*
3. **`tools/video/corpus_builder.py`, `clip_cache.py`, `direct_clip_search.py`** (`corpus_builder.py:1-5`): construção e busca do acervo do `documentary-montage`. *Não declarado.*
4. **`tools/capture/cap_recorder.py`** (`:1-5`): integração com o Cap (alternativa local ao Loom). *Não declarado.*
5. **Licença do GSAP**: o `ink-theater.js` e vários componentes dependem de GSAP, e o 10 não discute a licença do GSAP (`grep -c "no charge\|licença do gsap"` = 0). O 07 registra "GSAP licença 'no charge'" para o huashu-motion (`07:262`). *Não declarado.*
6. Seleção de pipeline por pedido (README:356-368) fica no 07; correto.

### Contradições
- Interna: o card "12 pipelines · 100+ tools · 700+ agent skills" (`10:108`) contra "mais de 200 ferramentas" (`10:12`). O 10 mostra os dois números como estão (o primeiro é de uma imagem de marketing, o segundo é contagem própria; medi 222 `.py` em `tools/`). Coerente, mas o resumo devia dizer qual vale.
- Níveis de som: ver "Contradições entre os 5".

### Licenças e custos
- **AGPL-3.0** do repositório: `OM/LICENSE:1-2`, `README.md:766-768`; o 10 aponta que `ink-theater/` não tem licença própria e vale a da raiz (`10:320`) — confere (`find -iname LICENSE*` só acha as dos `manim*-best-practices`, MIT, citadas em `10:703`).
- Remotion: "licença própria; empresas podem precisar de licença comercial" (`10:1014`; `SKILL.md:144-146`). Correto e mais completo que o 07.
- Todo componente `.tsx` do `remotion-composer` marcado "AGPL-3.0"; o recomendado é reescrever (`10:462, 495, 521`): decisão prudente e correta.
- Pago/nuvem: o 10 marca os clientes de API (200+ ferramentas "a maioria clientes de API paga") e lista substitutos locais; correto.

### Correções obrigatórias
1. Provas 12, 27, 28: corrigir as linhas (`Explainer.tsx:361-365`) e dar caminho completo ao `index.html` do exemplo; apagar ou provar o "1,4 s".
2. Dizer no resumo qual contagem de ferramentas vale (222 `.py` em `tools/`; "100+" é texto de marketing).
3. Incluir uma linha sobre `_wan_engine.py` (único gerador de vídeo local) e sobre a licença do GSAP.

---

## Relatório 12

### Cobertura
- Prometido: o impeccable inteiro com inventário por pasta (5070 arquivos). A lista FALTOU LER (`12:932-`) declara o que não foi lido, inclusive `palette_data.rs`, `roll_selection.rs` e `concept_seed.rs`, que o 14 cobriu.
- Três pastas "amostra" olhadas por conteúdo: (1) `tests/fixtures/motion/` (17 casos, só 6 lidos; `motion.rs` tem a lógica e foi lido, então a perda é pequena); (2) `crates/core/src/browser/element_checks.rs` (13.721 linhas) e `page_checks.rs` (10.136), as regras por elemento: grande, declarado; (3) `skill/reference/*` — lido em boa parte. Nada importante para animação ficou fora que não esteja declarado. A cópia da skill em `.agent/skills/impeccable/reference/` e a de `skill/reference/` diferem (o 12 sabe: `12:151`, release 4.12.1 contra o atual); usei `skill/` em todas as provas.

### Provas conferidas (32)
| # | Afirmação (linha) | Evidência | Marca | O que o material diz |
|---|---|---|---|---|
| 1 | Skill 4.12.1 (8) | `.claude-plugin/plugin.json:4` | CONFIRMADO | idem |
| 2 | "4 visuais em que toda IA cai" (35) | `skill/reference/new-work.md:58` | CONFIRMADO | linha 58 "AI-generated interfaces cluster around a few looks" |
| 3 | Escolher o material pelo significado (287) | `skill/reference/animate.md:38-46` | CONFIRMADO | `:38` |
| 4 | Entrada focal autoral 500–800 ms (308) | `animate.md:59` | CONFIRMADO | idem |
| 5 | Hover: o filho se move `translateY(-2px)` (316) | `animate.md:65` | CONFIRMADO | idem |
| 6 | "Prova vazia exige recaptura" (342) | `animate.md:92` | IMPRECISO | a linha 92 é sobre `--steps <json>` (passos de teclado); a regra de recaptura não está nela |
| 7 | `crossfade-dip`: opacidade fora de [0,95; 1,05] (360) | `crates/browser/src/motion.rs:519-531` | CONFIRMADO | `:524` `!(0.95..=1.05).contains(&sum)` |
| 8 | `--viewport` padrão 1280x800 (390) | `docs/CLI-CONTRACT.md:172` | CONFIRMADO | idem |
| 9 | `low-contrast`: 4,5:1 e 3:1; grande ≥ 24 px ou ≥ 18,67 px em negrito (414) | `antipatterns.json:232-237`; `constants.rs:200-203` | CONFIRMADO | `crates/foundation/src/constants.rs:200-203`: 18·96/72 e 14·96/72 |
| 10 | `dark-glow`: 3 px; ≤ 2× a área; levanta ≥ 20/255 (421) | `crates/core/src/checks/rules.rs:2123,2130,2155` | CONFIRMADO | `GLOW_MIN_STRENGTH_PX = 3.0`; `GLOW_MAX_AREA_RATIO = 2.0`; `GLOW_MIN_LIFT = 20.0` |
| 11 | `line-length`: máx 80, marca com ≥2 linhas acima de 85 (428) | `crates/core/src/browser/quality.rs:3748, 2304-2307` | CONFIRMADO | `line_max: 80.0`; `over = line_max + 5.0`; `long >= 2` |
| 12 | `content-hidden-at-rest`: ≥200, ≥150, >30% (435) | `measures.rs:1049-1051` | CONFIRMADO | idem |
| 13 | Região de código >25% da comp é recusada (458) | `comp_spec.rs:25` | CONFIRMADO | `MAX_CODE_REGION_AREA = 0.25` |
| 14 | `generate-image` usa gpt-image-2 com a chave do usuário (464) | `CLI-CONTRACT.md:698-701` | CONFIRMADO | "gpt-image-2", `OPENAI_API_KEY` |
| 15 | Índice de ~3100 fontes: 42% top-1, 72% top-5; desiste abaixo de 10 px (482) | `COMP-FIDELITY.md:57`; `font_index.rs:14` | CONFIRMADO | `MIN_RANK_CAP_PX = 10.0`; 42%/72% na linha 57 |
| 16 | Faixas de nota de auditoria 18–20, 14–17... (511) | `audit.md:84-86` | CONFIRMADO | linha 86 |
| 17 | 7 sistemas visuais que o público conhece de cor; ≥3 famílias (543) | `new-work-world.md:8` | CONFIRMADO | "list seven concrete visual systems" |
| 18 | Estratégia de cor: Contida/Comprometida/Cheia/Encharcada (554) | `new-work.md:54` | CONFIRMADO | idem |
| 19 | `DESIGN.md`: tokens YAML + 8 seções (639) | `document.md:9-60` | CONFIRMADO | frontmatter YAML na linha 9 |
| 20 | Eixo 3: estender / superfície nova / mundo novo (676) | `new-work.md:32-46` | CONFIRMADO | `:32` "Extend an existing surface" |
| 21 | Contraste 4,5:1 / 3:1 pela fórmula WCAG (723) | `crates/foundation/src/color.rs:216-234` | CONFIRMADO | `relative_luminance` em 216 |
| 22 | Tracking: −0,07 (<40 px), −0,09 (≥40 px) (727) | `text_rules.rs:347-354` | CONFIRMADO | `DISPLAY_FONT_SIZE_PX 40`, `CRUSHED_TRACKING_EM −0.07`, `…_DISPLAY −0.09` |
| 23 | Título gigante: ≥40 caracteres, ≥72 px, ≥28% da altura (733) | `antipatterns.json:180` | CONFIRMADO | descrição "full-sentence headline ... display size" |
| 24 | Creme: menor canal ≥209, R≥G≥B, R−B entre 6 e 48 (739) | `measures.rs:392-403` | CONFIRMADO | idem |
| 25 | Teste da troca de nome do concorrente (762) | `docs/STYLE.md:99` | CONFIRMADO | "Swap 'Impeccable' for a competitor name" |
| 26 | Sem salto: >2 px ou >2 pontos de opacidade (768) | `motion.rs:300-303, 348` | CONFIRMADO | `delta` usa `abs()` e opacidade ×100; `if d > 2.` na linha 348 |
| 27 | Comemoração proporcional à frequência e à consequência (774) | `delight.md:59` | CONFIRMADO | idem |
| 28 | Cada achado leva severidade P0–P3 (782) | `skill/reference/critique.md:366-371` | CONFIRMADO | tabela P0-P3 nas linhas 366-371 (da `skill/`; a cópia em `.agent/` tem 330 linhas) |
| 29 | **"Desconfiar do primeiro palpite em temas quentes, infantis e [um tema a mais]" (790)** | `new-work.md:61` | **ERRADO** | `new-work.md:61` diz: "warm, bookish, family, and child-facing subjects come out as cream grounds, serif display with italic accents, and lamplight". **O tema a mais não aparece** em `skill/reference/` (grep = 0). A frase do relatório colocou um tema do estúdio dentro de uma regra do material |
| 30 | Licença Apache-2.0: "levar a licença, o NOTICE e aviso de mudanças" (46) | `LICENSE:95-122` | CONFIRMADO | condições (a) e (b) em 95-100 |
| 31 | "Copyright 2025 Paul Bakaus" (94) | `LICENSE:179` | CONFIRMADO | idem |
| 32 | NOTICE: MIT (ios/android), OFL (fontes), MPL-2.0 (autoconsent) (93) | `NOTICE.md` | CONFIRMADO | `:10` MIT; `:19,24` OFL 1.1; `:32` MPL 2.0 |

### Fidelidade da lógica de escolha
O 12 descreve o fluxo do impeccable (estratégia de cor antes das cores, mundo cultural, 3 eixos, sorteio de direções) com citações que batem (provas 17, 18, 20). O erro da prova 29 é de **atribuição**: a ideia (o prior "cream + serifa + abajur" para temas quentes e infantis) é do material, mas o tema a mais foi acrescentado pelo relatório. A linha 898 do 12 ("mais crítico em temas familiares e infantis, onde o prior ... atinge (`new-work.md:61`)") apresenta a ligação como inferência, o que é aceitável; a linha 790 apresenta como regra do material, o que não é.

### Omissões importantes (≥5)
1. **`crates/context/src/palette_data.rs`**: 128 sementes de paleta em OKLCH com frase de humor (`:6-133`), sorteadas com peso inverso à quantidade por faixa de 30° (`palette.rs:24-50`). *Declarado em FALTOU LER (prioridade alta); coberto no 14.*
2. **`roll_selection.rs`**: sorteio por `sha256` e bilhetes por nota (`:14-56`). *Declarado; coberto no 14.*
3. **`concept_seed.rs` + `seed_text.rs`**: o "índice atribuído" que recusa o vício do modelo e o modo degradado sem rede (`seed_text.rs:36-37,59`). *Declarado; coberto no 14.*
4. `crates/context/src/taste.rs` (`taste.rs:19`: foco `web`, `slides` ou `motion`): existe um modo "motion" de gosto da conta, que o 12 não menciona. *Declarado (`taste.rs` na lista).*
5. `LICENSE` x `NOTICE.md`: o 12 cobre; nada omitido. Em contrapartida o 12 afirma que "um manifesto declara MIT por engano (seção 5.6)" — não reabri essa linha (não verificado).
6. Não declarado e relevante: a cópia `.agent/skills/impeccable/reference/` tem linhas diferentes da `skill/reference/` (ex.: `critique.md` 330 contra 373 linhas; `new-work.md` 124 contra 127). O 12 avisa da diferença de versão (`12:151`) mas não avisa que a numeração de linhas muda entre as cópias; quem verificar na cópia errada verá divergência.

### Contradições
- Interna: nenhuma numérica. Prova 29 e a linha 898 se contradizem só na força da afirmação.

### Licenças e custos
- **Apache-2.0** no `LICENSE:1-3`; `README.md:248-250` ("Apache 2.0. See LICENSE"); `Cargo.toml` e `plugin.json` coerentes. NOTICE: MIT (`ehmo/platform-design-skills`), OFL (Albert Sans, Alumni Sans), MPL-2.0 (autoconsent) (`NOTICE.md:10,19,24,32`). O 12 está certo (prova 30-32).
- Custos/nuvem: `generate-image` usa `OPENAI_API_KEY` (gpt-image-2, pago); o 12 aponta e dá o substituto (ponte ChatGPT) (`12:464`). O sorteio `concept-seed` usa serviço de rede e telemetria (`seed_text.rs:36-37`): o 12 cita telemetria no README (`12:89`); o impacto no `concept-seed` entrou só no 14.

### Correções obrigatórias
1. `12:790`: trocar a lista de temas por "em temas quentes, de livro, de família e infantis (`new-work.md:61`)"; qualquer tema a mais só em `12:898`, como inferência marcada "Avaliação".
2. `12:342`: mover a regra de recaptura para a linha certa de `animate.md` ou apagar a citação `:92`.
3. Avisar que as linhas citadas são da `skill/` e não da cópia `.agent/skills/`.

---

## Contradições entre os 5 relatórios

1. **Sobre o OpenMontage (07 × 10).**
   - *Licença do Remotion.* O 10 diz que o Remotion tem licença própria e empresas podem precisar de licença comercial (`10:1014`, `OM/.agents/skills/remotion/SKILL.md:144-146`); o 07 só diz isso para o video-shotcraft (`07 §7.3`). O material sustenta o 10: o render do OM usa Remotion (`remotion-composer/package.json:24`). O 07 deve ser corrigido. Sobre a AGPL: os dois dizem AGPL-3.0, "reescrever em vez de copiar", e isso bate com `OM/LICENSE:1-2`. Nenhum dos dois erra a AGPL.
   - *Níveis de som.* O 07 escreve narração −6 a −12 dB, música −18 a −20 dB, efeitos −12 a −18 dB (`sound-design.md:22-27`); o 10 escreve diálogo pico −12 dB, música −30 a −20 dB, efeitos −18 a −12 dB (`sound-design.md:8-18`). **Os dois estão certos:** o próprio `sound-design.md` traz dois quadros diferentes (o "Quick Reference Card", linhas 8-18, e a tabela "Audio Ducking Levels", linhas 20-28). A síntese deve citar as duas faixas e dizer que o material se contradiz (música −30 a −20 dB no cartão; −18 a −20 dB na tabela).
   - *Pipelines.* 07: 13 YAML em `pipeline_defs/` (`07:66`); 10: card "12 pipelines" (`10:108`). Medido: 13 arquivos (12 + `framework-smoke`); os dois estão certos.
   - *Playbooks.* 07 conta 5 playbooks + custom (`07:1774`); `ls styles` = 5 `.yaml` + `custom/` (`sky-spectrum`). Certo; o 10 não discute.
   - *Motor por tipo de cena.* 07 (`animation-runtime-selector.md:57-72`) e 10 (`skills/core/hyperframes.md:42-55`) descrevem a mesma matriz (legenda palavra a palavra e avatar → Remotion; tipografia cinética, promo, site→vídeo, blocos do registry → HyperFrames; só concatenar → FFmpeg; motor ausente → escalar). Sem contradição.
2. **Remotion (09 × 07/10 × 14).** O 09 chama o classificador do template de IA de "seletor pronto" (`09:20`); ele roda em `gpt-5.2` (`route.ts:300`), pago. Isso diverge do requisito LOCAL_GPT e do 07 (que descreve o seletor do OpenMontage como lógica própria, sem LLM pago). Valer: o seletor do estúdio será escrito localmente; o do Remotion só inspira.
3. **Impeccable (12 × 08).** Ambos dizem Apache-2.0 e coincidem. O 08 cobre só o cabeçalho do `LICENSE` (`08:header`); o 12 cobre `NOTICE.md`. Sem contradição.
4. **open-design (08 × README do próprio repositório).** README: "151 design systems" e "11 HyperFrames templates + 39 Seedance prompts" (`README.md:241, 268`). Medido: 152 pastas de sistema e 18 `hyperframes-*` + 40 outros em `prompt-templates/video/`. O 08 usa a contagem medida de 40 Seedance (`08:92`); o material discorda de si mesmo. Quem escrever a síntese deve usar a contagem medida.
5. **Tema sem look pronto.** O 12 liga o prior "creme/serifa/abajur" a um tema que não está no material, como regra (`12:790`) e como inferência (`12:898`); nem o 07, nem o 08, nem o 09 nem o 10 têm look pronto para esse tema. A síntese precisa tratar tema sem look pronto como lacuna de catálogo, não como regra herdada.

---

## FALTOU CONFERIR

- **07:** campos `HM/THIRD_PARTY.md` linha a linha; número da seção da AGPL (§13); lista completa de itens do `qa_video.py`; "4–6 quadros" de `from-video.md:14-23`.
- **08:** `BL/guides/animation.md:44-68` (follow-through de 2 a 4 quadros); `taste-skill SKILL.md:87-103`; `AW/prompts/nft-chen-068069.md:11-42` (15 estilos); a lista de 15 estilos e a tabela energia → transição (`transitions.md:16-49`).
- **09:** "mola 100 em 5 quadros" do MovingPill; `Word.tsx`/`constants.ts` do audiograma; licenças MIT de cada pacote; `process-frequency-data.ts`.
- **10:** "1,4 s" em `character_animation.py`; 10 q/s do exemplo; fichas de `threejs_world.py` e `diagram_gen.py` fora das linhas amostradas.
- **12:** `craft-floor.md:12` (−0,04 em); "manifesto declara MIT por engano (5.6)"; `antipatterns.json:316`.
- Omissões e contradições estão completas. A contagem de provas foi feita por amostragem (28 a 37 por relatório).

# 13 — Complemento dos relatórios 06, 07, 08 e 10 (o que faltou ler)

Agente S1 · 01/12/2026 · somente leitura nos materiais. Siglas dos repositórios (iguais às dos relatórios originais):
`HM/` = `alchaincyf__huashu-motion/` · `RK/` = `rossark0__rossark-motion-skill/` · `CAB/` = `JohnHeibel__ClaudeAnimationBase/` ·
`PFX/` = `patch-gg__pixelfx/` · `RE/` = `NiazMorshed2007__reanimate/` · `ARGO/` = `shreyaskarnik__argo/` · `VU/` = `browser-use__video-use/` ·
`LY/` = `patriciogonzalezvivo__lygia/` · `OM/` = `OpenMontageInc__OpenMontage/` · `OD/` = `nexu-io__open-design/`.
Todos sob `...\scratchpad\repos\`. Citações `HM/skills/huashu-motion/references/...` abreviadas para `HM/ref/...`.

## 0. Resumo executivo

1. **huashu-motion (HM) tem de fato um seletor completo**: formato → linguagem → técnicas → look e som (`HM/ref/library/README.md:3-11`), com uma tabela "forma da mensagem × personalidade" que dá a linguagem-"Fit" e as opções "Amplify/Unexpected" (`README.md:41-55`). Transcrita na seção 2.1, junto com a lógica de escolha em 6 passos.
2. **Correção ao relatório 07: "já roda em formato HyperFrames" é IMPRECISO.** O contrato do projeto é parecido com o do HyperFrames (`data-composition-id`, `data-width/height`, GSAP pausado em `window.__timelines`; `HM/ref/contract.md:3`), mas o repositório diz que **o renderizador HyperFrames foi removido** e o `om render` usa motor próprio (`HM/cli/lib/render.js:30`). Os filmes dependem de `vendor/om.js` (`OM.clock`, `OM.sfx`, `OM.cue`, `OM.spring`). Veredito: **portar, provavelmente pouco; se o HyperFrames desenha um filme do HM como está: (não verificado)**.
3. **pixelfx** (244 efeitos pixel art em código, MIT) é puro e determinístico: `draw(p, t, o)` desenha o quadro só a partir de `t` (`PFX/README.md:202`). Encaixa direto no HyperFrames via canvas + `hf-seek` (família H). Melhor achado de "pronto para usar" da parte 06.
4. **argo** converte scripts Playwright em vídeo de demo de produto (família N) e **já adota blocos HyperFrames** (`ARGO/docs/superpowers/specs/2026-07-06-hyperframes-integration-design.md:9-17`). Narração padrão Kokoro local; 4 motores de voz são nuvem paga.
5. **video-use** (família L) é o único da lista com **regras duras de corte e áudio** reaproveitáveis (30 ms de fade, borda de corte 30-200 ms, legenda por último, -14 LUFS), mas a transcrição exige **ElevenLabs Scribe (pago)** → substituir por Whisper local.
6. **reanimate**: engenharia reversa de animação web (grava, mede, reconstrói, compara). Útil como método de QA, não como estilo; exige Bun + Playwright e não testa Windows.
7. **lygia tem licença NÃO comercial** (Prosperity 3.0.0, `LY/LICENSE.md:1,9`): uso comercial pela empresa só com licença Patron/comercial. Substitutos MIT no three.js (seção 3.7).
8. **OpenMontage `ink-theater`** (preto-no-branco, mascote que "executa" uma ideia abstrata) roda em HyperFrames por declaração (`OM/skills/creative/ink-theater.md:3`) e dá o método de metáfora mais claro de todo o estudo para temas abstratos.
9. **Lacuna de domínio do seletor do HM**: toda a evidência vem de lançamentos de produtos tech no X em out/2026, com N pequeno e "formas e personalidades são estimativas" (`HM/ref/library/product-fit.md:3-5`). Não cobre café nem infantil.

## 1. Inventário do que foi lido

Marcação: **inteiro** / **parcial (linhas)** / **grep** / **listagem**. Bytes obtidos com `wc -c`.

| Arquivo | Bytes | Como foi lido | O que tem |
|---|---|---|---|
| `MODELO-RELATORIO.md` | ~7 KB | inteiro | modelo deste relatório |
| relatórios 06, 07, 08, 10 (seção FALTOU LER) | — | parcial: linhas 644-654 (06), 1819-1859 (07), 1247-1330 (08), 1057-1081 (10) | listas do que faltou |
| `HM/skills/huashu-motion/SKILL.md` | 29 743 | parcial: inteiro, mas linhas 36, 72, 77, 87, 88, 93, 103, 106 cortadas em 700 caracteres | 9 passos, portões, ferramenta `om` |
| `HM/ref/director.md` | 18 729 | inteiro (cada linha cortada em 900 car.; nenhuma passou disso) | 6 etapas do diretor + 9 regras de gosto |
| `HM/ref/library/README.md` | 6 794 | inteiro | tabela de linguagens + tabela forma × personalidade |
| `HM/ref/library/product-fit.md` | 7 312 | inteiro | o que lançamentos reais usaram, por categoria |
| `HM/ref/library/formats.md` | 9 724 | inteiro (linhas cortadas em 700) | 17 formatos de filme com esqueleto |
| `HM/ref/library/languages/*.md` (20 arquivos) | 1,1-4,7 KB cada | inteiros: 3d-object, art-styles, card-montage, character, continuous-morph, cursor-demo, data-story, editorial-collage, flat-world, generative-field, hand-drawn, kinetic-type, liquid-glass, mechanism, modular-grid, photo-led, retro-digital, showreel, system-diagram, talking-head (continuous-morph, card-montage, cursor-demo, modular-grid, retro-digital lidos até a linha 70, que cobre todo o texto) | fichas das 20 linguagens |
| `HM/ref/grammars.md` | 6 909 | inteiro (linhas cortadas em 500) | os 8 templates de gramática |
| `HM/ref/contract.md` | 8 728 | inteiro (linhas cortadas em 500; as linhas 66 e 103 do SKILL e 66 do contrato têm texto além do corte) | contrato do projeto |
| `HM/docs/CONTRACT.md`, `HM/package.json`, `HM/THIRD_PARTY.md`, `HM/LICENSE`, `templates/*/template.json` (12) | 0,5-2 KB | inteiros (template.json cortado em 600) | licenças e resumo dos templates |
| `HM/cli/lib/render.js`, `HM/runtime/om-engine.js`, `HM/runtime/om.js` | 25-26 KB | grep `hyperframes` | prova da remoção do renderizador |
| `RK/README.md`, `RK/MOTION.md`, `RK/LICENSE` | 6 876 / 7 720 / 1 086 | inteiros | método de "vida" para desenhos |
| `RK/SKILL.md` | 35 934 | índice de seções + 12 linhas de cabeçalho + grep de plataformas | método completo (não lido linha a linha) |
| `RK/tools/sheet.sh`, `RK/tools/track_edges.py` | 1 357 / 4 112 | cabeçalhos | folha de contato e medidor de borda |
| `RK/templates/*`, `RK/demo/*.swift` | 3-52 KB | listagem | motor SwiftUI/React Native; demos em Swift |
| `CAB/README.md`, `CAB/package.json`, `CAB/LICENSE` | 3 827 / 484 / 1 089 | inteiros | kit p5.js + p5.brush |
| `CAB/ANIMATION_GUIDE.md` | 36 490 | parcial: linhas 15-112 e 414-445 (regras, princípios, música, falhas) | regras de estilo "pintado à mão" |
| `CAB/src/*`, `render.mjs`, `docs/*` | 1,6-51 KB | listagem + grep | código do kit; binário (`emotions.webp` 6,6 MB) só metadados |
| `PFX/README.md` | ~12 KB | inteiro até a linha 260 | catálogo, uso, atuação, "como funciona" |
| `PFX/skills/pixelfx/SKILL.md`, `NOTICE.md`, `LICENSE`, `package.json` | 12 279 / — / — | parcial (linhas 1-60) / inteiros | skill e licenças |
| `PFX/docs/AUTHORING.md`, `src/core/*`, `src/fx/*`, `tools/*`, `gallery/*` | 15 908 etc. | grep + listagem | código interno |
| `RE/README.md` (linhas 1-110), `RE/LICENSE`, `RE/skills/reanimate/references/verify.md` (grep), `scripts/inpage/clock.js` (grep), `scripts/package.json` | — | parcial | método de gravar/medir/comparar |
| `RE/site/*`, `references/{analysis,capture,implementation,webgl}.md`, `SKILL.md` (só cabeçalhos) | — | listagem | site de exemplos; marcas de terceiros (direitos) não conferidos |
| `ARGO/README.md` (1-80, 482-520 e índice), `ARGO/package.json`, `ARGO/LICENSE`, `ARGO/docs/superpowers/specs/2026-07-06-hyperframes-integration-design.md` (1-120) | 37 972 etc. | parcial | pipeline, motores de voz, integração HF |
| `ARGO/CLAUDE.md` (53 KB), `skills/argo-guide/SKILL.md` (40 KB), `src/**` | — | listagem (só nomes) | não lidos linha a linha |
| `VU/README.md` (1-90), `VU/SKILL.md` (linhas 18-36, 87-97, 106-116, 166-200, 272-282, 324-332), `VU/helpers/grade.py` (38-60), `.env.example`, `LICENSE` | 5 744 / 26 440 / 13 619 | parcial | regras duras de corte, grade, legenda |
| `VU/skills/manim-video/*` (13 referências), `helpers/{render,transcribe,timeline_view,pack_transcripts}.py`, `tests/*` | 2,9-30 KB | listagem + grep | não lidos linha a linha |
| `LY/LICENSE.md` (1-40), `LY/DESIGN.md` (1-60), `LY/README.md` (61-130), `LY/filter/kuwahara.glsl` (1-25), listagens de `animation/ color/ filter/ lighting/` | — | parcial | licença, convenções, cabeçalho de shader |
| `OM/skills/creative/ink-theater.md` | 5 160 | inteiro | estilo ink-sketch |
| `OM/skills/creative/animated-drawing.md` | 6 928 | parcial (linhas 1-80) | AnimatedDrawings da Meta |
| `OM/skills/creative/animation-pipeline.md` | 6 758 | parcial (linhas 1-70) | tabela de easing, fps |
| `OM/skills/creative/short-form.md` | 7 831 | parcial (linhas 1-80) | cartão rápido de vídeo vertical |
| `OD/design-templates/hyperframes/SKILL.md` | — | parcial (linhas 1-124 das 146 prometidas) | roteiro de render dentro do Open Design |

**Fora do escopo deste complemento (continuam em FALTOU LER, ninguém leu nesta rodada):** do relatório 07 — `talsiach__take-one`, `Vincentwei1021__video-shotcraft`, `vincentsch__explainroo`, `win4r__video-director`, a governança do OM (120 diretores de etapa, `skills/meta/*`, `docs/PROVIDERS.md`); do HM — `experience.md`, `colour.md`, `depth.md`, `craft.md`, `visual-direction.md`, `punch-up.md`, `music*.md`, `talking-head.md`, `product-demo-continuity.md`, `verification.md`, `provenance.md`, `about-author.md`, `library/techniques.md`, `rhythm.md` §3-9, `sound.md`, `runtime/clip/grammars/*.js`, `cli/lib/*`, `studio/`, `site/`, `examples/`, `test/`; do 08 — os 643 prompts do AW, docs do ES (`MAKE.md`), TS, LR, BL, AE, o catálogo dos 229 plugins do OD; do 10 — `tools/`, `lib/`, `backlot/`, `tests/`, 10 skills `threejs-*`, manim, d3-viz, remotion-best-practices. **Este arquivo NÃO completa esses itens.**

---

## 2. Complemento do relatório 07 — sistemas de vídeo com IA

### 2.1 huashu-motion (HM) — o seletor de linguagem de movimento

#### Ficha: seletor "formato → linguagem → técnicas → look e som" (método do diretor)
- Família: D/E/C/G/F/B/M/N/I (por linguagem) · Fonte: `HM/skills/huashu-motion/`, `HM/ref/director.md`, `HM/ref/library/`
- Como reconhecer: o próprio agente age como "diretor, designer e animador" e o filme é código (HTML + GSAP) (`HM/skills/huashu-motion/SKILL.md:13`). O ponto central é evitar o "estilo da casa" que todo agente produz (`director.md:7-9`).
- Motor: HTML + GSAP em Chrome próprio do usuário (`SKILL.md:13`); Three.js r186 empacotado para o template `object-3d` (`HM/THIRD_PARTY.md:8`). HyperFrames: **portar (pouco, não verificado)**. Prova: contrato em `HM/ref/contract.md:3` (mesmo esqueleto), mas `HM/cli/lib/render.js:30` diz "the HyperFrames renderer was removed — om render uses its own engine now", e `HM/runtime/om-engine.js:51-56` mantém `window.__hyperframes.getVariables` só como apelido de compatibilidade. Dependências do filme: `vendor/om.js` (`OM.clock`, `OM.sfx`, `OM.music`, `OM.cue`, `OM.spring`, `OM.camera`, `OM.space`; `contract.md:62-77`). A assinatura "Made with huashu-motion" nos últimos 1,2 s de filmes ≥ 4 s é desenhada pelo motor do HM (`contract.md:43`, `SKILL.md:105`): **no HyperFrames ela não apareceria sozinha**; precisa decidir se se quer o selo.
- Pipeline do pedido ao MP4 (os 9 passos de `SKILL.md:74-96`):
  1. **Dirigir**: ler o produto, achar a forma da mensagem, ler a personalidade, escolher formato e linguagem (`SKILL.md:76`; `director.md:11-41`). `om learn <tópicos>` antes (`SKILL.md:76`).
  2. **Material real antes de qualquer direção**: `om grab <pasta|url>` põe logo, telas, cores e tipografia em `materials/` (`SKILL.md:78-86` e `:44`).
  3. **Três direções** (A Fit, B Amplify, C Unexpected), cada uma com 1 quadro-chave real e um cartão; **exatamente uma** é a direção de profundidade (3D) (`director.md:101-158`; `SKILL.md:88`). Para e espera o usuário escolher.
  4. **Tratamento** `treatment.md`: folha de ritmo, mapa de batidas, 4 stills (gancho, herói, mais denso, final) e cadeia de continuidade (`director.md:160-181`; `SKILL.md:89`). Sem tratamento não há build completo.
  5. **Construir primeiro a cena mais difícil** (`SKILL.md:90`; `director.md:184`).
  6. **Olhar**: `om check` com 0 erros, `om still`, `om qa` (estouros de 1 quadro, tempo morto, quadro 0 vazio, curva de movimento) (`SKILL.md:91`, `:60-62`).
  7. **Som**: nenhuma entrega sem música (`SKILL.md:93`, `director.md:225`); trilha real primeiro, na ordem: do usuário, ferramenta do ambiente, `om music` (biblioteca de 11 faixas geradas por IA) (`SKILL.md:93`, `THIRD_PARTY.md:16`).
  8. **Estúdio ao vivo** com comentários (`om inbox`, `om done`) (`SKILL.md:94`, `:108-116`).
  9. **Exportar** (`om render`, `--blur` para movimento rápido, 60 fps com `data-fps="60"`) e `om share` (GIF ≤ 10 MB) (`SKILL.md:95`).
  10. **Colher** o aprendizado (`om learn harvest`) (`SKILL.md:96`).
- Ferramentas: Node ≥ 22 (`HM/package.json:7`), Chrome/Edge/Chromium já instalado (`THIRD_PARTY.md:14`: "nothing is downloaded"). Windows: o texto não afirma suporte (não verificado).
- LOCAL_GPT: `om voice` baixa **Kokoro** e **whisper.cpp** na primeira vez (`THIRD_PARTY.md:14`) — local e grátis, mas o padrão do estúdio é VoxCPM2: usar `om voice --audio <gravação do VoiceStudio>` (`SKILL.md:55`). Música: biblioteca `om music` é gerada por IA pelo autor, sob `music/LICENSE.md`, **não MIT**, "release assets" de download (`THIRD_PARTY.md:16`); substituto: biblioteca local do estúdio. Nada de API paga exigida (`om grab` por URL usa rede, só leitura).
- Regras medidas (todas com linha):
  - Ritmo: 21 filmes de lançamento medidos, BPM confiáveis 77–130 (mediana 105); corte médio 1,8–3,5 s, 15–33 cortes/min, 9 de 12 com uma rajada de 5–8 cortes em 5 s (`director.md:83-91`). Filme de lançamento: 100–125 BPM, gancho ou 1º corte em 3 s, rajada em 30–60 % da duração (`director.md:91-93`). Calmo só a 80–100 BPM sem bateria quando pedido ou loop/ident (`director.md:94-95`).
  - Caso medido: marca calma a 96 BPM = "chata"; refeito a 120 BPM com contraste de escala de plano, montagem em colcheias e parada antes do drop, nota do mesmo usuário 80 contra 60 (`director.md:95-97`).
  - Cortes duros: mediana 0; 34 de 48 filmes com no máximo 3 (`HM/ref/library/product-fit.md:15`). Som audível em 65 %; abaixo de 13 s só 2 de 9; ≥ 61 s todos os 13 (`product-fit.md:16-17`). Loudness audível mediana −17 LUFS, metade central −22 a −14 (`product-fit.md:17-18`); master social −14 LUFS (`director.md:227`).
  - Rosto: 80 % dos filmes com mais de 60 s têm pessoa; 1 de 20 abaixo de 20 s (`product-fit.md:19`; `director.md:37-38`: "12 of 15").
  - Final: top filmes muitas vezes sem CTA/URL, terminam na marca (`product-fit.md:21`; `director.md:228`).
  - Social 9:16: gancho nos primeiros 0,5 s, nome na tela ≥ 2 s, zona segura 220 px em cima e 520 px embaixo em 1080×1920 (`formats.md:101-108`).
  - Sting de lançamento: 6–15 s, esqueleto em 120 BPM com 32 batidas ≈ 16 s: gancho 0–4 B, produto 4–16 B, herói no drop em 16 B, benefício 20–26 B, marca 26–32 B (`formats.md:11-20`). Climax de filme de lançamento a 70–85 % (`formats.md:38`). Reel de showreel: ~8 seções de 1–1,3 s em 15 s; ≥ 30 s "did markedly worse" (`formats.md:93-96`; `languages/showreel.md:29-32`).
- Roteiro: formas de mensagem × escolha errada (tabela abaixo); "Dê algo para levar" (lista nomeada, prompt na tela, cheat-sheet: salvamentos 1,3–2,4× curtidas no formato lista em loop) (`director.md:230-231`; `formats.md:110-114`).
- QA automático: `om check` (scripts, arquivos, regras de movimento, quadros amostrados com texto cortado, coberto ou de baixo contraste) (`SKILL.md:60,72`); `om qa [--loop]`, `--sheet` (filme inteiro em folha a 4 quadros por segundo) (`SKILL.md:61-62`); gates fixos: material real antes do design, três direções e parar, `treatment.md`, `om check` 0 erros, notas próprias em stills e folha de contato, `om qa` limpo, "nothing published or posted by you" (`SKILL.md:36`, cortado; trecho visto: "The gates are fixed…" na linha 36 só até o corte).
- Melhor para: lançamentos e explicadores de **produto digital** (a evidência é toda deles). Pior para: nichos sem produto/UI (café, infantil): a tabela não os cobre, ver lacunas.
- Custo de produção: alto em tokens e tempo (3 direções com quadros reais + tratamento + notas); `om render` de 30 s ≈ 12–15 s num Mac de 14 núcleos sem blur, 1–1,5 min com blur (`SKILL.md:95`).
- Código reaproveitável: `HM/runtime/clip/grammars/*.js` (t1 3b1b, t2 keynote, t3 finance, y1 Kurzgesagt, y2 Vox, y3 whiteboard, y4 storytime, y5 kinetic; tamanhos 13-27 KB) + `runtime/clip/lib/*` (camera, chart, collage, diagram, paint, toon, typo, ui) — MIT (`LICENSE`), exceto o personagem "bean Huashu" em `runtime/clip/lib/toon.js` (**não MIT**, `THIRD_PARTY.md:12`). Corpo dos grammars não lido; "(não verificado)" se rodam no HyperFrames.
- Armadilhas: o "estilo da casa" de out/2026 (fundo off-white ou quase preto, acento laranja/lima, grotesk gigante, módulos de 1 s) vale como alerta, não como receita (`library/README.md:65-73`); estado `fromTo` sem `immediateRender: false` quebra o quadro quando se salta no tempo (`contract.md:56`); `overwrite: true` apaga tweens anteriores (`contract.md:57`); `mix-blend-mode` dentro de wrapper transformado mistura com o wrapper (`contract.md:60`); cortes com `--blur` devem cair meio quadro adiante, `(Math.floor(t*fps)+0.5)/fps` (`contract.md:59`).

**Instruções que o material manda seguir (só registradas, não obedecidas):** (a) a rotina de "versão" que roda `git ls-remote --tags` na pasta da skill e grava `.last-update-check` (`SKILL.md:147-157`); (b) a assinatura obrigatória "Made with huashu-motion", que só sai com `data-om-signature="off"` quando o trabalho é encomenda (`SKILL.md:105`); (c) "never post anything yourself" (`SKILL.md:95`) — coincide com a política do estúdio.

##### A tabela de escolha, transcrita (`HM/ref/library/README.md:18-39`, 41-55)

**As 20 linguagens** (id · diz · melhor para · template de partida):

| id | Diz | Melhor para | Template |
|---|---|---|---|
| cursor-demo | funciona; veja como | recursos, fluxos, SaaS, apps de IA | `blank` (+ product-demo-continuity) |
| continuous-morph | um sistema feito com cuidado | apps de consumo, recursos de UI, stings, loops | `blank` |
| card-montage | passo a passo, pronto e real | promos de produto de time pequeno, apps de consumo | `blank` |
| kinetic-type | uma afirmação com convicção | slogans, listas, ganchos, finais | `kinetic-type` |
| modular-grid | preciso, engenheirado | ferramentas de dev, infra, fintech, specs | `blank` |
| data-story | aqui está a evidência | métricas, relatórios, marcos | `finance-chart` |
| mechanism | por que funciona | IA/ML, algoritmos, ciência | `math-3b1b` |
| system-diagram | como as partes se ligam | infra, agentes, pipelines | `blank` |
| flat-world | maravilha, escala | ciência, saúde, educação | `kurzgesagt` |
| editorial-collage | é real; olhe esta linha | notícia, comentário, estudos de caso | `vox-collage` |
| hand-drawn | humano, pensando alto | ensino, marcas amigáveis, anotações | `whiteboard` |
| character | emoção, personalidade | histórias, consumo, agentes como atores | `storytime` |
| 3d-object | tangível, premium | hardware, logos, dispositivos, mapas → cidades, interface no espaço | `object-3d` (Three.js) · `ui-space` (CSS 3D) |
| generative-field | inteligência, clima | lançamentos de modelo, música, loops | `blank` |
| liquid-glass | consumo premium | apps iOS, foto/mídia | `blank` |
| photo-led | o mundo real | viagem, comida, moda, anúncios | `blank` |
| showreel | alcance e domínio | vitrines de capacidade, "feito com X" | `blank` |
| retro-digital | cultura, ponta | cultura dev, jogos, CLIs; mais tempero que estilo | `blank` |
| art-styles | cultura, deleite | vitrines, a direção inesperada | huashu-art-motion (outro repositório, não clonado) |
| talking-head | uma pessoa real por trás | fundadores, criadores | `talking-head` |

**Forma da mensagem × personalidade** (`library/README.md:41-55`; cada célula lista primeiro a linguagem **Fit**, depois as opções Amplify/Inesperado):

| | Preciso / técnico | Calmo / premium | Brincalhão / energético | Humano / caloroso |
|---|---|---|---|---|
| **Claim** | kinetic-type · modular-grid · system-diagram ident (wireframe → marca) | 3d-object · generative-field · photo-led | kinetic-type (slams) · showreel · retro-digital | hand-drawn · kinetic-type · character |
| **Workflow** | cursor-demo · system-diagram · continuous-morph | cursor-demo · continuous-morph · card-montage | continuous-morph · cursor-demo · card-montage | cursor-demo · talking-head · hand-drawn annotations |
| **Mechanism** | mechanism · system-diagram · modular-grid | mechanism · 3d-object · flat-world | flat-world · character · art-styles | hand-drawn · flat-world · character |
| **Evidence** | data-story · modular-grid · kinetic-type | data-story · editorial-collage · 3d-object (mapa → cidade) | data-story (ousado) · kinetic-type | data-story · editorial-collage · talking-head |
| **List** | modular-grid · kinetic-type · continuous-morph | card-montage · continuous-morph · kinetic-type | continuous-morph · card-montage · 3d-object | card-montage · hand-drawn · character |
| **Transformation** | continuous-morph · data-story | continuous-morph · photo-led | continuous-morph · character | photo-led · hand-drawn |
| **Story** | system-diagram (agente como pacote) · talking-head · character | photo-led · talking-head · flat-world | character · art-styles · photo-led | talking-head · photo-led · character |
| **Showcase** | um artefato profundo (mechanism / 3d-object) · showreel · generative-field | um artefato profundo · 3d-object · showreel (contido) | showreel · art-styles · retro-digital | art-styles · character · o produto se demonstrando |

Depois de escolher a linguagem, "set the parameters from the personality sentence: tempo, easing family, palette energy, type contrast, amount on screen" (`library/README.md:57-58`). Notas das evidências (`README.md:60-63`): toda "história" de lançamento foi contada por pessoas reais, nenhuma por personagem animado; "showcase" foi um artefato profundo (simulação funcionando, desenho de epiciclos), não reel; claim calmo e premium moveu um objeto ou campo, não as palavras.

##### A lógica de escolha, na ordem (como o agente decide)
1. **Ler o produto** (`director.md:11-41`): o que é e a categoria; "a única coisa" que o filme deixa; personalidade em 5 sliders com evidência; material real (logo, UI, números com fonte, filmagem, voz); onde toca (feed X/LinkedIn 16:9 ou 1:1 mudo no início, TikTok/Reels 9:16 com legenda, hero de landing em loop sem som, palco 16:9 com som, App Store, GIF de README); material (código, CG, filmagem, vídeo de IA, gravação de tela); pessoas (nenhuma / mãos / PiP / em câmera); modo de som (mudo-primeiro ou som-primeiro); campanha única ou série. Perguntar só o que não dá para inferir, em **uma** mensagem com padrões escritos (`director.md:46-48`).
2. **Forma da mensagem** (`director.md:50-63`; a "escolha errada" de cada uma):

| Forma | Soa como | Linguagens naturais | Escolha errada |
|---|---|---|---|
| Claim / sentimento | "Apresentamos X." "Any model." | kinetic-type, generative-field, 3d-object; ident de marca | um tour de UI |
| Workflow | "Digite isto, receba aquilo." | cursor-demo, continuous-morph | formas abstratas sem produto |
| Mecanismo | "Aqui está por que funciona." | mechanism, system-diagram, flat-world | corte rápido de reel |
| Evidência | "As inscrições dobraram." | data-story, editorial-collage | números piscando sem dar para ler |
| Lista | "Cinco novidades." | kinetic-type em capítulos, modular-grid, card-montage, continuous-morph | cinco slides iguais |
| Transformação | "Antes / depois." | continuous-morph, data-story, comparação dividida | corte entre dois stills |
| História | "Um pequeno agente acorda…" | talking-head, photo-led, character, flat-world, hand-drawn | tópicos |
| Showcase | "Veja o que isto faz." | um artefato profundo; showreel; art-styles | lista de recursos |

   "A forma da mensagem decide a linguagem muito mais que a categoria do produto" (`director.md:52-53`). Um filme pode ter duas formas; só troca de linguagem quando a troca significa algo; máximo de 3 linguagens em 30 s (`library/README.md:75-80`).
3. **Personalidade em 5 sliders −2…+2** (`director.md:68-80`): preciso↔brincalhão (easing: ease-out duro/linear → molas com overshoot; grade → blobs), calmo↔energético (tempo 80–100 → 125–150 BPM, comprimento de plano, densidade de corte), premium↔acessível (espaço negativo, contraste de escala de tipo, número de cores), técnico↔humano (mono/código/diagramas vs fotos/rostos/desenho à mão), estabelecido↔novo. Escrever uma frase ("Preciso, calmo, premium, técnico, novo — tipo Linear") que é o briefing de todas as escolhas. Cautelas: não deixar um slider arrastar o outro; o corte importa mais que o BPM (`director.md:83-91`). **Padrão para filme de lançamento é energético** qualquer que seja a marca; a calma da marca define o look, não a energia (`director.md:91-93`).
4. **Três direções genuinamente diferentes** em linguagem ou material, não só cor (`director.md:101-124`): A Fit; B Amplify; C Inesperada; **exatamente uma** de profundidade 3D; nunca três calmas. Cada direção: nome por referência real ("Linear changelog", "Apple bumper", "Kurzgesagt"), paleta com origem, logline, por que serve, sensação (rota, BPM, o que mostra em 3 s sem som), risco, mais **um quadro-chave real** (`director.md:132-142`, `157-158`). Se o usuário disser "só faz", escolher A, dizer em 1 linha o porquê e oferecer B e C (`director.md:155-157`).
5. **Formato** (`formats.md`): 17 formatos (sting 6–15 s, lançamento 30–90 s, demo de recurso 10–45 s, explainer 30–180 s, data story 15–60 s, manifesto cinético 8–30 s, logo reveal 3–6 s, showreel 10–20 s, hook/anúncio 9:16 6–20 s, lista em loop 8–25 s, galeria de prompts 12–35 s, trailer de jogo 30–60 s, loop 4–12 s, talking-head, step promo 15–30 s, tutorial 30 s–5 min, recap 15–45 s, antes/depois 6–20 s), cada um com esqueleto, linguagens que costumam servir e checagens (`formats.md:11-185`).
6. **Template de gramática** quando a narração se encaixa (`grammars.md:5-14`): `math-3b1b` (mecanismo que vira o próximo passo), `keynote-ui` (lançamentos, specs, 1 número), `finance-chart` (tendência com um ponto de virada, números conferíveis), `kurzgesagt` ("o que há dentro de X"), `vox-collage` (argumento com prints e documentos reais), `whiteboard` (raciocínio passo a passo), `storytime` (histórias na 1ª pessoa, piada com pausa), `kinetic-type` (listas e capítulos, até ~5 itens). Os demos são 2,5–3× mais densos que o ritmo real; sem narração usar `pace` 2–3 (`grammars.md:16`). Âncora na fala: `word`, `nth`, `offset`, `edge` (`grammars.md:34-47`); 2–5 cues por 3–8 s (`grammars.md:53`).

##### Categoria de produto → padrão A/B/C (`product-fit.md`)
Evidência: 48 vídeos de lançamento de alto engajamento no X, out/2026, ~40 campanhas independentes; "Shapes and personality are estimates, not measurements. Categories with N<5 are marked weak" (`product-fit.md:3-5`).

| Categoria (N) | Padrão | A Fit | B Amplify | C Inesperado |
|---|---|---|---|---|
| Modelo/lab de IA (9) | mechanism ou generative-field + 3d-object; 10–60 s, 0 cortes duros, BPM ~100 ou sem batida; azul-marinho/preto + 1 acento brilhante (`:23-26`) | mechanism com leitura ao vivo e um arco de convergência (`:27-29`) | subir uma dimensão: 2D → órbita 3D (`:31`) | um objeto fosco como teaser, 10 s (`:33-34`) |
| Recurso de app de IA (10, uma campanha) | continuous-morph ou cursor-demo, sting 16 s a ~2 s por batida, 110–140 BPM, branco + 1 cor de "mundo" (`:36-39`) | mundo cotidiano concreto que se desdobra na UI (`:40-41`) | colocar num lugar real (`:42-43`) | o filme é a demo do recurso (`:44-45`) |
| Dev tool / infra (12) | cursor-demo, 15–30 s, 0 cortes, quase preto ou branco puro (`:49-51`) | comando real digitado no 1º segundo, resultado mantido (`:52-53`) | kinetic-type com hype-cut sobre hardware real, 17 s, 19 cortes (`:54-57`) | ident de marca em linguagem de desenho técnico, 12–22 s (`:56-57`) |
| Design/criativo (3, fraco) | cursor-demo + continuous-morph a 115–130 BPM funk (`:62-63`) | uma cadeia de capacidades em 30 s | cartões pretos de capítulo como metrônomo | re-skin por tokens como gancho |
| Produtividade (4, fraco) | cursor-demo na UI clara do produto, 6–20 s (`:69`) | uma automação em 3 cliques | abertura live-action cinematográfica | passeio longo do fundador, ~3 min |
| Fintech (1, muito fraco) | cursor-demo, branco + índigo, sem palavras, chime de sucesso (`:76-77`) | herdar de dev tools e dizer que é herdado | — | — |
| Consumo (0 amostras) | "Start from AI app feature or design tool and mark as unverified" (`:79-80`) | — | — | — |
| Hardware (2, fraco) | 3d-object com cortes na batida (~1,5 s), eletrônico alto, rótulos mono (`:83-85`) | — | — | sem motion design, o teste bruto é o filme (`:85`) |
| B2B/eventos (2, fraco) | — | loop desenhado à mão calmo, 12 s, mudo (`:88`) | — | rosto + quadro monocromático (`:89`) |
| Jogos/entretenimento (2, fraco) | kinetic-type travado na batida, textura retrô/cartaz, 123 BPM teaser, 76 trailer (`:92-95`) | — | — | — |

Regras para as três direções: ao menos uma direção difere em **material** (live action, código, CG, vídeo de IA), não só em linguagem; se o produto gera mídia, oferecer a demo auto-referente como C; mudo-primeiro abaixo de 20 s, som-primeiro acima de 30 s ou com pessoas (`product-fit.md:96-100`).

##### Mapa das 20 linguagens para as famílias do modelo (Avaliação: julgamento meu, critério = o que a linguagem desenha na tela)
| Linguagem | Família | | Linguagem | Família |
|---|---|---|---|---|
| cursor-demo | N | | flat-world | C (rig 2D chapado; com viagem de escala, vizinha de E) |
| continuous-morph | N (UI) e D | | editorial-collage | F |
| card-montage | N | | hand-drawn | G |
| kinetic-type | D | | character | C |
| modular-grid | E (e D) | | 3d-object | B (K se fotorreal) |
| data-story | E | | generative-field | I |
| mechanism | E | | liquid-glass | N (com M se sobre foto) |
| system-diagram | E | | photo-led | M |
| showreel | D/E/I (mistura sobre uma "espinha") | | retro-digital | H |
| art-styles | I/F (mudança de era; depende de outro repositório) | | talking-head | L |

Nenhuma linguagem do HM corresponde à família **A** (2D chapado em mundo 3D com nanquim) nem a **J/K**; a família **A** não tem ficha no HM (Avaliação: lacuna, o mais próximo seria `3d-object` "matte, paper-model or clay looks", `languages/3d-object.md:17-18`).

##### Fichas curtas das linguagens que mais importam para os tipos de vídeo do estúdio
- **flat-world** (família C/E): formas chapadas com um gradiente suave e luz de borda, formas grossas e arredondadas, paleta saturada limitada; viagem de escala empurrando por dentro de um objeto; personagens pequenos como referência; movimento secundário constante (`languages/flat-world.md:11-16`). Easing: `sine.inOut` nos drifts, `OM.spring(0.15)` nas ações (`:20`). Som: ambiente, narração à frente, foley suave (`:24`). Template `kurzgesagt` (`:28`). Quebra com look genérico de banco de imagens, contornos demais, personagens sem propósito (`:32`).
- **hand-drawn** (G): traço que segue a velocidade da caneta (acelera nas curvas, desacelera nos cantos); **boil**: o traço treme a cada 2–3 quadros com semente; grão de papel; 1–2 tintas; escrita ~0,5 s depois da frase começar; fecha no quadro inteiro ou em loop reverso (`hand-drawn.md:14-19`). Build: SVG com dash offset; boil = `feTurbulence` re-semeado por 2–3 quadros do número do quadro (`:31-32`). Quebra com velocidade uniforme, boil em tudo, fonte manuscrita fingindo mão (`:36`).
- **character** (C): silhueta clara e poucas expressões (olhos fazem a maior parte da atuação), os 12 princípios visíveis, mundo simples com adereços que importam, batidas com virada e payoff (`character.md:13-17`); "do not draw people with code primitives when the style needs real character art (generate the art, then animate it)" (`:36-37`). Nota: em lançamentos de out/2026 não houve personagens animados (`:22-23`).
- **kinetic-type** (D): 1 ideia por batida; contraste de escala 300–400 px de palavra contra rótulos de 28–40 px; eixos variáveis (peso 300→900, largura 75→125) na batida; 110–140 BPM, 1–2 batidas por palavra no build, depois quebra, depois payoff; `expo.out` nas pancadas; mínimo 0,4 s por palavra curta (`kinetic-type.md:16-19,34-36,56-58`). Esqueleto de 12 s a 128 BPM (`:48-51`). Quebra com palavras demais por segundo, rotações aleatórias, fontes do sistema (`:60-62`).
- **data-story** (E): a pergunta primeiro, o gráfico depois; contagem que pousa no número exato na batida; destacar escurecendo o resto a 20–30 %; gridlines a 10–15 % de contraste; rótulos de eixo ≥ 32 px em 1080p; ≥ 2 s de pausa legível por gráfico; barras sempre a partir do zero; dado fictício leva selo "示意/illustrative" (`data-story.md:14-19,23-28,43-45`).
- **mechanism** (E, 3Blue1Brown): fundo escuro, traços brilhantes; objetos se transformam em vez de serem trocados; a cor carrega a identidade da grandeza; uma ideia nova por frase da narração; 0,8–1,5 s por transformação com `power2.inOut` (`mechanism.md:13-17,22`).
- **editorial-collage** (F): fontes reais como objetos físicos (textura de papel, sombra, leve rotação); marca-texto/círculo/sublinhado que se desenha quando o narrador diz; zoom até a linha exata e o resto escurece; deriva de câmera de mão; slides de papel com `power3.out` e 2–4° de rotação; planos de 0,5–1,5 s em anúncios (`editorial-collage.md:12-22`). "Fake documents" quebram (`:35`).
- **generative-field** (I): uma regra gera a imagem; paleta restrita (uma família de matiz + branco), mistura aditiva só onde a luz é o ponto; determinismo: posições = f(seed, t), nunca estado acumulado; Canvas 2D até 20 mil partículas, WebGL/Three.js acima (`generative-field.md:13-16,29-30`). Clichê a evitar: "blue particles forming a brain" (`:9-10`).
- **3d-object** (B): um objeto herói, luz de estúdio suave (principal + recorte + rebote), sombras de contato; órbita lenta a 2–4 s com `power2.inOut`; materiais fosco/papel/argila "avoid uncanny realism and render fast" (`3d-object.md:13-17,27`). Template `object-3d` com `OM3.stage/lights/cyc/logo/screen/gltf/film` (`:36-38`; `contract.md:67-74`).
- **photo-led** (M): fotos consistentes e com a mesma gradação; transições por formas (íris, máscara de linha, morph de retângulo); gráficos pintados por cima com um acento; 0,5–1,5 s por imagem em anúncios, pausa longa na imagem herói; "Ken Burns on everything" quebra (`photo-led.md:14-17,26`). Vídeo re-encodado all-intra (`ffmpeg -g 1`) e desenhado após `seeked` (`:22-23`).
- **retro-digital** (H): fontes bitmap/mono, `image-rendering: pixelated`, dithering; dissolução de pixels, scanlines, glitch na batida; render em baixa resolução interna e escala crisp; glitch = fatias com semente por 2–4 quadros (`retro-digital.md:13-21`).
- **continuous-morph, cursor-demo, card-montage, modular-grid, system-diagram, liquid-glass, showreel, art-styles, talking-head**: valores principais já estão nas tabelas acima; detalhes extras: cursor-demo cresce 1,3–1,55× no hover, encolhe 15 % no clique, câmera com zoom 1,6–3×, movimentos 0,3–0,8 s e leituras 1–2,5 s (`cursor-demo.md:18-19,32-34`); continuous-morph "all four in the top prompt gallery cleared 270 likes (median about 1,400)" mas era raro no geral (0 de 40 na onda do X) (`continuous-morph.md:6-10`) — **banido**: easing elástico, bursts de partículas, brilhos, crossfades, blur-ins, flips 3D, pausas > 1 s (`:42`); card-montage: 12 dos 54 filmes mais curtidos da galeria de prompts, 1,5–3 s por tela a 110–125 BPM (`card-montage.md:5-8,31-32`); modular-grid: eventos em oitavos a 115–130 BPM, sem bounce (`modular-grid.md:21-23`).

- Armadilha geral do HM: **texto não é validado por exemplos de nicho fora de tecnologia**; os exemplos de produto têm "ao menos uma direção em material diferente" como regra de ouro (`product-fit.md:96-98`).

#### Dados para o seletor (HM)
| Estilo | Família | Nichos/temas ideais | Gatilho de atenção | Custo | Tempo de produção | Motor | Pronto para usar? |
|---|---|---|---|---|---|---|---|
| kinetic-type / hype | D | claims, listas, slogans, finais, hooks 9:16 | palavra pousando na batida, escala 300–400 px | baixo | horas | HTML+GSAP | portar `y5_kinetic_type` e o método (não verificado no HF) |
| cursor-demo | N | recurso/fluxo de software | causa → efeito real, cursor com intenção | médio | horas | HTML+GSAP | método sim; código depende de `om.js` |
| continuous-morph | N/D | app de consumo, sting, loop | um elemento que nunca sai da tela | alto | dias | HTML+GSAP | método |
| data-story | E | métricas, recaps | gráfico que desenha e pousa o ponto | médio | horas | HTML+SVG | portar `t3_finance_chart` |
| mechanism (3b1b) | E | ciência, IA, matemática | transformação contínua, 1 frase = 1 mudança | médio | horas | canvas/SVG | portar `t1_3b1b` |
| flat-world (Kurzgesagt) | C/E | ciência, saúde, educação, "o que há dentro de X" | viagem de escala, mundo saturado | alto (arte) | dias | SVG/Canvas | portar `y1_kurzgesagt`; arte precisa de ilustração real |
| hand-drawn | G | ensino, causas em cadeia | traço que se desenha, boil | médio | horas | SVG | portar `y3_whiteboard` |
| editorial-collage | F | notícia, história, estudos de caso | evidência real, marca-texto | médio | horas | HTML | portar `y2_vox`; exige material real |
| character | C | histórias, infantil | emoção, gag | alto | dias | SVG/Canvas | só método; personagem precisa ser arte real |
| 3d-object | B | hardware, logos, premium | luz de estúdio, órbita | alto | dias | Three.js | portar `object-3d` (Three.js já roda no HF) |
| photo-led | M | viagem, comida, moda | fotos reais + máscaras de forma | médio | horas | HTML/ffmpeg | método |

### 2.2 rossark-motion-skill (RK) — método para fazer qualquer desenho "ficar vivo"

#### Ficha: "Motion For Anything You Draw"
- Família: C/G/M (animar ilustração, mascote, ícone, planta, fogo, gráfico) · Fonte: `RK/SKILL.md`, `RK/MOTION.md`, `RK/templates/`, `RK/tools/`
- Como reconhecer: movimento calmo, sem teletransporte, sem quique; ilustração que respira, pisca e olha ao redor (`RK/README.md:9`, `RK/MOTION.md:9`). Demos de 9–10 s em loop a 60 fps (`README.md:46-69`).
- Motor: **SwiftUI e React Native** (`RK/templates/swiftui/Motion.swift`, `templates/react-native/motion.ts`); na web "the same math on `requestAnimationFrame`" (`SKILL.md:319`). HyperFrames: **portar** (a matemática do relógio único, `track/flow/wave/loop/bell/seg/seeded` é pura em função de `t` e cabe em canvas/GSAP; os demos de Swift **não** rodam, exigem macOS 14+, `README.md:79-85`).
- Pipeline: (1) ler `MOTION.md` do projeto; (2) listar o que pode viver no desenho; (3) 1 ação principal + 2–3 loops de repouso; (4) separar a arte em camadas nos pivôs; (5) números em tokens; (6) checar quadro 0, quadros finais e emendas do loop (folha de contato a cada 4º quadro); (7) rodar as checagens; (8) entregar dizendo o que mexe e o que não foi visto em dispositivo (`MOTION.md:97-105`).
- Ferramentas: macOS 14+ para o render dos demos (`README.md:79`); `tools/sheet.sh` (ffmpeg + ffprobe, bash) e `tools/track_edges.py` (Python, só biblioteca padrão, precisa de ffmpeg) rodam no Windows via Git Bash/Python (não testado).
- LOCAL_GPT: nada pago ou de nuvem.
- Regras medidas (`RK/MOTION.md`):
  - Piscada: fecha em ~110 ms e reabre em ~190 ms; abaixo de ~100 ms tremeluz a 30 fps; exportar a 60 quando der (`:25`).
  - Receitas: respiração 1–2 unidades em 3–5 s; piscada a cada 3–4 s; inclinação de cabeça 3–6°; "esperando toque" = balanço a cada ~270 ms (squash 2 %, largura 2 %); fogo: inclinação 2–4° e esticada 3–6 % em duas ondas de períodos diferentes; planta balança 1,5–4° em 3–6 s; nuvens derivam em 20–60 s; raios de sol 30–60 s por volta; gráfico: desenho com barras escalonadas 40–80 ms (`:53-68`).
  - Curvas: viagem `(0.77, 0, 0.175, 1)`, entrada `(0.23, 1, 0.32, 1)`, saída ease-in, loops infinitos lineares (`:45-48`).
  - Atuação: seguir o pai lendo-o 90–140 ms antes; aterrissagem com squash 0,8 e volume preservado `width = 1 / height^0.6`; vista de cima: cabeça 40–50 % da altura (`:71-79`).
  - Interface: movimentos < 300 ms, saídas mais rápidas que entradas, nada nasce de escala 0 (`:30-33`).
- Roteiro / Áudio: não se aplica (é método de movimento).
- QA automático: `tools/sheet.sh VIDEO START DUR CROP [PER_ROW] [FPS]` gera folha de contato à taxa total de quadros; "Only the full frame rate shows the timing" (`RK/tools/sheet.sh:10-11`); `track_edges.py` mede borda do sujeito quadro a quadro para pegar movimento de 2 % (`track_edges.py:3-9`); `sample_colors.py` lê cores exatas (`MOTION.md:85`).
- Melhor para: mascote, ilustração de app, personagem simples, planta, chama, logo que "respira" — qualquer coisa que seja arte já separada em camadas. Pior para: tipografia, dados, 3D.
- Custo: baixo a médio; risco: precisa de arte em camadas (a skill não cria a arte).
- Código reaproveitável: `RK/templates/react-native/motion.ts` (6,2 KB) e `liveFace.tsx` (8,3 KB), MIT (`RK/LICENSE`). Os `.swift` só como leitura.
- Armadilhas: agente troca desenhos (rosto teletransporta), move cada pose com tween próprio e para em cada pose, tudo em sincronia, piscadas curtas demais, linha fina onde duas formas se encontram (`README.md:25`).

### 2.3 ClaudeAnimationBase (CAB) — kit "Clawd pintado" em p5.js + p5.brush

#### Ficha: Clawd handmade (pincelada + nanquim que fervilha, 2D chapado)
- Família: C (cartoon 2D) com G (traço que "ferve") · Fonte: `CAB/ANIMATION_GUIDE.md`, `CAB/src/`, `CAB/render.mjs`
- Como reconhecer: tudo pintado com pincel e linha de tinta, linhas que tremem 12 vezes por segundo (`BOIL`), 2D chapado, cores suaves sem preto nem branco puros (`ANIMATION_GUIDE.md:30-33`). Demo de 11 s (`README.md:26`).
- Motor: p5 ^2.3.3 + p5.brush ^2.2.3 + puppeteer-core ^25 (`CAB/package.json`), render em Chrome headless por `render.mjs`. HyperFrames: **portar** — "Frames are pure functions of time" (`ANIMATION_GUIDE.md:227`), logo cabe num `hf-seek` com p5 desenhando de `t`; o render lento de preenchimentos de aquarela sem GPU ("seconds per frame", `README.md:19`) pesa.
- Pipeline: (1) storyboard escrito antes de código; (2) construir cena a cena; (3) revisão: folha de contato, faixa com **todos** os quadros de um momento, recortes em resolução cheia; (4) `node render.mjs --clip --out=out/video.mp4` (`README.md:21-24`; `ANIMATION_GUIDE.md:113-210`).
- LOCAL_GPT: nada pago (Claude como autor e p5/Chrome/ffmpeg locais).
- Regras medidas (`ANIMATION_GUIDE.md`): Clawd em plano médio com `u` 20–28 e em close 40–70; `u` < 12 só para plano geral e nunca o vídeo todo (`:68`); `BOIL` re-semeado 12 vezes por segundo (`:29`); tudo em uma batida `PROJECT.bpm` (`:69`); **sem texto** (nada de letreiros, legendas ou balões com palavras) (`:35-40`); **toda emenda tem transição** (varredura de pincel, íris, whip pan, match cut, corte na ação) (`:73-80`); "something happens in every scene" (`:42-47`); "um read por vez" e tempo pelo que o espectador precisa entender (`:49-61`); proibido 3D: o personagem gira por vistas desenhadas (frente → 3/4 → lado → costas) (`:31`).
- Áudio: opcional; BPM e `offset` do 1º tempo forte em `config.js`; acertos e cortes nas batidas; "lyrics are not text" (`:414-421`).
- QA: folha de contato, faixa de quadros, `crop-at` seguindo um ponto do mundo (`:174-181`); lista de falhas comuns (`:423-440`).
- Melhor para: curta autoral de 10–60 s com 1 personagem, tom "feito à mão" (animação infantil/fábula). Pior para: qualquer coisa com texto, dados ou realismo.
- Custo: médio (storyboard + revisão de folhas); aquarela do p5.brush é lenta em CPU.
- Código: `CAB/src/clawd.js` (51 KB, personagem), `core.js` (22 KB: pintura, tempo, câmera, luz, papel), `timeline.js` (varredura de pincel), MIT (`CAB/LICENSE`). **O personagem Clawd é imagem de marca de terceiros** — usar o método, trocar o personagem (Avaliação; o `LICENSE` é MIT para o código, sem cláusula separada visível).
- Lições: "Don't reuse its story, night sky, hills, star or shot structure" do demo (`:445`); amarelo sobre azul pintado vira verde sujo porque o p5.brush mistura como pigmento: usar `glow()` para luz (`:32`).

### 2.4 take-one, video-shotcraft, explainroo, win4r, governança do OM
Não cobertos nesta rodada (fora do escopo definido por prioridade); continuam em FALTOU LER no relatório 07.

### 2.5 O que o OM tem de animação que o 07 não leu (skills `creative/`, média prioridade)

#### Ficha: ink-theater (`ink-sketch`) — mascote que executa uma ideia abstrata
- Família: G/C · Fonte: `OM/skills/creative/ink-theater.md`
- Como reconhecer: mundo **preto no branco**, mascote deadpan (olhos de ponto branco) que opera uma engenhoca de baixa tecnologia para encenar um conceito abstrato (`:6`). Cor estrita: preto = estrutura e mascote, laranja = só fluxo e setas, vermelho = problema, azul = estado final bom; ≥ 35 % de espaço negativo, sujeito 40–60 % (`:29-32`).
- Motor/HF: "Runtime: HyperFrames (atelier)" (`:3`): **roda**, 1 timeline GSAP pausada em `window.__timelines`, springs de forma fechada, boil por semente fora da timeline, sem `repeat:-1` (`:54-55`). Licença do OM: **AGPL-3.0** (`OM/LICENSE:1-2`, texto GNU Affero v3). O motor `ink-theater/ink-theater.js` está no repositório; a skill credita "Ian's Xiaohei MIT skill" (`:4`).
- Método: conceito abstrato → **uma AÇÃO física** → **um OBJETO de baixa tecnologia** → mascote **executa** a ação no objeto; "If you can delete the mascot and the metaphor survives, it's decoration — redo it" (`:10-14`). Seis arquétipos com receita de movimento: contraption, antes/depois, jornada com armadilhas, um→muitos, empurrar/momentum (lento forçado `power1` e rolagem rápida `power2.in`), poço/extrair (`:20-27`).
- Personagem que anda/dança: `InkPuppet` + 12 clipes de mocap CMU (walk, run, climb, march, shuffle, jump, kick, sit, wave, twist, dance_spin, dance_glide); "NEVER loop one clip" (`:46-47`).
- Armadilhas: fonte manuscrita precisa ser o TTF completo `patrickhand.ttf` (subset do Google Fonts cai em serifa); texto de balão em `<div>` HTML, não em canvas (`:53`).
- Melhor para: ideias abstratas e metáforas (finanças, produtividade, hábitos, processos), vídeo explicador sem arte pesada. Custo baixo; **substitui personagem desenhado caro**.

#### Ficha: animated-drawing — desenho/foto do usuário ganha movimento com mocap
- Família: C/M · Fonte: `OM/skills/creative/animated-drawing.md`
- AnimatedDrawings da Meta (código MIT, "repo archived 2025", `:4`): detecta 16 articulações no desenho e re-mira um BVH por malha ARAP; só humanoide, sem efeito de "se desenhando", textura esticada em zoom (`:8`, `:69`).
- Modo A (personagem de demo + movimento pré-pronto): "verified on Windows", Python 3.8 via uv, ~10–12 s por clipe em CPU, sem Docker (`:21-32`). Modo B (rig automático): Docker TorchServe + modelos de 311 MB e 357 MB, ~16 GB de RAM; no Windows só pelo contêiner (`:34-38`).
- Integração com HyperFrames: GIF congela no render determinístico, converter para WebM VP9 com alfa (`:61-62`); `<video>` deve ser filho direto do palco com `id` próprio (`:63`).
- Gerar o personagem exige gerador de imagem (FLUX/Imagen = **nuvem/paga**, `:15-16`): substituir pela ponte ChatGPT (`cine-studio-ai`).

#### Ficha: animation-pipeline e short-form (cartões de regras)
- animation-pipeline: fps 30 padrão, 24 cinema, 60 UI, 12–15 "stylized/limited" (`animation-pipeline.md:39-48`); easing padrão `easeInOutCubic (0.65, 0, 0.35, 1)`, nunca linear para movimento (`:30,70`); antecipação 2–3 quadros; overshoot 10–15 % e acomodação em 3–5 quadros; pausa em pose-chave 6–12 quadros; máx. 5 cores da paleta; H.264 CRF 18–20 (`:28-37`). Escolha entre Remotion (dados, React) e HyperFrames (tipografia cinética, promos, UI) (`:9-20`).
- short-form: 1080×1920; zona segura universal 900×1400; gancho em 1–2 s; legenda obrigatória (85 % assistem mudo); texto ≥ 42 px; mudança visual a cada 1–3 s; −14 LUFS e −1 dBTP; música 120–140 BPM energética, 90–110 explicadores (`short-form.md:9-19`); zonas mortas: TikTok topo 108/base 320, Reels 210/310, Shorts 120/300 (`:23-28`); duração × conclusão: 0–15 s 92 %, 16–30 s 84 %, 31–60 s 68 %, 60 s+ 48 % (`:45-50`; **números de fontes de terceiros sem medição própria**).

### 2.6 O que continua sem leitura no OM
`skills/pipelines/*` (120 diretores), `skills/creative/{storytelling,commercial-product-video,screen-recording,manim-usage,...}.md`, `skills/meta/*`: **não lidos**.

---

## 3. Complemento do relatório 06 — repositórios de motores e render

### 3.1 pixelfx (PFX)

#### Ficha: pixelfx — 244 efeitos pixel art em código, atuados
- Família: **H** (pixel art) com J (partículas simuladas) · Fonte: `PFX/README.md`, `PFX/src/fx/<categoria>/<nome>.js` (21 categorias, `README.md:31-53`)
- Como reconhecer: fogo, explosões, magia, clima, UI, pickups, transições e bichinhos em pixel art; os que envolvem personagem são "atuados": preparação, congelamento no impacto, recuperação (`README.md:12-13`). Esqueleto 3D de ossos fixos renderizado em poucos tons chapados com uma linha de tinta, "the way Dead Cells makes its sprites" (`README.md:210-212`; poses em passos de 12 fps, partículas em taxa total, mesmo parágrafo).
- Motor: JS puro, **zero dependências** (`README.md:60`), duas buffers (`color` + `light` aditivo) (`:205`). Dois tipos: efeito puro `draw(p, t, o)` em função só de `t` (loops sem emenda); efeito simulado `create(o)` que passa partículas reais a 120 Hz, "so sparks bounce and smoke rolls the same at any frame rate" (`:202-203`; `PFX/docs/AUTHORING.md:17`). **Tudo semeado** (`:207`). HyperFrames: **roda** — desenhar num canvas pequeno (ex. 320×180) e escalar com `image-rendering: pixelated`, avançando `update(dt)` até o `t` pedido em cada `hf-seek`; os simulados precisam ser **re-simulados do zero** ou salvos por quadro para saltar no tempo (Avaliação).
- Pipeline: `node tools/render.mjs <id> [--gif|--mp4|--sheet|--all]` gera `records/<id>/contact.png` e animações (`README.md:175-179`); `tools/sheets.mjs` exporta tudo em PNG transparente + JSON estilo Aseprite (`:89-91`); `tools/check.mjs` acha "spills, seams, unseeded randomness, slow frames" (`:176`). Qualquer efeito aceita `palette` (rampa escuro→claro de hex) (`:93-98`).
- Ferramentas: Node ≥ 18, esbuild só em dev (`PFX/package.json`); ffmpeg opcional para GIF/MP4 (`PFX/skills/pixelfx/SKILL.md:5`). Windows: Node puro, sem ressalva no texto.
- LOCAL_GPT: nada. **Fonte "Patch Pixel" em `gallery/fonts` NÃO é MIT** (`README.md:219-220`; `NOTICE.md`).
- Regras: resolução de jogo `createFrame(320, 180)` no exemplo (`README.md:66`); congelamento `stop: 0.14` s no impacto com `shake: 0.18` (`:120`); poses em passos de 12 fps (`:180`).
- Melhor para: jogos retrô, **nicho gamer/retrô**, transições e efeitos de impacto em vídeos de gameplay, temas de fantasia (efeitos de RPG como cura, escudo e auréola existem, `README.md:45`). Pior para: realismo, dados, texto.
- Custo: baixo; efeitos prontos, dá para recolorir por paleta. Vale a pena: **sim**.
- Licença: MIT para código e efeitos, com partes adaptadas de Hugo Duprez (MIT) e Hollow Crown (MIT) (`README.md:219-220`; `NOTICE.md`).

### 3.2 reanimate (RE)

#### Ficha: reanimate — engenharia reversa de animação (grava, mede, reconstrói, compara)
- Família: N/E (UI animada, web) · Fonte: `RE/README.md`, `RE/skills/reanimate/`
- O que é: skill do Claude Code que grava a animação original em navegador headless a quadro fixo, escreve uma "spec" por elemento e propriedade (início, duração, de→para, easing, stagger), reconstrói com CSS/Framer Motion/GSAP/three.js, **grava a cópia do mesmo jeito e compara**, repetindo 2–5 rodadas (`RE/README.md:44-49`).
- Níveis de fidelidade: "Moves the same" (padrão: tempo com erro até 80 ms, família de easing, distância), "Looks the same" (≤ 2 % de pixels diferentes), "Yours on top" (`README.md:58-62`).
- Limiares de aprovação (de `verify.md`): erro de início/duração ≤ 0,08 s (dois quadros a 25 fps) (`RE/skills/reanimate/references/verify.md:21`); easing: mesma família e RMSE ≤ 0,05 (`:22`); incompatibilidade média de pixels ≤ 2 %, nenhum quadro acima de 5 % (`:30`); canais de GL: erro médio ≤ 5 % da faixa (`:38`); parar após 5 rodadas sem progresso (`:60`).
- Motor/HF: Bun ≥ 1.1 + Playwright 1.64 + ffmpeg-static + pixelmatch (`README.md:41`; `scripts/package.json`); **"macOS or Linux (Windows is untested)"** (`README.md:41`). Não renderiza vídeo final; é **instrumento de medida**. O relógio virtual (`scripts/inpage/clock.js:1-6`) torna a captura idêntica a cada vez, mesma ideia do `hf-seek`.
- LOCAL_GPT: "No API keys" (`README.md:41`); ~250 MB de ffmpeg + Chromium na primeira vez.
- Licença: MIT (`RE/LICENSE`). O repositório mostra clones de marcas (Stripe, Vercel, Clerk, Resend…) em `site/public/examples/*`: "Fonts, images and code from another site still belong to their owners" (`README.md:98`); **não reaproveitar os exemplos**.
- Vale a pena? **Como método de QA para "recriar um vídeo/animação"** (complementa a skill `reverse-any-video`, que já mede quadro a quadro): sim, em especial os limiares acima. Como estilo de animação: não.

### 3.3 argo (ARGO)

#### Ficha: argo — demo de produto com Playwright, voz e zoom pós-exportação
- Família: **N** · Fonte: `ARGO/README.md`, `ARGO/src/`, `ARGO/docs/superpowers/specs/2026-07-06-hyperframes-integration-design.md`
- O que é: "Turn Playwright demo scripts into polished product demo videos with AI voiceover" (`ARGO/package.json:4`; `README.md:16`). Fluxo: TTS → gravar (Playwright) → alinhar → ffmpeg (`README.md:26-38`). Dois arquivos por demo: script `.demo.ts` + manifesto de cenas `.scenes.json` (`README.md:68-120`).
- Recursos: cursor humano e destaque de clique (`README.md:143-187`), transições de cena e **18 shaders de transição** (adaptados do HyperFrames; `docs/.../hyperframes-integration-design.md:43`), speed ramp, movimentos de câmera pós-exportação (`zoomTo`), export multi-formato, legendas.
- **Integração HyperFrames (a mais forte da lista):** blocos e componentes do catálogo do HyperFrames (142 itens, 109 blocos, 25 componentes, 8 exemplos; `...design.md:11`) são instalados com `argo add` e pré-renderizados por `seek` do timeline quadro a quadro em Chromium headless (`...design.md:77-85`). Ambos "convergiram no mesmo primitivo: uma timeline GSAP pausada sob um atributo `data-*`" (`...design.md:9`). Ou seja: **o contrário** do que se quer (HyperFrames dentro do argo), mas prova que blocos do registry tocam fora do HF.
- Motores de voz (`ARGO/README.md:511-517`): **locais**: `kokoro` (padrão, ~410 MB), `mlx-audio` (Python, Apple), `transformers` (~380 MB); **nuvem paga**: `openai` (`OPENAI_API_KEY`), `elevenlabs`, `gemini`, `sarvam`. Substituto: gravação do VoiceStudio (VoxCPM2) como WAV de cena em vez do TTS (o argo alinha clipes de áudio nos instantes das cenas; `README.md:27-38`).
- Windows: Node ≥ 20, ffmpeg via `choco` (`README.md:482-493`), `mlx-audio` só Apple Silicon.
- Licença: MIT (`ARGO/LICENSE`); shaders adaptados do HyperFrames sob **Apache-2.0**, com cabeçalho de atribuição (`...design.md:43`).
- Vale a pena? Para **demo de produto/SaaS gravado de verdade**: sim, mas o estúdio já tem `editar-video` + HyperFrames; é útil o padrão "cena + narração alinhada + zoom pós". Para nichos criativos (café, infantil): não.
- Não lidos: `CLAUDE.md` (53 KB), `skills/argo-guide/SKILL.md` (40 KB), `src/**` (só nomes).

### 3.4 video-use (VU)

#### Ficha: video-use — edição de gravação por conversa (família L)
- Família: **L** · Fonte: `VU/SKILL.md`, `VU/helpers/*.py`
- O que é: "edit videos with Claude Code": transcreve, corta fala e silêncio, aplica grade e legendas, gera animações em paralelo (HyperFrames, Remotion, Manim ou PIL) e se autoavalia em cada corte (`VU/README.md:7-21`). O LLM "never watches the video; it reads it": transcrição de palavras em texto (~12 KB `takes_packed.md`) + imagem composta sob demanda (`README.md:73-90`).
- Motor: Python (uv) + ffmpeg; animações em HyperFrames por slot (`npx --yes hyperframes init . --example blank`, `VU/SKILL.md:214`) com **Node ≥ 22** (`:65`).
- **12 regras duras** (`VU/SKILL.md:22-33`): legenda aplicada **por último** na cadeia; extrair por segmento e concatenar com `-c copy`; **fades de áudio de 30 ms em cada fronteira** (`afade ... d=0.03`); overlays com `setpts=PTS-STARTPTS+T/TB`; SRT em tempo de saída; nunca cortar no meio de uma palavra; **margem de 30–200 ms em cada borda de corte** (a transcrição deriva 50–100 ms); transcrição palavra a palavra; cache de transcrição; sub-agentes em paralelo para animações; **confirmação da estratégia antes de executar**; tudo em `<videos_dir>/edit/`.
- Corte: exemplo real de 50 ms antes da primeira palavra e 80 ms depois da última (`:113`).
- Legenda `bold-overlay`: ~2 palavras por bloco, MAIÚSCULAS, quebra em pontuação e pausas ≥ 0,3 s, nunca um bloco < 0,35 s, Helvetica 18 Bold com contorno 2, `MarginV=35`; `natural-sentence`: 4–7 palavras, `MarginV=60–80` (`:188-197`).
- Grade: presets `subtle` (`contrast=1.03:saturation=0.98`), `neutral_punch` (`contrast=1.06` + curva S), `warm_cinematic` (+12 % contraste, −12 % saturação, só opt-in "too aggressive for standard launch content") (`VU/helpers/grade.py:38-60`).
- Áudio: música e efeitos: masterizar uma vez; loudnorm em duas passagens a **−14 LUFS, pico verdadeiro ≤ −1 dBTP**; começar o efeito `attack` segundos antes do quadro de contato (`SKILL.md:277-279`). Sincronia de payoff: começar a animação `reveal_duration` antes da palavra falada (`:228`).
- LOCAL_GPT: **ElevenLabs Scribe (pago, nuvem)** para transcrever (`VU/helpers/transcribe.py:1`; `.env.example` pede só `ELEVENLABS_API_KEY`). Substituto local: Whisper/WhisperX (já usado pela skill `editar-video`). Os demais passos são ffmpeg local.
- Licença: MIT (`VU/LICENSE`). `skills/manim-video/` com 13 referências (visual-design, camera-and-3d, paper-explainer…) **não lidas**.
- Vale a pena? **As regras duras sim** (copiar para `editar-video`); o programa em si depende de Scribe; baixa prioridade como ferramenta.

### 3.5 lygia (LY)
- **Licença: Prosperity Public License 3.0.0**: grátis para uso **não comercial**; uso comercial só 30 dias de teste, um por empresa (`LY/LICENSE.md:1,9,21`). Pessoal/hobby e organizações sem fins lucrativos não contam como comercial (`LY/LICENSE.md` seções "Personal Uses" e "Noncommercial Organizations"). Há uma "Patron License" para patrocinadores (`README.md:216-220` segundo o relatório 06, não revalidado aqui). **Para uso comercial pela empresa: tratar como proibida sem licença paga**.
- O que é: biblioteca de funções de shader, "um arquivo por função", cabeçalho YAML, `#include` e opções por `#define` (`LY/DESIGN.md:4-13,23-36,55`); GLSL, HLSL, WGSL, Metal e CUDA (`DESIGN.md:13-21`). Pastas: `animation/` (easing, spriteLoop), `color/` (blend, dither, palette, mixSpectral…), `distort/`, `draw/`, `filter/` (kuwahara, edge, bilateral, boxBlur, gaussianBlur, fibonacciBokeh, radialBlur, sharpen…), `generative/`, `lighting/` (inclui `gooch.glsl`; não há `toon.glsl`), `sdf/`, `simulate/`.
- `filter/kuwahara.glsl`: "oil-painting-like image", mas "extremely computationally expensive… best used for still images" (`LY/filter/kuwahara.glsl:5`). Útil para olhar de pintura em **imagem estática** (família M/I).
- HyperFrames: shaders rodam em WebGL/WebGPU dentro do canvas; precisa de resolvedor de `#include` (vite-plugin-glsl, `README.md:~86`) ou do servidor lygia.xyz (**rede**; evitar).
- Substitutos MIT do three.js (existem no repositório, **não** abertos): `ToonShader.js`, `HalftonePass.js`, `SimplexNoise.js`/`ImprovedNoise.js`, `curlNoise.js` (TSL), `webgpu_postprocessing_outline.html`, `..._pixel.html` (listados em 06 §8; **não verificados nesta rodada**).
- Não lidos: `README_*`, `EXAMPLES.md`, `CONTRIBUTE.md`, 94 testes, corpos dos shaders de `generative/`, `draw/`, `color/`, `simulate/`, `distort/`.

### 3.6 three.js e GSAP — itens opcionais
Não lidos nesta rodada (`webgpu_postprocessing_outline/pixel`, CSM, PCSS, VSM, `HalftonePass`, `ToonShader`, `SimplexNoise`, `curlNoise`; GSAP `Flip.js`, `SplitText.ts`). Importância: baixa para o seletor; os efeitos de contorno, halftone e toon são os substitutos naturais de lygia para o "look" **A** (nanquim) e **F** (colagem). Nada afirmado sobre eles além do que o relatório 06 já registrou.

### 3.7 Itens de baixa prioridade (06): por que não importam
`mrdoob__three.js` testes/infra e `GSAP` tipos: infraestrutura; `pmndrs__*`: pós-processamento e física já cobertos no 06; `lygia/test/` (94 testes): só valida shaders.

---

## 4. Complemento do relatório 08 — design, prompts, áudio
- **Open Design `design-templates/hyperframes/SKILL.md`** (linhas 1–124 lidas): descreve o fluxo de render **dentro do OD**: scaffold determinístico (`media scaffold`) escrevendo `hyperframes.json`, `meta.json` e `index.html` com GSAP e `window.__timelines.main` já registrado (`OD/design-templates/hyperframes/SKILL.md:56-71`); render despachado ao daemon do OD porque `puppeteer` pendura sob o sandbox do Claude Code (`:73-78`); "Skip the Visual Identity Gate inside OD" (`:108-116`) com padrão escuro `#0b0b0f` + acentos `#ffb76b` e `#7da4ff` (`:113-115`). **Instruções de terceiros (só registrar):** mandam pular o portão de identidade visual; o GE Studio não deve herdar isso.
- Resto do FALTOU LER do 08 (`transitions/css-*`, 22 templates de vídeo, 19 exemplos `motion-*`, catálogo dos 229 plugins, taste-skill TS, 643 prompts AW, earshot ES, librosa LR, Blender BL, After Effects AE): **não lido**. Lista de prioridade para outro agente: `docs/MAKE.md` do earshot (tabela de papéis do set "film", 112 KB), os 19 `motion-*/example.html` e `skills/animate/references/RECIPES.md` do OD.

## 5. Complemento do relatório 10 — OpenMontage
- Lido: `skills/creative/{ink-theater, animated-drawing, animation-pipeline, short-form}.md` (seção 2.5). `LICENSE` é **AGPL-3.0** (`OM/LICENSE:1-2`): copyleft de rede; usar como referência de método, não copiar código para dentro de uma ferramenta distribuída sem rever.
- **Não lido** (continua em FALTOU LER): `tools/` (silence_cutter, auto_reframe, green_screen, video_stitch, character_animation…), `lib/*`, `backlot/`, `tests/`, 10 skills `threejs-*`, `manimgl/manimce-best-practices`, `d3-viz`, `remotion-best-practices`, as `.agents/skills` do HyperFrames (comparar por hash com as skills do estúdio).
- Pelo nome, `.agents/skills/` traz `canvas-procedural-animation`, `character-animation-qa`, `character-rigging` e `hyperframes-animation` (**só listagem do diretório**); são candidatas a próxima rodada para as famílias C e G.

---

## 6. Dados para o seletor (consolidado do complemento)
| Estilo | Família | Nichos/temas ideais | Gatilho de atenção | Custo | Tempo de produção | Motor | Pronto para usar? |
|---|---|---|---|---|---|---|---|
| Método de seleção do HM (forma × personalidade → linguagem) | todas | qualquer pedido de vídeo de **produto/tech** | — | baixo (é método) | minutos | texto | **sim, como tabela de decisão**; calibrar para nichos fora de tech |
| pixelfx | H | gamer, retrô, fantasia, impactos, transições | efeito "atuado" com congelamento no impacto | baixo | minutos | JS puro + canvas | **sim** (MIT; trocar fonte Patch Pixel) |
| ink-theater (OM) | G/C | conceito abstrato, finanças, produtividade, processo | metáfora física com mascote deadpan, preto-branco + laranja/azul | baixo/médio | horas | HF (GSAP) | sim, mas repositório AGPL; reimplementar método |
| Clawd p5.brush (CAB) | C/G | fábula, infantil, curta autoral | linha que ferve + pincelada, nada de texto | médio | horas/dias | p5.js | portar |
| rossark (RK) | C/G/M | mascote, ilustração de app, ícone vivo | respiração e piscada calmas | baixo | horas | matemática de relógio único | método sim; código é Swift/RN |
| animated-drawing (OM) | C/M | "seu desenho ganha vida" | novidade | médio | horas | Python 3.8 + WebM com alfa | parcial (rig automático exige Docker + 16 GB) |
| argo | N | demo de produto gravada | zoom + narração alinhada | médio | horas | Playwright + ffmpeg | não necessário |
| video-use | L | talking head, cortes | cortes limpos, legenda 2 palavras | médio | horas | Python + ffmpeg | regras sim; Scribe é pago |
| reanimate | N/E | recriar animação web | — | alto | horas | Bun + Playwright | só como método de QA |
| lygia | I/M | shader, olhar pintado | — | baixo | horas | GLSL | **licença não comercial** |

## 7. Lacunas e dúvidas
1. **Se o HyperFrames desenha um filme do HM como está**: não testado. Teste prático: pegar `HM/templates/blank/index.html` (6 KB, lê `vendor/om.js`) e rodar no HyperFrames.
2. **Cobertura de nicho do seletor do HM**: a evidência é de lançamentos de produtos tech no X em out/2026 (48 filmes de ~40 campanhas, N por categoria 0–12); "Consumer app: no sample" (`product-fit.md:79-80`); nada sobre alimentos/bebidas (café) ou infantil, que são temas comuns no estúdio. A coluna "Calmo/premium × Story" aponta photo-led/talking-head/flat-world, mas é extrapolação.
3. As 8 gramáticas de `HM/runtime/clip/grammars/*.js` são códigos de 13–27 KB: **corpo não lido**; sem ele não dá para afirmar o que cada `cue kind` aceita.
4. HM `techniques.md`, `rhythm.md` §3–9 e `sound.md` não lidos; os números de áudio do 07 (−18 LUFS música, ~12 LU abaixo da narração, −1,5 dBFS) dependem de `sound.md:26,196`, **não reconferidos aqui**.
5. Linhas 36, 72, 77, 87, 88, 93, 103, 106 do `SKILL.md` do HM foram truncadas na leitura; só citei o que apareceu inteiro.
6. `pixelfx`: o salto no tempo de efeitos **simulados** a 120 Hz no HyperFrames não foi testado.
7. A cláusula da "Patron License" do lygia (`README.md:216-220`) veio do relatório 06 e não foi reaberta.
8. Itens fora do escopo (seção 1) seguem sem leitura.

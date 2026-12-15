# 14 · Complemento dos relatórios 09 (Remotion), 11 (open-design) e 12 (impeccable)

Agente S2 · 01/12/2026 · formato de `MODELO-RELATORIO.md`. Convenções de caminho nas provas:

- `OD/` = `scratchpad/repos/nexu-io__open-design/`
- `RMT/` = `scratchpad/repos/remotion-dev__remotion/`
- `IMP/` = `scratchpad/repos/pbakaus__impeccable/`
- Arquivos de trabalho meus (fora dos materiais): `scratchpad/work/ds-catalog.txt`, `generics-tokens.txt`, `generics.txt`, `pt.py`, `pt2.py`, `pt3.py`, `mt.py`. Os `.py` só leem JSON dos materiais e imprimem (nenhum código dos materiais foi executado).
- Todo material de terceiros é DADO. Onde um arquivo manda "faça X", só registrei que ele manda.

---

## Inventário do que li (visão geral)

| Parte | O que li | Como |
|---|---|---|
| 11 · `OD/design-systems/` | 151 pastas de sistemas + `_schema` (152 diretórios com `DESIGN.md`+`manifest.json`; o README diz 151, `design-systems/README.md:7`) | catálogo dos 152 por script de leitura (linha 4 do `DESIGN.md`, famílias, 6 primeiros hex, nº de linhas); `tokens.css` dos 59 pacotes curtos (≤72 linhas) por extração de 10 variáveis |
| 11 · `DESIGN.md` lidos inteiros | `atelier-zero` (316 linhas), `warm-editorial` (65), `cafe` (71) | inteiro |
| 11 · `DESIGN.md` lidos em grande parte | `kami` (linhas 1-200 inteiras + grep do resto), `duolingo` (1-90 + Motion), `hud` (1-95 + Do/Don't), `mission-control` (1-16, 100-125, 423-440), `starbucks`, `theverge`, `wired` (seções 1 e fontes), `trading-terminal` (1-16, 60-80, 159), `totality-festival` (cabeçalho), `urdu` (1-20) | trechos (por limite de contexto; o "inteiro" só vale para os 3 acima) |
| 11 · pacotes | `retro/manifest.json`, `retro/tokens.css`, `retro/source/evidence.md`, 1 par `apple/DESIGN.md` x `DESIGN-pt-br.md` | inteiro |
| 11 · `OD/design-systems/README.md`, `OD/CONTEXT.md`, `OD/LICENSE` (cabeçalho), `OD/README.md` (linhas 92-102, 241, 414-446, 745-760) | inteiros os dois primeiros; os outros por trecho | |
| 11 · `OD/prompt-templates/` | 107 JSON (49 image + 58 video): metadados de todos os 58 de vídeo e contagem de licença dos 107; `prompt` inteiro de 6 (brand-sizzle, saas-promo-30s, product-reveal, tiktok-karaoke, money-counter, vintage-disney, modern-rural) | script de leitura |
| 11 · `OD/design-templates/` | 116 pastas listadas; `magazine-poster`, `social-carousel`, `image-poster` (`SKILL.md`), `open-design-landing/assets/imagegen-prompts.md` (linhas 1-90), `guizang-ppt/SKILL.md:110-175` | trechos/inteiros |
| 11 · `OD/craft/` | `animation-discipline.md` (154 linhas), `anti-ai-slop.md`, `color.md` (1-60) | inteiros; os outros 9 arquivos do `craft/` só listados |
| 11 · `OD/story/` e `OD/charts/` | `story/STORY.md` = 0 bytes (vazio); `charts/open-design/` = chart Helm (Kubernetes) | listagem + `wc` |
| 11 · `OD/docs/motion-templates/` | `catalog.json` (286 modelos) por estatística + 12 amostras; `README.md` 1-60 | script de leitura |
| 09 · Remotion | `RMT/LICENSE.md`, `packages/docs/docs/{encoding,prores,5-0-migration,license/faq}.mdx` (trechos), `videos/jumpcuts.mdx` (inteiro), `recorder/{is-it-for-me,captions}.mdx` e listagem de `recorder/*`, `packages/transitions/src/` (listagem + `timings/spring-timing.ts`) | trechos |
| 12 · impeccable | `IMP/crates/context/src/palette.rs` (inteiro), `palette_data.rs` (inteiro, 136 linhas), `roll_selection.rs` (1-80 + lista de funções), `concept_seed.rs` e `seed_text.rs` (só índice de funções e constantes), `taste.rs` (índice) | inteiro/trechos |

Não li (e por isso não afirmo nada sobre): `OD/skills/` (171 pastas, coberto por 08), `OD/apps`, `OD/packages`, `OD/plugins`, `OD/e2e`, `OD/tools`, os 391 arquivos `DESIGN-<idioma>.md` (traduções; ver 11.1), os 4 JSON derivados por pacote (`design-tokens.json`, `components.manifest.json`, `tailwind-v4.css`, `components.html`) e `preview/`.

---

# PARTE A · Complemento do relatório 09 (Remotion)

## A.0 O que mudou em relação ao 09

1. **Licença: o limite é "até 3 pessoas" grátis, "4 ou mais" paga.** O 09 escreve "limite de 4 pessoas" (relatório 09, seção 8). O material diz:
   - `RMT/LICENSE.md:21`: "a for-profit organization with up to 3 employees" pode usar de graça;
   - `RMT/packages/docs/docs/license/faq.mdx:22`: "an organization or team of individuals with up to 3 people";
   - `faq.mdx:255` chama de "4-person threshold" o ponto em que a empresa passa a precisar de licença.
   Para o estúdio de 1 pessoa nada muda. O ajuste é de redação: 3 grátis, 4+ pagos.
2. `RMT/LICENSE.md:5` ainda avisa que "In Remotion 5.0, the license will slightly change"; a mudança está em `5-0-migration.mdx:245-256` (terceirizados passam a contar no tamanho do time; termos novos). A chave `"free-license"` é exigida na 5.0 (`5-0-migration.mdx:45`).
3. **Telemetria obrigatória só para licença de empresa** (`5-0-migration.mdx:40-45`). Quem usa a grátis passa `"free-license"`. Custo/nuvem: nenhum para o estúdio.

## A.1 Fichas novas (família L e geral)

#### Ficha: Jump cuts com `<Series>` + `<Video>` pré-montado (Remotion)
- Família: L · Fonte: `RMT/packages/docs/docs/videos/jumpcuts.mdx`
- Como reconhecer: gravação falada com os "ãhn" cortados; cada trecho aproveitado é um segmento com `trimBefore` e duração em quadros; os cortes são secos (sem transição).
- Motor: Remotion + `@remotion/media` · HyperFrames: portar (a ideia é só uma lista de trechos `{início, duração}`; no HyperFrames cada trecho vira um clipe de vídeo com `data-start`/`data-media-start`; o pré-montar é só para o preview no navegador, então não importa no render).
- Pipeline: 1) listar seções `{trimBefore, durationInFrames}` (`jumpcuts.mdx:21-30`, exemplo com 30 fps: 0-5 s, 7-10 s, 13-18 s); 2) duração total = soma das seções (`jumpcuts.mdx:36-45`); 3) um `<Series.Sequence>` com um `<Video>` por seção (`jumpcuts.mdx:47-63`).
- Regra medida: o próprio doc diz que no render "video frames are selected exactly" e o pré-montar serve só para preview suave (`jumpcuts.mdx:67-70`).
- LOCAL_GPT: tudo local. Licença: Remotion License (A.0).
- Melhor para: talking head, curso, vídeo de opinião com cortes. Pior para: animação sem gravação.
- Lição: o `editar-video` do estúdio já faz isso com FFmpeg; a contribuição daqui é só o formato de dados (lista de trechos) para o seletor.

#### Ficha: Remotion Recorder (template de talking head + tela)
- Família: L/N · Fonte: `RMT/packages/docs/docs/recorder/` (listados: `captions, create, demo, editing/{b-roll, captions, chapters, cutting-clips, endcard, layout, music, normalizing-audio, scenes, silence-removal, transitions}, record/{cropping, delete, index, manually}, setup, source-control, ...`)
- O que é: ferramenta de código aberto-com-licença "para criadores que filmam rosto e tela" e fazem conteúdo técnico (`recorder/is-it-for-me.mdx:8, 29`); "does not have a comparable feature set to traditional video editors" (`is-it-for-me.mdx:31`).
- Legendas: gera com Whisper.cpp a cada gravação (`recorder/captions.mdx:7-8`), mesmo motor que o 09 já listou. Estúdio: o Whisper local já existe no `editar-video`.
- Licença: "governed under the same license as Remotion" e a licença de empresa inclui o Recorder (`is-it-for-me.mdx:35-38`).
- O que levar: só a LISTA de capacidades (remoção de silêncio, normalização de áudio, capítulos, endcard, b-roll, camadas). São 12 páginas em `recorder/editing/` que podem alimentar uma checklist do `editar-video`. Não li o conteúdo delas (ver A.3).

#### Ficha: Guia de codecs e CRF do Remotion (para o render final)
- Família: geral (infra) · Fonte: `RMT/packages/docs/docs/encoding.mdx`, `prores.mdx`
- Codecs: h264 (padrão), h265, vp8, vp9, av1, prores (`encoding.mdx:12`). H.264: tamanho médio, "Very fast", compatibilidade "Very good", aceleração em macOS/Linux/Windows com GPU NVIDIA (`encoding.mdx:23-38`). H.265: compatibilidade "Very poor" (`encoding.mdx:47-53`). ProRes: arquivo grande, sem compatibilidade de navegador (`encoding.mdx:94-100`).
- CRF padrão por codec (tabela `encoding.mdx:121-161`): H264 1-51 padrão **18** (`:133-137`); H265 0-51 padrão 23; VP8 4-63 padrão 9; VP9 0-63 padrão 28; AV1 0-63 padrão 30 (`:157`). Aviso: o mesmo número significa qualidade diferente em cada codec (`encoding.mdx:123`).
- `videoBitrate` não combina com `crf` (`encoding.mdx:174`). ProRes não tem CRF, usa perfis (`:180`).
- ProRes e alfa: perfis `proxy` 45 Mbps, `hq` (padrão) 220 Mbps sem alfa; `4444` 330 Mbps e `4444-xq` 500 Mbps **com canal alfa** (`prores.mdx:78-85`), e "to export a transparent overlay or transition for a video editor, use 4444 ou 4444-xq" (`prores.mdx:106`).
- HyperFrames: roda como valor de referência. Se o estúdio precisar exportar overlay transparente para o CapCut, o equivalente é ProRes 4444 via FFmpeg (o Remotion usa FFmpeg por baixo, `encoding.mdx:8`). (não verificado no HyperFrames; depende do que o `hyperframes render` aceita.)
- Armadilha: CRF 18 do H264 é o padrão do Remotion; comparar com o CRF de outras ferramentas sem olhar o codec engana.

#### Ficha: `@remotion/transitions` (catálogo de transições e temporizações)
- Família: D/E (transição entre cenas) · Fonte: `RMT/packages/transitions/src/`
- Apresentações (23 arquivos em `presentations/`): `blur-slide, book-flip, clock-wipe, cross-zoom, crosswarp, cube, dissolve, dreamy-zoom, fade, film-burn, flip, iris, linear-blur, none, push-cut, ripple, slide, swap, three-dimensional-scene, wipe, zoom-blur, zoom-in-out` (+ `upload-element-image.ts`). Há também `html-in-canvas-presentation.tsx` e `motion-blur.tsx` na raiz de `src/`.
- Temporização: `linearTiming` e `springTiming`; o `springTiming` calcula a duração sozinho pelo `measureSpring` quando não se passa `durationInFrames`, com `reverse` opcional (`RMT/packages/transitions/src/timings/spring-timing.ts:4-28`).
- HyperFrames: o registro `hyperframes-registry` já tem ~450 blocos (inclui transições com shader); então só vale tirar daqui o NOME e o caráter (film-burn = queimadura de filme, iris, clock-wipe) para o seletor mapear "estilo retrô → film-burn/iris". Código TransitionSeries (1186 linhas) não lido: depende de React; portar é reescrever.
- Licença: o pacote está sob a licença do Remotion (A.0); copiar o código para outro produto é proibido (`LICENSE.md:31`). Reimplementar a IDEIA é permitido.

## A.2 Dados para o seletor (acréscimos ao 09)

| Estilo | Família | Nichos/temas ideais | Gatilho de atenção | Custo | Tempo de produção | Motor | Pronto para usar? |
|---|---|---|---|---|---|---|---|
| Jump cut de fala | L | opinião, curso, tutorial técnico | ritmo (sem pausas) | baixo | minutos de render | Remotion/FFmpeg | sim (já existe `editar-video`) |
| Overlay transparente ProRes 4444 | N/M | editar em outro programa | n/a | médio (arquivo de 330 Mbps) | render + disco | Remotion/FFmpeg | só se o fluxo precisar de alfa |
| Transições nomeadas (film-burn, iris, clock-wipe, cross-zoom) | D/E | retrô, doc, finanças | quebra de padrão no corte | baixo | por bloco | HyperFrames registry | sim (via registry) |

## A.3 FALTOU LER (09) depois deste complemento

Li só os itens citados em A.1. Ainda NÃO lidos (mesma lista do 09, descontados os acima): as ~150 páginas restantes de `docs/docs` raiz (incluindo `font-picker`, `html-in-canvas-bugs`, `visual-editing`, `resources`, `hdr`), as 12 páginas de `recorder/editing/` e 4 de `recorder/record/`, 10 de `videos/` (`accelerated-video`, `video-manipulation`, `transparency`...), `editor-starter` (27), `agents` (10), `lambda`/`cloudrun` (nuvem paga, irrelevante para LOCAL_GPT), `effects/src` (shaders), `TransitionSeries.tsx` e a galeria `jonnys-videos`/`brand`.
**Prioridade BAIXA e por quê:** `lambda`, `cloudrun`, `vercel`, `docker`, `distributed-rendering`, `studio-protocol`, `codemods`, `cli`, `sdk`, `troubleshooting`: são infraestrutura de render em nuvem/servidor e de produto; o estúdio renderiza local no HyperFrames, então não geram regra visual nem de edição.

---

# PARTE B · Relatório 11 completo: open-design (nexu-io), looks, regras, prompts

## B.0 Resumo executivo

- **O que é:** `nexu-io/open-design` é um "workspace de design local" (CONTEXT.md:3) com skills, modelos, sistemas de design e plugins. Licença do repositório: **Apache-2.0** (`OD/LICENSE:1`, `OD/README.md:19, 745-747`), com exceções MIT para `guizang-ppt`, `html-ppt` e `skills/web-clone` (`README.md:747`). Para o estúdio, o valor está em: (1) a **biblioteca de 152 sistemas de design** (cores, fontes, tom) que dá "look" a um vídeo, (2) **18 prompts de vídeo HyperFrames** prontos e 40 prompts Seedance, (3) as regras de `craft/` (disciplina de animação, anti-"cara de IA"), (4) o catálogo OpenMotion (286 referências de vídeo de produto, `docs/motion-templates/catalog.json`).
- **Achado de maior valor (medido):** dos 152 pacotes, **57 usam o modelo único "Token from style foundations" (medido com `grep -l`) e, junto com 2 pacotes curtos escritos à mão (`default`, `warm-editorial`), 59 pacotes de ≤72 linhas colapsam em 9 grupos de tokens idênticos** (ex.: `cafe, elegant, refined, artistic, storytelling, warm-editorial` têm exatamente o mesmo `bg #fbf6ee / accent #9b5b32 / fg #201914`). Só 21 desses 59 têm tokens próprios (B.2.1). Portanto "retro" ou "storytelling" NÃO trazem paleta própria: trazem fonte e adjetivos. Os sistemas realmente escritos à mão (atelier-zero, kami, hud, mission-control, trading-terminal, duolingo, starbucks, theverge, wired, claude, apple...) é que carregam look de verdade.
- **Contradição interna importante:** no pacote genérico, `DESIGN.md` e `tokens.css` discordam (ex.: `cafe` primário `#5D4432` e fonte Poppins no `DESIGN.md:16,32`; `tokens.css:16,23` dá `#9b5b32` e Georgia). O README diz que `tokens.css` é o canônico (`design-systems/README.md:20`), então a biblioteca abaixo usa os tokens.
- **5 lições para o seletor:**
  1. Cor: neutros 70-90%, UM acento 5-10%, no máximo 2 usos visíveis do acento por tela (`craft/color.md:15-28`); fundo nunca `#000`/`#fff` puros (`color.md:50-55`). Vale também para quadro de vídeo.
  2. Movimento: 150 ms é o padrão de feedback; 200-300 ms para entradas; 300-500 ms para trocas de tela; mais de 500 ms só em transições "grandes" (`craft/animation-discipline.md:38-49`). Meta-análise que o arquivo cita: animação não ensina melhor que estático (`:17-24`), então animar para orientar no tempo/espaço e não para "parecer premium" (`:31-34`).
  3. Marcas "de IA" a evitar: índigo/roxo padrão `#6366f1 #4f46e5 #4338ca #3730a3 #8b5cf6 #7c3aed #a855f7` como acento, gradiente roxo→azul, emoji como ícone, métricas inventadas (`craft/anti-ai-slop.md:18-41`). **Atenção:** os pacotes `cosmic, fantasy, neon` usam `#c084fc` (violeta) e `expressive/gradient` usam `#7c3aed`, o que a própria regra pune.
  4. Storytelling de apresentação: arco Hook (1) / Contexto (1-2) / Núcleo (3-5) / Virada (1) / Fecho (1-2) (`design-templates/guizang-ppt/SKILL.md:129-133`). Traduz direto para roteiro de vídeo curto.
  5. Os prompts `hyperframes-*.json` já vêm no contrato do HyperFrames (timelines pausadas, só entrada, `data-duration`, min 60 px de título, `lint/validate/inspect`) e são o melhor ponto de partida de "pedido → composição" (B.5).

## B.1 Inventário de leitura (por pasta)

| Pasta | Arquivos (medido) | Como li | O que tem |
|---|---|---|---|
| `design-systems/` | 4015 arquivos; 152 dirs com manifest+DESIGN.md (+`_schema`); **391 `DESIGN-<idioma>.md`** | catálogo por script; 3 inteiros, ~10 em trechos; traduções NÃO lidas | `apple/DESIGN.md` e `DESIGN-pt-br.md` têm as mesmas 250 linhas, só traduzem (`diff` mostrou só o título e a linha 3-4 mudando); por isso não li as 391 traduções |
| `design-systems/<x>/` (cada) | ~41 arquivos nos maiores: `DESIGN.md`, 17 traduções, `USAGE.md`, `components.html`, `components.manifest.json`, `design-tokens.json`, `manifest.json`, `tokens.css`, `tailwind-v4.css`, `preview/`, `source/`, `system/` | só `retro/` aberto por inteiro | derivados/ cache: `design-systems/README.md:85-90` |
| `design-templates/` | 116 pastas | 4 `SKILL.md` + 1 prompt-pack lidos | ver B.4 |
| `prompt-templates/` | 107 JSON (49 `image`, 58 `video`) | metadados dos 107, 7 prompts inteiros | B.5 |
| `craft/` | 12 arquivos | 3 lidos | B.4.3 |
| `story/` | 2 arquivos: `STORY.md` e `STORY.zh-CN.md`, **ambos 0 bytes** (`wc -c`) | `wc -c` | vazio: NÃO há modelo de storytelling aqui; a "história" do produto não foi preenchida |
| `charts/` | 13 arquivos YAML/tpl em `charts/open-design/` | listagem | **Chart Helm (implantação em Kubernetes)**, não gráfico de dados. Irrelevante para vídeo |
| `docs/motion-templates/` | `README.md` (339 KB), `README.zh-CN.md`, `catalog.json` (504 KB) | estatística + amostras | 286 referências de vídeo de produto (OpenMotion) |
| raiz | `README.md` (56 KB), `CONTEXT.md` (6,5 KB), `LICENSE` (11,5 KB, Apache 2.0) | trechos/inteiro | B.7 |

## B.2 Catálogo completo dos 152 sistemas (nome + 1 linha do look)

Fonte do "look": linha 4 do `DESIGN.md` de cada pasta (`OD/design-systems/<nome>/DESIGN.md:4`); a descrição do `manifest.json` é texto padrão ("Bundled OpenDesign package for X", `retro/manifest.json:5`), então não serve. Categoria = `manifest.json` `category`. Lista completa com hex e fontes extraídos está em `scratchpad/work/ds-catalog.txt` (arquivo de trabalho).

**Contagem medida:** 152 diretórios com `DESIGN.md` (README diz 151). Origem: 150 "OpenDesign curated bundled fixture", 1 `cloudflare-kumo` (integração do `cloudflare/kumo`, MIT), 1 `tom-modern` (origem `Tom-Opencart/tom-modern-html-style-rule`, MIT segundo o README) (`grep` em `manifest.json`; `design-systems/README.md:135-141`).

### B.2.1 Os 59 pacotes curtos (≤72 linhas; 57 em modelo único + `default` e `warm-editorial`) e seus 9 grupos

Medido em `tokens.css` (linhas 7, 10, 16, 23 = `--bg`, `--fg`, `--accent`, `--font-display`). Só 17 dos 59 têm o par `#3B82F6 #8B5CF6` (placeholder) no `DESIGN.md`; mas os `tokens.css` mostram a duplicação real:

| Grupo (tokens idênticos) | bg / fg / acento | Fonte display (tokens) | Membros |
|---|---|---|---|
| Azul corporativo claro (7) | `#f5f8ff` / `#101828` / `#2563eb` | Inter | bento, contemporary, corporate, flat, perspective, professional, simple |
| Amarelo vibrante (6) | `#fff8d7` / `#1d1836` / `#ff6b00` (surface-warm `#ffef9f`) | Inter (doodle: Comic Sans/Trebuchet) | colorful, creative, doodle, energetic, friendly, vibrant |
| Creme quente / café (6) | `#fbf6ee` / `#201914` / `#9b5b32` (surface-warm `#f1e3cf`) | Georgia (+Inter no corpo) | artistic, **cafe**, elegant, refined, storytelling, warm-editorial |
| Mono P&B (4) | `#fff` / `#111` / `#111` | Inter (mono: IBM Plex Mono) | bold (Arial Black), clean, minimal, mono |
| Retrô creme (3) | `#fff4cf` / `#2a1810` / `#d24b1f` (surface-warm `#ffdca8`) | Courier New (neobrutalism: Arial Black) | dithered, neobrutalism, retro |
| Pergaminho (3) | `#faf3df` / `#211b12` / `#8f5d24` (surface-warm `#efe0bd`) | Georgia (spacious: Inter) | paper, spacious, vintage |
| Argila (3) | `#f7eee6` / `#2b211c` / `#b46a46` (surface-warm `#ead6c7`) | Inter (skeumorphism: Georgia) | claymorphism, neumorphism, skeumorphism |
| Noite azul (3) | `#090b12` / `#f8fafc` / `#60a5fa` | Inter | dramatic, futuristic, sleek |
| Noite violeta (3) | `#070711` / `#f8f7ff` / `#c084fc` (surface-warm `#1e1540`) | Inter (fantasy: Georgia) | cosmic, fantasy, neon |

Singulares com token próprio (21): `agentic` (#0b1020/#60a5fa), `ant` (#d32029), `application`, `brutalism` (#f5f1e8 + #ffef5a, Arial Black 88 px, entrelinha 0,98), `dashboard`, `default` (#fafafa/#2f6feb), `editorial` (#fbf7f0, #9a5a2f, Georgia 92 px), `enterprise`, `expressive` (#7c3aed), `glassmorphism` (#eef6ff, #4f8cff, superfícies rgba), `gradient` (#7c3aed), `levels` (#fbf7ef + verde #2f8f46), `lingo` (#6d4aff), `luxury` (#080706, #fff8ea, **#c6a15b**, Didot/Bodoni 72, 96 px, entrelinha 0,98), `material`, `modern`, `pacman` (#050505, #fff7d6, **#ffcc00**, Press Start 2P), `premium` (#faf8f4, #a06a3b, Canela), `publication` (#fff, #c1121f, Franklin Gothic + Georgia, 88 px), `shadcn`, `tetris` (#050816, **#00f0f0**, Press Start 2P). Provas: `OD/design-systems/<nome>/tokens.css:7,10,16,23` (valores no arquivo de trabalho `generics-tokens.txt`).

**Contradições medidas entre `DESIGN.md` e `tokens.css` nos genéricos:**
- `retro`: `DESIGN.md:32` fonte Macondo; `tokens.css` Courier New. `vintage`: Silkscreen vs Georgia. `pacman`: `DESIGN.md` primário `#2A3FE5`, tokens `#ffcc00`. `lingo`: `DESIGN.md` `#58CC02/#CE82FF/#FFC800` e Nunito, tokens `#6d4aff` e Inter. `warm-editorial` (65 linhas): `DESIGN.md:11-16` bg `#FAF7F2` acento `#C0512F` vs tokens `#fbf6ee/#9b5b32` (idênticos ao `cafe`).
- Regra para o seletor: **usar `tokens.css` para a cor e o `DESIGN.md` só para o espírito**; e, para fonte, preferir a do `DESIGN.md` quando for fonte do Google (Macondo, Press Start 2P, Silkscreen, Poppins, Nunito) por ser mais característica.

### B.2.2 Os 93 sistemas escritos à mão (92 a 1001 linhas), em 1 linha cada

(Hex = 3 primeiros do `DESIGN.md`; as famílias proprietárias estão marcadas "P".) Fonte: `scratchpad/work/ds-catalog.txt`.

- **IA/LLM:** `claude` (`#f5f4ed #c96442`, terracota quente, editorial limpo), `cohere` (gradientes vibrantes), `elevenlabs` (escuro cinematográfico, forma de onda), `huggingface` (`#ffd21e`, mono, alegre), `minimax` (escuro com neon), `mistral-ai` (`#fa520f`, minimalismo francês), `ollama` (terminal P&B), `openai` (`#0d0d0d`, quase monocromático, teal-preto, tipografia editorial), `perplexity` (`#0f0f10` escuro, 1 acento violeta), `replicate` (`#ea2804`, branco, código), `runwayml` (UI escura cinematográfica), `together-ai` (`#010120` azul-prancheta), `voltagent` (`#050507 #00d992` terminal), `x-ai` (monocromático duro).
- **Dev/dados:** `clickhouse` (`#faff69` sobre preto), `composio`, `cursor` (`#f2f1ed #26251e #cf2d56`), `expo`, `github`, `hashicorp`, `linear-app` (`#08090a #5e6ad2`), `mongodb` (`#001e2b #00ed64`), `mintlify` (`#18E299`), `posthog` (`#F54E00` sobre `#fdfdf8`), `raycast` (`#07080a #FF6363`), `resend`, `sanity`, `sentry` (`#1f1633`, roxo-rosa), `supabase` (`#3ecf8e`), `superhuman` (`#1b1938`, brilho roxo), `vercel`, `warp`, `lovable`, `cloudflare-kumo`, `opencode-ai`, `cisco`.
- **Produtividade/SaaS:** `airtable`, `arc` (`#ff7e5f #feb47b #7f5af0`, translúcido), `cal`, `canva` (`#7d2ae8 #00c4cc #ff5757`), `clay` (`#faf9f7 #dad4c8`, formas orgânicas), `discord` (`#313338 #5865f2`), `figma`, `framer` (`#000 #09f`), `intercom` (`#ff5600`), `loom`, `miro` (`#ffd02f`), `notion` (`#31302e`, serifa, minimalismo quente), `slack` (`#4A154B`), `webex`, `webflow`, `zapier` (`#ff4f00`), `duolingo` (ver B.3).
- **Fintech:** `binance` (`#F0B90B` amarelo sobre cinza), `coinbase` (`#0052ff`), `kraken` (`#7132f5`), `mastercard` (`#F3F0EE #141413 #EB001B #F79E1B`, creme quente, pílulas orbitais), `revolut` (escuro, cartões em gradiente), `stripe` (`#533afd #061b31`, peso 300), `wise` (`#9fe870 #163300`).
- **Automotivo:** `bmw` e `bmw-m` (`#0066b1 #1c69d4 #e22718`, preto de cockpit), `bugatti` (`#000 #fff #999`, tipografia monumental), `ferrari` (`#DA291C`, claro-escuro editorial), `lamborghini` (`#000 #FFC000`, maiúsculas dramáticas), `renault` (`#EFDF00`, auroras), `tesla` (`#3E6AE1`, subtração radical, foto em tela cheia).
- **Mídia/consumo:** `apple` (`#000 #f5f5f7 #0071e3`, "imagética cinematográfica", SF Pro P), `ibm`, `nvidia` (`#76b900`), `pinterest` (`#e60023`), `playstation`, `spacex` (`#000 #f0f0fa`, futurista), `spotify` (`#1ed760 #121212`), `theverge` (`#131313 #3cffd0 #5200ff`), `uber`, `vodafone` (`#e60000`), `wired` (`#057dbc`, jornal denso), `xiaohongshu` (`#FF2442`), `meta`, `nike` (`#111`, maiúsculas gigantes, foto sangrando), `airbnb` (`#ff385c`), `shopify` (`#02090A #36F4A4`), `starbucks` (`#f2f0eb #006241 #cba258`), `wechat` (`#07C160`).
- **Temáticos:** `atelier-zero` (colagem editorial, B.3), `kami` (pergaminho + azul-tinta), `hud` (`#00FF41` sobre `#0A0A0A`), `mission-control` (`#0B1120` + âmbar `#FFB800`), `trading-terminal` (`#0D0D0D`, ciano/coral), `totality-festival` ("Cosmic Premium", eclipse, `#121318`, `#bdf4ff`), `urdu` (`#0F595E #F4F1EA #C05621`, Nastaliq, RTL, 1001 linhas), `tom-modern` (`#fafafa #27272a #ff5a00`, Geist, sombras duras).

## B.3 Fichas: os looks que valem (paleta, tipografia, grade, textura, tom, nichos)

Família = siglas do `MODELO-RELATORIO.md`. "Fonte livre" = substituta Google Fonts para renderizar offline no HyperFrames (só vale se a fonte for instalada/embutida; o HyperFrames carrega fontes do projeto: confirmar no teste).

#### Ficha: Atelier Zero (colagem editorial de revista)
- Família: F/M/D · Fonte: `OD/design-systems/atelier-zero/DESIGN.md` (316 linhas, lido inteiro)
- Look: papel de revista quente, colagem surreal de gesso e arquitetura, tipografia gigante com palavra emocional em serifa itálica, régua fina, numeração romana de seções, anotações em mono (`DESIGN.md:4-8, 12-24`).
- Paleta: papel `#efe7d2` (`:48`), papel-quente `#ece4cf`, papel-escuro `#ddd2b6`, osso `#f7f1de`, tinta `#15140f`, tinta-suave `#2a2620`, mudo `#5a5448`, fraco `#8b8676`, **coral `#ed6f5c`** (único acento, `:56`), mostarda `#e9b94a` ("joia", `:59`), oliva `#6e7448` (`:48-61`). Regras: um momento coral por ~600vh (`:65`), proibido preto puro e branco puro (`:68-70, 242`).
- Tipografia: Inter Tight 700-900 (display, tracking -0.025 a -0.04em), Playfair Display Itálico 500 (ênfase), Inter 300-500, JetBrains Mono 400-500 (`:96-104`). Escala px: `9.5 · 10.5 · 11 · 13 · 14 · 16 · 17 · 22 · 26 · 38 · 54 · 66 · 78 · 90 · 200` (`:108`). Regra: a serifa itálica é para substantivos emocionais, nunca verbos/adjetivos (`:308-310`); "mais dramático" = aumentar a tipografia (90-110 px) e a altura da imagem, não a cor (`:311-313`).
- Grade/espaço: container 1360 px, padding 64 px, seções 130 px; grade de 12 colunas; ritmo de 8 px (`:135-145`).
- Textura: ruído de papel `::before` em multiply a ~5-7% + 2 gradientes radiais `rgba(106,92,56,0.06)` (`:86-90`).
- Movimento: pulso 6x6 de 2,4 s, hover -3 px, transições 0,18 s, nunca > 0,25 s; "sem parallax, sem scroll-jacking" (`:213-219`).
- Imagem: colagem 16:9 ou 1:1, PNG ≥1024 px, sem lens flare/glitch/rosto fotorreal/bokeh (`:244-261, 276-294`); pacote de prompt em `design-templates/open-design-landing/assets/imagegen-prompts.md` (B.5.3) para o ChatGPT.
- Tom: editorial, tátil, poético, museu. Nichos: arte, design, arquitetura, cultura, curiosidades "inteligentes", história da arte, livros, café especial.
- HyperFrames: roda (tudo é CSS+imagem). Motion sugerido: reveal por clip-path, régua que cresce, números romanos que trocam; evitar parallax por regra do próprio sistema.
- LOCAL_GPT: as imagens de colagem pedem `gpt-image-fal`/`gpt-image-azure` (nuvem paga) (`atelier-zero/DESIGN.md:246-247`) → substituto: ChatGPT pela ponte `cine-studio-ai` com o mesmo "style anchor" (B.5.3).
- Fontes livres: Inter Tight, Playfair Display, Inter, JetBrains Mono (todas Google Fonts).

#### Ficha: Café e quentes rústicos (grupo "creme quente")
- Família: M/D/F · Fonte: `OD/design-systems/cafe/{DESIGN.md (71 linhas, inteiro), tokens.css}`; `warm-editorial/DESIGN.md` (65, inteiro); `starbucks/DESIGN.md`
- `cafe` (tokens): bg `#fbf6ee`, fg `#201914`, acento `#9b5b32`, surface-warm `#f1e3cf`; Georgia (display) + Inter (corpo), 88 px, entrelinha 1, tracking -0.025em (`cafe/tokens.css:7,10,16,23`; escala `--text-4xl` 88 px). `DESIGN.md` diz primário `#5D4432`, texto `#3E2B1E`, superfície `#F9F7F5`, Poppins (`cafe/DESIGN.md:16-22, 32`) e transições de 150-250 ms (`:57`).
- `warm-editorial` (`DESIGN.md`): bg `#FAF7F2`, fg `#1C1A17`, **terracota `#C0512F`**, floresta `#2F5B4F`, mudo `#8A817A`, "nunca preto/branco puros" (`:11-17`); GT Sectra (serifa display, **P**) + Söhne (**P**), mono JetBrains; escala 12·14·16·20·28·40·56·80, entrelinha 1,6 corpo / 1,2 display, tracking -0.02em acima de 40 px (`:19-25`); herói 72-120vh, conteúdo "top-biased", um acento por tela (`:35-37`); sem gradiente, sem emoji; raio 8-24 (`:49-52`). Frase-guia: "when asked for modern, this system isn't the right answer" (`:63`).
- `starbucks`: canvas creme `#f2f0eb`/`#edebe9`, verde de 4 níveis (`#006241 #00754A #1E3932`), ouro `#cba258` só para status de fidelidade; SoDoSans (**P**) com tracking -0.16 px; botões pílula de 50 px, `scale(0.95)` no clique; Lander Tall (serifa) só na área de Rewards e Kalam (script) só em Carreiras (`starbucks/DESIGN.md:8-18`). Substitutos que o próprio arquivo sugere: Inter, Manrope, Nunito Sans (`:122-126`). **Marca registrada:** só inspiração (`design-systems/README.md:143-144`); não usar verde Starbucks nem nome.
- Tom: acolhedor, artesanal, rústico, "domingo de manhã". Nichos: café, padaria, receitas, gastronomia, DIY, decoração, bem-estar, livros.
- Motion sugerido (meu, marcado como Avaliação com o critério "coerência com as regras do sistema"): entradas suaves de 200-300 ms, `power2.out`, vapor/grão sutil; nada de glitch. O `cafe` fixa 150-250 ms (`cafe/DESIGN.md:57`).
- HyperFrames: roda. Fontes livres: Playfair Display ou Lora (serifa), Inter, Manrope. 
- Pior para: tecnologia fria, finanças, infantil.

#### Ficha: Kami (pergaminho, azul-tinta, serifa única)
- Família: D/E/M · Fonte: `OD/design-systems/kami/DESIGN.md` (410 linhas; li 1-200 inteiras + grep)
- Look: pergaminho `#f5f4ed` (nunca `#fff`), um único acento azul-tinta `#1B365D` (≤5% da superfície, `:16, 31`), cinzas todos quentes, **serifa em peso 500 e sem itálico** (`:19`), sem gradientes (exceto 1 "pincel" de tag por página, `:62`), profundidade só por anel 1 px e sombra "sussurro" `0 4px 24px rgba(0,0,0,0.05)` (`:21`). Superfícies: marfim `#faf9f5`, areia `#e8e6dc`, escuro `#30302e`, fundo escuro `#141413` (`:34-38`); texto em 4 níveis `#141413 #3d3d3a #504e49 #6b6a64` (`:41-44`).
- Tipografia: Charter/Georgia (EN), TsangerJinKai02/Source Han Serif (CN), YuMincho (JA) (`:76-85`); herói 96-106 px, peso 500, entrelinha 1,05-1,10, tracking -1.2 px; seção 28-32; corpo 14; legenda 12 (`:117-129`); proibido entrelinha 1,6+ (`:143`).
- **Regras para vídeo/slide (as únicas do repositório com razão de escala):** slide 1920x1080 = tokens macro (fonte, padding) x ~1,6 e micro (borda, tracking) x ~0,6 do valor de impressão (`:106-113`); "para slide, reduza o tracking à metade e escale macro por 1,6" (`:406`); padding de slide 80 px, topo 72-80 (`:311-314`); capa e capítulos podem inverter para fundo azul-tinta com texto marfim (`:315`); exemplo de capa: fundo `#1B365D`, título serifa 500 a 96 px marfim, filete de 1 px e 96 px de largura (`:396`).
- Tom: sóbrio, acadêmico, "papel de qualidade". Nichos: história, ciência, finanças calmas, currículo, documentário.
- Licença: MIT, © Tw93 (`:410`). Fontes livres: Source Serif 4 / Lora / Noto Serif.
- HyperFrames: roda.

#### Ficha: Duolingo (gamificado, chunky, mascote)
- Família: C/E · Fonte: `OD/design-systems/duolingo/DESIGN.md` (160 linhas; lidas 1-90 + Motion)
- Paleta: verde coruja `#58cc02` (30%+ da superfície, `:15`), sombra `#58a700`, claro `#89e219`, pálido `#dbf8c5`; laranja streak `#ff9600`, gema `#ce82ff`, azul `#1cb0f6`, vermelho `#ff4b4b`, amarelo `#ffc800`; fundo `#fff`, texto `#3c3c3c`, cinzas `#e5e5e5 #777 #afafaf` (`:26-52`).
- Forma: borda de 2-3 px, **sombra inferior de 4 px em todo elemento clicável** ("press tátil", `:16-17`); raios 16-20 (cartão), 12 (botão), 9999 (chip) (`:12`).
- Tipografia: Feather Bold (**P**) a 800 + Mona Sans; display 56 px, H1 32, H2 24, corpo 15-17 (`:57-73`); "tamanhos de título 25-40% maiores que o normal" (`:76-78`).
- Movimento (útil para infantil): botão 180 ms; desbloqueio 320 ms; pulso 1,6 s; easing `cubic-bezier(0.34, 1.56, 0.64, 1)` (back-out com leve estouro); mascote pisca a cada 4-6 s e pula em marcos (480 ms, ease-out spring) (`:150-154`); guarda: "movimento lúdico com parcimônia, sem quicar em tudo" (`:160`).
- Tom: divertido, infantil/escolar, recompensa. Nichos: educação, idiomas, crianças, hábitos, jogos casuais.
- Fontes livres: Nunito ou Fredoka (arredondadas) no lugar da Feather. Marca: só inspiração.
- HyperFrames: roda (GSAP `back.out(1.56)` equivale a esse bezier; avaliação minha).

#### Ficha: HUD / Mission Control / Trading Terminal (técnico, dados, espaço)
- Família: E/N/I · Fonte: `hud/DESIGN.md`, `mission-control/DESIGN.md`, `trading-terminal/DESIGN.md`
- HUD: fundo `#0A0A0A`, painel `#111316`, borda `#1E2328`; dados `#00FF41` (primário), `#7FFF00`, grade `#5A9A5A`, aviso `#FFB800`, alerta `#FF3B3B` (`hud/DESIGN.md:10-19`); display JetBrains Mono 32/700, rótulos Inter maiúsculos 10-12 (`:76-81`); só modo escuro (`:59, 156`); sem gradiente, raio ≤ círculo (`:157-158`); "não animar o que não sinaliza estado" (`:155`).
- Mission Control: `#0B1120` fundo, `#111827` painel, `#1E3A5F` borda, **âmbar `#FFB800`** dado primário, `#00D4FF` secundário; mono para leituras, Inter para texto (`mission-control/DESIGN.md:6-16, 100-104`); tabela de movimento: pulso de alerta 2 s ease-in-out em loop, painel 200 ms ease-out, mudança de valor 150 ms com flash de fundo, preenchimento 300 ms, hover 100 ms (`:423-430`).
- Trading Terminal: `#0D0D0D`, ciano `#00D4AA` = compra, coral `#FF4757` = venda; JetBrains Mono 28/14/10 + Inter 16/12 (`trading-terminal/DESIGN.md:67-72`); "não animar valores de dados de forma decorativa" (`:159`).
- Tom: técnico, preciso, tensão (espaço, finanças, aviação). Nichos: espaço, tecnologia, trading, esportes de dados, gaming, documentário científico, curiosidades técnicas.
- HyperFrames: roda (CSS/canvas). Contagem, tabelas e tickers são `gsap` determinístico. Fontes livres: JetBrains Mono, Inter, IBM Plex Mono.

#### Ficha: Luxo escuro / cinema (luxury, bugatti, lamborghini, premium, apple)
- Família: M/D · Fonte: `luxury/tokens.css`, `bugatti`, `lamborghini`, `apple`, `premium/tokens.css`
- `luxury`: bg `#080706`, fg `#fff8ea`, ouro `#c6a15b`, Didot/Bodoni 72/Georgia 96 px, entrelinha 0,98 (`luxury/tokens.css:7,10,16,23`; `--text-4xl`). `DESIGN.md`: Oswald e preto monocromático (`luxury` catálogo). `bugatti`: `#000 #fff #999 #0070cc`, "tela de cinema, austeridade monocromática, tipografia monumental" (`bugatti/DESIGN.md:4`). `lamborghini`: `#000 #FFC000`, maiúsculas dramáticas (`:4`). `premium`: bg `#faf8f4`, acento `#a06a3b`, Canela (**P**).
- Tom: premium, silencioso, cinematográfico. Nichos: carros, relógios, joias, moda, imóvel de luxo, perfumes (ouro sobre preto).
- Fontes livres: Playfair Display / Cormorant Garamond / Bodoni Moda; Oswald.

#### Ficha: Retrô e arcade (retro, vintage, pacman, tetris, dithered)
- Família: H · Fonte: `retro/{DESIGN.md, tokens.css, manifest.json}`, `pacman/tokens.css`, `tetris/tokens.css`
- `retro` (tokens): bg `#fff4cf`, fg `#2a1810`, acento laranja-ferrugem `#d24b1f`, surface-warm `#ffdca8`, Courier New, tracking 0 (`retro/tokens.css:7,10,16,23`); `DESIGN.md:32`: Macondo. `vintage`: pergaminho `#faf3df`, acento `#8f5d24`; DESIGN diz Silkscreen e "nostalgia 1950-1990 com textura granulada" (`vintage/DESIGN.md:4`). `pacman`: preto `#050505`, creme `#fff7d6`, amarelo `#ffcc00`, Press Start 2P (`pacman/tokens.css:8,11,17,24`). `tetris`: `#050816`, ciano `#00f0f0`, Press Start 2P; DESIGN diz Bangers.
- Tom: nostálgico, divertido, arcade. Nichos: games retrô, 8-bit, anos 80/90, curiosidades de tecnologia antiga.
- Fontes livres: Press Start 2P, Silkscreen, VT323, Courier Prime (Google Fonts).

#### Ficha: Editorial de mídia (wired, theverge, publication, editorial)
- Família: D/E · Fonte: `wired/DESIGN.md`, `theverge/DESIGN.md`, `publication/tokens.css`, `editorial/tokens.css`
- `wired`: jornal denso, branco-papel e preto, **único** acento azul de link `#057dbc`, cantos retos, bordas duras de 2 px, mono maiúsculo nos "kickers" com tracking 0,9-1,2 px (`wired/DESIGN.md:8-21`); transições só de cor (~150 ms, sem easing "pulante") (`:105-106, 146`). Fontes proprietárias (WiredDisplay etc.).
- `theverge`: fundo `#131313`, **menta ácida `#3cffd0` + ultravioleta `#5200ff`**, títulos Manuka (**P**) até 107 px com entrelinha 0,80, tiles em cor chapada, bordas de 1 px no lugar de sombra, transição ~150-180 ms (`theverge/DESIGN.md:10-21, 116, 135`); substitutos sugeridos pelo próprio arquivo: Anton, Oswald (`:99-104`).
- Tom: editorial técnico, jornalístico, "manchete". Nichos: notícias, tecnologia, curiosidades, listas, rankings.
- Fontes livres: Anton, Oswald, Playfair/Source Serif, JetBrains Mono.

## B.4 Padrões de "empresa de edição" e regras de craft

### B.4.1 Formato dos pacotes e como o produto escolhe estilo

- Cada pacote tem `manifest.json` (nome, categoria, caminhos), `DESIGN.md` (prosa para agentes) e `tokens.css` (tokens compilados) (`design-systems/README.md:10-20`). A escolha é MANUAL: "selecting one from the Design System surface or a supported project-creation workflow composes its design context into the agent prompt" (`design-systems/README.md:3-5`). **Não há seletor automático por nicho** neste repositório (busquei `select|niche|choose|pick` em `docs/design-systems.md` e li a tabela de precedência de metadados em `docs/design-systems.md:91-104` — trata de nome/título, não de escolha por nicho; não li os outros 40 arquivos de `docs/`): o seletor do GE Studio precisa ser criado e esta biblioteca é a matéria-prima.
- O `DESIGN.md` genérico tem 9 seções fixas (Visual Theme, Color, Typography, Spacing & Grid, Layout, Components, Motion, Voice, Anti-patterns) (`cafe/DESIGN.md:6-66`) e movimento padrão "150-250 ms com easing estável" (`:57`). Os escritos à mão têm 8-12 seções e incluem "Agent Prompt Guide" (`atelier-zero/DESIGN.md:296-316`; `warm-editorial/DESIGN.md:59-65`).
- Guardas de qualidade: o pacote precisa de ≥7 H2 substantivos, tokens coerentes, `pnpm guard` (`design-systems/README.md:99-113`).
- `USAGE.md` por pacote = "agent-facing read order" (`README.md:68`). Não li.

### B.4.2 `design-templates/` não-vídeo úteis para vídeo (capa, thumbnail, infográfico)

- **`magazine-poster`** (capa/pôster editorial): régua + dateline, eyebrow mono, título serifa gigante com **uma palavra riscada e uma em itálico no acento**, deck itálico a ~60% do título, barra de acento de ~80 px, grade de 6 células numeradas, fundo `#f3eee2` com ruído; autoverificação "hierarquia inequívoca; riscado e itálico aparecem exatamente uma vez" (`magazine-poster/SKILL.md:36-76`). Serve como **thumbnail/capa de vídeo** editorial.
- **`social-carousel`** (3 cartões 1080x1080 que se leem como uma frase): legendas "onwards. → to the next one. → looking ahead.", cada painel com cor dominante diferente, selo `1x LOOP`, índice mono "AI · 01/03" (`social-carousel/SKILL.md:35-78`). Serve para **abertura em 3 frases / série**.
- **`image-poster`**: monta o prompt de imagem em ordem fixa: sujeito+composição, luz+humor, paleta+texturas (âncoras hex ou "3 palavras de humor"), câmera/lente (só se fotográfico), o que evitar ("sem dedos extras, sem texto torcido, sem logo placeholder") (`image-poster/SKILL.md:57-71`). Regra: honrar o aspecto exato; sem texto na imagem salvo pedido (`image-poster/SKILL.md:97-105`). **Substitui bem o briefing do `cine-studio-ai`.** Usa `od media generate` (nuvem) → substituir pela ponte ChatGPT.
- **`motion-frames`** (quadro único em CSS em loop que um exportador "HyperFrames ou similar" transforma em vídeo): anel de tipo rotativo, globo, cronômetro, rótulos em parallax (`motion-frames/SKILL.md:2-12, 37`). Já coberto por 08.
- **`digital-eguide`, `kami-landing`, `open-design-landing`:** folhas editoriais; `open-design-landing` usa o sistema Atelier Zero e o prompt-pack da B.5.3.
- Não aproveitáveis: `dashboard`, `finance-report`, `invoice`, `kanban-board`, `orbit-*`, `wireframe-*`, `waitlist-page`, `saas-landing`, `pricing-page` etc. (interface/documento de produto, sem aplicação em vídeo).

### B.4.3 `craft/` (regras universais)

- **Disciplina de animação** (`craft/animation-discipline.md`): tabela de duração (50-100 ms feedback; 150 padrão; 200-300 entrada; 300-500 troca de tela; >500 só travessias; mobile 20-30% mais curto) (`:43-57`); curva para opacidade/cor, **mola para posição, escala e rotação** (`:61-63`); easing padrão Material 3 `cubic-bezier(0.2, 0, 0, 1)`; mola padrão Apple `response 0,5 / damping 0,825` (`:65-78`); movimento reduzido: remover eixo (translate/scale/rotate/parallax), manter crossfade (`:94-99`); **flash: no máximo 3 por segundo** (WCAG 2.3.1/2.3.2) (`:108-116`); recompensas (confete, brilho) disparam uma vez, sem loop (`:127`); sinal de alerta contra "hero choreography" em ferramentas de produtividade (`:153`). Aplicável ao vídeo: o limite de 3 flashes/s protege contra fotossensibilidade (importante para infantil) e o `flash-through-white` dos prompts HyperFrames (B.5) tem 0,18-0,4 s e deve respeitar isso.
- **Anti-IA** (`craft/anti-ai-slop.md`): 7 pecados P0 (`:14-41`), "80% padrões provados + 20% escolha distintiva" (`:69-71`) com 4 alavancas: um movimento visual ousado, voz/microcopy, uma microinteração memorável, um detalhe de quem usou o produto (`:72-81`).
- **Cor** (`craft/color.md`): neutros 70-90%, acento único 5-10%, semântico 0-5%, efeito <1% (`:15-20`); contraste mínimo 4,5:1 texto, 3:1 grande (`:36-42`); escuro `#0f0f0f`/`#f0f0f0`, claro `#fafafa`/`#111` (`:52-55`).
- Não li: `accessibility-baseline`, `form-validation`, `laws-of-ux`, `rtl-and-bidi`, `state-coverage`, `typography*` (interface, não vídeo; `typography.md` pode ter escala útil: lacuna baixa).

### B.4.4 Regras de capa, thumbnail e primeiro quadro (o que EXISTE no repositório)

Busca (`grep -l -i "thumbnail|first frame|poster frame|hook"` em `skills/`, `design-templates/{video-shortform,hyperframes}`, `craft/`; as 171 skills não foram lidas uma a uma): **não achei regra dedicada de thumbnail de vídeo nem de primeiro quadro**; não afirmo que não exista em skills que não abri. O que achei:
- `skills/motion-design/SKILL.md:396`: "Prefer a frame that communicates the product or main idea at thumbnail size" (escolha do quadro-capa) e `:322` (não depender só do texto da página ou de uma miniatura).
- `skills/oil-motion/references/prompting.md:91, 286`: o último quadro deve igualar o primeiro para loop sem emenda (regra de LOOP, não de capa); `qa.md:40` passa `--first-frame` ao teste.
- Wireframes: "deve ler-se no tamanho de miniatura; se o bloco some, aumente o contraste" (`wireframe-annotated/SKILL.md:74`; `wireframe-greybox/SKILL.md:53,73-76`). Vale como teste: reduzir a capa para ~320 px e conferir.
- `motion-frames`: trata o quadro como "poster frame" para exportador (`:37`).
- `hatch-pet/references/animation-rows.md:21`: `idle` é o "reduced-motion first frame" (primeiro quadro estático para movimento reduzido).
- Hook de apresentação: slide 1 "jogue um contraste / pergunta / número duro que faça parar" (`guizang-ppt/SKILL.md:129`).
- Atelier Zero: o herói precisa passar da dobra a 1440x900 (`atelier-zero/DESIGN.md:158-160`).
- Conclusão: as regras de thumbnail do estúdio têm de vir dos relatórios 01-05 e de 08 (fórmulas de gancho dos Shorts), não do open-design.

## B.5 Prompts e modelos (copiados por inteiro, com fonte)

Licença dos 107 prompts, medida no campo `source.license` de cada JSON: vídeo = 36 CC-BY-4.0 + 22 Apache-2.0; imagem = 36 CC-BY-4.0 + 9 Apache-2.0 + 1 MIT + 2 "Original X post" (licença não definida). **CC-BY-4.0 exige atribuição do autor** (campo `source.author`/`url`) ao reusar. Os 18 `hyperframes-*` vêm de `heygen-com/hyperframes`, Apache-2.0, autor HeyGen (`prompt-templates/video/hyperframes-brand-sizzle-reel.json:13-18`). **Contradição com o README:** o README fala em "11 HyperFrames templates + 39 Seedance prompts" (`README.md:241`), mas a pasta tem 18 `hyperframes-*` e 40 de outros modelos (medido por contagem).

Seedance 2.0 (40 dos 58) é geração de vídeo por IA em nuvem paga: **viola LOCAL_GPT**. Servem só como modelo de redação de plano de câmera com tempos (ex.: `modern-rural...json` usa `[00:00-00:05] Shot 1...`).

### B.5.1 `hyperframes-brand-sizzle-reel.json` (inteiro; `prompt-templates/video/hyperframes-brand-sizzle-reel.json:10`, Apache-2.0, HeyGen)

> Build a 30-second HyperFrames sizzle reel (1920×1080, 30fps) — five scenes hammered to a tempo, beat-synced display words, restrained color, one logo outro. The audio is a 90 BPM bed track (`bed.mp3`) — every scene cut and major pop lands on a beat (every 666ms). Use the audio-reactive reference for amplitude-driven scale, and pull `npx hyperframes add flash-through-white`, `npx hyperframes add cinematic-zoom`, `npx hyperframes add chromatic-radial-split`, `npx hyperframes add logo-outro`.
>
> Visual identity: ink canvas #0a0a0a, single jewel accent #f0c14b, off-white #f7f3e8. Display: "Druk Wide" 220px (or "Anton") for one-word scenes; body "Inter" 28px; tabular-nums on any number scene.
>
> Scene 1 (0–6s) WHO — full-bleed display word "BUILD" centered, scales 0.92→1 ease expo.out 0.5s on the first beat (beat 1, t=0.0s), then audio-amplitude reacts on every beat with a +2% scale pop (use audio-reactive: map 0–80Hz amplitude → scale, dampened). At 4s the kicker line "a film about shipping" fades in below at 36px. Transition at 6.0s → flash-through-white, 0.4s.
>
> Scene 2 (6.4–12s) WHAT — three quick cuts inside the scene of static product photography (img clips), each 1.8s, with x-axis whip-pan transitions between them (`whip-pan` shader, 0.25s each). Caption mode: a single mono line at the bottom changes per cut. Transition at 12.0s → chromatic-radial-split, 0.5s.
>
> Scene 3 (12.5–18.5s) STATS — three numbers, each in a dedicated 2s slot, animated with apple-money-count-style counters (use the catalog block as reference). 0 → 12k, 0 → 4.2×, 0 → $1.4M. Tabular-nums forced. Transition at 18.5s → cinematic-zoom, 0.5s.
>
> Scene 4 (19.0–25.0s) PEOPLE — three back-to-back testimonial pull-quotes typeset like NYT, each 2s, with a left hairline rule extending in from y=0 over 0.4s before the quote types in via a clip-path reveal. Transition at 25.0s → flash-through-white, 0.3s.
>
> Scene 5 (25.3–30s) END-CARD — logo-outro block: wordmark piece-by-piece assembly over 1.4s with #f0c14b bloom; one-line CTA fades in at 28.5s; hold to 30s.
>
> Non-negotiables: every cut on a beat, no orphan motion; min 60px headlines; entrance-only (transitions handle exits); deterministic; all timelines paused:true; root data-duration=30. Run lint/validate/inspect. Output: `brand-sizzle-30s.mp4`.

Leitura para o seletor: 5 cenas em 30 s (média 6 s), cortes em múltiplos de 666 ms (90 BPM), 1 acento, flash-through-white com 0,3-0,4 s (≤3 flashes/s ok). Nichos: marca, lançamento, "filme sobre X".

### B.5.2 `hyperframes-product-reveal-minimal.json` (inteiro; `...:10`)

> Build a 5-second HyperFrames composition (1920×1080, 30fps) for a minimal product reveal. The brief is restraint: one product, one accent color, no clutter.
>
> Visual identity: dark canvas #0b0b0f, warm rust accent #ffb76b, off-white text #f5f1ea, secondary slate #7da4ff used only on a single hairline rule. Display face: "Editorial New" or fallback "Times Now" at 140px for the brand wordmark; body in "Inter" 22px tracked +2%; tabular-nums on any digits.
>
> Scene 1 (0–2.0s) — empty stage with a single hairline rule entering from the left at 0.2s, easing power3.out, 0.8s duration. At 0.6s a small caps kicker label "NEW · MAY 2026" fades in below the rule, x-offset 24px → 0, opacity 0 → 1, ease power2.out, 0.5s.
>
> Scene 2 (2.0–4.2s) — the brand wordmark slides up from y=80 to y=0 with opacity 0→1 over 0.7s ease expo.out, staggered 80ms per character via gsap.from with each glyph wrapped in a span. Behind it a soft 540px radial glow #ffb76b at 12% opacity pulses once (scale 1 → 1.04 → 1, 1.6s ease sine.inOut). At 3.4s a one-line tagline (max 56 chars) rises in from y=24 over 0.5s.
>
> Scene 3 (4.2–5.0s) — final hold. No exit animations on any element — the composition simply ends on the hero frame. The hairline rule extends another 80px on a 0.4s ease power2.out for a final breath.
>
> Non-negotiables (HyperFrames contract): all timelines paused: true, registered to window.__timelines["main"]; deterministic only, no Math.random or Date.now; entrance-only animations (no opacity-to-0 exits); root <div> carries data-composition-id, data-width="1920", data-height="1080", data-duration="5".
>
> Deliverable: index.html plus hyperframes.json + meta.json scaffold from `npx hyperframes init --example blank`. Render via daemon dispatch. Output a single descriptive .mp4 in the project root (e.g. `product-reveal-minimal.mp4`).

Atenção: "render via daemon dispatch" e `npx hyperframes init` são do fluxo do open-design (daemon local); no estúdio o render é pela skill `hyperframes`.

### B.5.3 `hyperframes-saas-product-promo-30s.json` (inteiro; `...:10`)

> Build a 30-second HyperFrames product promo (1920×1080, 30fps) for a fictional SaaS app. Pull these catalog blocks first: `npx hyperframes add ui-3d-reveal`, `npx hyperframes add app-showcase`, `npx hyperframes add logo-outro`, `npx hyperframes add flash-through-white`, `npx hyperframes add chromatic-radial-split`.
>
> Visual identity: cool slate canvas #0e1116, single electric accent #6cf3c0, off-white text #f5f7fa, secondary indigo #7da4ff used only on UI chrome. Display face: "General Sans" 120px; body "Inter" 24px; mono "JetBrains Mono" 18px on UI bits; tabular-nums on numbers.
>
> Four scenes, each ~7s, separated by shader transitions:
>
> Scene 1 (0–7s) HOOK — full-bleed quote-typography. Headline scales in from 0.9 over 0.6s ease expo.out, then a single mono kicker line below appears with a marker-sweep highlight (use the css-patterns marker pattern). Background: subtle grain-overlay block at 8% opacity. Transition at 7.0s → flash-through-white, 0.4s.
>
> Scene 2 (7.4–14.4s) PROBLEM — three pull-quotes from "users" in stacked Reddit-style cards using the `reddit-post` overlay block, staggered 280ms apart, each entering with x:-60→0 + opacity 0→1 ease power3.out 0.5s. Hold for 2s on the third card. Background still grain-overlay; soft #6cf3c0 radial glow at 6% behind the stack. Transition at 14.4s → chromatic-radial-split, 0.5s.
>
> Scene 3 (14.9–22.0s) SOLUTION — the `app-showcase` block (three floating phones / desktop hybrid) renders the product UI. Use ui-3d-reveal to fly in the central UI panel from z=-400 with a 0.7s ease expo.out, then stagger three feature pills (each "plan / track / ship") sliding in from the right over 1.6s. Animate one cursor click on the active pill at 19.5s. Transition at 22.0s → flash-through-white, 0.3s.
>
> Scene 4 (22.3–30s) END-CARD — `logo-outro` block: piece-by-piece wordmark assembly with bloom glow over 1.4s, then a single CTA line "try it · 14-day free" fades in at 25.5s, then hold. Final 1s of grain-overlay continues for texture.
>
> Non-negotiables: all timelines `paused: true` registered to window.__timelines; entrance-only animations (no opacity-to-0 exits — transitions handle the cuts); root data-composition-id, data-width=1920, data-height=1080, data-duration=30; min font-size 60px on every headline; tabular-nums on any digit row. Run `npx hyperframes lint` and `npx hyperframes inspect --samples 10` before render. Output: `saas-product-promo-30s.mp4`.

### B.5.4 `hyperframes-tiktok-karaoke-talking-head.json` (vertical 1080x1920, Apache-2.0; `...:10`) e `hyperframes-money-counter-hype.json` (6 s vertical)

Resumo literal dos números (os textos inteiros estão nos arquivos; foram lidos por inteiro):
- **Karaokê** 25 s: TTS (`npx hyperframes tts`) + transcrição por palavra (`hyperframes transcribe`); legendas em grupos de **2-3 palavras, máx 28 caracteres por linha, a y=78% da tela**, entrada y 24→0 + opacidade 0→1 `power3.out` 0,18 s, palavra ativa vira `#ff5e3a` no quadro de início, saída por clip-path 0,12 s; fonte mínima 60 px; `fitTextFontSize` para blocos >22 caracteres; contraste WCAG 4,5:1 conferido em 5 instantes; paleta `#1a1410` / `#ff5e3a` / `#fff8f1`, fonte Druk Wide 84 px (ou Anton).
- **Contador** 6 s: `#052520` / `#00ff95` / ouro `#f0c14b` só nas partículas; contador 280 px com `tabular-nums slashed-zero`; conta 0,5-3,5 s, pop +4% em `back.out`, flash 0,18 s a 3,4 s; sem `repeat:-1`; sem `Math.random` (semente do bloco).
- Esses dois são o melhor "pedido → composição" para Shorts verticais (família D/L).

### B.5.5 Style anchor de imagem, "Atelier Zero" (para o ChatGPT; `design-templates/open-design-landing/assets/imagegen-prompts.md:26-81`)

Bloco de 17 campos que deve ser antecedido a TODO prompt de imagem da série: `Use case`, `Asset type`, `Primary request`, `Style/medium` ("digital collage, Swiss editorial layout, Bauhaus, plaster sculpture fragments, brutalist architecture"), `Scene/backdrop` ("warm off-white handmade paper, subtle grain, faint vertical folds, thin drafting lines"), `Subject`, `Composition/framing` ("wide 16:9, strong asymmetrical grid, generous negative space"), `Lighting/mood` ("soft diffused daylight, museum-like calm"), `Color palette` (marfim, bege pedra, cinza concreto, texto preto-profundo, **vermelho-coral lavado**, mostarda ocasional, azul-céu só em recortes), `Materials/textures`, `Typography`, `Graphic details`, `Constraints` ("no cartoon style; no neon colors; no glossy 3D; no busy gradients"), `Avoid` ("distorted typography, misspelled text, ... cyberpunk, saturated purple/blue palette, plastic materials, watermarks"). Tamanhos: 1024x1024 mínimo para quadrados, 816x816 para os 4 "method", 768x1024 para retrato (`:16-20`). **Padrão reaproveitável para o `cine-studio-ai`:** âncora de estilo fixa + slots variáveis + variantes por tela (`:6-14`).

### B.5.6 Outros prompts de vídeo úteis como MODELO DE ESCRITA (não para gerar com Seedance)

- `modern-rural-aesthetics-healing-short-film-video-prompt.json`: estrutura `[Style] [Scene] [Character] [Shot Details]` com `[00:00-00:05] Shot 1: Morning Harvest`, `[00:05-00:10] Shot 2: Extreme Craftsmanship`, `[00:10-00:15] Shot 3: Tranquil Time`; estilo "healing ASMR, macro, luz natural" → **molde para vídeos de comida/rural/café** (CC-BY-4.0).
- `vintage-disney-style-pirate-crocodile-animation.json`: 8 cenas numeradas, "Classic vintage Disney animation style" no início → molde de **cartoon 2D narrativo** infantil (CC-BY-4.0).
- `3d-animated-boy-building-lego`, `character-intro-motion-graphics-sequence` (apresentação de personagens com UI e transições) também são de estilo, não li inteiros.

## B.6 Comparação interna (critérios: valor visual, custo, robustez, portabilidade a HyperFrames)

| Material | Valor visual | Custo | Robustez | Portabilidade |
|---|---|---|---|---|
| Sistemas escritos à mão (atelier-zero, kami, hud, duolingo...) | alto | zero (texto) | alta (regras com número) | alta: é CSS |
| 59 genéricos | baixo (9 grupos repetidos) | zero | baixa (DESIGN.md x tokens.css divergem) | alta |
| `prompt-templates/video/hyperframes-*` | alto | zero | alta (contrato HyperFrames explícito) | **nativa** |
| `prompt-templates/video/*` Seedance | médio | **pago/nuvem** | baixa | não |
| `docs/motion-templates` (286 referências) | alto como referência de pacing | vídeos hospedados fora (`r.open-design.ai`), sem acesso offline | média | só como inspiração |
| `craft/` | alto (números) | zero | alta, citada em fontes primárias | alta |

## B.7 Licença e custos

- Repositório: **Apache-2.0** (`OD/LICENSE:1-3`; badge `README.md:19`; texto `README.md:745-747`). Permite uso comercial e modificação com aviso. Exceções MIT (README:747).
- Pacotes de design: sem arquivo de licença próprio em nenhuma pasta (`ls design-systems/*/LICENSE*` vazio); `manifest.source` diz só "OpenDesign curated bundled fixture" (150 de 152). O README diz que "package-level manifest.source, evidence files, and local license files are the source of truth for provenance" e cita as fontes: `VoltAgent/awesome-design-md` (MIT), `bergside/awesome-design-skills` (**licença não indicada**), `tw93/kami` (MIT), `Tom-Opencart/...` (MIT) (`design-systems/README.md:131-141`). **Risco:** os 59 genéricos provavelmente vêm do `bergside` sem licença declarada; usar o código/tokens como inspiração e reescrever com a paleta própria do estúdio.
- Marcas: "Brand-referencing packages are aesthetic inspirations, not official assets of the brands" (`design-systems/README.md:143-144`). Não usar nome/logo.
- Fontes proprietárias (Feather Bold, GT Sectra, Söhne, SoDoSans, Manuka, SF Pro, Canela, Lander Tall...) NÃO vêm no repositório; usar as livres listadas em cada ficha.
- Prompts: CC-BY-4.0 pede atribuição (B.5).
- Custos/nuvem: `gpt-image-fal`/`gpt-image-azure` (imagem), `od media generate` (nuvem), Seedance 2.0 (vídeo), ElevenLabs (áudio; `CONTEXT.md:51-53`), "AMR Cloud" (roteador de modelos; `CONTEXT.md:55-57`). Substitutos locais: ponte ChatGPT, VoxCPM2, biblioteca local de som.

## B.8 Recomendações para a skill seletora

- **Levar:** (1) a tabela "tema → look" da B.9; (2) os tokens dos 21 genéricos singulares e dos escritos à mão como paletas candidatas; (3) a disciplina de animação e as regras de cor; (4) os prompts `hyperframes-*` como molde de pedido; (5) o style-anchor de imagem como padrão do `cine-studio-ai`.
- **Adaptar:** toda fonte proprietária → fonte livre; todo `od media generate` → ponte ChatGPT; "Seedance" → só texto-modelo.
- **Descartar:** os 9 grupos duplicados (guardar só 1 representante por grupo); `charts/` (Helm); `story/` (vazio); `design-templates` de interface; traduções.

## B.9 Dados para o seletor: biblioteca de looks por tema

Famílias (siglas do modelo). "Tom" = o que transmite. Hex = os 3-4 essenciais.

| Tema / nicho | Look base (fonte) | Paleta | Tipografia (livre) | Tom | Famílias | Observação |
|---|---|---|---|---|---|---|
| Café, padaria, receitas, rústico | `cafe`/`warm-editorial` (grupo "creme quente") | `#fbf6ee` fundo, `#201914` texto, `#9b5b32` acento, `#f1e3cf` quente; alternativa terracota `#C0512F` + floresta `#2F5B4F` | Playfair Display/Lora + Inter | acolhedor, artesanal, rústico | M, D, F | `starbucks` só inspiração (marca) |
| Curiosidades inteligentes, arte, cultura | `atelier-zero` | `#efe7d2 #15140f #ed6f5c` (+mostarda `#e9b94a`) | Inter Tight + Playfair itálico + JetBrains Mono | editorial, museu, poético | F, M, D | imagens de colagem pelo ChatGPT |
| Notícia, tech, ranking, "manchete" | `theverge` / `wired` | `#131313 #3cffd0 #5200ff` ou branco-papel + `#057dbc` | Anton/Oswald + mono | jornalístico, ácido | D, E | máx. 1 acento em `wired` |
| História, ciência calma, documentário | `kami` | `#f5f4ed #1B365D #141413` | Source Serif 4 / Lora, peso 500 | sóbrio, acadêmico | D, M, E | regra de slide x1,6 |
| Infantil colorido | `duolingo` + grupo "amarelo vibrante" (`doodle`) | `#58cc02 #ff9600 #ce82ff #1cb0f6 #ffc800` ou `#fff8d7 #ff6b00 #1d1836` | Nunito/Fredoka | divertido, recompensa | C, G | movimento 180-480 ms, back-out; ≤3 flashes/s |
| Infantil macio/3D de argila | grupo "argila" (`claymorphism`) | `#f7eee6 #b46a46 #ead6c7` | Nunito/Poppins | fofo, tátil | B, C | conferir (DESIGN.md: Montserrat) |
| Retrô/8-bit/games antigos | `pacman`/`tetris`/`retro` | `#050505 #ffcc00 #fff7d6`; `#050816 #00f0f0`; `#fff4cf #d24b1f #2a1810` | Press Start 2P, Silkscreen, VT323 | nostálgico, arcade | H | tracking 0 |
| Técnico, espaço, dados | `mission-control`, `hud`, `trading-terminal` | `#0B1120 #FFB800 #00D4FF`; `#0A0A0A #00FF41`; `#0D0D0D #00D4AA #FF4757` | JetBrains Mono + Inter | preciso, tenso | E, N, I | sem animação decorativa |
| Luxo, carros, joias | `luxury`/`bugatti`/`lamborghini` | `#080706 #fff8ea #c6a15b`; `#000 #FFC000` | Playfair/Cormorant/Bodoni Moda; Oswald | premium, silencioso | M, D | pouca cor |
| Finanças, startups, SaaS | `stripe` (`#533afd #061b31`), `coinbase` (`#0052ff`), `wise` (`#9fe870 #163300`), `linear-app` (`#08090a #5e6ad2`) | ver ao lado | Inter / Geist | confiável, limpo | E, N | evitar roxo-IA em anúncio |
| Fitness, esporte, energia, uniformes esportivos | `nike` (`#111`, maiúsculas gigantes), `brutalism` (`#f5f1e8 #ffef5a`), `energetic` | alto contraste | Anton/Archivo Black | forte | D | cortes rápidos |
| Natureza, bem-estar, orgânico | `levels` (`#fbf7ef #2f8f46`), `warm-editorial` floresta `#2F5B4F`, sementes impeccable (musgo/oliva, ver C.1) | verdes e terras | Lora/Source Serif + Inter | calmo, orgânico | M, F | nenhum look "natureza" pronto |

---

# PARTE C · Complemento do relatório 12 (impeccable)

## C.1 Achados novos (motor de paleta e de sorteio de direção)

#### Ficha: `impeccable palette` — sorteio de cor-semente (128 sementes OKLCH com humor)
- Família: geral (paleta) · Fonte: `IMP/crates/context/src/palette_data.rs` (136 linhas, lido inteiro), `palette.rs` (129, inteiro)
- O que é: tabela de **128 sementes** `{id, L, C, H, mood, strategy}` (linhas 6-133). Cada semente é UMA cor âncora em OKLCH com uma frase de humor concreta. Exemplos reais: `seed-200` oxblood "Aesop apothecary shelf" L0,36 C0,137 H0 (`:6`); `seed-201` "sealing-wax crimson — one confident stamp of red on pristine white paper" (`:12`); `seed-044` "1970s desert highway at golden hour — sun-faded terracotta" H45,9 (`:44`); `seed-119` "moss garden at Saihō-ji" H130 (`:68`); `seed-185` "weathered copper patina" (`:81`); `seed-188` "blueprint ink" (`:95`); `seed-114` "fin-de-siècle Parisian rose — velvet curtain, theatre program" (`:128`).
- Como sorteia: com `--id` pega a semente; senão usa a chave (`--from` ou `IMPECCABLE_PALETTE_SEED`) → `hash_unit(sha256)`; sem chave usa aleatório (`palette.rs:100-116`). **Pesos:** cada semente pesa `1 / (número de sementes no mesmo balde de 30° de matiz)`, então cada faixa de matiz tem a mesma chance, independentemente de quantas sementes tem (`palette.rs:24-50`).
- O texto de saída manda o agente: escrever UMA frase de humor granular ("1970s travel poster — sun-baked warmth", **não** "modern and clean"); manter o matiz da primária a ±10° da semente; compor 5 papéis mais (bg, etc.); "o humor vive nas CORES DA MARCA e na tipografia, NÃO na superfície" (`palette_data.rs:136`, constante `TEMPLATE`).
- Palavras de matiz: <15 vermelho puro; <35 vermelho quente/carmim; <55 coral/laranja queimado; <80 laranja/mel; <105 âmbar; <135 amarelo-esverdeado/oliva; <170 verde; <200 teal; <230 azul-céu; <265 cobalto/índigo; <295 violeta; <330 magenta; resto rosa-profundo (`palette.rs:52-80`).
- **Uso no seletor:** é um banco de **paletas por humor** com semântica ("oficina de ferreiro", "farmácia de ervas", "jazz de meia-noite"). Mapeamento sugerido (Avaliação, critério: humor da semente x nicho): café/rústico → seeds H20-60 (`seed-028` cerâmica sienna, `seed-052`, `seed-053`); natureza/bem-estar → H110-160 (`seed-119`, `seed-121`, `seed-155`); tecnologia/mar → H190-250 (`seed-125`, `seed-163`, `seed-081`); noite/místico → H260-290 (`seed-131`, `palette_data.rs:113`); romance/luxo → H330-356 (`seed-100`, `seed-114`).
- HyperFrames: o dado é puro (L,C,H); converter OKLCH → hex no código. Licença do `impeccable`: Apache-2.0 (`IMP/LICENSE:1-3` é o texto da Apache License 2.0; `IMP/README.md:248-250` diz "Apache 2.0"; `IMP/NOTICE.md` lista terceiros, ex.: `platform-design-skills` de ehmo, MIT).
- LOCAL_GPT: roda offline (a escolha por `--id` ou chave não usa rede).

#### Ficha: `impeccable concept-seed` — sorteio de direção "para recusar o vício do modelo"
- Fonte: `IMP/crates/context/src/{roll_selection.rs (532 linhas), concept_seed.rs (1675), seed_text.rs (119)}`
- Função: dá ao agente um **índice atribuído** entre as direções que ele mesmo listou, "para recusar o ranking habitual do modelo" (`seed_text.rs:59`: "The assignment exists to refuse the model's ranking rut, never to outrank the user or the brief"). Os "challengers" (conceitos de um catálogo) entram misturados e são avaliados depois de "fundidos" ao produto (`seed_text.rs:8`).
- Mecânica de ranking: `rank()` ordena por `sha256("<entrada>:<id>")` decrescente, empate por id (`roll_selection.rs:14-29`). Bilhetes: nota 1 → 1 bilhete; 2 → 2; 3 → 2; sem nota → 2; conceitos de nicho (`breadth == niche`) ficam de fora dos challengers (`roll_selection.rs:31-56`). Grãos de composição: `product, flow, view, region`; plataformas: `web, ios, android` (`:8-9`).
- **Dependência de nuvem:** o sorteio usa um "roll service" e telemetria; sem rede há modo "degradado" com cartão só de texto (`seed_text.rs:36-37, 23`: "the roll service was unreachable and no local catalog exists", "telemetry is off... the roll service was not contacted"). Há também cache de "gosto" da conta Impeccable (`taste.rs:7`, foco `web, slides ou motion`, `taste.rs:19`). → Para o estúdio: usar só a IDEIA (sorteio determinístico por hash para variar estilo entre vídeos; guardar semente no registro do vídeo), sem o serviço.
- O modo `--focus motion` existe (`taste.rs:19`); o conteúdo de motion não foi lido (C.3).
- Lição de seletor: **guardar a chave de semente em cada vídeo** para reproduzir e para evitar repetir o mesmo estilo na série de vídeos (diversidade forçada). Isso resolve "todos os vídeos da série saírem iguais".

## C.2 Dados para o seletor (acréscimos ao 12)

| Estilo | Família | Nichos/temas ideais | Gatilho de atenção | Custo | Tempo | Motor | Pronto? |
|---|---|---|---|---|---|---|---|
| Paleta por humor (128 sementes OKLCH) | geral | qualquer; escolhe pelo humor do tema | coerência de cor | baixo | segundos | dado puro (Rust no repo, tabela copiável) | sim (copiar tabela e converter OKLCH) |
| Sorteio determinístico de direção por hash | geral | variar estilo entre vídeos da mesma marca ou série | variedade | baixo | segundos | sha256 | só a ideia (o serviço é nuvem) |

## C.3 FALTOU LER (12) depois deste complemento

Li somente C.1. Continuam NÃO lidos todos os itens de prioridade alta do relatório 12 que não são paleta/sorteio: `element_checks.rs` (13721 linhas), `page_checks.rs` (10136), `painted.rs`, `quality.rs`, `driver.rs`, `visual.rs`, `css_scan.rs`, `gradient_geometry.rs`, `hard_offset_shadow.rs`, `side_bar.rs`, `row_stripe.rs`, `text_context.rs`, `measures.rs`, o resto de `concept_seed.rs` (1675 linhas: só índice) e `taste.rs`, `comp-verbs/*`, `tests/fixtures/antipatterns/` (316), `tests/fixtures/motion/` (11 casos) e os `.js` do `browser-bundle`.
**Prioridade BAIXA e por quê (um parágrafo):** `extension/` (extensão de navegador), `ui/component-review/`, `.github/`, manifestos de hooks (`.codex/`, `.cursor/`, `.grok/`), `cursor-plugin/`, `Cargo.lock`/`bun.lock`, `WINDOWS-SIGNING.md`, `BUNDLE-SIGNING.md`, `VSCODE-EXTENSION.md`, `openai-plugin-submission.md` e `tests/oracle/golden/` (1502 arquivos): são distribuição, assinatura de binário, CI e testes de regressão do próprio produto. Não contêm regra de estilo nem de edição que o estúdio possa usar, e o detector é de páginas web (o relatório 12 já mostrou que os limiares vêm de corpus de sites, `12:itens 8`), não de quadros de vídeo.

---

# 7. Lacunas e dúvidas (gerais deste complemento)

1. Não abri nenhum `components.html`, `preview/` nem `USAGE.md` dos pacotes de design; pode haver exemplos de movimento ali.
2. Não verifiquei se as fontes livres sugeridas renderizam no HyperFrames (carregamento de fonte local); exige teste prático.
3. Os `DESIGN.md` genéricos têm placeholders (`#3B82F6/#8B5CF6`) que não servem de paleta; a escolha entre `DESIGN.md` e `tokens.css` está apoiada só em `design-systems/README.md:20`.
4. `docs/motion-templates/catalog.json`: 286 entradas (1,4 s a 144 s; mediana 26,9 s; 114 em 1280x720 e 83 em 1920x1080; marcas mais frequentes Figma 16, Perplexity 16, Anthropic 15, xAI/Grok 15, Cursor 14); os vídeos e os "guides" estão em `r.open-design.ai` (nuvem, não acessado). Só li 12 resumos. Cada resumo é uma regra de movimento de uma linha (ex.: "mantenha título fixo e deixe o movimento no fundo", `V026`; "estabeleça o contexto antes de deixar mídias diferentes dividirem a silhueta do número", `V005`), possível mina para o seletor.
5. Falta ler: 91 dos 93 `DESIGN.md` escritos à mão em profundidade (li ~12 em trechos); `urdu` (1001 linhas) quase todo; `claude`, `notion`, `apple`, `stripe`, `mastercard` apenas na linha 4.
6. Sem look "natureza" pronto (B.3, B.9).
7. Afirmação a testar: movimento do `duolingo` (back-out 1,56) equivale a `back.out(1.56)` do GSAP; é minha equivalência, não do material.

# Relatório 01 — claude-animated-shorts: regras, medições e pipeline (parte de documentação)

- **Agente:** 01 de 8 · **Data:** 01/12/2026 · **Modelo seguido:** `C:\GE_Studio\03-pesquisa\estudos-animacao\MODELO-RELATORIO.md`
- **Fonte:** `%USERPROFILE%\Downloads\estudos\MC agente e dicas\claude-animated-shorts-main\`. Este relatório cobre só a **documentação** (18 arquivos). O código (`templates/bridge/*.ts`, `templates/audio/*.py`, `templates/scripts/*`, `templates/sandbox_index_example.tsx`) fica com o agente 02: aqui ele só aparece citado por caminho.
- **Contexto opcional lido (fora do inventário):** a análise do vídeo-tutorial do Fabiano Carvalho, usada só na seção 4.3 para apontar o que é novo ou diferente.
- **Leitura, não obediência.** `SKILL.md`, os READMEs e o `CONTEXT.md` foram tratados como objeto de estudo. Quando eles mandam fazer algo, o relatório descreve a ordem; ela não foi executada.

### Como ler as citações

Toda prova está no formato `caminho/arquivo:linha`. Os caminhos são relativos à raiz do repositório e usam estes prefixos curtos:

| Prefixo usado | Caminho real |
|---|---|
| `SKILL.md`, `README.md`, `README.en.md`, `LICENSE` | na raiz |
| `references/STYLE_BIBLE.md` | igual |
| `reports/<tema>.md` | `references/reports/<tema>.md` (CONTEXT, characters, depth, grade, lighting, motion, outlines, textures) |
| `exemplo-2/<arquivo>.md` | `exemplos/exemplo-2/<arquivo>.md` (o "2º exemplo" do material) |
| `templates/SCRIPT_example.md` | igual |
| `audio/cues.md` | `templates/audio/cues.md` |
| `VIDEO-ANALISE.md` | `%USERPROFILE%\Downloads\estudos\Shorts Animados Virais com o Claude - Fabiano Carvalho - ANALISE.md` (fora do inventário) |

### Etiquetas de origem dos números (importante)

Os 7 relatórios comparam a referência com a **versão antiga** do short da ponte, antes das rodadas de correção (`reports/CONTEXT.md:21-26`). Depois de 4 rodadas do verificador, o `SKILL.md` registrou outros valores (`SKILL.md:82-104`). Por isso, cada número traz uma etiqueta:

- **[ref]**: medido no canal de referência. É o **alvo real**.
- **[receita]**: valor proposto por um relatório para o projeto da ponte, antes das rodadas de verificação.
- **[final]**: valor que ficou no `SKILL.md` depois de 4 rodadas do verificador. O `SKILL.md` diz que o template `templates/bridge/` tem esses valores (`SKILL.md:82-84`).
- **[ponte-antes]**: medição da versão antiga, citada só quando explica um conserto.

### Unidades

- **px720** = pixels no quadro da referência (720×1280). Para 1080×1920, multiplique por 1,5 (`reports/motion.md:3`).
- **px1080** = pixels na saída 1080×1920.
- **sigma720** = desvio da borda borrada, em px720. O raio do disco de desfoque a 1080p é R ≈ 3 × sigma720 (`reports/depth.md:6`).
- **f** = quadro a 30 fps.
- **%/f** = quanto o assunto cresce por quadro num avanço de câmera.
- **LU/LUFS** = loudness EBU R128.

---

## 0. Resumo executivo

1. **O que é.** A documentação da skill `cartoon-3d-short` (`SKILL.md:2`). A licença é MIT, de Mr omi (`LICENSE:1-3`), e há um fork em português de Matheus Celtic (`README.md:3`, `README.md:15-17`). A skill faz shorts verticais de 55-70 s da família A: cartões 2D num mundo 3D com nanquim, em three.js dentro do Remotion, sem IA de vídeo e sem imagem gerada (`SKILL.md:3`, `README.md:6-9`).
2. **O que faz de melhor: mede antes de opinar.** Sete agentes mediram 20 shorts da referência (32.337 quadros, `reports/motion.md:4`) e transformaram cada diferença em número, receita de código e alvo de QA. Depois vem um laço com um dono por arquivo e um verificador que dá nota por área (`SKILL.md:130-141`). Avaliação: o custo é alto. Cada cenário pede código novo, o 2º exemplo levou 8 rodadas de stills, o render 2K roda a ~4 fps e os temporários chegaram a 110 GB (`exemplo-2/NOTAS.md:7-11`, `SKILL.md:148`, `SKILL.md:153`).
3. **Lição 1 — câmera.** Deslize simétrico de 18-40 f, com pico ≤ 25 px720/f. Acima de meia largura de quadro ou de 40 % de zoom, vira corte. Todo plano parado avança 0,15-0,35 %/f, e o impacto é um tranco que troca de lado a cada quadro e some em 7 f. O "80 % do tempo parada" do STYLE_BIBLE estava errado: 65 % dos quadros se movem (`SKILL.md:117-121`, `reports/motion.md:11-16`, `reports/motion.md:178-179`).
4. **Lição 2 — cor e luz.** Nenhum preto puro: p5 fora do nanquim ≈ 0,23 e preto quente (35,19,20). De dia, luma ≈ 0,57, com o par laranja × azul. A sombra de dia fica ≈ 0,5× a luz, mantendo o matiz; no pôr do sol vira violeta, com o azul até 3× o da luz (`reports/grade.md:72-111`, `reports/lighting.md:138-142`).
5. **Lição 3 — som 100 % sintetizado.** Master em −15 LUFS / −1,2 dBTP. Efeitos 6 dB abaixo do nível "ingênuo" e música 9,5-12 LU sob a voz. O andamento segue o ritmo da cena (120/84/116 bpm), e há silêncio total na hora da piada (`audio/cues.md:13`, `audio/cues.md:51-52`, `audio/cues.md:69-72`, `audio/cues.md:81`).
6. **Lição 4 — roteiro.** A 1ª frase é um paradoxo dito como fato. Depois vêm a escalada, o "You see," (em 14 de 20), uma analogia do dia a dia e um desfecho irônico que acaba na última palavra. Ritmo de ~3,7 palavras/s em inglês (`references/STYLE_BIBLE.md:7-23`).
7. **Atenção.** Os valores finais divergem das receitas dos relatórios sem explicação, e os scripts de medição não vieram no repositório (seção 7).

---

## 1. Inventário de leitura

Os 18 arquivos do inventário foram lidos **inteiros**: 379.203 bytes e 5.280 linhas, conferidos com `wc -c` e `wc -l`. Os bytes batem um a um com `inventario/agente-01.txt`. Não há imagem nem binário neste inventário: todos são texto (`.md` e `LICENSE`).

| Arquivo | Bytes | Como foi lido | O que tem (1 linha) |
|---|---|---|---|
| `exemplos/exemplo-2/NOTAS.md` | 1497 | inteiro (20 linhas) | Notas de produção do 2º exemplo: arquivos novos, voz edge-tts, mix −15 LUFS, 8 rodadas de stills, render 2K e versão PT com legenda |
| `exemplos/exemplo-2/SCRIPT_EN.md` | 10470 | inteiro (95 linhas) | Roteiro EN v1.2 aprovado: fatos históricos com fonte, tabela de 16 batidas (tempo, visual, som), ganchos alternativos e riscos |
| `exemplos/exemplo-2/SCRIPT_PT.md` | 1428 | inteiro (19 linhas) | Roteiro PT-BR v3: gancho do usuário, teste de clareza "QI 90", Flesch-PT 84 e duração de 69,2 s |
| `references/STYLE_BIBLE.md` | 3615 | inteiro (44 linhas) | Primeiro "guia de estilo" medido em 20 shorts: formato, voz, loudness, legenda, fórmula de roteiro, imagem, câmera (com o erro dos 80 % parado) e efeitos |
| `references/reports/CONTEXT.md` | 4788 | inteiro (55 linhas) | Briefing comum dos 7 agentes de medição: objetivo, material privado, estado da ponte, stack com versões, ferramentas e formato de entrega |
| `references/reports/characters.md` | 48362 | inteiro (728 linhas) | Medição de cabeça, contorno, rosto, corpo e membros; especificação de desenho (proporções, espessuras, 14 expressões, cores) e código TS |
| `references/reports/depth.md` | 32449 | inteiro (556 linhas) | Medição de desfoque, perspectiva aérea, céu, brilho e enquadramento; shader de lente fina e tabela de desfoque por plano |
| `references/reports/grade.md` | 27287 | inteiro (380 linhas) | Tom e cor medidos em 2.164 quadros (dia, dourado, noite, interior); gradação ajustada (curva, saturação, tinta, vinheta) e o que ela não conserta |
| `references/reports/lighting.md` | 42547 | inteiro (603 linhas) | Direção da luz, cor da sombra, bordas, contato, cabeças e brilhos; sombreamento em dois tons, presets dia/dourado e laço de calibração |
| `references/reports/motion.md` | 28092 | inteiro (435 linhas) | Câmera (deslizes, avanço, trancos, chicotes) e animação de personagem (passo, piscada, reação); receitas de câmera e de corpo |
| `references/reports/outlines.md` | 36391 | inteiro (624 linhas) | Nanquim do mundo 3D (largura, cor, quais bordas); InkPass de profundidade + normal completo no apêndice |
| `references/reports/textures.md` | 67164 | inteiro (978 linhas; lido em 2 partes) | Tábuas, pedra, telhado, grama, água, céu, nuvem e metal; densidade de texel; pintores Canvas2D completos no apêndice |
| `README.md` | 4212 | inteiro (63 linhas) | README do fork PT: crédito ao Mr omi, conteúdo, mudanças, instalação e dicas do 2º exemplo (render, GPU no Windows, disco, versão PT) |
| `README.en.md` | 2519 | inteiro (35 linhas) | README original: conteúdo, instalação, aviso de disco e licença; cita as pastas de quadros que o fork removeu |
| `SKILL.md` | 15131 | inteiro (166 linhas) | A skill: regras do usuário, pipeline de 11 passos, valores finais, alvos medidos, laço de look-match com agentes, armadilhas e erros de leitura |
| `LICENSE` | 1063 | inteiro (15 linhas) | Licença MIT, Copyright (c) 2026 Mr omi |
| `templates/SCRIPT_example.md` | 1849 | inteiro (22 linhas) | Roteiro EN v1 da ponte de 1831, com fatos e fonte; 218 palavras (contadas com `wc -w`) |
| `templates/audio/cues.md` | 50339 | inteiro (442 linhas; lido em 2 partes) | Folha de cues do som da ponte: loudness do master e por seção, mapa da música, convenção de nível e 358 eventos com tempo e quadro |

**Fora do inventário, lido inteiro só como contexto:** `VIDEO-ANALISE.md` (31.766 bytes, 301 linhas).

**Existe no repositório, mas não é deste inventário:** `templates/bridge/` (13 arquivos), `templates/audio/*.py` (7), `templates/scripts/` (5) e `templates/sandbox_index_example.tsx` (agente 02). Os scripts de medição citados nos relatórios **não estão no repositório**. Exemplos: `cam2.py`, `blurlib.py`, `fit2.py`, `model.py`, `scanline.py`, `heads2.py`, `measure_patches.py` e `GradeEffect.ts`. A lista completa de arquivos (`find`) tem 44 arquivos e nenhuma pasta `references/<tema>/`.

---

## 2. Fichas de técnica/estilo

São cinco fichas:
- **A** é o estilo completo.
- **B** (câmera), **C** (cor e luz), **D** (som) e **E** (roteiro) servem também a outras famílias. Por isso têm ficha própria.

Nanquim, texturas, profundidade e personagens são partes do estilo A, não escolhas separadas do seletor. Ficam como subseções A.1-A.10.

#### Ficha: Cartoon 3D story short (cartões 2D num mundo 3D com nanquim)
- **Família:** A · **Fonte:** `SKILL.md`, `references/STYLE_BIBLE.md`, `reports/*.md`, `templates/SCRIPT_example.md`, `audio/cues.md`, `exemplo-2/*`
- **Como reconhecer:**
  - Personagens 2D chapados em pé num cenário 3D de verdade. Eles recebem a luz da cena e projetam sombra no chão (`references/STYLE_BIBLE.md:26-29`).
  - Corpo de ~3,5 cabeças, cabeça em forma de feijão, braços e pernas de um traço fino e mãos de ponto de tinta. O contorno ameixa é mais grosso embaixo e do lado da sombra (`reports/characters.md:9-15`).
  - Mundo 3D com nanquim quase preto de ~3 px1080 nas silhuetas, saltos de profundidade, quinas e contatos com o chão. Não há linha no encontro parede/chão nem no horizonte (`reports/outlines.md:8-11`, `reports/outlines.md:52-54`).
  - Texturas pintadas à mão e chapadas, cores saturadas com laranja × azul e nenhum preto puro. O fundo fica desfocado em ~1/3 dos planos (`reports/textures.md:8-9`, `reports/grade.md:107-111`, `reports/depth.md:12`).
  - A câmera desliza e avança o tempo todo. A voz masculina é rápida e começa no quadro 1-4, sem intro, logo, outro ou CTA (`reports/motion.md:15-16`, `references/STYLE_BIBLE.md:6-7`).
- **Motor:** three.js 0.175 + @react-three/fiber 9.1.2 + @react-three/postprocessing 3.0.4 + postprocessing 6.37.2, dentro do Remotion 4.0.290; composição 1080×1920 a 30 fps (`reports/CONTEXT.md:29-30`, `SKILL.md:9`). Personagens e texturas são desenhados em Canvas2D (`SKILL.md:58`, `SKILL.md:61`). O som é feito em Python com numpy e scipy (`audio/cues.md:3`).
  - **HyperFrames — Avaliação: portar.** Critério: mundo, shaders e Canvas2D são three.js e canvas comuns, e tudo depende só do número do quadro, o mesmo modelo do `hf-seek`. O que muda:
    - (a) tirar o `<ThreeCanvas>` e o R3F do Remotion e criar o renderizador three.js à mão;
    - (b) montar o `EffectComposer` à mão, na ordem final. O R3F junta sozinho efeitos seguidos num único EffectPass, e o nanquim depende disso: ele precisa ser um `Pass` separado, antes do desfoque (`reports/outlines.md:93-96`, `reports/outlines.md:116-118`);
    - (c) trocar `useCurrentFrame` pelo tempo do `hf-seek`;
    - (d) o áudio entra como uma trilha WAV pronta.
  - O caminho natural é a skill `remotion-to-hyperframes`. Nada disso foi testado.
- **Pipeline do pedido ao MP4.** É o que o `SKILL.md` manda fazer (`SKILL.md:29-80`):
  1. **Tema e fatos.** Escolher uma história verdadeira e surpreendente, com causa e efeito físicos e visíveis, mais uma analogia do dia a dia. Os fatos, com fonte, vão no topo do `SCRIPT.md` (`SKILL.md:30-31`).
  2. **Roteiro.** Cerca de 3,7 palavras/s e 55-70 s, pela fórmula da ficha E (`SKILL.md:32-41`). Aqui o usuário aprova; depois disso a ordem é "Just do it" (`SKILL.md:27`).
  3. **Voz.**
     - Gera `voice.wav` e `words.json`, com o tempo de cada palavra ("any speech-to-text with word times").
     - O `words.json` é corrigido à mão: "Everything is timed to words.json" (`SKILL.md:42-44`).
  4. **Plano de cenas** em `story.ts`.
     - Copiar `templates/bridge/` para `src/videos/<nome>/` e registrar a composição em `src/Root.tsx` (`SKILL.md:45`).
     - Tabelas do arquivo (`SKILL.md:46-52`):
       - `SHOTS`: id, quadros a/b, luz day/golden, modo de multidão, `tau`;
       - `XFADE`: fusões ao trocar de lugar ou de hora;
       - `FLASH_AT`: flash branco depois do gancho;
       - `CAMS`: chaves `{f, dur?, cut?, s: f => {pos, look, fov, roll}}`;
       - `KICKS`, `DOF`/`dofAt` e `FOREGROUND`.
     - Regra: "Every visual reaction lands 0-3 frames before its word" (`SKILL.md:53`).
  5. **Mundo** (`SKILL.md:54-59`):
     - `lights.ts`: luzes e a paleta LOOK;
     - `shade.ts`: sombreamento em dois tons;
     - `build.ts`: cidade, casas, kit Kenney CC0 recolorido e remoção do que bloqueia a câmera;
     - `paint.ts`: texturas Canvas2D em alta, com as juntas pintadas;
     - `world.ts`: céu, névoa da cor do horizonte, rio e sol congelado por plano, relativo à câmera.
  6. **Personagens** (`SKILL.md:60-63`):
     - `toon.ts`: API `Pen` em Canvas2D, tela de 600×1000 com as solas em y = 975, cabeças de feijão, membros de traço, contorno ameixa e biblioteca de rostos;
     - `cast.ts`: cartões virados para a câmera, multidões, efeitos, piscadas e caminhada, tudo na camada `NOINK`;
     - `cardshade.ts`: cartões iluminados pela cena, sem emissivo.
  7. **Pós.** A ordem do composer é ink → lens pre → lens main → bloom → tone map NEUTRAL → grade, com MSAA 4. Todo parâmetro em pixel escala com a altura/1920 (`SKILL.md:64-66`).
  8. **Som.**
     - Os scripts `timeline.py`, `sfx_gen.py`, `sfx.py`, `music.py`, `instruments.py`, `dsp.py` e `mix.py` geram o `mix.wav` (48 kHz, comprimento exato), os stems e o `cues.md`.
     - Os tempos da imagem são travados antes: qualquer mudança depois obriga a refazer o som (`SKILL.md:67-70`).
  9. **Conferência do visual** (`SKILL.md:71-74`):
     - stills: `node scripts/bridge-stills.mjs out/<nome>/x_ 100,400 0.5`;
     - sandbox: `BRIDGE_ENTRY=src/sandboxes/<n>/index.tsx`;
     - folhas lado a lado: `python scripts/sbs_sheet.py out.jpg --ours ... --ref ...`;
     - verificador: recebe 1-3 imagens e devolve um veredito de até 200 palavras.
  10. **Render final** (`SKILL.md:75-79`):
      - `npx remotion render src/index.ts <Comp> out/<nome>/video.mp4 --codec h264 --crf 16 --scale 1.3333`;
      - mux com `-map 0:v:0 -map 1:a:0`, porque o Remotion grava uma faixa de áudio muda;
      - QA com `python scripts/short_qa.py final.mp4 out/<nome>/qa shots.json`, correção e auditoria profunda.
  11. **Entrega.** O `SKILL.md` manda enviar o MP4 (SendUserFile), atualizar a memória e escrever notas (`SKILL.md:80`).
- **Ferramentas e dependências:**
  - Node.js, Python 3 e ffmpeg. O `npm install` instala o Remotion com `@remotion/three` (`README.md:42-46`).
  - Versões do stack: no campo Motor acima (`reports/CONTEXT.md:29-30`). Python dos agentes de medição: numpy 2.4, PIL 12 e scipy 1.18, sem OpenCV (`reports/CONTEXT.md:43`).
  - Objetos 3D do kit Kenney (CC0) (`SKILL.md:57`). O desenho dos personagens usa `ctx.filter = "blur()"`, que funciona no canvas do Chromium (`reports/characters.md:668`).
  - **Windows:** funciona; o 2º exemplo foi renderizado num PC. O README dá duas dicas (`README.md:53-56`):
    - pôr o Chrome do Remotion em "Alto desempenho", na placa de vídeo dedicada;
    - apontar `REMOTION_TMP` para uma unidade com espaço.
  - Armadilha do Windows: numa string JS, `\r` vira retorno de carro, então o caminho deve usar `/` (`SKILL.md:149`).
- **LOCAL_GPT:**
  - **Narração.** O `SKILL.md` só diz "Record or generate `voice.wav`" (`SKILL.md:42`).
    - No 2º exemplo, edge-tts `en-US-AndrewNeural` +25 % (`exemplo-2/NOTAS.md:9`).
    - Na versão PT, `en-US-AndrewMultilingualNeural` +25 % (`exemplo-2/NOTAS.md:19`); o `README.md:57-58` diz +25 a +30 %.
    - **edge-tts é um serviço de nuvem da Microsoft: grátis, mas online.** Substituto local: VoxCPM2 no VoiceStudio.
    - O vídeo-tutorial usou ElevenLabs (`VIDEO-ANALISE.md:47`), que é pago e está fora da política. O substituto é o mesmo.
  - **Tempo de cada palavra:** "any speech-to-text with word times" (`SKILL.md:42`). Substituto: Whisper local, que a skill `editar-video` já usa.
  - **Imagens:** **nenhuma imagem gerada.** Personagens e texturas são desenhados por código em Canvas2D; os pintores "need no images" (`reports/textures.md:293-296`). Os objetos 3D vêm do kit Kenney CC0 (`SKILL.md:57`). A ponte `cine-studio-ai` fica fora deste estilo.
  - **Som:** sintetizado em numpy/scipy (`audio/cues.md:3`); já é local.
  - **Verificador:** o `SKILL.md` pede "Opus max" em toda checagem (`SKILL.md:25`, `SKILL.md:74`). Avaliação: são agentes do próprio Claude Code, não uma API paga à parte.
- **Regras medidas (números):** estão nas subseções A.1 a A.10, logo abaixo. As fichas B (câmera), C (cor e luz), D (som) e E (roteiro) detalham as que servem a outras famílias.
- **Roteiro, fórmula e ganchos:** ficha E.
- **Áudio:** ficha D.
- **QA automático:**
  - `short_qa.py` confere cada quadro: preto, branco, congelado e "pop" (salto brusco de um quadro). Confere também o loudness e gera folhas de contato (`SKILL.md:78`).
  - Um trecho parado de 12 f ou mais é lido como congelamento (`SKILL.md:166`).
  - O verificador recebe as folhas lado a lado e devolve nota de 0 a 10 por área, mais uma lista numerada de consertos com o número do quadro (`SKILL.md:140`).
  - `npx tsc --noEmit` roda depois de cada junção de arquivos (`SKILL.md:139`).
  - Há metas de aceitação por tema (`reports/lighting.md:572-581`, `reports/textures.md:423-434`).
  - No 2º exemplo: oscilação média de brilho entre quadros de 0,21 % (`exemplo-2/NOTAS.md:15`).
- **Melhor para:**
  - O `SKILL.md` aponta "a history/science story short with cartoon characters in 3D" (`SKILL.md:3`) e exige "one surprising true story with a physical cause and effect (it should be visual)" (`SKILL.md:30`).
  - O 2º exemplo mostra que funciona com uma história do passado ligada a finanças pessoais (`exemplo-2/SCRIPT_EN.md:4`).
  - Avaliação: ótimo para vídeos de curiosidade (história e ciência com um evento físico) e bom para narrativas com evento visível, como a história de um produto ou de uma marca. Critério: a regra da causa física e os dois exemplos.
  - **Por que prende a atenção.** São traços medidos na referência; não há dado de retenção destes shorts.
    - Paradoxo na 1ª frase e voz desde o quadro 1-4 (`references/STYLE_BIBLE.md:6`, `references/STYLE_BIBLE.md:13`).
    - Câmera em movimento em 65 % dos quadros (`reports/motion.md:56`).
    - Flash branco logo depois do gancho (`SKILL.md:48`).
    - Cada frase ilustrada ao pé da letra (`references/STYLE_BIBLE.md:32`).
    - Reação 0-3 f antes da palavra (`reports/motion.md:124`).
    - Luz que muda junto com a história (`references/STYLE_BIBLE.md:31`).
    - A dupla "Luckily / Unluckily" (`SKILL.md:37`).
    - Fim exatamente na última palavra (`references/STYLE_BIBLE.md:21`).
  - **Pior para:**
    - Temas abstratos sem evento físico, dados e infográficos, tutoriais e produto. Avaliação: ficam fora da regra do `SKILL.md:30`.
    - Infantil: o material não cobre e seria preciso testar. O humor é de queda e machucado (`templates/SCRIPT_example.md:15-17`, `audio/cues.md:238`), o olhar é "deadpan" (`reports/characters.md:82`) e o ritmo é de 3,7 palavras/s.
- **Custo de produção:**
  - **Render 2K a ~4 fps:** cerca de 10 min para 67 s (`SKILL.md:153`) e ~12 min para 69 s com `--concurrency=3` (`README.md:53`, `exemplo-2/NOTAS.md:14`).
  - **Stills a 0,5:** 3-8 s cada, depois de ~40 s de bundle (`SKILL.md:153`).
  - **Disco:** cada bundle copia a pasta `public/` (~1,3 GB). Mais de 60 GB encheram o disco do sistema; depois de 4 rodadas eram ~500 pastas, ~110 GB (`SKILL.md:148`).
  - **Rodadas:** 4 do verificador na ponte (`SKILL.md:82`) e 8 de stills no 2º exemplo (`exemplo-2/NOTAS.md:11`). Para aprender o estilo, o vídeo fala em "~10 horas de trabalho do Claude" (`VIDEO-ANALISE.md:18`).
  - **Avaliação — complexidade e risco altos:** cada cenário novo pede código de mundo próprio. O 2º exemplo precisou de um cenário novo (arquivo de mundo próprio) e de luzes novas (`exemplo-2/NOTAS.md:7-8`); o `SKILL.md` diz que "the story lives in story.ts / build.ts layout / cast.ts roles" (`SKILL.md:83-84`).
- **Código reaproveitável:**
  - **Licença:** MIT, Copyright (c) 2026 Mr omi. O aviso tem de ir junto em toda cópia (`LICENSE:3`, `LICENSE:10`, `README.md:62-63`). A análise do código é do agente 02; aqui só os caminhos.
  - `templates/bridge/`: "o código completo de um short pronto: mundo, personagens, contorno, desfoque, cor, câmera" (`README.md:23`). Depende de Remotion, three, R3F e postprocessing.
  - `templates/audio/*.py`: "o som sintetizado: efeitos, trilha e a mixagem" (`README.md:24`).
  - `templates/scripts/`: stills, folhas lado a lado, junção de cenas e checagem quadro a quadro (`README.md:25`).
  - **Trechos completos dentro dos relatórios, prontos para copiar:**

    | Trecho | Onde está |
    |---|---|
    | InkPass completo | `reports/outlines.md:265-624` |
    | `LensBlurEffect` (lente fina) | `reports/depth.md:291-366` |
    | Tabela `DOF` + `dofAt` | `reports/depth.md:398-435` |
    | Núcleo do shader de gradação | `reports/grade.md:299-313` |
    | Presets dia/dourado da gradação | `reports/grade.md:270-278` |
    | `shade.ts` em dois tons + `cardShade` | `reports/lighting.md:354-439` |
    | `LIGHTS` | `reports/lighting.md:316-335` |
    | Manchas de contato | `reports/lighting.md:463-470`, `reports/lighting.md:503-515` |
    | Câmera: `glide`, `push`, `kickAt`, `keyEnd` | `reports/motion.md:162-245` |
    | Personagem: `lidAt`, `hammerK`, `loll` | `reports/motion.md:286-363` |
    | `WhipBlur` | `reports/motion.md:379-390` |
    | Personagens v2 | `reports/characters.md:370-665` |
    | Pintores Canvas2D | `reports/textures.md:492-957` |
    | `SKY`/`skyAt` | `reports/textures.md:959-977` |

  - **Não incluído:**
    - O código do 2º exemplo: a pasta do vídeo, o arquivo do cenário e o `ptmap.ts` (`exemplo-2/NOTAS.md:7-8`, `exemplo-2/NOTAS.md:18`).
    - Os scripts de medição (seção 1).
- **Armadilhas e lições** (o que deu errado → conserto):
  - O desfoque no mesmo passo do nanquim apagava as linhas → o nanquim virou um passo próprio, antes do desfoque (`SKILL.md:146`, `reports/outlines.md:93-96`).
  - O Laplaciano de 1/z não enxerga quinas: numa quina de 45° o sinal fica 79× abaixo do limiar → teste de profundidade mais ângulo da normal (`reports/outlines.md:97-99`, `reports/outlines.md:127-134`).
  - Emissivo de 0,36 nos cartões dava cara de "colado por cima" → sem emissivo, com sombreamento próprio do cartão (`reports/grade.md:370`, `reports/lighting.md:224-225`).
  - O bloom não fazia nada: o máximo da imagem era 0,85, abaixo do limiar → brilho só em fontes HDR (`reports/depth.md:185-188`, `reports/depth.md:449-453`).
  - O material do kit Kenney sai verde-azulado → recolorir pelo nome do material (`SKILL.md:144`).
  - Câmera dentro de casa → remover tudo que bloqueia a linha de visão da câmera (`SKILL.md:145`).
  - Todo parâmetro em pixel tem de escalar com a resolução. O R3F prende o dpr em ≥ 1, então stills a 0,5 ainda renderizam um buffer de 1080×1920 (`SKILL.md:147`).
  - Grão de filme a 2,5 % levou o arquivo de ~250 MB para 910 MB → grão desligado (`SKILL.md:154`).
  - Arquivo `.ts` de rascunho dentro de `out/` quebra o `tsc` → salvar com extensão `.txt` (`SKILL.md:152`).
  - **Erros de leitura pegos pelo verificador** (`SKILL.md:156-166`):
    - balanço de uma corda só parece enforcamento → duas cordas;
    - objeto a menos de ~2 m da lente vira borrão;
    - arbusto cortado na borda vira "bola verde";
    - bandeira errada para a época;
    - placa iluminada de lado fica ilegível → material sem luz;
    - contorno de luz dourado como cópia externa vira moldura → só por dentro;
    - corrimão na altura do peito atravessa os personagens → lente a ~2,5 m;
    - plano parado é lido como congelado → sempre avançar.
  - **No 2º exemplo** (`exemplo-2/NOTAS.md:11-13`):
    - personagem cortado e cena torta (r1);
    - câmera mirando o lugar errado, com a cena vazia (r3);
    - monte de grãos crescendo fora do quadro;
    - pôr do sol saindo roxo em vez de dourado.

##### A.1 Formato, voz e duração
- [ref] 1080×1920, 30 fps, 31-78 s (mediana ~60 s). A voz entra no quadro 1-4; não há intro, logo, outro nem CTA (`references/STYLE_BIBLE.md:6`).
- [ref] Um narrador masculino a 3,5-4,1 palavras/s (mediana 3,7). As pausas acima de 0,25 s somam menos de 1 s por vídeo (`references/STYLE_BIBLE.md:7`).
- [final] Regras de usuário do autor original (`SKILL.md:18-27`):
  - sem legenda nem rótulo;
  - só inglês;
  - voz num tom só;
  - piada tem de ser fato real pesquisado;
  - mix padrão: música +3 dB, efeitos −6 dB, voz sem mudança;
  - exportação 2K vertical 1440×2560 com `--scale 1.3333`.

##### A.2 Câmera e cortes (resumo; detalhe na ficha B)
- [ref] 65 % dos quadros em movimento. Pico mediano de 13,7 px720/f. Deslizes simétricos de ~23 f (`reports/motion.md:11-16`, `reports/motion.md:56-63`).
- [ref] Quase não há corte seco: 0-1 por vídeo em 12 dos 20 (`references/STYLE_BIBLE.md:35`).
- [final] (`SKILL.md:103-104`):
  - corte só nos saltos grandes;
  - deslizes de 18-40 f;
  - nenhum trecho parado de 4 f ou mais;
  - trancos de 7 f nos impactos;
  - rolagens de 4-4,6°;
  - objeto em primeiro plano em ~1/3 dos planos.

##### A.3 Cor (resumo; detalhe na ficha C)
- [ref] Dia (`SKILL.md:110-111`, `reports/grade.md:72-85`):
  - mediana de luma ~0,57;
  - p5 fora do nanquim ~0,23 (sem pretos esmagados);
  - croma das superfícies iluminadas: C* p90 ~55;
  - topo do céu ~`#5e93d9`, com o horizonte 1,28× mais claro.
- [ref] Dourado: horizonte pêssego `#ffd08a`, sombras violeta-azuladas ("never brown") e sol em contraluz (`SKILL.md:112`).

##### A.4 Luz e sombra (resumo; detalhe na ficha C)
- [ref] De dia, a sombra fica ≈ 0,5× a luz no mesmo material e mantém o matiz (`reports/lighting.md:138-142`).
- [ref] No pôr do sol, a sombra é trocada por um violeta-azul, com o azul até 3× o da luz (`reports/lighting.md:138-142`).
- [ref] As cabeças ficam com brilho V ≈ 0,97, nunca abaixo de 0,86, e sem contorno de luz (`reports/lighting.md:204`).

##### A.5 Nanquim (contorno do mundo 3D)
- [ref] **Onde há linha.** Em 74 % das bordas de geometria examinadas (36 de 49). Na imagem inteira, em 45,1 % das bordas fortes (`reports/outlines.md:8`, `reports/outlines.md:73`).
- [ref] **Largura** equivalente a 1080p (`reports/outlines.md:31-34`):

  | Tipo de borda | Largura (px1080) |
  |---|---|
  | Salto de profundidade | 3,09 |
  | Silhueta contra o céu | 3,04 |
  | Quina convexa | 2,17 |
  | Contato com o chão | 2,42 |

- [ref] **Nitidez.** A borda sobe de 10 a 90 % em 1,45 px720, a mesma subida das legendas vetoriais (`reports/outlines.md:43-45`).
- [ref] **Distância.** A largura na tela quase não muda: 3,36 → 2,82 → 2,15 px enquanto a geometria encolhe ~4× (`reports/outlines.md:46-49`).
- [ref] **Onde não há linha:** encontro parede/chão, rodapé e horizonte do mar. O nanquim do mundo nunca contorna os cartões: o personagem tem o próprio contorno, de 4,6 px (`reports/outlines.md:50-54`).
- [ref] As linhas de textura são pintadas, não feitas pelo nanquim (`reports/outlines.md:55-57`).
- [ref] **Cor:** preto neutro `#0b0a0c` (`reports/outlines.md:40-42`, `SKILL.md:108`).
- [receita] Parâmetros do InkPass (`reports/outlines.md:207-213`):
  - largura de 3,4 px a 6 m → 2,2 px a 90 m, em escala logarítmica de distância;
  - quinas ×0,64, entre 50° e 65°;
  - `depthLo`/`depthHi` 0,02/0,05;
  - contato (`concaveGain`) 0,7, e 0 em interiores;
  - opacidade 0,75 ao longe, apagando entre 150 e 450 m;
  - mistura na gama da tela.
- [final] Valores finais (`SKILL.md:94-95`):
  - `#030303`, 5,1 px perto (6 m) → 3,3 px longe (90 m) a 1080×1920;
  - quinas ×0,8 a partir de 35°;
  - saltos de profundidade a partir de 1 %;
  - tinta de névoa 0,3 só ao longe;
  - cartões na camada `NOINK`.
- **O final é ~1,5× mais grosso que o medido. Ver seção 7.**

##### A.6 Texturas pintadas
- [ref] Cada superfície é feita de poucos campos de cor chapados, com linhas pintadas finas de 3-5 px1080 (`reports/textures.md:8-9`).
- [ref] Linha de textura tem ~0,7-0,9× a largura do nanquim e metade do contraste: "so surfaces never compete with silhouettes" (`reports/textures.md:177-178`, `reports/textures.md:421`).
- [ref] **Tábuas** (`reports/textures.md:64-72`):
  - campo iluminado com L* 61-74;
  - fresta de ~3,3 % do passo da tábua (FWHM 4,6-5,5 %);
  - uma borda com +4..+7 L* e a outra com −3..−6 L*.
- [ref] **Pedra:** blocos com C* 5-16 e L* 60-73; argamassa de 2,8-4,5 px1080 (`reports/textures.md:95-96`).
- [ref] **Escuros:** nada abaixo de L* 19, fora o nanquim e o fundo das frestas (`reports/textures.md:420`, `reports/textures.md:470-471`).
- [ref] **Água** (`reports/textures.md:203-210`):
  - degradê vertical, mais clara e mais ciano no horizonte, caindo 10-35 L*;
  - marcas horizontais esparsas, que rareiam perto da câmera: 1,5-5 % da área longe e 0-0,9 % perto;
  - crista com +8..+13 L* e um vale escuro logo abaixo;
  - nenhum reflexo espelhado.
- [ref] **Nuvens:** 3 tons com a barriga lavanda, borda de 8-20 px1080; 9 de 11 sem contorno (`reports/textures.md:232-248`).
- [ref] **Rocha:** dois planos chapados, a face na luz quente e a face na sombra fria (`reports/textures.md:147`).
- [ref] **Metal:** pintado como "matcap", com uma faixa clara em 25-30 % da área (`reports/textures.md:163-164`).
- [receita] **Densidade de texel:** no máximo 6 px de tela por texel na lente mais próxima e 3 nas distâncias de trabalho. A conta: px/m = 2954/D com fov vertical de 36° (`reports/textures.md:252-266`).
- [final] **Cores de base** (`SKILL.md:91-93`):
  - casas de tijolo, creme, ocre e terracota, com 7 / 8,4 / 9,8 m de altura;
  - pedra com saturação 35 % menor que a do "storybook";
  - tábua ocre com C* ~51-58 e juntas quase pretas;
  - "Never lemon, never lavender lit faces".

##### A.7 Profundidade, névoa, céu, brilho e composição
- [ref] **Desfoque (DOF):** ligado em ~1/3 dos planos (`reports/depth.md:49-56`). Quando está ligado, o fundo fica assim:

  | Plano | sigma720 | Raio em px1080 |
  |---|---|---|
  | CU (close) | 4,2 | ~12,5 |
  | MS (plano médio) | 4,0 | ~12 |
  | FS (corpo inteiro) | 2,7 | ~8 |
  | WS (aberto) | 1,9 | ~5,7 |

- [ref] O desfoque é escolhido por momento: ligado nos momentos íntimos, nos inserts e nos planos com primeiro plano; desligado nos planos de apresentação (`reports/depth.md:62`).
- [ref] Primeiro plano borrado (sigma720 3,7-7,8) em 20 % dos quadros. Nunca há troca de foco dentro do plano (`reports/depth.md:13-14`, `reports/depth.md:101`).
- [ref] **Perspectiva aérea:** o que está no horizonte puxa ~40 % para a cor do horizonte, e os escuros distantes clareiam ~15 % (`reports/depth.md:151`).
- [ref] **Brilho:** só em fonte que emite luz, com queda (e-fold) de 14-21 px720 (21-31 px1080). Rosto branco nunca brilha (`reports/depth.md:18`, `reports/depth.md:179-183`).
- [ref] **Enquadramento** (`reports/depth.md:213-226`, `reports/depth.md:231`):

  | Item | Valor |
  |---|---|
  | Topo da cabeça (y) | CU 0,28 · MS 0,35 · FS 0,38 · WS 0,50 |
  | Horizonte (y) | 0,45 |
  | Mistura de planos | CU 3 % · MS 27 % · FS 28 % · WS 12 % · EWS 8 % · inserts 22 % |
  | Altura da câmera | 0,79× a do personagem; 82 % na altura dos olhos |
  | Câmera inclinada (holandês) | só 2 % |

- [receita] **Lente fina:** CoC = C∞·|1 − F/d| (`reports/depth.md:89`).
- [receita] **Névoa** da cor do horizonte, linear: 25 → 420 m de dia e 20 → 360 m no dourado (`reports/depth.md:267`, `reports/depth.md:465`).
- [receita] **Bloom:** limiar 1,0, 6 níveis, raio 0,6, intensidade 0,5; emissivo HDR ×3, e ×8 nas faíscas (`reports/depth.md:276-279`).
- [receita] **Primeiro plano:** objeto a 0,3-0,5× a distância de foco, cobrindo 10-25 % de uma borda do quadro (`reports/depth.md:521`).
- [final] **C∞ em px a 1080, com foco nos olhos da fileira da frente** (`SKILL.md:96-97`):

  | Plano | C∞ |
  |---|---|
  | Gancho / close do rio | 15-16 |
  | Closes | 12-14 |
  | MS | 10-12 |
  | Parque | 7 |
  | Balanço no dourado | 5 |
  | Abertos e aéreos | 0 |

- [final] **Bloom:** limiar 1,0, intensidade 0,5, 6 níveis, raio 0,6 (`SKILL.md:98`).

##### A.8 Personagens
- [ref] **Proporções** (`reports/characters.md:107-108`, `reports/characters.md:115-118`):
  - adulto de 3,5 cabeças (3,3-3,7): tronco 1,1, pernas 1,4;
  - criança de 2,7-3,0 cabeças;
  - pernas de um traço só, com 0,055 da largura da cabeça (W); braços 0,05 W; mãos de ponto de tinta com 0,11 W; pés de traço curto.
- [ref] **Cabeça** (`reports/characters.md:39-47`):
  - altura/largura 0,93;
  - queixo afinando (egg −0,125);
  - topo um pouco pontudo (n 1,70) e mandíbula cheia (n 2,26);
  - 10 % de assimetria para o lado do rosto; 1 % de ondulação no contorno.
- [ref] **Contorno do personagem** (`reports/characters.md:58-62`):
  - ameixa `#201628`-`#2f1d28`;
  - 5 % da largura da cabeça;
  - de 2,9 a 3,5× mais grosso num ponto que no outro: mais grosso embaixo e do lado da sombra (~64°).
- [ref] **Rosto** (`reports/characters.md:69-89`):
  - olhos a 0,26 W um do outro;
  - olho padrão de pálpebra caída ("deadpan");
  - sobrancelha em −0,20 W e boca em +0,19 W;
  - **sem blush e sem brilho no olho** (0 de ~40 rostos);
  - rosto com luma ~0,93.
- [ref] **Sombreamento:** meia-lua suave no rosto (×0,88-0,89) e degradê forte no tronco (de 1,0 a 0,55-0,66) (`reports/characters.md:70`, `reports/characters.md:126`).
- [ref] **Animação** (`reports/motion.md:114-128`):
  - desenho "on ones": muda a cada quadro;
  - sem tremida de linha, sem squash/stretch e sem respiração em pose parada;
  - passo de 9-12 f, sobe e desce de 3-7 %, inclinação de 1-7°, pé grudado no chão;
  - piscada a cada 0,5-2,3 s, em 4 f (meia / fechada / fechada / meia), e uma piscada em cada troca de expressão;
  - reação 0-3 f antes da palavra;
  - golpe com preparação parada de ~6 f e ataque de 1 f;
  - figurantes parados, mexendo só na deixa.
- [receita] **Especificação completa** (`reports/characters.md:167-349`):
  - 3 tipos de corpo;
  - contorno `w(θ) = w0·(1 + 0,45·cos(θ − θgrosso))`;
  - tabela de 14 expressões e cores.
- [final] (`SKILL.md:100-102`):
  - cabeças de feijão com h/w 0,94 e nanquim ameixa `#241726`;
  - olhos a 0,26 W, sem blush, 14 expressões;
  - adultos de 3,5 cabeças;
  - sobe e desce de 5 %, inclinação de 1-7°, passada plantada de 0,8 m;
  - piscadas a cada 0,5-2,3 s;
  - sombra de contato apertada (~0,5), com um "rabo" na direção do sol de dia;
  - contorno de luz dourado só por dentro.

##### A.9 Efeitos
- [ref] Faísca de tiro, aura, brilhinhos de impacto, respingo, linhas de velocidade, poeira, notas musicais, estrelas e fachos de luz. Todos são sprites 2D chapados dentro da cena 3D (`references/STYLE_BIBLE.md:42-44`).
- [ref] No impacto, um flash e um anel de 4-5 f (`reports/motion.md:126`).
- [final] Flash branco depois do gancho (`SKILL.md:48`). Na ponte, ele cai no quadro 130, junto de um acorde (`audio/cues.md:59`).

##### A.10 Legenda
- [ref] Uma palavra por vez (às vezes 2-3), branca, grossa, com contorno preto fino, no meio-baixo do quadro e com troca seca a cada palavra (`references/STYLE_BIBLE.md:9`).
- [ref] **Faixa vertical** da legenda:
  - ~60-74 % da altura (`reports/CONTEXT.md:18`);
  - linhas 662-694 de 960 (69-72 %) em 99,5 % dos quadros (`reports/grade.md:34`).
- [final] Regra do autor: "no captions unless the user asks" (`references/STYLE_BIBLE.md:10`, `SKILL.md:19`).
- A versão PT do 2º exemplo **tem** legenda queimada: blocos de 1-3 palavras, gerados pelo tempo de cada palavra (`exemplo-2/NOTAS.md:20`).

#### Ficha: Gramática de câmera — deslize simétrico, avanço contínuo e tranco de impacto
- **Família:** A (origem). Avaliação: transferível para B, K, M e D.
  - Em M (Ken Burns e parallax), o que se aproveita são as taxas de avanço.
  - Em D, o avanço lento nos momentos parados.
  - Critério: as regras dependem só do movimento na tela, não do motor.
  - **Fonte:** `reports/motion.md`, `references/STYLE_BIBLE.md:34-40`, `SKILL.md:103-104`, `SKILL.md:117-121`, `reports/depth.md:211-256`
- **Como reconhecer:**
  - A câmera nunca para de vez, mas não treme como câmera na mão.
  - Os deslizes entram e saem devagar.
  - Nos momentos parados, a câmera avança devagar, quase sem se notar.
  - No impacto, um tranco curto e seco.
  - A troca de lugar vem por movimento contínuo, chicote borrado ou fusão curta.
- **Motor:** funções puras do número do quadro, em TypeScript (`reports/motion.md:162-245`).
  - **HyperFrames — Avaliação:** roda quase como está. Basta tirar os tipos do TS e usar o tempo do `hf-seek`.
  - Numa família 2D (M, D), o "push" vira a escala da camada.
- **Pipeline:**
  1. Listar as chaves de câmera de cada plano: posição, alvo, fov e roll.
  2. Medir cada movimento em px720 (ou em px1080 ÷ 1,5) e em % de zoom.
  3. Decidir entre deslize e corte (`reports/motion.md:78-79`, `reports/motion.md:163`, `reports/motion.md:178-179`):
     - até 360 px720 (meia largura do quadro) e até 40 % de zoom → deslize `glide` com `dur` de 18-40 f;
     - o pico é 1,875 × distância ÷ dur, então use `dur ≥ 0,075 × distância` (em px720) para ficar em ≤ 25 px720/f;
     - acima disso → corte.
  4. Começar cada deslize ~dur/2 antes, para que o pico caia onde antes caía o salto. É julgamento, não medição (`reports/motion.md:181-182`).
  5. Em todo plano parado, trocar o deslize lateral por avanço (`push`): 0,0015-0,0035 por quadro, e 0,006 por ~35 f nas palavras de impacto (`reports/motion.md:184-198`).
  6. No impacto, parar o avanço e aplicar o tranco (`kickAt`) (`reports/motion.md:200`, `reports/motion.md:203-224`).
  7. Nas chaves de ênfase, rolagem de 0,06-0,14 rad (3,6-8°) com `dur` ≥ 18 (`reports/motion.md:200-201`).
  8. Chicote só com borrão direcional (`reports/motion.md:373-390`).
- **Ferramentas e dependências:** nada além do motor 3D/2D. Windows: sem restrição (código puro).
- **LOCAL_GPT:** não se aplica (nada pago).
- **Regras medidas — na referência:**

  | Medida | Valor | Prova |
  |---|---|---|
  | Parado (< 0,3 px720/f) / deriva (0,3-2) / movimento (≥ 2) | 10 % / 24 % / 65 % dos quadros | `reports/motion.md:54-56` |
  | Movimentos por 10 s | 6,0 | `reports/motion.md:59` |
  | Pico do movimento | mediana 13,7 px720/f (p75 24,6; p90 36) | `reports/motion.md:60` |
  | Forma do movimento | sobe 10 f, desce 10 f, ~23 f no total; 62 % simétricos | `reports/motion.md:11-12`, `reports/motion.md:61-63` |
  | Tamanho de um movimento | 101 px720 e 23 % de zoom | `reports/motion.md:65` |
  | Avanço nos quadros calmos | ativo em 70 % deles, 83 % para dentro; 0,14 %/f na mediana (p75 0,34; p90 0,70) | `reports/motion.md:67` |
  | Avanços de 12 f ou mais | 336 para dentro × 180 para fora; mediana de 35 f, +22 %, 0,61 %/f | `reports/motion.md:68` |
  | Rolagem | 3,2 por 10 s; mediana de 3,6° em 18 f | `reports/motion.md:70` |
  | Câmera na mão | **nenhuma** (resíduo mediano de 0,08 px) | `reports/motion.md:71` |
  | Tranco de impacto | troca de lado **a cada quadro** (15 Hz), ~3 px720, rolagem de ±0,1-0,35°, some em 6-8 f; o avanço para no golpe | `reports/motion.md:72` |
  | Chicote | 0,45 por minuto; 45-93 px720/f por 7-25 f; rampa de 2-3 f; borrão direcional forte | `reports/motion.md:73` |
  | Multidões | ficam paradas enquanto a câmera se move | `reports/motion.md:74` |
  | Corte seco | quase nunca: 0-1 por vídeo em 12/20 | `references/STYLE_BIBLE.md:35` |
  | Pulso de desfoque no quadro todo | sigma720 3,6-5 por 0,3-1 s, em alguns cortes | `reports/depth.md:14`, `reports/depth.md:103-106` |

  - **Cortes e transições.** A maior parte dos "cortes" detectados é um flash de 4 f. As transições são a câmera seguindo um objeto, um chicote borrado, a passagem por uma janela ou uma fusão de 6-8 f ao trocar de lugar (`references/STYLE_BIBLE.md:35`, `references/STYLE_BIBLE.md:38-39`).
  - **Composição** (`reports/depth.md:213-231`):
    - câmera a 0,79× a altura do personagem, 82 % na altura dos olhos;
    - topo da cabeça em y 0,28 / 0,35 / 0,38 / 0,50 (CU / MS / FS / WS);
    - horizonte em 0,45;
    - objeto em primeiro plano em 38 % dos MS e CU.
  - **fov:** não deu para medir; manter 34-46° (`reports/depth.md:250-256`).
- **Regras medidas — receita e valor final:**
  - [receita] `glide(u) = x³(x(6x − 15) + 10)`, a curva smootherstep (`reports/motion.md:163-164`).
  - [receita] Tranco: `g · (±1, trocando a cada quadro) · (1 − n/7)^1,5`, com ~3 px720 e ±0,23° de rolagem por unidade (`reports/motion.md:207-214`).
  - [final] Valores finais (`SKILL.md:103-104`, `SKILL.md:117-121`):
    - corte nos saltos grandes;
    - deslize smootherstep de 18-40 f, com pico ≤ 25 px720/f (≈ 37 px1080/f);
    - todo plano parado avança (nenhum fica parado por 4 f ou mais), a 0,15-0,35 %/f e a 0,6 %/f nas palavras de impacto;
    - trancos de 7 f;
    - rolagens de 4-5° (`SKILL.md:120`).
- **Roteiro:**
  - Os avanços mais rápidos vão nas palavras de impacto. Na ponte: "pride of the whole town", "starts bouncing", a frase do parafuso e "the best drilled soldiers" (`reports/motion.md:198`).
  - Reação 0-3 f antes da palavra (`SKILL.md:53`).
- **Áudio:** cada movimento ou corte de câmera ganha um `whoosh_cam` a −17/−18 LU (`audio/cues.md:95`, `audio/cues.md:120`, `audio/cues.md:211`).
- **QA automático:**
  - Um trecho parado de 12 f ou mais é lido como congelamento (`SKILL.md:166`).
  - `short_qa.py` acha quadros congelados e "pop" (`SKILL.md:78`).
  - Como a câmera da referência foi medida: ajuste de similaridade por correlação de fase sub-pixel, em 9 blocos a 360×640, sem a faixa da legenda (`reports/motion.md:29-36`).
- **Melhor para:** qualquer vídeo com câmera virtual. Prende porque o quadro nunca morre, e o movimento não chama atenção para si, sem saltos de 3 f. Avaliação, apoiada em `reports/motion.md:394-397`: os saltos rápidos eram "the biggest 'cheap' tell" (o maior sinal de barato).
  - **Pior para:** gravação real (L), em que a câmera já vem filmada.
- **Custo de produção:** baixo. São funções curtas, sem render extra. O chicote com borrão custa um passo de pós.
- **Código reaproveitável** (MIT):
  - `glide` e `run`: `reports/motion.md:162-175`;
  - `push`: `reports/motion.md:186-193`;
  - `KICKS`, `kickAt` e `camAt`: `reports/motion.md:206-224`;
  - `keyEnd`: `reports/motion.md:239-245`;
  - `WhipBlur`: `reports/motion.md:379-390`.
- **Armadilhas e lições:**
  - **A primeira medição errou.** Ela dizia "câmera parada ~80 % do tempo, movimentos em rajada que só desaceleram" (`references/STYLE_BIBLE.md:36-37`). Estava errado: a correlação de fase em pixels inteiros não vê movimento abaixo de ~4 px/f (`reports/motion.md:12-14`). Lição: medir de novo com outro método.
  - **Saltos de 3 f soam baratos.** Saltos de 3 f (ease-out quártico) a 79-488 px720/f, sem borrão, eram o maior sinal de "barato" (`reports/motion.md:394-397`).
  - **Cartões que viram no meio do deslize "pulam".** Escolher a vista por chave, não por quadro (`reports/motion.md:128`, `reports/motion.md:236-245`).
  - A contradição sobre rolagem e câmera torta está na seção 7.

#### Ficha: Cor, luz em dois tons e gradação ajustada à referência
- **Família:** A (origem). Avaliação:
  - a luz em dois tons serve para B e K (cena 3D);
  - a gradação (curva + saturação por zona + tinta + vinheta) serve a qualquer família renderizada: A, B, C, E e M.
  - **Fonte:** `reports/grade.md`, `reports/lighting.md`, `reports/depth.md:124-155`, `reports/textures.md:218-230`, `SKILL.md:86-93`
- **Como reconhecer:**
  - Imagem clara e saturada, sem nenhum preto chapado. Os escuros são coloridos: marinho, berinjela, ameixa.
  - De dia, luz quente e sombra que mantém a cor da superfície. No pôr do sol, sombra violeta e sol em contraluz.
  - Laranja × azul dominando, vinheta leve e rostos sempre claros.
  - A luz muda com a história: meio-dia → pôr do sol → noite azul na explicação.
- **Motor:**
  - Gradação: GLSL num `Effect` do postprocessing.
  - Dois tons: remendos `onBeforeCompile` nos materiais three.js.
  - **HyperFrames — Avaliação:** portar. Os shaders são three.js; a gradação pode virar um passo de pós em WebGL ou em canvas, para qualquer família.
- **Pipeline:**
  1. Separar a referência em grupos de luz, com rótulos manuais: dia (D), dourado (G), noite (N), interior (I) e excluídos (X) (`reports/grade.md:45-54`).
  2. Medir com a faixa da legenda e o nanquim mascarados (`reports/grade.md:34-35`).
  3. Ajustar a gradação (`reports/grade.md:255-268`):
     - curva monotônica de 7 nós (Hermite Fritsch-Carlson) nos quantis de luma;
     - saturação separada para sombras, meios e altas;
     - tinta Cb/Cr por zona;
     - vinheta.
  4. Aplicar a gradação **depois** do tone map NEUTRAL, com o preset escolhido pela luz do plano (`reports/grade.md:316-331`).
  5. Consertar no material o que a gradação não resolve: cor da sombra, cor de base e pretos (`reports/grade.md:345-370`). No three.js, isso é o sombreamento em dois tons, `albedo × mix(corSombra, corLuz, sol)` (`reports/lighting.md:289-294`).
  6. Pôr o sol em relação à câmera e congelá-lo em cada plano (`reports/lighting.md:294`, `SKILL.md:86`).
  7. Recalibrar depois do primeiro render:
     - medir de novo e escalar o canal da sombra por alvo ÷ medido; 2 rodadas bastam (`reports/lighting.md:565-583`);
     - refazer o ajuste da gradação (`reports/grade.md:333-336`).
- **Ferramentas e dependências:**
  - postprocessing 6.37.2 + three 0.175 (`reports/grade.md:295`).
  - Medição em Python (numpy, PIL, scipy) e ffmpeg (`reports/CONTEXT.md:43`).
  - Os scripts de ajuste (`fit2.py`, `validate.py`) e o `GradeEffect.ts` **não estão** no repositório.
- **LOCAL_GPT:** não se aplica (nada pago).
- **Regras medidas — tom por grupo de luz** [ref], mediana por quadro (`reports/grade.md:66-105`):

  | Medida | Dia | Dourado | Noite | Interior |
  |---|---|---|---|---|
  | Luma Y' p50 | 0,571 | 0,516 | 0,243 | 0,448 |
  | Y' p99 | 0,967 | 0,912 | 0,817 | 0,942 |
  | Y' p5 fora do nanquim | 0,234 | 0,211 | 0,088 | 0,129 |
  | Saturação HSV p50 | 0,429 | 0,448 | 0,611 | 0,422 |
  | Colorido (Hasler-Süsstrunk) | 82,8 | 71,2 | 66,6 | 68,0 |
  | C* iluminado p50 / p90 | 33,8 / 54,9 | 36,8 / 53,0 | 36,7 / 64,4 | 28,4 / 54,9 |
  | Nanquim (% dos pixels) | 2,6 % | 1,9 % | 1,8 % | 2,5 % |
  | Vinheta canto/centro | 0,856 | 0,754 | 0,461 | 0,671 |
  | Ponto de preto RGB | 35,19,20 | 48,16,22 | 9,10,38 | 23,12,20 |
  | Ponto de branco RGB | 254,251,246 | 254,240,220 | 242,230,236 | 253,246,239 |

- **Regras medidas — cor** [ref]:
  - **Direção comum.** Todo vídeo concorda: zona escura rosada e quente (a* positivo nos 13 vídeos com quadros de dia), preto levantado e quente, topo quase branco (p99 ≥ 0,94). O tamanho varia: Y' p50 de 0,38 a 0,68 (`reports/grade.md:143-149`).
  - **Matiz de dia.** Nas altas luzes, 50 % laranja + 29 % azul-celeste; nos meios-tons, 40 % laranja + 28 % azul-celeste (`reports/grade.md:107-111`). Avaliação: um par complementar laranja × azul.
  - **Matiz no dourado.** ~20 % vermelho/rosa e ~17 % azul/violeta/magenta (`reports/grade.md:368`).
  - **Cores-alvo de superfície iluminada, de dia** (`reports/grade.md:355-365`):
    - vermelho `#e85648`, laranja/madeira `#e3b684`, amarelo `#d3c677`;
    - verde `#7fbc4e`/`#5ab04c`, azul-celeste `#93c6f9`, azul `#7980b0`;
    - escuros coloridos com L* 16-22: marinho `#262c51`, berinjela `#2e2439`, ameixa `#3d2530`, sangue-de-boi `#4d2725`.
- **Regras medidas — luz** [ref]:
  - **Luz principal** (`reports/lighting.md:15`):
    - de dia: lateral-traseira (az ~50-70°) em 6 de 20 quadros; frontal suave em 7 de 20;
    - no pôr do sol: **contraluz em 10 de 15** (az 0-40°, elevação ~3-15°), com sombras longas vindo para a câmera.
  - **Sombra × luz no mesmo material** (`reports/lighting.md:13-14`, `reports/lighting.md:111-122`):
    - de dia, Y de 0,49-0,52 na madeira (0,37-0,65 no geral), um pouco mais vermelha e mais saturada;
    - no pôr do sol, Y de 0,15-0,27, com o azul 1,35-3,04× o da parte iluminada.
    - A regra escrita: "Day. Shadow = about 0.5 × lit, keeping the surface's own hue... Sunset. Shadow = a violet-blue replacement colour" (`reports/lighting.md:139-140`).
  - **Bordas e brilho.** Borda de sombra em foco de 3-12 px720. Não há oclusão ambiente (SSAO). Brilho especular só no metal (`reports/lighting.md:16-17`, `reports/lighting.md:22`).
  - **Cabeças.** V de 0,97 (0,86-1,0) em qualquer luz. Elas pegam a cor da luz: dia `#f8f1ef`, pôr do sol `#fddeb6`, lua `#b1ace7`. Degradê lateral de ~14 %; sem contorno de luz (`reports/lighting.md:204`, `reports/lighting.md:209-221`).
  - **Sombra do personagem no chão.** De dia, uma mancha suave deslocada para longe do sol (Y 0,52-0,74). No pôr do sol, uma silhueta longa e suave (`reports/lighting.md:190-191`).
  - **Neblina ao longe.** De dia, azul (`#94cefe`); no pôr do sol, rosa e pêssego (`#db9594`, `#d1a57c`); à noite, violeta (`#877aea`) (`reports/lighting.md:252-255`).
  - **Céu.** De dia, topo `#5e93d9` e horizonte 1,28× mais claro. No dourado, horizonte `#ffd18a` que passa a malva e índigo, com razão de 1,55 (`reports/depth.md:16-17`, `reports/depth.md:143-145`).
  - **A luz segue a história:** meio-dia → pôr do sol → azul-noite na explicação (`references/STYLE_BIBLE.md:31`).
- **Regras medidas — receita e valor final:**
  - [receita] **Presets da gradação** (`reports/grade.md:270-287`):
    - dia: curva y = 0,0345 / 0,1828 / 0,3812 / 0,6605 / 0,8814 / 0,9631 / 1 nos nós 0 / 0,1 / 0,25 / 0,5 / 0,75 / 0,9 / 1;
    - saturação 0,983 / 1,273 / 1,457;
    - vinheta k 0,10 e r0 0,45;
    - dourado com `amount` 0,8.
  - [receita] **`LIGHTS`** (`reports/lighting.md:316-335`):
    - dia: az 75 / el 48, lit [1,54, 1,47, 1,35], shade [0,80, 0,71, 0,83];
    - dourado: az 15 / el 9, shade [0,176, 0,206, 0,72].
  - [final] **Dia** (`SKILL.md:87-88`):
    - az 75 / el 48;
    - lit [1,58, 1,5, 1,33], shade [0,30, 0,29, 0,36], lift [0,05, 0,06, 0,11] ("cool tint ONLY in shade");
    - céu `#3e7fd2` → `#b8d0ec`;
    - névoa da cor do horizonte, 25 → 300 m; uSat 1,08; ~15 % de neblina azul depois de 60 m.
  - [final] **Dourado** (`SKILL.md:89-90`):
    - az 6 / el 7, sol baixo em contraluz;
    - luz principal `#FFB36B` ×1,5;
    - sombra violeta-azul (fachada ≈ `#444380`);
    - céu `#ffc47c` → `#8a6f8a`;
    - névoa pêssego só depois de 50 m;
    - disco do sol `#ffcf9e` + bloom;
    - manchas de contato e sombras reais dos cartões.
  - [final] Grão de filme desligado (`SKILL.md:99`).
- **Roteiro:**
  - Trocar a luz nas viradas da história (`references/STYLE_BIBLE.md:31`).
  - No 2º exemplo: paleta de sonho; na crise, laranja quente e depois poeira (`exemplo-2/SCRIPT_EN.md:37`, `exemplo-2/SCRIPT_EN.md:43`).
- **Áudio:** não se aplica.
- **QA automático** — metas de calibração (`reports/lighting.md:572-581`):
  - sombra/luz com Y de 0,45-0,55 de dia;
  - chão iluminado no dourado com V ≥ 0,75;
  - sombra no dourado com azul ≥ 1,3× (ideal 2-3×) e matiz 240-260°;
  - cabeças com V ≥ 0,86 e degradê de 0,10-0,17;
  - croma da faixa escura ≥ 10 de dia.
  - A gradação é validada com `validate.py` (`reports/grade.md:336`), que não está no repositório.
- **Melhor para:** qualquer look de "cartoon colorido premium". Avaliação: prende pela saturação alta sem pretos chapados e pela troca de luz que marca cada virada.
  - **Pior para:** looks sóbrios, de documentário ou noir (não medidos).
- **Custo de produção:** médio. Os shaders estão prontos nos relatórios, mas o reajuste "em ~5 min" depende de scripts que não vieram (`reports/grade.md:336`).
- **Código reaproveitável** (MIT):
  - núcleo do shader: `reports/grade.md:299-313`;
  - presets: `reports/grade.md:270-278`;
  - `shade.ts`: `reports/lighting.md:354-439`;
  - `LIGHTS`: `reports/lighting.md:316-335`;
  - céu e névoa: `reports/depth.md:460-489`;
  - código final: `templates/bridge/grade.ts`, `shade.ts`, `lights.ts` e `cardshade.ts` (agente 02).
- **Armadilhas e lições:**
  - A base do tone map PBR-Neutral esmaga o canal azul das sombras quentes e deixa a pedra cinza. Por isso a cor da sombra vai no material (`reports/lighting.md:133-136`).
  - Misturar azul com laranja no céu dourado passa pelo cinza → girar o matiz por coral, rosa e lilás (`reports/textures.md:229-230`).
  - Sem limites, o ajuste do dourado "explodiu" numa tinta magenta de +71/255 → limite de 28/255 por canal e termos de preservação do croma (`reports/grade.md:265`, `reports/grade.md:289`).
  - A gradação ajustada nas imagens antigas corrige demais depois que a luz melhora → baixar o `amount` para 0,5-0,7 ou refazer o ajuste (`reports/grade.md:333-336`).
  - O pôr do sol final do 2º exemplo saiu roxo em vez de dourado (`exemplo-2/NOTAS.md:13`).
  - A contradição sobre o matiz da sombra de dia está na seção 7.

#### Ficha: Som sintetizado guiado por uma folha de cues
- **Família:** todas (origem A). · **Fonte:** `audio/cues.md`, `SKILL.md:23`, `SKILL.md:67-70`, `references/STYLE_BIBLE.md:8`, `exemplo-2/SCRIPT_EN.md:33-49`, `exemplo-2/NOTAS.md:10`
- **Como reconhecer:**
  - Uma marcha original cuja batida é o passo dos personagens.
  - Um efeito para cada ação e para cada movimento de câmera.
  - A música some de vez antes da piada.
  - A voz fica sempre por cima, com folga.
- **Motor:** Python com numpy e scipy (`audio/cues.md:3`).
  - **HyperFrames — Avaliação:** roda à parte; o `mix.wav` entra como trilha pronta.
  - Exige travar antes os tempos da imagem (`SKILL.md:70`).
- **Pipeline:**
  1. Travar os tempos da imagem. Qualquer mudança depois obriga a refazer o som (`SKILL.md:70`).
  2. Montar a tabela de eventos (`timeline.py`) a partir do `words.json` e dos quadros (`SKILL.md:67-68`).
  3. Sintetizar efeitos e instrumentos (`sfx_gen.py`, `instruments.py`) e posicionar cada um (`sfx.py`, `music.py`) (`audio/cues.md:3`).
  4. Mixar com `mix.py` (`audio/cues.md:15`, `audio/cues.md:52-54`):
     - abaixar a música 3 dB quando há voz, guiado pelo `words.json`;
     - "rides" (ajustes curtos de volume) nas palavras finais;
     - limitador no fim.
  5. Exportar (`audio/cues.md:9-10`):
     - `mix.wav` a 48 kHz, estéreo, 24-bit, com o comprimento exato em amostras;
     - os stems, que somam o mix;
     - o próprio `cues.md`.
  6. Medir o loudness com um medidor BS.1770-4 próprio e conferir com `ffmpeg ebur128` (`audio/cues.md:12-30`).
  7. Fazer o mux com `-map 0:v:0 -map 1:a:0` (`SKILL.md:77`).
- **Ferramentas e dependências:** Python 3, numpy e scipy (`audio/cues.md:3`); ffmpeg (`audio/cues.md:17`). Windows: ok; o 2º exemplo foi feito num PC (`README.md:52-53`).
- **LOCAL_GPT:** tudo local, sem banco de sons pago. A voz é a única peça externa (ver ficha A).
- **Regras medidas — referência × ponte:**
  - [ref] −14 LUFS integrado e LRA de ~2,4 LU, ou seja, muito comprimido. Música e efeitos ficam só ~5-10 dB abaixo da fala (`references/STYLE_BIBLE.md:8`).
  - [final ponte] **Loudness:**
    - master a −15,0 LUFS, pico real −1,2 dBTP, LRA de 2,6 LU, momentâneo máximo de −9,0 LUFS (`audio/cues.md:13`);
    - stems: voz −15,4, música −25,8, efeitos −29,1 LUFS (`audio/cues.md:14`);
    - limitador com oversampling 4× e look-ahead, teto de −1,2 dBTP; redução máxima de 1,45 dB, ativa em 3,53 % das amostras (`audio/cues.md:15`);
    - o 2º exemplo repete −15 LUFS / −1,2 dBTP (`exemplo-2/NOTAS.md:10`).
  - [final ponte] **Folga entre voz e cama**, por seção (`audio/cues.md:33-49`):
    - 8,2-11,6 LU nas seções faladas;
    - 18,1 LU na seção da água, onde está a piada;
    - o p10 da folga nas palavras vai de 0,7 a 12,1 LU.
  - [final ponte] **Música:** 9,5-12,0 LU abaixo da voz, depois de abaixar 3 dB onde há fala (guiado pelo `words.json`). Ajustes de −2 a −4 dB nas palavras finais de frase, para a banda "florescer" nas pausas (`audio/cues.md:52-54`).
  - [final ponte] **Convenção de volume dos efeitos** (`audio/cues.md:81`). Bate com o "SFX −6 dB" do `SKILL.md:23`.
    - Nível aplicado = nível "ingênuo" − 6 dB, mais ajustes de distância e de intensidade. O nível ingênuo é o máximo momentâneo do efeito, em LU contra a voz.
    - Ambiências são medidas pelo integrado e não levam o −6 dB.
    - Os sons da coluna de soldados ganham passa-baixa conforme a distância da câmera e reverb de vale.
  - [final ponte] **Exemplos de nível aplicado:**

    | Efeito | Nível (LU) | Prova |
    |---|---|---|
    | Passos a 80 m | −27,0 | `audio/cues.md:109` |
    | Passos a 4 m | −14,1 | `audio/cues.md:126` |
    | `whoosh_cam` | −17/−18 | `audio/cues.md:95` |
    | Ambiências | −26 a −30 | `audio/cues.md:85`, `audio/cues.md:243`, `audio/cues.md:282` |
    | Parafuso estourando | −6 | `audio/cues.md:227` |
    | Grande respingo | −8 | `audio/cues.md:236` |

  - [final ponte] **Voz:** só ganho, sem EQ, compressão ou pitch (`audio/cues.md:4`); "one steady tone" (`SKILL.md:21`).
  - [final ponte] **Andamento amarrado ao movimento na tela:**
    - marcha original em Si bemol maior a 120 bpm: cada semínima é um passo (`audio/cues.md:51`; os passos caem a cada 0,5 s em `audio/cues.md:88-106`);
    - vibrafone em cada extremo do balanço da ponte, a 84 bpm, casado com o balanço de 0,7 Hz (`audio/cues.md:70`, `audio/cues.md:245-249`);
    - valsa de caixinha de música a 116 bpm, em 3/4: um compasso por ciclo do balanço do parque, com os empurrões nos tempos fortes (`audio/cues.md:71-72`, `audio/cues.md:253-262`).
  - [final ponte] **Música pontuando a imagem e a fala:**
    - acorde + prato exatamente no quadro 130, o do flash branco; depois a banda some (`audio/cues.md:59`);
    - um compasso sem melodia, para dar espaço a "Somebody starts whistling" (`audio/cues.md:63`);
    - **parada total em "Then,"**: silêncio no parafuso, na queda e na piada dos "two feet deep" (`audio/cues.md:69`);
    - metais nas três marteladas, nas palavras "rule", "Never" e "step" (`audio/cues.md:76`);
    - acorde final em "tourists", que soa até o silêncio aos 67,5 s (`audio/cues.md:78`).
  - [final ponte] **Efeito em cima da palavra:**
    - aplausos em "pride of the whole town" (`audio/cues.md:116`);
    - gemido das correntes logo depois de "groaning," (`audio/cues.md:198`);
    - os dois últimos passos do gancho 3 dB mais baixos sob "...walking across it." (`audio/cues.md:54`).
  - [final ponte] **Piada sonora:** 24 turistas, cada um no seu passo, fora de compasso, para "like a crowd of tourists" (`audio/cues.md:293-442`).
  - [2º exemplo] **Coluna de som por batida no roteiro** (`exemplo-2/SCRIPT_EN.md:35-49`):
    - no gancho: zumbido grave, mugido distante e um "sting";
    - marcha quente;
    - "Music cuts to drone" na virada;
    - navalha com "shing" em "shave", marca final de música e silêncio.
- **Roteiro:** o som é planejado junto com o roteiro, na coluna "SFX / music" da tabela de batidas (`exemplo-2/SCRIPT_EN.md:33`).
- **QA automático:** medidor próprio BS.1770-4 mais `ffmpeg ebur128` (`audio/cues.md:12-30`); `short_qa.py` mede o loudness (`SKILL.md:78`).
- **Melhor para:** qualquer família com ações físicas na tela. Avaliação: o andamento tirado do movimento e o silêncio antes da piada servem a qualquer narração.
  - **Pior para:** vídeos que pedem música licenciada ou de biblioteca, porque o método é de síntese.
- **Custo de produção:** médio. Avaliação:
  - a folha tem 358 eventos para 67,5 s (`audio/cues.md:83-442`), o que só é viável gerado por código;
  - cada mudança de tempo na imagem obriga a refazer o som (`SKILL.md:70`).
- **Código reaproveitável** (MIT): `templates/audio/` com `timeline.py`, `sfx_gen.py`, `sfx.py`, `music.py`, `instruments.py`, `dsp.py` e `mix.py` (`SKILL.md:67`). A análise é do agente 02.
- **Armadilhas e lições:**
  - O Remotion grava uma faixa de áudio muda: o mux precisa de `-map` (`SKILL.md:150`).
  - **Contradição com o vídeo.** O vídeo-tutorial diz "sem música por cima da fala" (`VIDEO-ANALISE.md:140`). A referência medida tem cama de música e efeitos 5-10 dB sob a voz (`references/STYLE_BIBLE.md:8`), e a ponte também. Vale o medido.
  - "Music +3 dB" (`SKILL.md:23`) não diz em relação a quê (seção 7).

#### Ficha: Fórmula de roteiro "paradoxo → You see → desfecho irônico"
- **Família:** todas as narradas (origem A). Avaliação: serve direto para D, E e M. · **Fonte:** `references/STYLE_BIBLE.md:12-23`, `SKILL.md:30-41`, `templates/SCRIPT_example.md`, `exemplo-2/SCRIPT_EN.md`, `exemplo-2/SCRIPT_PT.md`
- **Como reconhecer:**
  - A 1ª frase é absurda, com algo em jogo e sem preparação.
  - Presente narrativo, escalada e uma pergunta-mistério.
  - "You see," abre o porquê, com uma analogia do tipo "Ever ...?".
  - O fim é irônico, curto, e acaba na última palavra.
- **Motor:** texto. HyperFrames: não se aplica.
- **Pipeline:**
  1. Escolher uma história verdadeira e surpreendente, com causa e efeito físicos e visíveis, mais uma analogia do dia a dia (`SKILL.md:30`).
  2. Checar os fatos e escrever a fonte no topo (`SKILL.md:31`; exemplo em `templates/SCRIPT_example.md:3-6`).
  3. Ver se a referência já contou essa história; se contou, descartar. Foi o que o vídeo fez (`VIDEO-ANALISE.md:38`).
  4. Escrever pela fórmula abaixo, numa tabela de batidas `# | Beat | Narration | ~s | Visual / shot idea | SFX / music` (`exemplo-2/SCRIPT_EN.md:33`).
  5. Medir com a voz real e cortar até caber em 55-70 s (`exemplo-2/SCRIPT_EN.md:69-71`).
  6. Entregar ao usuário os ganchos e o final alternativos e a lista de riscos (`exemplo-2/SCRIPT_EN.md:79-95`). Depois da aprovação, seguir sem perguntar (`SKILL.md:27`).
- **Ferramentas e dependências:** nenhuma. No 2º exemplo, o roteiro foi escrito por um agente "Fable 5.1" e revisado pelo Opus (`exemplo-2/SCRIPT_EN.md:2`).
- **LOCAL_GPT:** não se aplica.
- **Regras medidas — a fórmula** [ref]. 20 de 20 vídeos seguem a fórmula (`references/STYLE_BIBLE.md:12`):
  1. **Gancho.** Um paradoxo dito como fato, na 1ª frase, com ~10-16 palavras (`references/STYLE_BIBLE.md:13-14`). Três formas:
     - alguém fez algo que parece burro ou impossível, com algo em jogo;
     - "If you X, you'd Y";
     - "X is illegal, yet ...".
  2. **Cenário.** 1-2 frases no presente, com detalhe concreto: hora, um homem comum com nome, números (`references/STYLE_BIBLE.md:15`).
  3. **Escalada.** 3-6 batidas: os outros riem, duvidam ou zombam em falas curtas, e o risco sobe; 1-2 piadas de exagero (`references/STYLE_BIBLE.md:16-17`).
  4. **Mistério.** Uma pergunta ou um "Wait, ...?", cerca de 1 por vídeo (`references/STYLE_BIBLE.md:18`).
  5. **Virada "You see,"** (em 14 de 20) para o mecanismo real. Quase sempre vem com analogia: "Ever ...?", "think about the last time ...", "picture your body as ..." (`references/STYLE_BIBLE.md:19-20`).
  6. **Desfecho irônico** nas 1-2 últimas frases. O vídeo termina na última palavra (`references/STYLE_BIBLE.md:21`).
- **Regras medidas — estilo de escrita** [ref]:
  - **Dois modos:** história (terceira pessoa, presente, homem comum com nome) ou "Imagine you're..." (segunda pessoa) (`references/STYLE_BIBLE.md:22`).
  - **Frases** de ~13,5 palavras na mediana, em inglês falado, com contrações. Sem jargão, ou com o jargão explicado na oração seguinte (`references/STYLE_BIBLE.md:23`).
  - **Ritmo** de 3,5-4,1 palavras/s (mediana 3,7); as pausas acima de 0,25 s somam menos de 1 s (`references/STYLE_BIBLE.md:7`).
  - **Imagem:** toda frase é ilustrada ao pé da letra, e os objetos carregam a piada (`references/STYLE_BIBLE.md:32`).
- **Regras medidas — batidas da ponte** [final] (`SKILL.md:32-40`):
  1. **Gancho:** o fato absurdo numa linha.
  2. **Cenário:** ano, lugar, orgulho.
  3. **Ação:** 3-4 batidas, cada uma maior que a anterior.
  4. **Estalo:** o momento em que tudo quebra.
  5. **Dupla impassível:** "Luckily ... / Unluckily ...".
  6. **Explicação:** uma ideia de física, por meio de uma analogia do dia a dia.
  7. **Consequência:** a regra que nasceu daí.
  8. **Volta irônica:** o final.
  - Mais duas regras: "Never describe on screen what the viewer already sees" (`SKILL.md:41`) e "Jokes are researched real facts" (`SKILL.md:22`).
- **Regras medidas — os exemplos** (palavras contadas com `wc -w`):

  | Roteiro | Palavras | Duração | Palavras/s | Gancho (palavras) |
  |---|---|---|---|---|
  | Ponte EN v1 (`templates/SCRIPT_example.md:8-22`) | 218 | short de 67 s (`SKILL.md:8`); a duração da voz não é informada | ~3,2 sobre 67,5 s, contando os silêncios | 12 |
  | 2º exemplo EN v1.2 (`exemplo-2/SCRIPT_EN.md:53-67`) | 255 (bate com `exemplo-2/SCRIPT_EN.md:70`) | 68,3 s | 3,73 | 14 |
  | 2º exemplo PT v3 (`exemplo-2/SCRIPT_PT.md:5-19`) | 209 | 69,2 s (`exemplo-2/SCRIPT_PT.md:3`) ou 70,0 s (`exemplo-2/NOTAS.md:19`) | ~3,0 | 17 |
  | Ponte PT do vídeo (`VIDEO-ANALISE.md:48-50`) | 177 | 46,8 s | 3,78 | — |

- **Ganchos do material:**
  - Ponte: "Seventy-four soldiers knocked down an iron bridge just by walking across it." (`templates/SCRIPT_example.md:8`)
  - 2º exemplo EN, gancho H1 escolhido pelo usuário: uma pergunta de dor do dia a dia (dinheiro curto antes do pagamento) + uma solução inesperada vinda do passado, em 14 palavras (`exemplo-2/SCRIPT_EN.md:53`). É pergunta + paradoxo e foge da regra "fato na 1ª frase".
  - 2º exemplo PT, gancho do usuário: alguém improvável + uma crise enorme resolvida + "uma regra que você provavelmente ignora até hoje", em 17 palavras (`exemplo-2/SCRIPT_PT.md:5`).
  - Alternativas não usadas, pela estrutura (`exemplo-2/SCRIPT_EN.md:81-83`):
    - superlativo ("o mais antigo do mundo") + causa banal e inesperada;
    - imagem absurda e concreta + a lição que "pagou" algo enorme;
    - virada extrema de posição (de baixo ao topo) num prazo curto, por um motivo improvável.
- **Clareza em PT:** 6 trocas de clareza num "teste QI 90" e índice Flesch-PT de 84, "fácil" (`exemplo-2/SCRIPT_PT.md:2-3`).
- **Roteiro, fórmula e ganchos:** é a ficha inteira. Ver as regras medidas, a tabela dos exemplos e os ganchos acima.
- **Áudio:** narração num tom só (`SKILL.md:21`); tempos de palavra corrigidos à mão (`SKILL.md:43-44`).
- **QA automático:** não há script. Os controles são manuais:
  - medir a duração com a voz;
  - teste de leitura (em PT);
  - lista do que nunca afirmar (`exemplo-2/SCRIPT_EN.md:95`).
- **Melhor para:** curiosidades (história, ciência) e narrativas com lição prática; adaptável a vídeo de marca com uma virada (ex.: "por que a camisa de pesca é de manga longa?"). Prende pelo paradoxo logo no quadro 1, pela escalada e pelo final irônico que fecha a história.
  - **Pior para** (Avaliação): infantil, pela ironia adulta e pelo ritmo alto; e temas sem um "absurdo" verdadeiro.
- **Custo de produção:** baixo.
- **Código reaproveitável:** não há código. Os modelos são `templates/SCRIPT_example.md` e a tabela de `exemplo-2/SCRIPT_EN.md:33-49`.
- **Armadilhas e lições:**
  - **Passou do tempo → cortar uma batida.** No 2º exemplo, a batida 12 foi fundida na 13 e o final ficou mais curto. A versão anterior ia a 71,3 s e afirmava ser "o primeiro" (`exemplo-2/SCRIPT_EN.md:71`).
  - **TTS tropeçou** em "whom he forgot to mention" → testar e reescrever (`exemplo-2/SCRIPT_EN.md:94`).
  - **"Primeiro da história" é arriscado** de afirmar (`exemplo-2/SCRIPT_EN.md:95`).
  - **A melhor piada veio de um fato pesquisado:** o rio de 2 pés (`templates/SCRIPT_example.md:5`, `templates/SCRIPT_example.md:16-17`).

---

## 3. Padrões de "empresa de edição"

### 3.1 Etapas e papéis

- **Etapas.** O pipeline tem 11 passos, do tema à entrega (ficha A; `SKILL.md:29-80`).
- **Papéis no laço de "look-match"** (deixar parecido com a referência; `SKILL.md:130-141`):
  - **Líder.** Coordena, junta os arquivos, roda o `tsc` e manda cada conserto para o dono certo.
  - **7 agentes de medição**, um por tema: motion, depth, textures, characters, lighting, outlines e grade. Cada um grava "numbers, not adjectives" em `references/reports/<tema>.md`, a partir de um briefing comum, o `CONTEXT.md`. Os relatórios viram "the source of truth for every agent after" (`SKILL.md:131`).
  - **5 donos de arquivo**, cada um na sua cópia (sandbox) do projeto (`SKILL.md:132-137`):

    | Dono | Arquivos | Cuida de |
    |---|---|---|
    | cam | `story.ts` | chaves de câmera, cortes, trancos, tabela de DOF, objetos de primeiro plano |
    | world | `world.ts`, `lights.ts`, `shade.ts`, `grade.ts` | sol, céu, névoa, rio, cor, gradação |
    | mat | `paint.ts`, `build.ts` | texturas pintadas, prédios, objetos |
    | char | `toon.ts`, `cast.ts`, `cardshade.ts` | desenho, pose, luz do cartão, efeitos |
    | post | `ink.ts`, `Bridge.tsx`, `lensblur.ts` | nanquim, composer, desfoque, bloom |

  - **Verificador.** Um agente novo a cada rodada ("fresh Opus max agent") (`SKILL.md:140`).
  - **Roteirista e revisor.** No 2º exemplo: um agente "Fable 5.1" escreveu e o Opus revisou (`exemplo-2/SCRIPT_EN.md:2`).
- **No vídeo**, eram 12 agentes: 7 de medição, 1 de som e 4 de reconstrução (câmera, mundo, personagens, visual final) (`VIDEO-ANALISE.md:90-95`). O `SKILL.md` separa "mat" de "world" e chega a 5 donos.

### 3.2 Divisão de arquivos, contratos e briefing

- **Sandboxes** (`SKILL.md:132`, `SKILL.md:138`):
  - pastas `src/videos/<nome>_{cam,world,mat,char,post}`, com entradas `src/sandboxes/<n>/index.tsx` (o mesmo `index.tsx`, só muda o import);
  - cada agente edita só os próprios arquivos e renderiza stills com `BRIDGE_ENTRY=src/sandboxes/<n>/index.tsx node scripts/bridge-stills.mjs out/<nome>/<n>/x_ <quadros> 0.5`.
- **Junção, em 3 passos** (`SKILL.md:139`):
  1. `python scripts/bridge_merge.py [cam,world,mat,char,post]` faz backup do main em `backup/bridge_<hora>/` e copia só os arquivos de cada dono;
  2. `npx tsc --noEmit`;
  3. **ressincronizar todos os sandboxes** com o main (`cp -f ...`) antes da próxima rodada.
- **Contratos.** São as constantes exportadas: `NOINK` (`ink.ts`), `dofAt`/`FOREGROUND` (`story.ts`) e `LIGHTS`/`LOOK` (`lights.ts`). Mudar um contrato obriga a avisar todo dono que o lê (`SKILL.md:141`).
- **Briefing dos medidores** (`reports/CONTEXT.md`):
  - **Objetivo,** na língua do usuário: o short "looks flat, pastel and cheap" (`reports/CONTEXT.md:4-10`).
  - **Privacidade do material de referência** (`reports/CONTEXT.md:12`).
  - **Como tirar quadros:** `ffmpeg ... -frames:v 1 out.png`, em PNG para medir e JPEG só para ver (`reports/CONTEXT.md:16-17`).
  - **Mascarar a legenda** antes de qualquer estatística (`reports/CONTEXT.md:18-19`).
  - **Estado atual do short** (`reports/CONTEXT.md:21-25`).
  - **Proibido renderizar ou editar o projeto** (`reports/CONTEXT.md:26`).
  - **Stack com versões** (`reports/CONTEXT.md:28-42`).
  - **Sem `pip install` e sem baixar código** (`reports/CONTEXT.md:43-44`).
  - **Entrega** (`reports/CONTEXT.md:46-55`):
    - tabelas medidas referência × nosso, com a diferença dita "plainly";
    - caminhos das imagens de comparação;
    - receita com valores exatos;
    - **as 5 mudanças de maior impacto visual**;
    - mensagem final de até 200 palavras.
  - Os 7 relatórios trazem o "top 5" (ex.: `reports/motion.md:392-416`, `reports/grade.md:372-380`).
- **Contradição.** O CONTEXT manda cada agente escrever o próprio relatório (`reports/CONTEXT.md:48`). O SKILL avisa: "Sub-agents can't write report files in this harness: ask them for a ≤150-word final message and save it yourself" (`SKILL.md:151`).

### 3.3 Pontos de aprovação com o usuário

- **Roteiro aprovado → "Just do it"** (`SKILL.md:27`): depois disso, o fluxo segue sem novas perguntas.
- **No 2º exemplo:**
  - a v1.2 foi "APPROVED by user", com o gancho H1 e o final escolhidos pelo usuário (`exemplo-2/SCRIPT_EN.md:1-2`, `exemplo-2/SCRIPT_EN.md:73-74`);
  - o pacote de aprovação trouxe 3 ganchos alternativos, 1 final alternativo e "Open questions and risks" (`exemplo-2/SCRIPT_EN.md:79-95`);
  - no PT, o gancho também veio do usuário (`exemplo-2/SCRIPT_PT.md:2`).
- **Limpeza de disco:** perguntar ao usuário antes de apagar pastas temporárias de bundle (`SKILL.md:148`).
- **Entrega:** o MP4 vai para o usuário (`SKILL.md:80`).
- **O que falta.** Não há ponto explícito de aprovação do tema nem dos stills. Avaliação: os stills vão para o verificador, não para o usuário.

### 3.4 Versionamento

- **Roteiro com versão e data no título,** mais um registro do que mudou:
  - ponte v1, de 2026-10-30 (`templates/SCRIPT_example.md:1`);
  - 2º exemplo EN v1 → v1.2, com "Changes from v1" (`exemplo-2/SCRIPT_EN.md:1`, `exemplo-2/SCRIPT_EN.md:70-71`);
  - PT v3, com o que mudou (`exemplo-2/SCRIPT_PT.md:1-2`).
- **Rodadas numeradas:** r1-r8 de stills no 2º exemplo (`exemplo-2/NOTAS.md:11`); rodadas do verificador com notas (`SKILL.md:140`).
- **Backup** automático do main a cada junção (`SKILL.md:139`).
- **"Save after every step"** (`SKILL.md:26`); notas e memória atualizadas no fim (`SKILL.md:80`).

### 3.5 QA

- **Durante a produção:** stills a 0,5 (`SKILL.md:71`), folhas lado a lado (`SKILL.md:73`) e verificador com 1-3 imagens e até 200 palavras (`SKILL.md:74`).
- **Laço de notas** (`SKILL.md:140`):
  1. o verificador dá uma nota de 0 a 10 por área;
  2. faz uma lista de consertos, com o número do quadro;
  3. cada conserto vai ao dono do arquivo;
  4. o líder retoma esse mesmo dono com SendMessage, para ele não perder o contexto.

  | Área | Rodada 1 | Rodada 2 | Final (depois de 4 rodadas) |
  |---|---|---|---|
  | Cor de dia | 5 | 5 | 7 |
  | Cor no dourado | 3 | 4 | 5-6 |
  | Luz | 4 | 5 | 5-6 |
  | Nanquim | 5 | 6 | 6 |
  | Texturas | 4 | 4 | 5-6 |
  | Personagens | 7 | 7 | 7 |
  | Profundidade | 4 | 6 | 6-7 |
  | Composição | 6 | 6 | 6-7 |

  Fonte: `SKILL.md:84-85` e `SKILL.md:140`. A rodada 3 diz só "see notes", e essas notas não estão no material. **Nenhuma área passou de 7/10.**
- **Render final:** `short_qa.py` confere preto, branco, congelado, "pop", loudness e folhas; depois vem a auditoria profunda (`SKILL.md:78-79`).
- **Checklist de erros de leitura** ("Readability traps") para todo objeto ou plano novo (`SKILL.md:156-166`).
- **Metas de aceitação por tema:** `reports/lighting.md:572-581` e `reports/textures.md:423-434`.

### 3.6 Lógica de escolha de estilo

**Não há seletor de estilo:** a skill tem um estilo só. As únicas regras de decisão que existem:

1. **Gatilho** (`SKILL.md:3`): "like the bridge video", "in that cartoon 3D style", "a history/science story short with cartoon characters in 3D" ou "use the cartoon short skill".
2. **Tema:** "one surprising true story with a physical cause and effect (it should be visual)" (`SKILL.md:30`).
3. **Corte ou deslize** (`reports/motion.md:178-179`): até 360 px720 e até 40 % de zoom → deslize; acima disso → corte.
4. **Desfoque por tipo de plano:**
   - ligado em CU, MS, inserts e planos com primeiro plano; desligado em apresentação, abertos e aéreos (`reports/depth.md:62`, `reports/depth.md:401-403`; valores finais em `SKILL.md:96-97`);
   - se um plano ficar mole demais, cortar C∞ pela metade antes de desligar (`reports/depth.md:440`).
5. **Luz por plano:**
   - o campo `SHOTS.light` (day/golden) escolhe o preset de luz e o de gradação (`SKILL.md:46`, `reports/grade.md:326-328`);
   - exceção por plano com `sunAz`/`sunEl`, quando uma fachada precisa de luz de frente (`reports/lighting.md:350`).
6. **Contato do nanquim:** `concaveGain` 0 em interiores, 0,5-0,8 em exteriores (`reports/outlines.md:211`).
7. **Sombra do cartão:** de dia, nenhuma sombra projetada, só a mancha; no dourado, sombra longa (`reports/lighting.md:517-520`).

### 3.7 Como cada número foi medido (método e ferramenta)

Os nomes de script entre crases **não estão no repositório**: são citados nos relatórios, mas não vieram.

| Tema | Amostra | Método | Ferramenta | Prova |
|---|---|---|---|---|
| Câmera | 20 shorts, 32.337 quadros | Ajuste de similaridade (translação, zoom, rolagem) por correlação de fase sub-pixel em 9 blocos a 360×640, com blocos fora da legenda e descarte de outliers. Caminho suavizado por gaussiana σ = 1,2 f. Velocidade = translação + zoom × 734 px. Classes: parado < 0,3, deriva < 2, movimento ≥ 2 px720/f. Rajada = pico ≥ 6 px/f, com subida e descida medidas até 10 % do pico | Python (`cam2.py`, `camstats.py`, `camshape.py`) | `reports/motion.md:4`, `reports/motion.md:29-36` |
| Câmera "nossa" | código `CAMS` | O código de câmera, rodado no node e passado pela mesma medição (sem renderizar) | `dump.mjs`, `ourcam.py` | `reports/motion.md:5-7`, `reports/motion.md:37-40` |
| Personagem em movimento | folhas de 2-4 s | Rastreio NCC compensado pela câmera; detecção de quadros repetidos; pixels escuros na faixa dos olhos (piscada); área da boca × envelope RMS da voz, com atrasos de −4 a +4 f | `track.py`, `idle.py`, `walkstat.py`, `uniq.py`, `blink.py`, `mouth.py` | `reports/motion.md:41-46` |
| Desfoque | 539 quadros, 1 a cada 2 s | Ajuste da borda `a + b·Φ((t−t0)/σ) + c·t` (Levenberg-Marquardt em lote), aceito com RMS relativo ≤ 0,07, nas escalas 1, 2 e 4. Validado em bordas sintéticas de sigma 0,6-16. Blocos de 40 px no percentil 30. Rótulos à mão por quadro: tipo de plano, topo da cabeça, pés, horizonte, altura da câmera | `blurlib.py`, `batch_blur.py`, `analyze_ref.py`, `box_measure.py` | `reports/depth.md:36-45` |
| Atmosfera | 40 exteriores com horizonte | Máscara do céu (\|∇L\| < 0,01/px, L > 0,35, ligada ao topo); linha do horizonte; "dark channel" p10 e distância RGB à cor do horizonte em 5 faixas | `atmos.py` | `reports/depth.md:127-137` |
| Brilho (bloom) | fontes de luz recortadas | Largura das bordas "quentes" × normais; perfil radial em volta das fontes; o MipmapBlurPass reescrito em numpy | `bloom.py`, `glow_crops.py`, `sim_bloom.py` | `reports/depth.md:162-192` |
| fov | quadros com arquitetura | Pontos de fuga. **Falhou** na validação: estimou 25° onde o real era 42° | `vp_fov.py` | `reports/depth.md:250-256` |
| Cor | 2.164 quadros (1 a cada 15) | Decodificação ffmpeg bt709 corrigida (a padrão errava 1 nível). Luma Rec.709 sobre os valores codificados. Máscara da legenda (linhas 650-706 de 960) e do nanquim (top-hat 7×7 > 0,12 e Y' < 0,30). Percentis, HSV, colorido Hasler-Süsstrunk, contraste local, histograma de matiz ponderado, Lab por zona, ponto de preto, vinheta radial | `metrics.py`, `labels.py`, `fit2.py` | `reports/grade.md:29-54` |
| Luz | 67 quadros de estudo + 539 | Pares luz/sombra no mesmo material (caixas à mão ou Otsu em log-luminância), com média em luz linear e razão por canal. Borda de sombra por ajuste logístico (10-90 % = 4,394σ). Cabeças achadas como bolhas claras num anel escuro, com um plano ajustado à luminância. Um modelo numérico do caminho de render (Lambert + hemisfério + direcional + Neutral + sRGB), conferido contra as sombras medidas e usado para calcular os valores | `run_pairs.py`, `run_auto.py`, `edges.py`, `heads.py`, `model.py` | `reports/lighting.md:3-4`, `reports/lighting.md:24-44` |
| Nanquim | 66 varreduras + ~357 quadros | Varreduras de luma perpendiculares à borda (média de 5 px, passos de 0,25 px). Largura equivalente EW = área da cavidade / (fundo − luma do nanquim 12), que não depende do borrão. Linha "presente" se ≥ 35 % mais escura e FWHM ≤ 5 px720. A receita foi testada numa cena de brinquedo | `scanline.py`, `scans.py`, `density.py`, `edgeink.py` | `reports/outlines.md:19-25`, `reports/outlines.md:68-73`, `reports/outlines.md:243-247` |
| Personagens | 96 quadros, 38 cabeças, 15 corpos | Contorno da cabeça ajustado como superelipse, com expoentes separados para topo e queixo, afinamento, assimetria e giro (23 de frente e 8 de 3/4 aproveitáveis). Espessura do contorno medida por raios. Corpos lidos a olho sobre recortes com grade (±5 px, ±3 % da altura da cabeça). Perfis de coluna no tronco. Prévia desenhada em PIL e checada com `tsc --strict` | `heads2.py`, `torso_profile.py`, `spec_preview.py` | `reports/characters.md:17-21`, `reports/characters.md:35-37`, `reports/characters.md:93`, `reports/characters.md:125`, `reports/characters.md:707` |
| Texturas | 91 quadros de 14 vídeos | 99 recortes, 93 amostras de superfície e 40 perfis de linha. K-means com k = 4 em Lab. FWHM e borda 10-90 %. Marca de água = ±6 L* em relação à mediana local. Ampliação estimada pela rampa da borda: rampa ≈ √((0,8M)² + 1,5²). Prévia em CPU para conferir a receita | `measure_patches.py`, `lines.py`, `water.py`, `sky.py`, `clouds.py` | `reports/textures.md:21-42`, `reports/textures.md:259-266`, `reports/textures.md:436-451` |
| Som | mix final | Medidor próprio BS.1770-4, conferido com `ffmpeg ebur128` | Python, ffmpeg | `audio/cues.md:12-30` |

**Regras comuns a todos os temas:**
- Mascarar a legenda queimada antes de qualquer estatística (`reports/CONTEXT.md:18-19`).
- Sem render, medir "o nosso" a partir do código, com a mesma matemática (`reports/motion.md:5-7`).
- Em imagens de meia resolução, comparar diferenças (fundo − assunto), não a nitidez absoluta (`reports/depth.md:553`).
- "Measure the reference first... numbers, not adjectives" (`SKILL.md:131`).

**Lições de medição.** A própria medida pode errar:
- a câmera "parada 80 % do tempo" era um limite da ferramenta (`reports/motion.md:12-14`);
- a "cabeça em forma de ovo" estava invertida: a referência é que tem a cabeça mais redonda (`reports/characters.md:7-9`).

---

## 4. Comparação interna

### 4.1 Técnicas dentro do estilo A: qual rende mais

**Critérios das colunas:**
- **Qualidade visual:** o impacto que o próprio relatório declara no seu "top 5", mais a nota do verificador (antes → final; `SKILL.md:84-85`, `SKILL.md:140`).
- **Custo, robustez e porte:** são Avaliação minha. O custo considera o tamanho da mudança e o custo de render. A robustez pergunta se o resultado depende de calibração ou da ordem dos passos.

| Técnica | Qualidade visual (prova) | Custo | Robustez | Portar para HyperFrames |
|---|---|---|---|---|
| Câmera: deslize + avanço + tranco | "the biggest 'cheap' tell" (`reports/motion.md:394-397`); composição 6 → 6-7 | baixo (funções curtas) | alta (determinística, sem calibrar) | fácil |
| Nanquim (InkPass) | "the difference between no lines and lines everywhere" (`reports/outlines.md:251-253`); nanquim 5 → 6 | médio: um passo a mais, ~30-60 ms por quadro (`reports/outlines.md:215-216`) | média: depende da ordem do composer e da camada `NOINK` | média: composer montado à mão |
| Gradação | dia Y' 0,436 → 0,577 (ref 0,571); colorido 66 → 86 (`reports/grade.md:374-376`); cor de dia 5 → 7 | baixo, depois de ajustada | média: precisa reajustar quando a luz muda (`reports/grade.md:333`) | fácil (um passo de pós) |
| Luz em dois tons | "Every frame" (`reports/lighting.md:589`); luz 4 → 5-6; dourado 3 → 5-6 | médio | baixa a média: o dourado parou em 5-6 e saiu roxo no 2º exemplo (`exemplo-2/NOTAS.md:13`) | média |
| Desfoque de lente fina | "Ours: zero. Reference: about 1/3 of shots" (`reports/depth.md:262-265`); profundidade 4 → 6-7 | médio: ~96 leituras × 2 por pixel (`reports/depth.md:368`) | alta | média |
| Personagens v2 | "the biggest single change in silhouette" (`reports/characters.md:676-680`); personagens 7 → 7 | alto (redesenhar o elenco) | alta (Canvas2D) | fácil (canvas) |
| Texturas em alta | céu, água e tábuas (`reports/textures.md:455-471`); texturas 4 → 5-6 | alto: pintores grandes; a textura de tábua sozinha ocupa ~22 MB (`reports/textures.md:283-287`) | média | fácil (canvas) |
| Som sintetizado | o verificador não deu nota | médio | baixa: mudou a imagem, refaz o som (`SKILL.md:70`) | independente da imagem |

Avaliação geral:
- Os maiores ganhos medidos vieram de **gradação, lente e luz**: cor de dia +2, profundidade +2-3, dourado +2-3.
- Os personagens já estavam em 7 e não subiram.
- O dourado e as texturas continuam fracos: 5-6.

### 4.2 Ponte × 2º exemplo × versão PT

- **Qualidade visual.**
  - Ponte: notas de 5 a 7 (`SKILL.md:84-85`).
  - 2º exemplo: sem notas registradas; 8 rodadas de stills, com problemas de enquadramento e de cor (`exemplo-2/NOTAS.md:11-13`).
- **Retenção:** não há dado de audiência de nenhum dos dois (seção 7).
- **Custo.**
  - Ponte: 4 rodadas do verificador.
  - 2º exemplo: cenário novo, luzes novas e 8 rodadas.
  - Render 2K de ~10-12 min nos dois (`SKILL.md:153`, `exemplo-2/NOTAS.md:14`).
- **Robustez.** Avaliação: o template não "transfere sozinho" para outro cenário. O 2º exemplo repetiu problemas de câmera e de cor (`exemplo-2/NOTAS.md:12-13`).
- **Versão PT** (`exemplo-2/NOTAS.md:17-20`):
  - é a mais barata: a mesma imagem remapeada, mais a legenda;
  - fala a ~3,0 palavras/s (209 palavras em 69,2-70,0 s), contra a regra de ~3,7;
  - liga a legenda que a regra desliga (`SKILL.md:19`).
  - Avaliação: localização boa e barata. O ritmo mais lento não foi testado contra a retenção.

### 4.3 Receita dos relatórios × valor final (o que sobreviveu)

| Item | [ref] | [receita] | [final] | Comentário |
|---|---|---|---|---|
| Nanquim: largura e cor | ~3 px1080, `#0b0a0c` (`SKILL.md:108`, `reports/outlines.md:31-34`) | 3,4 → 2,2 px, `#0b0a0c` (`reports/outlines.md:207`) | 5,1 → 3,3 px, `#030303` (`SKILL.md:94`) | o final é ~1,5× mais grosso e mais preto, sem justificativa |
| Quinas | 2,17 px (`reports/outlines.md:33`) | ×0,64, entre 50° e 65° (`reports/outlines.md:208-210`) | ×0,8 a partir de 35° (`SKILL.md:94`) | mais quinas, e mais grossas |
| Ordem do pós | linha antes do desfoque (`reports/outlines.md:81-83`) | duas receitas em conflito: bloom → ink → DOF + tone (`reports/outlines.md:165-177`) × ink → lente → bloom (`reports/depth.md:288`) | ink → lens pre → lens main → bloom → tone → grade (`SKILL.md:65`) | o final seguiu o `depth.md`; o `outlines.md` tinha medido que o bloom depois do nanquim clareia o miolo da linha (0 → 53) e a afina 22-28 % perto do céu claro (`reports/outlines.md:173-174`) |
| Sombra de dia | 0,49-0,52× a luz, mantendo o matiz (`reports/lighting.md:13`) | shade [0,80, 0,71, 0,83] (`reports/lighting.md:319`) | shade [0,30, 0,29, 0,36] + lift [0,05, 0,06, 0,11] (`SKILL.md:87`) | Avaliação (razão calculada, supondo a mesma fórmula do `shade.ts`): a sombra ÷ luz da receita dá ≈ 0,48-0,61 por canal, perto do medido; o modelo previa Y 0,50 na madeira (`reports/lighting.md:343`). A do final dá ≈ 0,19-0,27 antes do lift, ~2,5× mais escura que a referência. Não há explicação |
| Sol no dourado | contraluz, az 0-40°, el 3-15° (`reports/lighting.md:15`) | az 15 / el 9 (`reports/lighting.md:327`) | az 6 / el 7 (`SKILL.md:89`) | dentro da faixa medida |
| Névoa de dia | — | 25 → 420 m (`reports/depth.md:465`) | 25 → 300 m (`SKILL.md:88`); o alvo no mesmo arquivo diz 25 → 420 (`SKILL.md:115`) | contradição dentro do próprio `SKILL.md` |
| Céu de dia | topo `#5e93d9`, razão 1,28 (`reports/depth.md:143-145`) | três receitas diferentes: 2 cores com curva (`reports/depth.md:465`), 4 paradas (`reports/textures.md:963`), só cor de origem (`reports/grade.md:340-342`) | `#3e7fd2` → `#b8d0ec` (`SKILL.md:88`) | o final ficou com 2 cores |
| Cortes | quase nunca (`references/STYLE_BIBLE.md:35`) | 12 chaves viram corte (`reports/motion.md:87-106`) | "cuts on big jumps" (`SKILL.md:103`) | Avaliação: a ponte corta mais que a referência |
| Rolagem | mediana de 3,6°; câmera torta em 2 % dos quadros (`reports/motion.md:70`, `reports/depth.md:225`) | 3,6-8° nas ênfases (`reports/motion.md:200`) × no máximo 0,05 rad em 2-3 planos (`reports/depth.md:522`) | 4-5° (`SKILL.md:120`) | o final ficou com o `motion.md` |
| Contorno de luz | nenhum nas cabeças (`reports/lighting.md:251`) | — | dourado "inner only" (`SKILL.md:102`) | acréscimo da ponte |
| Sombra do personagem | mancha de dia, silhueta no pôr do sol (`reports/lighting.md:190-191`) | mancha de 0,7 × 1,1 m; cartão sem sombra de dia (`reports/lighting.md:514-520`) | mancha ~0,5 + "rabo" na direção do sol, de dia (`SKILL.md:101-102`) | meio-termo |
| Desfoque (C∞) | sigma720 4,2 / 4,0 / 2,7 / 1,9 → ~12,5 / 12 / 8 / 5,7 px1080 (`reports/depth.md:49-56`) | 12-14 / 8 / 5 (`reports/depth.md:264`) | 15-16 no gancho, 12-14 em CU, 10-12 em MS, 0 nos abertos (`SKILL.md:96-97`) | coerente |
| Bloom | — | limiar 1,0, 6 níveis, raio 0,6, intensidade 0,5 (`reports/depth.md:277`) | igual (`SKILL.md:98`) | coerente |
| Personagens | proporções e rosto (`reports/characters.md:39-118`) | especificação v2 (`reports/characters.md:167-349`) | igual na essência (`SKILL.md:100-102`) | coerente |

### 4.4 Material × vídeo do Fabiano: o que é novo ou diferente

| # | Tema | Vídeo (`VIDEO-ANALISE.md`) | Este material | Para o seletor |
|---|---|---|---|---|
| 1 | Valores finais prontos | não dá | luz, nanquim, lente, pós, personagens e câmera (`SKILL.md:82-104`) | começar de valores já testados |
| 2 | Nanquim | "3 de cada 4 bordas" (`VIDEO-ANALISE.md:148`) | 74 % (36/49) das bordas examinadas e 45,1 % das bordas fortes na imagem toda, com largura e cor (`reports/outlines.md:8`, `reports/outlines.md:73`) | número reproduzível |
| 3 | Câmera | ~23 f; 65 % dos quadros em movimento (`VIDEO-ANALISE.md:162-163`, `VIDEO-ANALISE.md:188`) | fórmula, limiar corte × deslize, taxas de avanço, trancos, chicotes e a causa do erro dos 80 % (`reports/motion.md:12-14`, `reports/motion.md:178-179`) | regra aplicável |
| 4 | Música sob a fala | "sem música por cima da fala" (`VIDEO-ANALISE.md:140`) | cama 5-10 dB abaixo da fala (`references/STYLE_BIBLE.md:8`) e folha de cues completa | **contradição; vale o medido** |
| 5 | "You see" / "Sabe por quê?" | 14 (na fala) ou 16 (na tela) de 20 (`VIDEO-ANALISE.md:108`, `VIDEO-ANALISE.md:229`) | 14 de 20 (`references/STYLE_BIBLE.md:19`) | resolve a dúvida: 14 |
| 6 | Duração e ritmo | 55-78 s (mediana 61,7); ~232 palavras; 3,78 (3,32-4,13) palavras/s (`VIDEO-ANALISE.md:111-113`) | 31-78 s (mediana ~60); 3,5-4,1 (mediana 3,7) palavras/s (`references/STYLE_BIBLE.md:6-7`) | as faixas diferem; as medianas batem |
| 7 | Legenda | descreve a da referência, a ~75 % da altura (`VIDEO-ANALISE.md:141`) | regra "sem legenda" (`SKILL.md:19`); faixa medida de ~60-74 % (`reports/CONTEXT.md:18`); o PT tem legenda (`exemplo-2/NOTAS.md:20`) | especificação pronta para quando o usuário pedir |
| 8 | Voz | ElevenLabs "Davi Andrei" a 1,0x (`VIDEO-ANALISE.md:47-48`) | edge-tts Andrew +25 % (`exemplo-2/NOTAS.md:9`) | as duas ficam fora do LOCAL_GPT |
| 9 | Equipe | 12 agentes: 7 + 1 + 4 (`VIDEO-ANALISE.md:90-95`) | 5 donos (cam/world/mat/char/post) + verificador com notas (`SKILL.md:133-140`) | o material detalha mais |
| 10 | Cor | "0,2 % dos pixels abaixo de luma 16"; saturação ~0,44; brilho médio ~115/255 (`VIDEO-ANALISE.md:153-155`) | p5 fora do nanquim 0,234; preto (35,19,20); saturação média 0,439; luma média 0,43-0,54 por vídeo (`reports/grade.md:78`, `reports/grade.md:80`, `reports/grade.md:103`, `references/STYLE_BIBLE.md:30`) | coerente; o material traz a receita |
| 11 | Só no material | — | armadilhas de disco, mux, grão, dpr e render (`SKILL.md:143-154`); erros de leitura (`SKILL.md:156-166`); folha de cues; teste de clareza em PT | novo |
| 12 | Só no vídeo | teste de 5 s antes do vídeo inteiro (`VIDEO-ANALISE.md:52-55`); descartar tema que a referência já fez (`VIDEO-ANALISE.md:38`); Blender testado e abandonado (`VIDEO-ANALISE.md:57-59`); ~10 h de Claude (`VIDEO-ANALISE.md:18`) | — | levar o teste de 5 s e a checagem de tema |
| 13 | A ponte | PT; 177 palavras; 46,8 s; "Por sorte... ninguém morreu / Por azar... vinte saíram machucados" (`VIDEO-ANALISE.md:121-131`) | EN; 218 palavras; 67 s; "Luckily / Unluckily, the river was only two feet deep." (`templates/SCRIPT_example.md:16-17`) | são versões diferentes do mesmo short |
| 14 | Autoria | o Fabiano conta o processo como dele (`VIDEO-ANALISE.md:12`, `VIDEO-ANALISE.md:18`) | o README original diz que a skill é "from the video 'How to Make Viral Animated Shorts Using Claude (Full Workflow)'", de Mr omi (`README.en.md:5`, `LICENSE:3`) | a relação entre os dois não é verificável |

---

## 5. Recomendações para a skill seletora

### 5.1 Levar

1. **Módulo de câmera** (ficha B).
   - O quê: `glide`, `push` e `kickAt`, mais o limiar entre corte e deslize (até 360 px720 e até 40 % de zoom) e as taxas de avanço: 0,15-0,35 %/f, e 0,6 %/f nas palavras de impacto.
   - Onde vale: A, B e K. Avaliação: adaptado, também em M e D.
2. **Metas de cor de "cartoon premium"**, como checklist do seletor (`reports/grade.md:66-111`, `reports/lighting.md:138-142`, `references/STYLE_BIBLE.md:31`):
   - p5 fora do nanquim ≥ ~0,2;
   - ponto de preto quente, perto de 35,19,20;
   - nanquim em 2-2,6 % dos pixels;
   - mediana de luma de dia perto de 0,57, com C* p90 perto de 55;
   - par laranja × azul;
   - sombra de dia ~0,5× a luz, mantendo o matiz, e violeta no pôr do sol;
   - luz que muda nas viradas da história.
3. **Shader de gradação** como passo de pós genérico: curva de 7 nós, saturação por zona, tinta e vinheta (`reports/grade.md:299-313`).
4. **Método de som** (ficha D). Combina com a política LOCAL_GPT.
   - Folha de cues, com a convenção "nível ingênuo − 6 dB".
   - Master a −15 LUFS / −1,2 dBTP.
   - Folga voz-cama ≥ 8 LU; música −3 dB onde há fala, guiada pelo `words.json`.
   - Andamento tirado do ritmo da cena; silêncio na hora da piada; efeito em cima da palavra.
5. **Fórmula de roteiro e tabela de batidas** (ficha E): colunas de visual e de som, ganchos alternativos e lista de riscos para a aprovação do usuário.
6. **Organização** (`SKILL.md:130-141`):
   - Laço: medir a referência por tema com números → um dono por arquivo, em sandbox → verificador com nota por área e lista de consertos com o número do quadro → junção com backup e `tsc`.
   - Briefing no formato do `CONTEXT.md`, com o "top 5 por impacto".
   - Checklist de erros de leitura (`SKILL.md:156-166`).
   - QA de quadros pretos, brancos, congelados e "pop", mais loudness e oscilação de brilho.
7. **Métodos de medição** (seção 3.7), como receita para quando o seletor precisar "bater" um estilo novo, junto das skills `reverse-any-video` e `style-sampling`.
8. **Personagens v2 em Canvas2D**, como gerador de elenco: cabeça de superelipse, contorno grosso/fino, 14 expressões, sem blush (`reports/characters.md:167-349`, `reports/characters.md:370-665`).

### 5.2 Adaptar

1. **Motor.** Portar para o HyperFrames com `remotion-to-hyperframes`:
   - three.js puro;
   - composer montado à mão, na ordem final;
   - o tempo do `hf-seek` no lugar de `useCurrentFrame`.
   - Testar primeiro o nanquim e a lente, que são os mais sensíveis à ordem dos passos.
2. **Voz.**
   - VoxCPM2 local no lugar de edge-tts ou ElevenLabs.
   - Tempo de cada palavra pelo Whisper local.
   - Calibrar o ritmo pela duração real. Para comparar: o 2º exemplo em PT ficou em ~3,0 palavras/s (209 palavras), e o vídeo, também em PT, em 3,78 (177 palavras).
3. **Loudness.** O material entrega −15 LUFS; a referência mede −14 (`references/STYLE_BIBLE.md:8`). Avaliação: escolher um alvo único para todos os vídeos do estúdio.
4. **Legenda.** A regra do autor é "sem legenda", mas a referência tem e o PT do 2º exemplo também. Para vídeos em PT, quando o usuário quiser, usar a especificação medida:
   - uma palavra por vez, branca e grossa;
   - contorno preto fino;
   - na faixa de ~60-74 % da altura;
   - troca seca a cada palavra.
5. **Regras de usuário do autor:** "só inglês", "sem legenda", "música +3 dB" e "Opus max" (`SKILL.md:18-27`) são preferências de outra pessoa. Tratar como configuração.
6. **Custo.** Avaliação: montar uma biblioteca de cenários (cidade europeia de 1831, loja, campo de futebol, beira de rio para pesca...) para não reescrever o mundo a cada vídeo. O cenário do 2º exemplo não veio no repositório.
7. **Teste de 5 s** antes do primeiro render longo (vem do vídeo: `VIDEO-ANALISE.md:52-55`).

### 5.3 Descartar (e por quê)

1. **O "80 % parado, rajadas que só desaceleram" do STYLE_BIBLE:** provado errado (`reports/motion.md:12-14`).
2. **edge-tts e ElevenLabs:** são nuvem ou pagos.
3. **Grão de filme:** a referência não tem, e ele quadruplica o tamanho do arquivo (`SKILL.md:99`, `SKILL.md:154`).
4. **SSAO:** a referência não tem esse escurecimento (`reports/lighting.md:549-551`).
5. **`DepthOfFieldEffect` embutido para desfoque forte:** sai granulado e com halos escuros (`reports/depth.md:115-120`).
6. **Nanquim por Laplaciano de 1/z:** não enxerga quinas (`reports/outlines.md:97-99`).
7. **Qualquer material do canal de referência** (quadros, roteiros, personagens): é privado e foi removido do fork (`SKILL.md:13-16`, `README.md:37`).

---

## 6. Dados para o seletor

| Estilo | Família | Nichos/temas ideais | Gatilho de atenção | Custo (baixo/médio/alto) | Tempo de produção | Motor | Pronto para usar? |
|---|---|---|---|---|---|---|---|
| Cartoon 3D story short (cartões 2D num mundo 3D com nanquim) | A | curiosidades de história e ciência com causa física visível; narrativas com evento físico (`SKILL.md:3`, `SKILL.md:30`) | paradoxo na 1ª frase; voz no quadro 1-4; câmera sempre em movimento; cada frase ilustrada; "Luckily / Unluckily"; fim na última palavra | alto | render 2K de ~10-12 min por 67-69 s; ponte com 4 rodadas do verificador e 2º exemplo com 8 de stills; ~10 h de Claude para aprender o estilo, segundo o vídeo | three.js + R3F + postprocessing no Remotion; som em Python | **No Remotion, sim:** o template da ponte vem completo, mas cada cenário novo pede código novo. **No HyperFrames, não:** precisa portar |
| Câmera "deslize + avanço + tranco" | A (Avaliação: transferível a B, K, M e D) | qualquer vídeo com câmera virtual | quadro nunca morto, sem tremida; avanço lento nas falas de impacto | baixo | minutos (Avaliação) | funções TS por quadro | quase: copiar `reports/motion.md:162-245` |
| Cor e luz em dois tons + gradação | A (Avaliação: luz para B e K; gradação para qualquer família) | look "cartoon colorido premium" | saturação laranja × azul; nenhum preto puro; sombra violeta no pôr do sol; luz muda nas viradas | médio | horas, com ajuste e calibração (Avaliação) | GLSL no postprocessing | em parte: os shaders estão nos relatórios, mas os scripts de ajuste não vieram |
| Som sintetizado com folha de cues | todas | narrativa com ações físicas | efeito em cada ação; música no ritmo da cena; silêncio na piada | médio | não informado | Python (numpy/scipy) | sim, para este estilo (código em `templates/audio/`, agente 02) |
| Roteiro "paradoxo → You see → desfecho irônico" | todas as narradas | curiosidades, narrativas com lição, vídeo de marca com virada | gancho absurdo; escalada; mistério; analogia; final irônico | baixo | não informado | texto | sim |

---

## 7. Lacunas e dúvidas

### 7.1 Valor final diferente da receita e da medida, sem explicação

Os detalhes estão na tabela 4.3. Os casos que mais pesam:

1. **Nanquim** ~1,5× mais grosso e mais preto que o medido.
   - Final: 5,1 → 3,3 px, `#030303` (`SKILL.md:94`).
   - Medido: ~3 px, `#0b0a0c` (`SKILL.md:108`, `reports/outlines.md:31-34`).
   - Pode ter sido pedido do verificador, mas o material não diz.
2. **Sombra de dia mais escura no final.**
   - Multiplicador `shade` de 0,30 no final (`SKILL.md:87`) contra 0,80 na receita (`reports/lighting.md:319`).
   - Em razão sombra ÷ luz: ≈ 0,19-0,27 no final (antes do `lift`) contra ≈ 0,48-0,61 na receita e 0,49-0,52 medido na madeira (`reports/lighting.md:13`). Avaliação: razão calculada, supondo que o `shade.ts` final usa a mesma fórmula `albedo × mix(sombra, luz, sol)` (`reports/lighting.md:290`).
   - Se a fórmula mudou, a diferença pode não existir. Conferir com o agente 02.
3. **Névoa de dia** de 25 → 300 m (`SKILL.md:88`) contra 25 → 420 m no alvo do **mesmo** arquivo (`SKILL.md:115`).
4. **Ordem do pós.** Dois relatórios propõem ordens diferentes:
   - o `depth.md` põe a lente depois do nanquim e antes do bloom (`reports/depth.md:288`);
   - o `outlines.md` pede bloom → nanquim → desfoque, porque mediu que o bloom depois do nanquim clareia e afina a linha (`reports/outlines.md:165-177`).
   - O final seguiu o `depth.md` (`SKILL.md:65`). Não está claro se a perda do nanquim foi compensada, talvez pelo nanquim mais grosso e mais preto do item 1.
   - Os passos "lens pre" e "lens main" não aparecem no `depth.md`, que descreve um passo único com dois laços (`reports/depth.md:291-366`). Conferir no código (agente 02).
5. **Rodada 3 do verificador:** "see notes" (`SKILL.md:140`), mas as notas não estão no material.

### 7.2 Contradições dentro do material

1. **Rolagem e câmera torta.** São três versões:
   - "frequent dutch tilts" (`references/STYLE_BIBLE.md:40`);
   - câmera torta em 2 % dos quadros, e no máximo 0,05 rad em 2-3 planos (`reports/depth.md:225`, `reports/depth.md:522`);
   - 3,6-8° nas ênfases (`reports/motion.md:200`).
   - O final ficou com 4-5° (`SKILL.md:120`). Avaliação: o `depth.md` mede inclinação parada e o `motion.md` mede rolagem em movimento, mas os relatórios não fazem essa distinção.
2. **Cortes.** A referência "quase nunca" corta (`references/STYLE_BIBLE.md:35`). O final corta "on big jumps" (`SKILL.md:103`), e a receita transformou 12 movimentos em corte (`reports/motion.md:87-106`).
3. **Matiz da sombra de dia.**
   - O `lighting.md` diz que ela mantém o matiz da superfície (quente na madeira) e mede um vermelho levemente maior (`reports/lighting.md:13`, `reports/lighting.md:139`).
   - O `grade.md` dá sombras de dia azul-violeta, com b* de −20 a −30, em areia e calçada (`reports/grade.md:219-221`, `reports/grade.md:350-351`).
   - O `STYLE_BIBLE` fala em "blue/purple shadows" (`references/STYLE_BIBLE.md:28`).
   - O final usa "cool tint ONLY in shade" (`SKILL.md:87`).
   - Avaliação: depende do material, mas o seletor precisa de uma regra única.
4. **Contorno de luz.** A referência não tem nenhum (`reports/lighting.md:251`); o final usa um dourado por dentro (`SKILL.md:102`).
5. **Sombra do cartão.** O `characters.md` manda manter a sombra projetada e somar uma mancha (`reports/characters.md:149`). O `lighting.md` tira a sombra do cartão de dia (`reports/lighting.md:517-520`). O final faz uma mancha com um "rabo" (`SKILL.md:101-102`).
6. **Quem escreve os relatórios.** O CONTEXT manda os agentes escreverem (`reports/CONTEXT.md:48`); o SKILL diz que eles não conseguem (`SKILL.md:151`). E o briefing é citado como `compare/CONTEXT.md` (`SKILL.md:131`), mas está em `references/reports/CONTEXT.md`.
7. **Duração e velocidade da voz PT do 2º exemplo.**
   - Duração: 69,2 s (`exemplo-2/SCRIPT_PT.md:3`) × 70,0 s (`exemplo-2/NOTAS.md:19`).
   - Velocidade do edge-tts: "+25 %" (`exemplo-2/NOTAS.md:19`) × "+25 a +30 %" (`README.md:58`).
8. **Música sob a fala.** O vídeo diz que não há (`VIDEO-ANALISE.md:140`); a referência medida tem uma cama 5-10 dB abaixo (`references/STYLE_BIBLE.md:8`).
9. **Duração da referência.** 31-78 s (`references/STYLE_BIBLE.md:6`) × 55-78 s no vídeo (`VIDEO-ANALISE.md:113`).

### 7.3 O que não deu para verificar

1. **As medições não podem ser refeitas a partir deste repositório.**
   - Faltam os scripts de medição (seção 1), o `GradeEffect.ts` e as pastas `references/<tema>/`.
   - Os quadros e folhas da referência foram removidos do fork (`README.md:37`), e os vídeos são privados (`reports/CONTEXT.md:12`).
2. **Retenção.** Não há dado de audiência (views, curva de retenção) da ponte nem do 2º exemplo. Os "gatilhos de atenção" são traços da referência, não resultados testados. O vídeo cita as views do canal de referência (`VIDEO-ANALISE.md:11`), não as destes shorts.
3. **Velocidade da voz da ponte.** A duração da voz não é dada: são 218 palavras num short de 67,5 s (`audio/cues.md:9`), ou seja, ~3,2 palavras/s contando os silêncios.
4. **Ritmo em PT.** O 2º exemplo em PT a ~3,0 palavras/s funciona ou cansa? Não foi testado. A regra de 3,7 é do inglês.
5. **"Music +3 dB"** (`SKILL.md:23`): o material não diz em relação a quê.
6. **Código do 2º exemplo.** O arquivo do cenário, o `ptmap.ts` e as luzes de noite, sonho e poeira não estão no repositório (`exemplo-2/NOTAS.md:8`, `exemplo-2/NOTAS.md:18`).
7. **Porte para o HyperFrames, não testado.** É preciso reproduzir o agrupamento de efeitos do R3F (o nanquim tem de ser um passo separado) e confirmar que o `ctx.filter = "blur()"` do canvas funciona no Chromium do HyperFrames (`reports/characters.md:668`).
8. **Conteúdo da pasta `public/`** (~1,3 GB) e lista de objetos Kenney: não documentados (`SKILL.md:148`, `README.md:56`). A licença CC0 dos objetos Kenney aparece só como menção (`SKILL.md:57`).
9. **Autoria.** Não dá para verificar a relação entre o vídeo em inglês de Mr omi (`README.en.md:5`), o fork de Matheus Celtic (`README.md:3`) e o vídeo do Fabiano (`VIDEO-ANALISE.md:12`). O canal de referência nunca é nomeado no material; o "the reference-Clips-style short" (`templates/SCRIPT_example.md:2`) sugere um nome terminado em "Clips", o que bate com o "Ricks Clips" do vídeo (`VIDEO-ANALISE.md:11`) (não verificado).
10. **Infantil.** Nada no material trata disso. Seria preciso testar outro tom: personagens mais fofos, humor sem machucado e ritmo mais lento.
11. **"Never describe on screen what the viewer already sees"** (`SKILL.md:41`) é ambíguo: não fica claro se fala da narração ou de texto na tela. Avaliação: provavelmente quer dizer que a narração não deve descrever o que a imagem já mostra, já que toda frase é ilustrada (`references/STYLE_BIBLE.md:32`).
12. **O dourado é o ponto fraco.**
    - Nota de 5-6 (`SKILL.md:84-85`).
    - O ajuste da gradação é mais fraco nessa luz (`reports/grade.md:287`), e a amostra é pequena: n = 3 no céu e na atmosfera (`reports/depth.md:554`).
    - No 2º exemplo, o pôr do sol saiu roxo (`exemplo-2/NOTAS.md:13`).

### 7.4 O que exigiria teste prático

1. Portar um plano da ponte para o HyperFrames e comparar quadro a quadro com o render do Remotion (skill `remotion-to-hyperframes`).
2. Gerar a narração PT no VoxCPM2 e medir palavras/s, para ver se 55-70 s cabem com ~200-230 palavras.
3. Testar a especificação de legenda (uma palavra, faixa de ~70 %) contra a versão sem legenda em vídeos em PT.
4. Escolher a regra do matiz da sombra de dia (quente ou fria) com um still lado a lado.
5. Testar o estilo num vídeo de marca com evento físico (por exemplo, uma camisa de pesca enfrentando sol e água, ou um uniforme esportivo num jogo debaixo de chuva). Avaliação: são exemplos meus, não estão no material.

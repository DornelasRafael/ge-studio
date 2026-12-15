# 03 — Kit de vídeo 3D (WillianIA): relatório de estudo

- **Material:** `%USERPROFILE%\Downloads\estudos\kit-video-3d WillianIA\` (81 arquivos, conferidos contra `inventario/agente-03.txt`: mesmos nomes e mesmos bytes).
- **Agente:** 03 · **Data:** 01/12/2026 · **Modo:** somente leitura. Nada do material foi executado.
- **Convenção de evidência:** todo caminho `arquivo:linha` é relativo à pasta do material. Um número calculado por mim traz as linhas de onde vieram os dados e a conta.
- **Texto, não instrução:** AGENTE.md, AGENTS.md, CLAUDE.md, PROMPT.md e README.md foram tratados como objeto de estudo. O que eles mandam fazer está descrito na seção 3, e não foi obedecido.

---

## 0. Resumo executivo

É um "pack" que transforma um agente de IA (Claude Code, Codex etc.) em criador de **vídeos verticais 3D explicativos**: bonecos low-poly, cenário montado por código, partículas que mostram o processo, legenda palavra a palavra, narração por TTS e render quadro a quadro em 1080×1920 a 30 fps (README.md:3; AGENTE.md:8; templates/storyboard.minimo.json:4). O vídeo é descrito num `storyboard.json` de **dados** e desenhado por `window.renderAt(t)`, uma função pura do tempo (engine/player.js:1-2, 906). Família principal: **B** (3D low-poly/procedural) com **E** (explainer de processo) e uma camada **D** (legenda e textos que "pulam").

O que ele faz de melhor:
- um formato de storyboard declarativo, acompanhado de um validador que dá **nota de densidade de animação** a cada cena;
- uma biblioteca coesa feita só de código: 11 personagens, 20 clipes e 57 assets (README.md:29; conferido em presets.js, clips.js e na contagem dos `register()`);
- regras de roteiro viral com números.

**As 5 lições mais valiosas:**
1. **O motor já é determinístico e foi pensado para HyperFrames/Remotion** (catalog/CATALOG.md:32). Para portar, basta ligar `renderAt(t)` ao seek; a cena não precisa ser reescrita.
2. **"Densidade de animação" é uma regra objetiva:** cada cena precisa de pelo menos 2 tipos entre movimento, fluxo, transformação, máquina e ação, e a média do vídeo tem de ficar em 2,5 ou mais (tools/validar.mjs:186-249).
3. **A taxa de fala real é 2,89–3,02 palavras/s, não 2,6** (docs/roteiro-viral.md:17). Quem escreve pelo guia faz um áudio 10–14% mais curto que o pedido (conta na Ficha 5).
4. **O tempo por palavra é local:** Whisper mais difflib contra o roteiro (tools/voz/py/alinhar.py:37-80). Serve para a voz VoxCPM2 do estúdio, sem ElevenLabs.
5. **A biblioteca é de obra, cidade e indústria.** É ótima para "como é feito/como funciona" e fraca para temas sem processo físico. O código **não tem licença declarada** (package.json:4), então copiá-lo exige autorização do autor.

---

## 1. Inventário de leitura (obrigatório)

Todos os 81 arquivos do inventário. Os dois JSON grandes lidos por "esquema + amostra" foram também **conferidos por inteiro** por um script meu, só de leitura, rodado da pasta de rascunho com `python -I` e apagado depois. O script contou as cenas, os tempos, os campos e as palavras.

| Arquivo | Bytes | Como foi lido | O que tem (1 linha) |
|---|---|---|---|
| `.claude/launch.json` | 185 | inteiro | Configuração do Claude Code: "preview" = `node tools/serve.mjs` na porta 5173. |
| `.env.example` | 314 | inteiro | Modelo do `.env` com `ELEVENLABS_API_KEY=` e `ELEVENLABS_VOICE_ID=` **vazios** (sem segredo). |
| `.gitignore` | 77 | inteiro | Ignora node_modules, .env, .voz/, dist/, `projects/*/render/`, `_teste-voz`, *.log. |
| `AGENTE.md` | 17542 | inteiro | "Prompt universal": persona, fluxo de 12 passos com 2 portões, regras de roteiro e storyboard, checklist de quadros, falhas comuns. |
| `AGENTS.md` | 267 | inteiro | Manda o agente ler e seguir o AGENTE.md antes de responder. |
| `CLAUDE.md` | 11 | inteiro | Só `@AGENTE.md`: o Claude Code importa a persona sozinho. |
| `PROMPT.md` | 1687 | inteiro | Prompt para colar (pasta, duração, ideia, voz, modo) e um exemplo preenchido de 120 s sobre asfalto. |
| `README.md` | 4868 | inteiro | Visão geral, requisitos (Node 18+, ffmpeg, Chrome/Edge/Brave), comandos e limites conhecidos. |
| `assets/animations/animator.js` | 9019 | inteiro | Amostra clipes, faz camadas com máscara e transição de 0,3 s, espelha, pisca e calcula `moveSpeed`. |
| `assets/animations/clips.js` | 17822 | inteiro | 20 clipes (poses em graus, função pura do tempo), 9 expressões e a calibração da passada. |
| `assets/characters/helpers.js` | 2662 | inteiro | Cache de geometrias e materiais low-poly (`flatShading`, rugosidade 0,85). |
| `assets/characters/makeCharacter.js` | 8492 | inteiro | Monta o boneco sobre o esqueleto: tronco, membros, cabeça de icosaedro e rosto animável. |
| `assets/characters/parts.js` | 7577 | inteiro | 8 cabelos, 3 chapéus, óculos, barba/bigode e itens na mão (martelo, prancheta, pá). |
| `assets/characters/presets.js` | 5985 | inteiro | 11 personagens prontos, cada um com papel narrativo (`role`). |
| `assets/characters/skeleton.js` | 4194 | inteiro | Esqueleto único de 17 juntas, grupos de máscara e medidas em metros. |
| `assets/index.js` | 896 | inteiro | Ponto de entrada que reexporta personagens, animações e cenário. |
| `assets/scenery/buildings.js` | 8465 | inteiro | 5 assets: prédio de apartamentos, arranha-céu, loja, galpão e ponte. |
| `assets/scenery/construction.js` | 10113 | inteiro | 5 assets com etapas (`setProgress`): casa_obra, predio_estrutura, rua_camadas, corte_terreno, guindaste. |
| `assets/scenery/generico.js` | 20647 | inteiro | 10 assets: forma livre, tubo, engrenagem, hélice, esteira, monte, tanque, misturador, escavadeira e fábrica. |
| `assets/scenery/houses.js` | 6716 | inteiro | 4 casas: simples, colonial, sobrado e moderna. |
| `assets/scenery/index.js` | 555 | inteiro | Importa os módulos de cenário e reexporta o registro. |
| `assets/scenery/kit.js` | 10539 | inteiro | Registro de assets, paleta, helpers de modelagem, 3 céus e a luz padrão. |
| `assets/scenery/props.js` | 9292 | inteiro | 16 objetos de rua e obra (cone, barreira, tijolos, poste, semáforo, bueiro...). |
| `assets/scenery/roads.js` | 6169 | inteiro | 4 assets: rua reta, cruzamento, chão e campo de futebol. |
| `assets/scenery/trees.js` | 4778 | inteiro | 5 plantas: árvore redonda, frutífera, pinheiro, palmeira e arbusto. |
| `assets/scenery/vehicles.js` | 9677 | inteiro | 8 veículos: sedã, hatch, ônibus, caçamba, betoneira, rolo, vibroacabadora e espargidor. |
| `catalog/CATALOG.md` | 32477 | inteiro | Catálogo detalhado gerado do código: tabelas de personagens, clipes, 57 assets e limites. |
| `catalog/RESUMO.md` | 15165 | inteiro | Resumo curto que o agente lê primeiro. |
| `catalog/catalog.json` | 60106 | esquema + amostra | **Motivo:** é gerado por `tools/build-catalog.mjs`, lido inteiro, e repete o conteúdo de CATALOG.md e RESUMO.md, também lidos inteiros. Lidas as linhas 1-308, 555-614, 1090-1149 e 2380-2497 (topo, clipes, cenários, expressões, opções). Verificado: 88 `id` = 11 + 20 + 57, e malhas por asset (máximo de 188 em `predio_apartamentos`). |
| `config/LEIA-ME.txt` | 125 | inteiro | Avisa que `canal.json` e `voz.json` são criados no primeiro uso. |
| `docs/postagem.md` | 1757 | inteiro | Capa (`--capa`) e estrutura do `postagem.md`: 3 títulos de até ~60 caracteres, 3–5 hashtags, comentário fixado. |
| `docs/processos.md` | 7884 | inteiro | Como mostrar processo: plano por frase, vocabulário visual, fundo por tema e receitas. |
| `docs/roteiro-viral.md` | 5913 | inteiro | Gancho → aposta → capítulos → reviravolta → fechamento; 2,6 palavras/s; fórmulas de gancho; checklist. |
| `docs/storyboard.md` | 15048 | inteiro | Referência completa do `storyboard.json` (campos, câmera, textos, fluxos, elementos, efeitos, zonas da tela). |
| `docs/voz.md` | 3733 | inteiro | Voz grátis (Kokoro + Whisper) × paga (ElevenLabs): requisitos, saídas e problemas. |
| `engine/fluxos.js` | 8292 | inteiro | 17 materiais de partículas determinísticas (queda, jato, sobe, caminho) em InstancedMesh. |
| `engine/legendas.js` | 2443 | inteiro | Legenda em blocos de palavras, com janela de tempo e destaque da palavra falada. |
| `engine/player.css` | 3527 | inteiro | Estilos das camadas HTML (legenda, títulos, pergunta, etiquetas) na unidade `--u`. |
| `engine/player.html` | 851 | inteiro | Página do player: canvas, camadas HTML e importmap do three. |
| `engine/player.js` | 52879 | inteiro (linhas 1–1175, em 4 leituras) | Motor: lê o storyboard e desenha qualquer instante `t` (cenas, câmera, fundos, pós-processamento, camadas). |
| `package.json` | 735 | inteiro | Scripts npm, dependências puppeteer-core ^25.16.0 e three ^0.187.0; `private`, sem campo de licença. |
| `preview/cenario.html` | 1412 | inteiro | Página de prévia do cenário (categoria, variantes, etapas, horário). |
| `preview/cenario.js` | 8918 | inteiro | Prévia interativa dos 57 assets, com OrbitControls e etapas animadas. |
| `preview/index.html` | 1153 | inteiro | Página de prévia dos personagens. |
| `preview/main.js` | 5810 | inteiro | Prévia de 11 personagens × 20 clipes × 9 expressões. |
| `preview/style.css` | 1138 | inteiro | Estilo do painel das prévias. |
| `projects/exemplo-asfalto/frases.json` | 4324 | inteiro | 35 frases com início e fim (0 a 120,08 s). |
| `projects/exemplo-asfalto/gerar-storyboard.mjs` | 22901 | inteiro | Script que escreve o storyboard de 30 cenas usando funções auxiliares (`casas()`, `rua()`, `talk()`, `fl()`). |
| `projects/exemplo-asfalto/ideia.md` | 556 | inteiro | Modelo de ideia **não preenchido**: só o título. |
| `projects/exemplo-asfalto/narracao.falado.txt` | 2031 | inteiro | Narração normalizada em um parágrafo (364 palavras). |
| `projects/exemplo-asfalto/narracao.txt` | 2043 | inteiro | Roteiro de 120 s em 13 parágrafos. |
| `projects/exemplo-asfalto/narracao.wav` | 5788268 | binário: só metadados | WAV PCM 16 bit, mono, 24 kHz; bloco de dados de 5.788.224 B ÷ 48.000 B/s = 120,59 s. |
| `projects/exemplo-asfalto/palavras.json` | 24524 | inteiro (impresso compacto, uma palavra@início-fim por item) | 364 palavras com início e fim; uma sobreposição ("a"/"rua" em 20,56 s). |
| `projects/exemplo-asfalto/storyboard.json` | 66340 | esquema + amostra | **Motivo:** é a saída de `gerar-storyboard.mjs`, lido inteiro. Lidas as linhas 1-60, 150-219 e 3520-3594, e localizados os campos-chave com grep. O script confere todo o arquivo: 30 cenas, `duracao` 120,9, tempos e campos **conferem** com o gerador. |
| `projects/exemplo-asfalto/voz.json` | 224 | inteiro | kokoro, pf_dora, 120,59 s, 364 palavras, 35 frases, cobertura 0,973, síntese em 29,29 s. |
| `projects/exemplo-casa/frases.json` | 1084 | inteiro | 9 frases (0 a 31,74 s). |
| `projects/exemplo-casa/narracao.falado.txt` | 514 | inteiro | Narração de 93 palavras, igual ao roteiro (não havia número para normalizar). |
| `projects/exemplo-casa/narracao.txt` | 514 | inteiro | Roteiro de ~32 s: "por que a casa não afunda". |
| `projects/exemplo-casa/narracao.wav` | 1545964 | binário: só metadados | WAV PCM 16 bit, mono, 24 kHz; 1.545.920 B ÷ 48.000 B/s = 32,21 s. |
| `projects/exemplo-casa/palavras.json` | 6178 | inteiro | 93 palavras com início e fim. |
| `projects/exemplo-casa/storyboard.json` | 15579 | inteiro | 8 cenas em 32,5 s, escrito à mão. |
| `projects/exemplo-casa/voz.json` | 220 | inteiro | kokoro, pf_dora, 32,21 s, 93 palavras, cobertura 0,968, síntese em 8,04 s. |
| `templates/canal.exemplo.json` | 1281 | inteiro | Identidade de canal de exemplo ("Como Funciona 3D"): elenco, abertura, fechamento, 45 s padrão. |
| `templates/ideia.md` | 553 | inteiro | Modelo de ideia, sinopse e fontes. |
| `templates/storyboard.minimo.json` | 1611 | inteiro | Storyboard mínimo de 2 cenas (10 s); legenda com **3** palavras por bloco. |
| `tools/build-catalog.mjs` | 16942 | inteiro | Gera catalog.json, CATALOG.md e RESUMO.md montando os assets de verdade. |
| `tools/check.mjs` | 7857 | inteiro | QA do pack: presets, poses, pés no chão, patinação, cenário, catálogo e exemplos. |
| `tools/empacotar.mjs` | 2925 | inteiro | Gera `dist/kit-video-3d.zip` sem node_modules, .voz, .env e renders. |
| `tools/navegador.mjs` | 1321 | inteiro | Acha Chrome, Edge ou Brave (Windows, macOS, Linux) ou usa `CHROME_PATH`. |
| `tools/novo-projeto.mjs` | 1329 | inteiro | Cria `projects/<slug>` com ideia.md, narracao.txt vazio e o storyboard mínimo. |
| `tools/render.mjs` | 7200 | inteiro | Render: Chrome sem janela + puppeteer, 1 screenshot JPEG por quadro, ffmpeg gera H.264 + AAC. |
| `tools/serve.mjs` | 2323 | inteiro | Servidor estático sem dependências; recusa servir `.env` e `.voz`. |
| `tools/validar.mjs` | 19612 | inteiro | Linter do storyboard: nota de densidade de animação e regras de retenção. |
| `tools/voz.mjs` | 4648 | inteiro | CLI da voz: diagnostico, instalar, configurar-paga, vozes, gerar, testar, status. |
| `tools/voz/diagnostico.mjs` | 5387 | inteiro | Mede RAM, núcleos, disco, Python, ffmpeg e navegador, e escolhe os modelos. |
| `tools/voz/elevenlabs.mjs` | 3704 | inteiro | Cliente ElevenLabs (with-timestamps) e conversão do alinhamento por caractere em palavras. |
| `tools/voz/gerar.mjs` | 5477 | inteiro | Gera narração (Kokoro ou ElevenLabs), palavras.json, frases.json e voz.json. |
| `tools/voz/instalar.mjs` | 6847 | inteiro | Cria venv em `.voz/`, instala kokoro-onnx, soundfile e faster-whisper, baixa os modelos e testa. |
| `tools/voz/normalizar.mjs` | 3030 | inteiro | Normaliza o **texto** (números por extenso, %, R$, km, kg...); não mexe em volume. |
| `tools/voz/py/alinhar.py` | 3601 | inteiro | Alinhamento forçado: Whisper com tempo por palavra mais difflib contra o roteiro. |
| `tools/voz/py/kokoro_tts.py` | 2658 | inteiro | Síntese Kokoro frase a frase, pausa de 0,2 s, pedaços de até 260 caracteres, 24 kHz. |

Total: **81/81**. Nenhum segredo encontrado: a busca por padrões de chave só achou o **nome** das variáveis, em `docs/voz.md:16` e `tools/voz/elevenlabs.mjs:11`. Também não existe arquivo de licença.

---

## 2. Fichas de técnica/estilo

São cinco fichas. A **Ficha 1** é o estilo completo, de ponta a ponta. As fichas 2 a 5 são técnicas desse estilo que dá para escolher e reaproveitar separadamente.

#### Ficha: Explainer 3D low-poly de processo ("Como Funciona 3D")
- **Família:** B + E (com camada D) · **Fonte:** a pasta inteira; motor em `engine/`, assets em `assets/`, regras em `AGENTE.md` e `docs/`.
- **Como reconhecer** (inferido do código; o material não tem quadro renderizado, `.gitignore:5`):
  - bonecos "de brinquedo", de peças rígidas facetadas, cabeça grande e olhos pretos ovais, muitas vezes de capacete de obra, sempre **fazendo** algo (cavar, martelar, apontar);
  - mundo 3D colorido e alegre: céu azul em degradê, colinas verdes com pinheiros, nuvens fofas, grama com flores; nunca fundo liso (AGENTE.md:10, 22);
  - em toda cena algo acontece: pedra caindo, asfalto jorrando, vapor, máquina girando, obra subindo; uma cena que "parece uma foto" é erro (AGENTE.md:10);
  - por cima, uma palavra de legenda branca com contorno preto, título no topo e painel amarelo com a pergunta final (Ficha 4).
- **Motor:** Three.js 0.187 no navegador (package.json:20), capturado por puppeteer-core e montado pelo ffmpeg (tools/render.mjs:15, 121-127) · **HyperFrames:** *portar (pouco)*. O desenho já é função pura de `t`. Mudam a carga dos dados, o importmap e o relógio do modo prévia; o render.mjs é substituído inteiro (lista exata na seção 5).
- **Pipeline do pedido ao MP4** (AGENTE.md:71-86):
  1. **Projeto.** `node tools/novo-projeto.mjs "<título>"` cria `projects/<slug>/` com ideia.md, narracao.txt vazio e o storyboard mínimo (tools/novo-projeto.mjs:10-21).
  2. **Pesquisa.** Fatos e fontes vão no `ideia.md` (AGENTE.md:17, 76).
  3. **Sinopse → PORTÃO 1.** Gancho, cadeia de capítulos, reviravolta, pergunta final e número de cenas. Espera aprovação, salvo no "modo automático" (AGENTE.md:77).
  4. **Narração.** `narracao.txt` com cerca de duração × 2,6 palavras, mais o checklist (AGENTE.md:78; docs/roteiro-viral.md:76-85).
  5. **Voz.** `node tools/voz.mjs gerar projects/<nome>` gera `narracao.falado.txt`, `narracao.wav` (ou `.mp3`), `palavras.json`, `frases.json` e `voz.json` (docs/voz.md:36-48). Critério de aceite: duração a ±15% do pedido e `coberturaTempos` de 0,9 ou mais (AGENTE.md:79).
  6. **Plano de animação.** Escrever `plano-animacao.md`, uma linha por frase de `frases.json`: o que se move, o que flui, o que se transforma, quem faz e qual cenário (docs/processos.md:12-20).
  7. **Storyboard.** Depois do plano, escrever o `storyboard.json` (regras em AGENTE.md:80):
     - uma cena para 1–2 frases, de 3–5 s;
     - pelo menos 2 tipos de animação por cena;
     - `duracao` = áudio + ~0,5 s.
  8. **Validar.** `node tools/validar.mjs projects/<nome>` até zerar os erros (AGENTE.md:81).
  9. **Quadros.** `node tools/render.mjs projects/<nome> --quadros` gera 2 PNG por cena (render.mjs:98-113): um em início + min(0,4 s; 15% da cena) e outro no meio. Conferir com a checklist, em até 3 rodadas (AGENTE.md:82, 115-126).
  10. **Prévia → PORTÃO 2 (opcional).** `--previa`: 540×960, até 24 fps, CRF 28, preset veryfast (render.mjs:45-49, 124).
  11. **Final.** 1080×1920 a 30 fps, H.264 CRF 18 preset medium, yuv420p, AAC 192 kbps, `+faststart` (render.mjs:121-127). Cada quadro vira um screenshot JPEG de qualidade 95 (render.mjs:134).
  12. **Capa e postagem.** `--capa <s>` gera um PNG (render.mjs:89-96); o `postagem.md` segue docs/postagem.md:15-34.
  13. **Entrega.** Informar os caminhos de video.mp4, capa.png e postagem.md (AGENTE.md:86).
- **Processo de postagem** (docs/postagem.md):
  - **Capa:**
    - o quadro mais forte do vídeo: personagem em close com expressão exagerada e o objeto do tema, ou o cenário mais impactante (postagem.md:7);
    - para uma capa dedicada, criar uma cena extra de **0,3 s** no começo do storyboard ou usar o instante do gancho;
    - texto da capa: pergunta ou provocação de **até 5–6 palavras**, com `expressao: "surprised"` e `plano: close` (postagem.md:13);
    - o canal-modelo pede o mesmo: até 6 palavras (templates/canal.exemplo.json:21).
  - **`postagem.md`:**
    - **título** com 3 opções de até ~60 caracteres, curiosidade + tema, sem mentira (postagem.md:20-21), repetindo a curiosidade e não o spoiler (:38);
    - **descrição:** 1ª linha com a promessa ou pergunta, 2ª linha com o contexto, depois fontes e o vídeo relacionado (:24);
    - **hashtags:** 3 a 5, com `#shorts` (:27; canal.exemplo.json:23);
    - **comentário fixado:** a **mesma** pergunta do fim do vídeo, mais o link do vídeo relacionado (:30, :39-40);
    - **fontes** dos fatos (:33).
  - **Rotina de publicação:**
    - postar com constância, o mesmo número de vídeos por semana, em vez de rajadas (:41);
    - conferir antes as regras vigentes da plataforma sobre conteúdo de IA e uso comercial (:42; roteiro-viral.md:66).
  - **O que o kit não faz:** não publica nada; é só texto pronto para copiar. No estúdio, a publicação também é um passo à parte, fora da produção.
- **Formato do storyboard** (esquema; docs/storyboard.md:9-33, conferido em validar.mjs):
  - **Topo:**
    - `versao` (= 1), `titulo`, `formato{largura,altura,fps}`, `duracao`, `audio`, `palavras`;
    - `legendas{ativo,palavrasPorBloco,maiusculas,corDestaque,posicaoY,tamanho}`;
    - `ambiente{horario,chao,clima,fundo,decoracao,nuvens}`, `qualidade` (alta|basica) e `cenas[]`.
  - **Cena:**
    - `inicio`, `fim` e `transicao` (corte|flash|fade);
    - `ambiente`, `objetos[]`, `personagens[]`, `camera` e `textos[]`;
    - `fluxos[]`, `rastros[]`, `elementos[]` e `efeitos[]`.

    Os tempos são **absolutos**, em segundos desde o início do vídeo (storyboard.md:5). As cenas não podem ter buraco, com tolerância de 0,06 s (validar.mjs:29, 104-106).
  - **Objeto:**
    - identificação e forma: `id`, `asset`, `variante`, `params`, `escala`;
    - posição: `pos` ([x,z] ou [x,y,z]) e `giro`;
    - tempo: `etapa[[t,0..1]]`, `aparece`, `some`, `movimentos[{de,ate,para:[x,z]}]`;
    - animação e aparência: `anim{pos,giro,gira,eixo,escala,oscila,pulsa,suave}` e `opacidade` (storyboard.md:63-78, 178-184).
  - **Personagem:**
    - `id`, `preset`, `pos`, `giro`, `overrides`;
    - `viraPara[{em,alvo}]` e `movimentos[{de,ate,para,clip,velocidade}]`;
    - `acoes[{clip,de,ate,params,expressao,velocidade,mascara,camada,fala,suavizacao}]` (storyboard.md:82-102; player.js:679-684).
  - **Câmera**, em três tipos (storyboard.md:108-140; player.js:803-856):
    - `enquadrar{alvo,plano(geral|medio|close|topo),angulo,elevacao,deriva,aproxima,fov,olhaDesloca}`;
    - `fixa{pos,olha,fov}`;
    - `travelling{de{pos,olha,fov},para{...},easing}`.
  - **Regra de continuidade.** Cada cena é montada do zero; para manter o cenário, repete-se o mesmo objeto com o mesmo `asset`, `pos` e `params` (storyboard.md:52).
- **Biblioteca pronta de cenário: o que existe.** São 57 assets em 9 categorias (catalog/RESUMO.md:51-124). Todos têm variantes e parâmetros de cor e tamanho.

  | Categoria | Qtd | Assets (`id`) | Evidência |
  |---|---|---|---|
  | Casas | 4 | casa_simples, casa_colonial, sobrado, casa_moderna | RESUMO.md:52-55 |
  | Prédios e pontes | 5 | predio_apartamentos, arranha_ceu, loja (variantes padaria e mercado), galpao, ponte_viga | RESUMO.md:58-62 |
  | Em construção, com etapas | 5 | casa_obra, predio_estrutura, rua_camadas, corte_terreno, guindaste | RESUMO.md:65-69 |
  | Árvores e plantas | 5 | arvore_redonda, arvore_frutifera, arvore_pinheiro, palmeira, arbusto | RESUMO.md:72-76 |
  | Ruas e terreno | 4 | rua_reta, cruzamento, chao, campo_futebol | RESUMO.md:79-82 |
  | Veículos | 8 | carro_sedan, carro_hatch, onibus, caminhao_cacamba, betoneira, rolo_compressor, vibroacabadora, espargidor | RESUMO.md:85-92 |
  | Objetos de rua e obra | 16 | cone, barreira, pilha_tijolos, saco_cimento, carrinho_mao, escada, poste_luz, semaforo, placa_pare, banco, cerca, muro, hidrante, lixeira, caixa_madeira, bueiro | RESUMO.md:95-110 |
  | Formas livres | 2 | forma (caixa, cilindro, esfera, cone, toro, cápsula), tubo | RESUMO.md:113-114 |
  | Máquinas e processos animados | 8 | engrenagem, helice, esteira, monte, tanque, misturador, escavadeira, fabrica_processo | RESUMO.md:117-124 |

  - **Fundos (`ambiente.fundo`).** Sempre há um, e um valor inválido vira `campo` (player.js:923-924). São 7:
    - `campo`: 9 colinas com pinheiros (player.js:208-246);
    - `cidade`: anel de 70 prédios com textura de janelas e 6 morros (player.js:272-305);
    - `floresta`: 360 árvores e 4 colinas (player.js:307-350);
    - `deserto`: 12 dunas e 30 cactos (player.js:352-378);
    - `litoral`: mar de 75 a 700 m, 28 palmeiras e uma ilha (player.js:380-408);
    - `industrial`: 26 galpões, com chaminés e tanques (player.js:410-439);
    - `interior`: sala de 68 × 68 m e 16 m de pé-direito, com janelas que brilham e uma luz pontual (player.js:441-471).
  - **Chão padrão por fundo** (player.js:473): campo e floresta → grama; cidade e industrial → concreto; deserto e litoral → areia; interior → madeira.
  - **Horários:** `dia`, `tarde` e `nublado` (assets/scenery/kit.js:211-215).
  - **Clima:** `chuva`, com 900 riscos de chuva (player.js:501-513).
  - **Nuvens:** 18 (player.js:481).
  - **O que falta**, declarado pelo próprio kit (README.md:61; CATALOG.md:261-263):
    - estádio, metrô, elevador;
    - interior de casa ou de prédio;
    - motorista dentro do veículo.
- **Ferramentas e dependências:**
  - **Node** 18 ou mais (package.json:7), com `three ^0.187.0` e `puppeteer-core ^25.16.0` (package.json:18-21).
  - **ffmpeg e ffprobe** no PATH (render.mjs:40-43; validar.mjs:46).
  - **Navegador:** Chrome, Edge ou Brave, ou `CHROME_PATH` (tools/navegador.mjs:5-21).
  - **Windows:** o kit foi escrito pensando nele.
    - Procura os caminhos de Chrome, Edge e Brave do Windows (navegador.mjs:9-14).
    - Usa o venv em `Scripts\python.exe` (tools/voz/instalar.mjs:21) e o `tar.exe` do Windows (tools/empacotar.mjs:37-42).
    - Sugere `winget install ffmpeg` (render.mjs:41).
    - Não testei na prática.
  - **Voz:** Python 3.9–3.12 e as bibliotecas da Ficha 5.
- **LOCAL_GPT:**
  - **ElevenLabs** (pago, nuvem; tools/voz/elevenlabs.mjs:6) → **proibido**. Substituto: VoxCPM2 + `alinhar.py` (Ficha 5).
  - **Downloads únicos** de modelos gratuitos: Kokoro, do GitHub (instalar.mjs:11-16), e Whisper, do HuggingFace (instalar.mjs:27, 89). Não são custo, mas exigem internet uma vez.
  - **Imagem:** nenhuma imagem é gerada por IA, tudo é procedural. Não precisa da ponte `cine-studio-ai`.
  - **Render:** 100% local.
- **Regras medidas (números):**
  - **Formato:** 1080×1920 a 30 fps (templates/storyboard.minimo.json:4; storyboard.md:13).
  - **Duração do vídeo:** `duracao` = áudio + 0,3 a 1 s (storyboard.md:25), ou + ~0,5 s (AGENTE.md:80).
    - Exemplos: asfalto 120,9 s para 120,59 s de áudio, ou seja, +0,31 s (projects/exemplo-asfalto/storyboard.json:9; voz.json:4). Casa 32,5 s para 32,21 s, ou +0,29 s.
    - O validador dá erro se o storyboard for menor que o áudio − 0,05 s e aviso se passar do áudio + 2,5 s (validar.mjs:49-50). Também avisa acima de 180 s (validar.mjs:38).
  - **Duração da cena:** 3 a 5 s, "nunca > 7 s" (AGENTE.md:99; storyboard.md:235).
    - O validador avisa acima de 7,5 s ou abaixo de 1 s (validar.mjs:108-109), e quando a média passa de 5,5 s (validar.mjs:262).
    - Medido no asfalto: 30 cenas, média de 4,03 s (120,9 ÷ 30), mínimo de 2,0 s (cena 28, gerar-storyboard.mjs:280) e máximo de 7,4 s (cena 1, gerar-storyboard.mjs:23).
    - Medido na casa: 8 cenas, média de 4,06 s (32,5 ÷ 8), entre 2,7 e 5,6 s (exemplo-casa/storyboard.json:21-22, 103-104).
  - **Densidade de animação** (validar.mjs:186-249).
    - Fórmula: nota = número de tipos presentes em {movimento, fluxo, transformação, máquina, ação}, + 0,5 se há fala, + 0,5 se a câmera é dinâmica.
    - Erro de cena: nota abaixo de 1,5 em cena com mais de 2,5 s, exceto a primeira e a última.
    - Erro do vídeo: média abaixo de 2,5.
    - Exemplos, recalculados com a mesma fórmula pelo meu script: média de 2,7 no asfalto e 3,0 na casa.
  - **Personagens:** devem aparecer em mais de 50% das cenas (validar.mjs:250-251). Asfalto: 21 de 30; casa: 8 de 8.
  - **Câmera** (player.js):
    - FOV padrão de 38° (player.js:93, 807);
    - elevação padrão por plano: topo 70°, close 5°, médio 10°, geral 16° (player.js:846);
    - `aproxima` 0,8 termina a cena 20% mais perto (storyboard.md:124);
    - a câmera nunca desce abaixo de 0,4 m (player.js:854);
    - `deriva` gira linearmente ao longo da cena (player.js:845).
  - **Material e forma:** RoundedBox de 2 segmentos, `flatShading` e rugosidade 0,85 (assets/characters/helpers.js:13, 28); cabeça de icosaedro (makeCharacter.js:162); olhos ovais pretos com brilho branco (makeCharacter.js:67-68); sem dedos (catalog/CATALOG.md:256).
  - **Céu e chão:** degradê de `#2f86e0` a `#bfe3fb` no "dia" (engine/player.js:105-107); colinas com pinheiros (player.js:208-246); 18 nuvens (player.js:481); 2.600 tufos de grama e 300 flores (player.js:176, 192).
  - **Luz:**
    - sol 2,2 e hemisfério 1,1 no "dia" (assets/scenery/kit.js:212); o player multiplica o hemisfério por 0,8, então o efetivo é 0,88 (player.js:939);
    - sombra PCF com mapa de 2048 px (kit.js:227; player.js:87-88);
    - neblina começando em 70 m (player.js:938);
    - no clima "chuva", o sol cai a 45% e o hemisfério a 90% (player.js:940).
  - **Acabamento de cor:**
    - tone mapping ACES com exposição 0,88, sempre (player.js:89-90);
    - só em `qualidade: alta`, que é o padrão (player.js:77, 526): GTAO (player.js:531-533), bloom de força 0,1 (player.js:535) e grade de cor com contraste 1,08, saturação 1,2 e vinheta 0,18 (player.js:517).
  - **Legenda e textos:** na Ficha 4. **Fala:** na Ficha 5.
- **Roteiro: fórmula e ganchos** (docs/roteiro-viral.md):
  - **Estrutura:**
    - gancho em 0–3 s;
    - aposta em 3–8 s;
    - capítulos no formato problema → solução → novo problema;
    - reviravolta perto de 2/3 do vídeo;
    - fechamento nos últimos 5–8 s (roteiro-viral.md:7-13).
  - **Tabela de tempos** (roteiro-viral.md:19-25):

    | Vídeo | Palavras | Capítulos | Cenas |
    |---|---|---|---|
    | 30 s | ~75 | 3 | 7–9 |
    | 45 s | ~115 | 4 | 10–13 |
    | 60 s | ~155 | 5 | 13–18 |
    | 90 s | ~235 | 6–7 | 20–27 |
    | 3 min | ~470 | 10–12 | 40–55 |

  - **Gancho** nas primeiras 15 palavras (AGENTE.md:90). Cinco fórmulas (roteiro-viral.md:29-33):
    - crença contrariada;
    - pergunta com tensão;
    - "você vai…";
    - número surpreendente;
    - polêmica honesta.

    Proibido abrir com "oi pessoal", nome do canal ou "neste vídeo" (roteiro-viral.md:35).
  - **Ritmo:**
    - frases de no máximo ~15 palavras (roteiro-viral.md:43);
    - gancho interno a cada 8–12 s (roteiro-viral.md:44);
    - pelo menos 2 perguntas ou ganchos no meio (roteiro-viral.md:81);
    - o fato mais surpreendente depois da metade (roteiro-viral.md:82).
  - **Fechamento:**
    - paga o gancho;
    - faz **uma** pergunta fácil, de preferência com opções ("foi A ou B?");
    - convida a comentar;
    - aponta o vídeo relacionado;
    - se der, fecha em loop (roteiro-viral.md:50-56).

    A mesma pergunta aparece no painel da tela, na fala e no comentário fixado (roteiro-viral.md:58).
  - **Medido nos exemplos:**
    - **Asfalto, gancho:** "A rua onde você mora é só a casca." (crença contrariada), seguido de "Como isso é possível?" aos 7,58 s (exemplo-asfalto/frases.json:4, 16-17).
    - **Asfalto, fato surpreendente:** "A rua é um pouco mais alta no meio", aos 99,66 s, ou seja, 83% de 120,59 s (frases.json:178-179).
    - **Asfalto, tamanho das frases:** 10,4 palavras em média, com 7 de 35 passando de 15 (máximo de 18, pelo script).
    - **Casa, gancho:** número surpreendente ("Uma casa pequena pode pesar dezenas de toneladas") mais pergunta com tensão aos 3,4 s (exemplo-casa/frases.json:4, 10-11).
- **Áudio: música, efeitos e mixagem.**
  - **Não existe trilha, efeito sonoro nem alvo de LUFS no kit.** O render só junta a narração, em AAC de 192 kbps com `apad` (render.mjs:116-127).
  - `normalizar.mjs` normaliza **texto** (números por extenso), não volume (tools/voz/normalizar.mjs:1-2).
  - A voz Kokoro sai em WAV mono de 24 kHz (kokoro_tts.py:48; metadados dos dois `.wav`).
  - No estúdio, trilha e efeitos da biblioteca local teriam de ser mixados fora do motor.
- **QA automático:**
  - `validar.mjs` bloqueia erros e avisa sobre qualidade (lista completa na seção 3);
  - `check.mjs` testa o rig, o cenário e o catálogo (Ficha 2);
  - `--quadros` produz 2 imagens por cena para conferir com a checklist (AGENTE.md:115-126).
- **Melhor para** (*Avaliação*; critério: o material só promete "como as coisas funcionam e como são construídas", templates/canal.exemplo.json:4, e a biblioteca é de obra, cidade, indústria e agro):
  - **Temas:** "como é feito/como funciona", infraestrutura urbana, construção, indústria, agro, água, energia, curiosidade técnica. No estúdio, encaixa em vídeos de **curiosidade/explicação** e em "como é feito" de produto (ex.: como uma camisa esportiva é estampada).
  - **Por que prende:**
    - toda cena tem movimento, garantido pela nota mínima de densidade;
    - a pergunta do gancho aparece escrita aos 0,2 s (exemplo-asfalto/storyboard.json:205-206; exemplo-casa/storyboard.json:95-96);
    - a cadeia "problema → solução" renova a curiosidade.
- **Pior para** (*Avaliação*, mesmo critério):
  - temas abstratos sem processo físico (finanças, psicologia, opinião);
  - narrativa emocional que precise de rosto expressivo (o rosto tem 5 peças);
  - conteúdo de época (não há figurino de época; só o fundo "deserto" ajuda);
  - conteúdo infantil com animais ou fofura (não existe animal no catálogo).
- **Custo de produção:**
  - **Render:** o tempo não foi medido no material. O README fala em "de 1 a alguns minutos" para 30 s num computador comum (README.md:63; AGENTE.md:84). *(não verificado)*
  - **Voz Kokoro:** cerca de 4× o tempo real; 29,29 s de síntese para 120,59 s de áudio (exemplo-asfalto/voz.json:4, 9).
  - **Storyboard:** é o grosso do trabalho. Os 120 s do asfalto viraram 30 cenas e 3.594 linhas de JSON, geradas por um script de 312 linhas.
  - **Complexidade alta:**
    - as coordenadas são em metros;
    - o ângulo da câmera é relativo ao `giro` do alvo, e a câmera dentro de um objeto produz tela cinza (AGENTE.md:110, 132; storyboard.md:126).
  - **Risco médio.**
- **Código reaproveitável:**
  - `engine/player.js`: motor storyboard → quadro (three + addons GTAO, Bloom, RoomEnvironment);
  - `engine/legendas.js` e `engine/player.css`: camada 2D;
  - `engine/fluxos.js`: partículas;
  - `assets/**`: personagens, clipes e cenário;
  - `tools/validar.mjs`: linter e nota de densidade;
  - `tools/render.mjs`: captura com puppeteer e ffmpeg;
  - `projects/exemplo-asfalto/gerar-storyboard.mjs`: padrão de "storyboard gerado por script com helpers de continuidade".

  **Licença: nenhuma declarada** (package.json:4 diz `"private": true` e não tem campo `license`; não existe arquivo LICENSE). Estudar pode; copiar o código para a skill exige autorização do autor.
- **Armadilhas e lições.** Da tabela do próprio material (AGENTE.md:128-141):
  - quadro cinza ou escuro → a câmera está dentro de um objeto; mudar `angulo`, `plano` ou `giro`;
  - personagem de costas → faltou `viraPara: camera`;
  - legenda atrasada → número ou nome difícil; escrever por extenso;
  - áudio cortado → `duracao` menor que o áudio.

  Encontradas por mim:
  - `anim.pos` quebra o render: `chavesVec` não está definido (player.js:962; ver seção 7);
  - o modelo de projeto nasce com 3 palavras por legenda (seção 7);
  - o exemplo usa flash em 29 de 30 cortes (seção 4).

#### Ficha: Personagens procedurais com esqueleto único e biblioteca de clipes
- **Família:** B · **Fonte:** `assets/characters/*`, `assets/animations/*`, `preview/main.js`.
- **Como reconhecer:**
  - boneco de peças rígidas que não deformam, cabeça grande, mãos em bolinha e roupa em blocos coloridos;
  - rosto de cinco peças: olhos ovais com brilho, sobrancelhas em barra, nariz em bolinha e uma boca que vira linha, sorriso ou "o";
  - crianças baixinhas de cabeça maior; idosos de costas curvadas.
- **Motor:** Three.js, em qualquer cena · **HyperFrames:** *roda*. São módulos ES puros, e o resultado é função de `t` sem relógio interno (animator.js:6-7). Só é preciso servir o `three` e o addon `RoundedBoxGeometry` (helpers.js:3-4).
- **Pipeline:**
  1. `makePreset(nome, overrides)` devolve `{root, joints, faceRig, ...}` (presets.js:143-155).
  2. Adiciona-se `root` à cena.
  3. A cada quadro: `animate(personagem, camadas, t)` (animator.js:219-223).
  4. Para andar, move-se `root` a `moveSpeed(personagem, clip)` m/s (animator.js:124-130).
  5. No storyboard, o motor faz isso a partir de `personagens[]` (player.js:653-687).
- **Ferramentas e dependências:** `three ^0.187.0` (package.json:20). Sem outra dependência. Funciona no Windows (é JS de navegador).
- **LOCAL_GPT:** nada pago.
- **O que existe pronto:**
  - **11 presets com papel:**
    - `construtor`: protagonista e narrador;
    - `engenheiro` e `engenheira`: especialistas;
    - `servente`: trabalho braçal;
    - `homem`, `mulher`, `velhinho`, `velhinha`, `crianca` e `menina`: moradores e curiosos;
    - `motorista`.

    Fonte: presets.js:14-138; CATALOG.md:51-63.
  - **20 clipes** (clips.js:93-399):
    - idle, walk, run, wave, point, talk, hammer, carry, push;
    - dig, cheer, surprised, think, look_around, nod;
    - shake_head, shrug, crouch, sit, read_clipboard.
  - **9 expressões** (clips.js:40-50).
  - **Peças:** 8 cabelos, 3 chapéus e 4 itens na mão (parts.js:10-12).
- **Como é montado e animado:**
  - **Esqueleto.** É o mesmo para todos: 17 juntas (hips, spine, chest, neck, head, braços e pernas com 3 juntas cada; skeleton.js:12-18). Tem grupos de máscara `torso`, `head`, `face`, `arms`, `armL`, `armR`, `legs`, `legL` e `legR` (skeleton.js:24-34).
  - **Clipe.** É uma função pura `pose(fase, t, params)` que devolve rotações em graus (clips.js:3-7). Clipes de um lado só são espelhados com `side:'L'` (clips.js:7; animator.js:103).
  - **Camadas** (animator.js:164-174):
    - a camada 0 é o corpo; sem segmento ativo, o personagem fica em `idle`;
    - as camadas acima sobrepõem só as juntas da `mascara`;
    - o exemplo típico é falar com cabeça, rosto e um braço enquanto o corpo aponta (storyboard.md:89).
  - **Pés no chão.** O quadril desce até o pé de apoio tocar y = 0 (animator.js:86-118).
  - **Velocidade da passada.** É calibrada por amostragem de 720 pontos (clips.js:423-440). O motor ajusta a velocidade do clipe entre 0,3 e 2,6× para o pé não patinar (player.js:675).
- **Regras medidas:**
  - **Corpo e rosto:**
    - peças rígidas, sem pele que deforme (CATALOG.md:256);
    - cabeça em elipsoide de raios 0,235 × 0,225 × 0,215 m (skeleton.js:49);
    - mãos em esferas de 0,055 m (makeCharacter.js:144);
    - roupas em caixas chanfradas (makeCharacter.js:129-155);
    - rosto com olhos, sobrancelhas, nariz e boca em 3 estados (makeCharacter.js:60-91).
  - **Crianças:** altura 0,62–0,64 e cabeça 1,18× (presets.js:108, 119). **Idosos:** costas curvadas de 10–12° (`stoop`; presets.js:86, 97).
  - **Alturas:** adulto 1,72 m; crianca 1,1 m e menina 1,07 m; velhinha 1,55 m (catalog/RESUMO.md:13-23).
  - **Velocidades a speed 1** (RESUMO.md:29-36): walk 0,943 m/s; run 2,781; push 0,597; carry 0,943.
  - **Transições:**
    - entre clipes, 0,3 s (animator.js:191);
    - ao andar, entram em 0,2 s (player.js:677);
    - virar para um alvo leva 0,4 s, ou 0,2 s em movimento (player.js:797).
  - **Piscar:** a cada 3,4 s, durando 0,16 s, com fase variada pelo nome (animator.js:134-139).
  - **Boca na fala** (player.js:859-874):
    - durante cada palavra: abertura = 0,22 + 0,62·|sen(π·sílabas·k)|;
    - sílabas ≈ letras ÷ 3;
    - em silêncio, 0,03.
- **Roteiro: elenco por papel.** O mesmo personagem faz o mesmo papel no vídeo inteiro (AGENTE.md:105). Quem fala usa `talk` com `fala: true` e `viraPara: camera` (AGENTE.md:105).
  - O canal-modelo define guia, especialista, ajudante e curiosos (templates/canal.exemplo.json:7-12).
  - Nos exemplos, os papéis usados foram construtor (8 cenas no asfalto), engenheira (8) e servente (6), contados pelo script.
- **Áudio:** a boca segue `palavras.json`. Não há som próprio.
- **QA automático** (`tools/check.mjs`):
  - os 11 presets montam com as 17 juntas (check.mjs:15-26);
  - os 20 clipes geram poses válidas em 21 amostras (check.mjs:28-42);
  - em 8 clipes, o pé não afunda mais de 3 cm nem flutua mais de 3 cm (check.mjs:54-70);
  - o deslize médio do pé de apoio fica abaixo de 0,2 m/s em walk, push e carry (check.mjs:72-97).

  O limite declarado é ~3 cm de afundamento e ~0,15 m/s de deslize (CATALOG.md:257).
- **Melhor para** (*Avaliação*; critério: o figurino disponível): profissões (obra, engenharia, motorista), famílias e moradores, cotidiano urbano. Prende porque **alguém está sempre fazendo algo**: cava, martela, empurra, aponta (docs/processos.md:9).
- **Pior para** (mesmo critério): animais, fantasia, épocas históricas e emoção sutil. Também não serve para close nos pés ou nas mãos, que não têm dedos (CATALOG.md:256-257).
- **Custo de produção:** baixo, porque está pronto. Um preset novo exige editar `presets.js` ou usar `overrides` no storyboard (AGENTE.md:161).
- **Código reaproveitável:**
  - `assets/characters/skeleton.js`, `makeCharacter.js`, `parts.js`, `presets.js` e `helpers.js`: o boneco;
  - `assets/animations/clips.js` e `animator.js`: os clipes e a linha do tempo.

  Dependência: three. **Licença: nenhuma declarada.**
- **Armadilhas e lições:**
  - **`think` com prancheta** fica estranho; usar `read_clipboard` (CATALOG.md:259). O catálogo diz que `think` "levanta a mão esquerda", mas o código põe a mão **direita** no queixo (clips.js:289). Diferença menor.
  - **`sit` não cria a cadeira** (CATALOG.md:258).
  - **Câmera atrás do personagem.** Com `giro: 180`, um `enquadrar` com `angulo: 0` põe a câmera entre o personagem e a casa (storyboard.md:126).
  - **Um falante só.** A boca de **qualquer** personagem com `fala: true` segue a única narração (player.js:997). Não dá para ter dois falantes com vozes diferentes; seria preciso um `palavras.json` por personagem.

#### Ficha: Processo visível — fluxos de partículas, rastros, máquinas, etapas de obra e corte
- **Família:** B + I + E · **Fonte:** `engine/fluxos.js`, `assets/scenery/construction.js`, `generico.js`, `vehicles.js`, `docs/processos.md`.
- **Como reconhecer:**
  - matéria em movimento: pedrinhas caindo de uma caçamba sobre um monte que cresce, jato preto de asfalto, água em arco, vapor e fumaça subindo;
  - uma faixa escura que cresce atrás de uma máquina andando (o "rastro");
  - obra que "sobe" por etapas, bloco em corte com camadas coloridas, tanque transparente enchendo;
  - máquinas em ciclo: escavadeira, esteira, misturador, engrenagens, fábrica com tambor em chamas e chaminé.
- **Motor:** Three.js (`InstancedMesh`, até 1.600 partículas por fluxo; fluxos.js:71) · **HyperFrames:** *roda*. É função pura de `t` com sorteio determinístico (fluxos.js:2, 41), sem estado entre quadros.
- **Pipeline (no storyboard):**
  1. Escrever o plano por frase (processos.md:12-20).
  2. Escolher o recurso na tabela "o que quero mostrar → use" (processos.md:22-39).
  3. Preencher os campos `fluxos[]` (origem e destino como ponto ou `ancora` + `desloca`, ou `caminho` para canos), `rastros[]`, `etapa` e `anim` (storyboard.md:157-186).
  4. Partir das receitas (processos.md:54-97): caminhão despeja pedra, espargidor, vibroacabadora, água no cano, engrenagens, escavadeira, fábrica.
  5. Conferir com `--quadros`.
- **Ferramentas e dependências:** three. Funciona no Windows.
- **LOCAL_GPT:** nada pago.
- **O que existe pronto:**
  - **17 materiais de fluxo** (fluxos.js:11-29):
    - sólidos: pedra, brita, areia, terra, concreto;
    - líquidos: asfalto, água;
    - gases e partículas: fumaça, vapor, poeira, ar, bolha, neve;
    - energia: eletricidade, luz, fagulha, fogo.
  - **7 assets que se mexem sozinhos com `update(t)`:** escavadeira, esteira, misturador, engrenagem, hélice, fábrica e betoneira (storyboard.md:186; catalog.json, chave `update`).
  - **8 assets com nível ou crescimento (`etapa`):** monte, tanque, casa_obra, predio_estrutura, rua_camadas, corte_terreno, guindaste e caminhao_cacamba; o espargidor também liga o jato com `setProgress` (vehicles.js:192-195).
  - **Peças livres para compor o que falta:** `forma` (caixa, cilindro, esfera, cone, toro, cápsula; generico.js:48-79) e `tubo` (generico.js:81-106).
- **Regras medidas:**
  - **Tamanho do fluxo:** N = min(1600, ⌈taxa·vida⌉ + 2) partículas (fluxos.js:71).
  - **Padrões do material pedra:** tamanho 0,17 m, vida 0,8 s, modo queda (fluxos.js:12).
  - **Padrões do material fumaça:** tamanho 0,8 m, vida 3,4 s, sobe 5,5 m, taxa 6/s (fluxos.js:19).
  - **Jato:** arco de 0,35 (fluxos.js:69).
  - **O que sobe:** vento lateral padrão de 0,35 m/s (fluxos.js:129).
  - **Saída de cada partícula:** a partícula encolhe nos últimos 10% da vida (fluxos.js:143).
  - **Etapas da casa_obra** (construction.js:92-105):

    | Etapa | Faixa de `etapa` |
    |---|---|
    | fundação | 0–0,1 |
    | pilares | 0,12–0,25 |
    | paredes | 0,25–0,55 |
    | laje | 0,55–0,65 |
    | madeiramento | 0,65–0,82 |
    | telhas | 0,82–1 |

    A descrição do próprio asset diz "fundação 0–0,12" (construction.js:19), mas o código usa 0–0,1.
  - **rua_camadas:** 5 camadas, com 0,5 + 0,35 + 0,3 + 0,12 + 0,08 m de altura (construction.js:172-178).
  - **Escavadeira:** ciclo padrão de 6 s (generico.js:260).
  - **Aparecer e sumir:** `aparece` dá um "pop" de 0,4 s com overshoot (player.js:984-988); `some` leva 0,25 s (player.js:989-993).
  - **Como foi usado no exemplo do asfalto** (contado pelo script):
    - 25 fluxos: vapor 8, água 5, poeira 4, asfalto 4, pedra 2, terra 1, brita 1;
    - 3 rastros;
    - 6 usos de `rua_camadas` como "vista por dentro".
- **Roteiro:** "cada substantivo e verbo da frase é uma oportunidade de animação" (processos.md:20). O ritmo dentro da cena é **entra → acontece → resultado**, e o ângulo muda a cada corte: plano geral, close no processo, vista em corte (processos.md:99-101).
- **Áudio:** não há som de máquina nem de partícula. Efeitos sonoros teriam de vir da biblioteca local.
- **QA automático** (validar.mjs:163-183):
  - o material existe;
  - a âncora existe na cena;
  - o `caminho` tem pelo menos 2 pontos [x,y,z];
  - o rastro só é aceito se o objeto seguido tiver `movimentos`;
  - `etapa` só é aceita em asset que tem etapas;
  - os campos de `anim` são conferidos;
  - tudo isso entra na nota de densidade (validar.mjs:190-194).
- **Melhor para** (*Avaliação*; critério: os materiais e máquinas disponíveis): fabricação, obra, agro (esteira de grão, fábrica "graos"; generico.js:166, 318), saneamento (tubo + água), energia (eletricidade, luz), culinária em ambiente `interior` (misturador, vapor, fogo; processos.md:47). Prende porque o espectador **vê** o que a narração diz.
- **Pior para** (mesmo critério): processos invisíveis, como dinheiro, leis ou emoções; aí os fluxos viram metáfora fraca.
- **Custo de produção:** médio. Origem e destino ficam em metros relativos à âncora, o que exige tentativa e erro com `--quadros`. As receitas reduzem esse custo.
- **Código reaproveitável:**
  - `engine/fluxos.js`: partículas, só three;
  - `assets/scenery/generico.js`: máquinas e formas;
  - `assets/scenery/construction.js`: etapas e corte.

  **Licença: nenhuma declarada.**
- **Armadilhas e lições:**
  - **A escavadeira despeja em −X** (generico.js:259, 294). O exemplo põe o monte em −X (gerar-storyboard.mjs:43-44), mas `docs/processos.md:95` diz "+X". O doc está errado.
  - **`anim.pos` quebra o render** (player.js:962).
  - **Materiais `basico`** (ar, bolha, neve, eletricidade, luz, fagulha, fogo) não recebem luz nem neblina (fluxos.js:74-75). Podem "brilhar" demais em cena escura.
  - **Fluxo sem `de`/`ate`** dura a cena inteira (player.js:714).

#### Ficha: Camada de retenção 2D — legenda palavra a palavra, títulos, setas, ícones, etiquetas, P&B e flash
- **Família:** D + E · **Fonte:** `engine/legendas.js`, `engine/player.css`, `engine/player.js:540-592` e `:1052-1129`.
- **Como reconhecer:**
  - uma palavra de legenda por vez, branca e grossa, com contorno preto, um pouco abaixo do meio da tela;
  - título branco no alto que entra com "pop", destaque amarelo inclinado e painel amarelo com a pergunta final;
  - setas azuis que balançam, ícones cartoon de contorno preto (X, V, alerta, ?, $…) e etiquetas em pílula branca;
  - flash branco nos cortes e preto e branco com zoom lento no "momento ruim".
- **Motor:** HTML/CSS sobre o canvas, atualizado por `t` · **HyperFrames:** *roda*. É HTML e CSS comuns, e basta chamar a atualização no seek. *Exige teste:* se a captura inclui `canvas.style.filter` e `transform` (player.js:1114-1115), usados no P&B, zoom e tremor.
- **Pipeline:**
  1. `palavras.json` alimenta `criarLegendas(container, palavras, cfg)` (legendas.js:4).
  2. A cada quadro, `atualizar(t)` (legendas.js:45-61).
  3. Textos, elementos e efeitos vêm do storyboard de cada cena (storyboard.md:142-227).
- **Ferramentas e dependências:** nenhuma, só DOM. A fonte pedida é "Montserrat ExtraBold", mas **não vem no pack**; o navegador cai para "Arial Black" ou "Segoe UI Black" (player.css:6). Os dois existem no Windows.
- **LOCAL_GPT:** nada pago.
- **Regras medidas:**
  - **Legenda:**
    - **Blocos:** 1 palavra por vez é o padrão (legendas.js:5). O bloco quebra em fim de frase, ou numa vírgula quando já tem 2 ou mais palavras (legendas.js:13).
    - **Janela de cada bloco:** do início da 1ª palavra − 0,04 s até min(fim da última + 0,35 s; início do próximo bloco − 0,04 s) (legendas.js:18-23).
    - **Destaque:** a palavra fica destacada quando `inicio ≤ t` (legendas.js:58).
    - **Tamanho:** 62u, com contorno de 9u, onde u = altura ÷ 1920 px, ou seja, 62 px em 1080×1920 (player.css:1, 14-15).
  - **Textos:**
    - título 58u, destaque 64u, pergunta 50u, rodapé 44u (player.css:26-33);
    - destaque em amarelo `#ffd60a` (player.css:27), inclinado −3°, com entrada de escala 0,6 → 1 (player.js:1061).
  - **Gráficos:**
    - seta azul `#2f80ed` (player.js:576);
    - 13 ícones SVG: x, v, alerta, interrogação, exclamação, coração, estrela, lâmpada, relógio, dinheiro, fogo, proibido e raio (player.js:545-559);
    - 6 direções de seta (validar.mjs:95).
  - **Zonas da tela:**
    - título em 6–14%, destaque em 16–24% e pergunta em 10–22% da altura;
    - a legenda fica em 68% e desce para 73% quando há título (player.js:1117-1120);
    - o topo (~8%) e a base (~20%) ficam tampados pela interface do app (storyboard.md:231).
  - **Limites de quantidade e tamanho:**
    - texto até ~30 caracteres; o validador avisa acima de 34 (validar.mjs:216);
    - títulos e destaques: no máximo max(3, duração ÷ 15) (validar.mjs:256-257);
    - elementos + efeitos: no máximo max(3, duração ÷ 8) (validar.mjs:258).
  - **Animação dos textos:** entrada de 0,25 s com overshoot e saída de 0,15 s (player.js:1059-1062).
  - **Animação dos elementos:**
    - entrada de 0,3 s e saída de 0,2 s;
    - pulso de 6% (player.js:1081-1083);
    - a seta balança 1,4% da largura (player.js:1087).
  - **Transição:** flash ou fade de 0,3 s (player.js:1124-1126).
  - **Preto e branco:** rampa de 0,25 s, zoom padrão de 1,12 e contraste +15% (player.js:1109-1114).
  - **Tremor:** amplitude de 0,5 × 9 px × (altura ÷ 1920) (player.js:1112).
- **Roteiro:**
  - **Texto na tela:** só no gancho, em 1–2 ideias-chave e na pergunta final. O destaque **acrescenta** informação, nunca repete a legenda (AGENTE.md:107; storyboard.md:155).
  - **Uso dos efeitos:**
    - `pretoebranco` em momentos ruins ou dramáticos, junto de um `x` ou `alerta` (storyboard.md:224);
    - `x`/`v` para errado/certo;
    - `seta` para direção ou força (AGENTE.md:108).
- **Áudio:** nenhum. Não há "whoosh" no flash.
- **QA automático** (validar.mjs:213-237):
  - estilo do texto válido;
  - ícone e direção da seta existentes;
  - `pos` entre 0 e 1;
  - âncora existente;
  - quantidade de títulos e elementos;
  - "?" no texto da última cena (validar.mjs:266);
  - texto na tela antes de 3 s na primeira cena (validar.mjs:264).
- **Melhor para** (*Avaliação*; critério: a camada não depende do 3D): qualquer short narrado e vertical. É universal e serve de base para D e E.
- **Pior para:** vídeo sem narração, porque a legenda depende de `palavras.json`.
- **Custo de produção:** baixo.
- **Código reaproveitável:**
  - `engine/legendas.js`: sem dependências;
  - `engine/player.css`;
  - os SVG dos ícones e das setas (player.js:541-564).

  **Licença: nenhuma declarada.** Antes de portar, vale comparar com as legendas e títulos prontos do `hyperframes-registry`.
- **Armadilhas e lições:**
  - **Modelo de projeto contra a regra.** O padrão é 1 palavra (legendas.js:5), mas `templates/storyboard.minimo.json:8` traz `palavrasPorBloco: 3`. Como `novo-projeto.mjs:17` copia esse modelo, todo projeto novo nasce contra a regra de AGENTE.md:107.
  - **Comentário contraditório.** O comentário de legendas.js:1 fala em "caixa alta", mas o padrão é `maiusculas: false` (legendas.js:6).
  - **Flash demais.** O exemplo do asfalto passa do limite do próprio validador: 16 elementos + 4 efeitos = 20, contra max(3, round(120,9 ÷ 8)) = 15 (validar.mjs:258). Logo, o "padrão de qualidade" gera um aviso.

#### Ficha: Narração TTS local e tempo de cada palavra (Kokoro ou ElevenLabs, mais Whisper)
- **Família:** B · D · E (suporte de áudio, não é família visual) · **Fonte:** `tools/voz.mjs`, `tools/voz/*`, `tools/voz/py/*`, `docs/voz.md`.
- **Como reconhecer:** voz feminina de preset em pt-BR, ritmo rápido e constante, pausa curta e regular entre frases; a legenda e a boca dos bonecos andam junto com cada palavra.
- **Motor:** Python (kokoro-onnx, faster-whisper) mais Node · **HyperFrames:** *outro motor*. Roda antes do vídeo e entrega um WAV mais os JSON.
- **Pipeline** (`tools/voz/gerar.mjs:45-101`):
  1. `normalizarNarracao(narracao.txt)` gera `narracao.falado.txt` (gerar.mjs:54-56).
  2. **TTS.**
     - **Kokoro:** `kokoro_tts.py` sintetiza frase a frase, quebra frases longas em pedaços de até 260 caracteres nas vírgulas, põe 0,06 s entre pedaços e 0,2 s entre frases, e grava WAV de 24 kHz (kokoro_tts.py:13-25, 48-62).
     - **ElevenLabs:** endpoint `with-timestamps` com `eleven_multilingual_v2` (elevenlabs.mjs:8, 60). O alinhamento por caractere já vem pronto e vira palavras (elevenlabs.mjs:37-55).
  3. **Alinhamento** (só no caminho Kokoro), em `alinhar.py`:
     - faster-whisper na CPU, int8, `beam_size=5`, `word_timestamps=True`, sem VAD, idioma pt (alinhar.py:37-41);
     - os tokens do **texto do roteiro** e as palavras reconhecidas são normalizados: minúsculas, sem acento, só [a-z0-9] (alinhar.py:16-19);
     - `difflib.SequenceMatcher` casa as duas listas (alinhar.py:53-58);
     - as palavras sem par ganham o tempo entre as vizinhas, proporcional ao tamanho (alinhar.py:61-80);
     - o resultado é forçado a ficar em ordem (alinhar.py:86-93);
     - **cobertura** = palavras casadas ÷ total (alinhar.py:96).
  4. `frasesDePalavras` agrupa as palavras nas pontuações `.!?…` e gera `frases.json` (gerar.mjs:32-43).
  5. `voz.json` guarda provedor, duração, contagens e cobertura (gerar.mjs:99-100).
- **Ferramentas e dependências:**
  - **Python** 3.9–3.12 (diagnostico.mjs:27), em venv isolado em `.voz/` (instalar.mjs:18-23).
  - **Bibliotecas:** `kokoro-onnx`, `soundfile`, `faster-whisper` (instalar.mjs:80).
  - **Modelos Kokoro v1.0** (instalar.mjs:12-16): fp32 de 310 MB ou int8 de 88 MB, mais as vozes (27 MB).
  - **Whisper**, escolhido pela máquina (diagnostico.mjs:88-89):
    - "small" com 16 GB de RAM e 8 núcleos;
    - "base" com 8 GB;
    - "tiny" abaixo disso.
  - **Requisitos:** mínimo de 4 GB de RAM; disco abaixo de 1,5 GB reprova (diagnostico.mjs:60-66). A recomendação é ~2–3 GB livres e 8 GB de RAM (voz.md:9).
  - **Windows:** previsto (venv em `Scripts\python.exe`, instalar.mjs:21). Não testado por mim.
- **LOCAL_GPT:**
  - **ElevenLabs:** pago e em nuvem, com créditos por caractere (voz.md:8, 12) → **proibido**.
  - **Kokoro e Whisper:** locais e grátis, mas baixam os modelos uma vez.
  - **Substituto no estúdio:** VoxCPM2 no VoiceStudio, com `alinhar.py` para o tempo por palavra. O script recebe **qualquer** WAV e o texto (alinhar.py:24-27).
    1. Passar o roteiro por `normalizarNarracao`.
    2. Mandar ao VoiceStudio exatamente o `narracao.falado.txt`.
    3. Rodar `alinhar.py --audio <wav do VoxCPM2> --texto narracao.falado.txt --saida palavras.json`.
    4. Gerar `frases.json` com a mesma lógica de gerar.mjs:32-43.

    **Condição:** o texto falado tem de ser idêntico ao passado ao alinhador. Se não for, a cobertura cai abaixo de 0,9. Ver lacunas: a precisão com voz clonada não foi medida.
- **Regras medidas:**
  - **Voz padrão:** `pf_dora`, feminina em pt-BR; há também as masculinas `pm_alex` e `pm_santa` (docs/voz.md:10; exemplo-asfalto/voz.json:7).
  - **Pausas:** 0,2 s fixos entre frases (kokoro_tts.py:37).
    - Somando o silêncio do próprio modelo, a pausa medida entre frases, quando não é zero, fica em **0,32–0,58 s**: a menor vai de 30,74 a 31,06 s (exemplo-asfalto/frases.json:60/65) e a maior de 21,8 a 22,38 s (:42/47).
    - **Pausa engolida.** Em 4 junções a pausa é **zero**, porque o alinhador jogou o silêncio para uma palavra vizinha, que ficou longa:
      - no asfalto: frases.json:54/59, 66/71 e 186/191, com "embaixo." de 0,90 s, "bueiros." de 0,84 s e "Então" de 0,64 s, vistas na impressão compacta;
      - na casa: exemplo-casa/frases.json:48/53, com "Comenta" de 29,22 a 30,2 s, ou seja, 0,98 s (exemplo-casa/palavras.json:438-440).

      Efeito: essa palavra fica na legenda durante o silêncio.
  - **Taxa de fala.** O guia diz 2,6 palavras/s (roteiro-viral.md:17; AGENTE.md:78). Nos exemplos:
    - asfalto: 364 palavras (exemplo-asfalto/voz.json:5) ÷ 120,59 s (voz.json:4) = **3,02 palavras/s**;
    - casa: 93 (exemplo-casa/voz.json:5) ÷ 32,21 s (voz.json:4) = **2,89 palavras/s**.

    Quem escreve "duração × 2,6" gera um áudio 2,6 ÷ 3,02 = 0,86 a 2,6 ÷ 2,89 = 0,90 do pedido, ou seja, **10–14% mais curto**. Isso ainda cabe na tolerância de ±15% (AGENTE.md:79). O exemplo de 120 s pedido (PROMPT.md:22) tem 364 palavras, o que dá ~3,0 palavras/s.
  - **Cobertura do alinhamento:** pedida de 0,9 ou mais (AGENTE.md:79); medida 0,973 no asfalto e 0,968 na casa (voz.json:8 de cada exemplo).
  - **Velocidade de síntese:** 29,29 s para 120,59 s e 8,04 s para 32,21 s (voz.json:9), cerca de 4× o tempo real.
  - **Ajuste de ritmo:** `--velocidade 0,95` ou `1,05` (voz.md:50).
  - **Limite do ElevenLabs:** 4.800 caracteres por pedido (elevenlabs.mjs:59).
  - **Formato:** 24 kHz, mono, 16 bit (metadados dos dois WAV).
- **Roteiro (escrever para TTS)** (roteiro-viral.md:70-74):
  - números por extenso;
  - sem símbolos, parênteses nem travessões;
  - ponto dá pausa maior que vírgula;
  - nomes difíceis escritos como se falam;
  - `narracao.txt` só com o que será falado.

  O normalizador cobre o resto (normalizar.mjs:50-77): números até 10¹², %, R$, km/h, km, m², kg, "&" e travessões.
- **Áudio:** voz sem tratamento. Não há normalização de volume, compressão nem LUFS em lugar nenhum do kit.
- **QA automático:**
  - `voz.json` traz duração e cobertura;
  - o validador dá erro se a última palavra passa do fim do vídeo (validar.mjs:59);
  - avisa se a fala começa depois de 1,2 s (validar.mjs:60);
  - `ffprobe` compara a duração do áudio com o storyboard (validar.mjs:46-51).
- **Melhor para:** qualquer vídeo narrado, por ser técnica. **Pior para:** diálogo entre vários personagens, porque há um áudio e uma lista de palavras só.
- **Custo de produção:** baixo depois de instalado. A instalação baixa cerca de 0,5–1 GB (voz.md:28).
- **Código reaproveitável:**
  - `tools/voz/py/alinhar.py`: faster-whisper + difflib, o mais valioso para o estúdio;
  - `tools/voz/normalizar.mjs`: sem dependências;
  - `tools/voz/gerar.mjs`, função `frasesDePalavras`;
  - `tools/voz/elevenlabs.mjs`, função `palavrasDoAlinhamento`: útil se algum TTS local entregar alinhamento por caractere.

  **Licença: nenhuma declarada.**
- **Armadilhas e lições:**
  - **Legenda atrasada.** Números e nomes difíceis atrasam a legenda; a solução é escrever por extenso e gerar de novo (AGENTE.md:136; voz.md:58).
  - **Uma sobreposição ficou no asfalto.** "a" vai de 20,56 a 20,59 s e "rua" começa em 20,56 s (impressão compacta de `palavras.json`). O conserto só garante 0,03 s de duração mínima (alinhar.py:91-93).
  - **Um narrador só.** Ver a Ficha 2.

---

## 3. Padrões de "empresa de edição"

**Etapas e papéis.**
- O criador dá só **a ideia e a duração**; o agente faz todo o resto (AGENTE.md:3).
- O agente é o "**diretor**": escolhe assets do catálogo e escreve só o roteiro de cenas, sem reescrever personagens nem animações (CATALOG.md:3-5).
- O estado do projeto fica no `ideia.md`, na sequência ideia → sinopse → roteiro → narração → storyboard → prévia → final → postagem (templates/ideia.md:5).
- O fluxo tem 12 passos (AGENTE.md:71-86), resumidos na Ficha 1.

**Uso de agentes.** Um agente só, de qualquer marca, que leia arquivos e rode comandos: Claude Code, Codex etc. (README.md:3; PROMPT.md:38). Não há subagentes nem divisão de papéis entre agentes.

**Divisão de arquivos:**
- `projects/<nome>/` contém:
  - texto: `ideia.md`, `narracao.txt` e `narracao.falado.txt`;
  - áudio e tempos: `narracao.wav`, `palavras.json`, `frases.json` e `voz.json`;
  - plano e cena: `plano-animacao.md` e `storyboard.json`;
  - saídas: `render/{quadros/, previa.mp4, video.mp4, capa.png}` e `postagem.md` (AGENTE.md:38; docs/voz.md:42-48; render.mjs:99, 119).
- `config/canal.json` guarda a identidade do canal e `config/voz.json` a voz escolhida (AGENTE.md:36-37).
- O catálogo é **gerado do código**, como "fonte única da verdade" (build-catalog.mjs:1-4). O `check.mjs` reprova se o RESUMO estiver desatualizado (check.mjs:149-152).
- **Leitura em dois níveis** para economizar tokens: o RESUMO (~3 mil tokens) é lido uma vez por sessão e o CATALOG só quando preciso (AGENTE.md:19; build-catalog.mjs:244).

**Checklists:**
- **roteiro**, com 8 itens (roteiro-viral.md:76-85);
- **quadros**, com 10 itens (AGENTE.md:115-126): objeto em foco, quem fala de frente, textos na zona certa, nada flutuando, cenário real, "não parece foto"…;
- **falhas comuns**, uma tabela sintoma → causa → conserto com 10 linhas (AGENTE.md:128-141).

**Pontos de aprovação com o usuário:**
- **PORTÃO 1 — sinopse**, obrigatório no modo com aprovação (AGENTE.md:77).
- **PORTÃO 2 — prévia**, opcional (AGENTE.md:83).
- O "modo automático" pula os dois (AGENTE.md:77; PROMPT.md:11).
- O "pedido completo" pula as rodadas de configuração do canal (AGENTE.md:51).
- Pedir permissão antes de instalar, gastar créditos ou apagar (AGENTE.md:15).
- Se um comando falhar duas vezes, parar e explicar ao criador (AGENTE.md:20).

**Versionamento e QA.**
- **Não há versionamento de projeto.** Não existe histórico, e `render/` fica fora do pacote (.gitignore:5; empacotar.mjs:22).
- **O QA tem três camadas:**
  1. **`validar.mjs`** — bloqueia erros e avisa sobre qualidade. As regras numéricas:
     - **cenas:**
       - sem buraco, com tolerância de 0,06 s (validar.mjs:104-106);
       - aviso acima de 7,5 s ou abaixo de 1 s (:108-109);
       - aviso se a média passar de 5,5 s por cena (:262);
       - aviso com 2 ou mais cortes seguidos com a mesma câmera (:267-274);
     - **áudio e fala:**
       - duração do vídeo ≥ áudio − 0,05 s e ≤ áudio + 2,5 s (:49-50);
       - aviso se a fala começa depois de 1,2 s (:60);
     - **densidade:**
       - nota de cada cena e média ≥ 2,5 (:186-249);
       - personagens em mais de 50% das cenas (:250-251);
     - **textos e elementos:**
       - texto até 34 caracteres (:216);
       - títulos ≤ max(3, dur ÷ 15) (:256-257);
       - elementos + efeitos ≤ max(3, dur ÷ 8) (:258);
     - **gancho e final:**
       - texto na tela antes de 3 s (:264);
       - "?" na última cena (:266);
     - **consistência:** nomes de asset, variante, parâmetro, clipe, expressão, máscara, fundo e chão validados contra o catálogo (:121-162).
  2. **`render.mjs --quadros`** — 2 imagens por cena para o agente conferir com a checklist, em até 3 rodadas (AGENTE.md:82).
  3. **`check.mjs`** — testa o pack: rig, pés, patinação, cenário, catálogo e os exemplos (check.mjs:1-3).

**Lógica de escolha de estilo.** **Não há seletor de estilos:** o kit tem um estilo só. Há, porém, **tabelas de decisão dentro do estilo**, que valem ouro para o seletor:

| Decisão | Regra do material | Evidência |
|---|---|---|
| Recurso visual por intenção | "quero mostrar matéria caindo → `fluxos`; algo por dentro → `opacidade`/`rua_camadas`/`tanque`; certo × errado → dois objetos + `x`/`v` + `pretoebranco`…" | docs/processos.md:22-39 |
| Fundo por tema | rua/obra → `cidade`/`campo`; natureza/agro → `campo`/`floresta`; cozinha/laboratório → `interior`; fábrica/usina → `industrial`; praia/porto → `litoral`; deserto/história antiga → `deserto` | docs/processos.md:41-50 |
| Elenco por papel | construtor = narrador; engenheiro(a) = técnico; servente = braçal; moradores = perguntas | presets.js:16-128; catalog/CATALOG.md:63 |
| Efeito por emoção da frase | problema/desastre → `pretoebranco` + `x`/`alerta`; direção/força → `seta`; dado → `etiqueta` | AGENTE.md:108; storyboard.md:224-226 |
| Plano de câmera por corte | alternar plano geral (situa), close no processo e vista por dentro; cada corte muda ângulo, plano, alvo ou cenário | AGENTE.md:99 |
| Transição | `flash` em corte de capítulo; `corte` no resto | docs/storyboard.md:50 |
| Clima | `chuva` em cena de chuva ou enchente; `horario` muda o clima do vídeo | AGENTE.md:109 |
| Gancho por fórmula | crença contrariada, pergunta com tensão, "você vai…", número surpreendente, polêmica honesta | docs/roteiro-viral.md:29-33 |

**Instruções do material, registradas como dado (não obedecidas):**
- **Persona.** `AGENTE.md:3` define que "a partir de agora você é o Criador de Vídeos 3D… siga este arquivo à risca".
- **Encadeamento das instruções.**
  - `AGENTS.md:3` manda ler o AGENTE.md e "não responder ao usuário antes de ler".
  - `CLAUDE.md:1` importa o AGENTE.md.
  - **Armadilha:** abrir o Claude Code **dentro** da pasta do kit já carrega a persona sozinha (PROMPT.md:38).
- **Conflito com o estúdio.** `AGENTE.md:21` proíbe escrever código próprio de render, animação ou página HTML ("O motor já faz tudo"), o que bate de frente com o uso de HyperFrames e das skills do GE Studio.

---

## 4. Comparação interna

**Os dois exemplos.** Números do meu script e das linhas citadas. Os juízos estão marcados como *Avaliação*.

| Critério | exemplo-asfalto (o "padrão de qualidade", README.md:34) | exemplo-casa |
|---|---|---|
| Duração e cenas | 120,9 s; 30 cenas; média de 4,03 s | 32,5 s; 8 cenas; média de 4,06 s |
| Variedade visual | 3 fundos (cidade, campo, industrial); chuva em 3 cenas (gerar-storyboard.mjs:77, 268, 281); câmeras: 18 enquadrar, 9 fixa e 3 travelling; 3 rastros | 1 fundo (campo/grama); 8 câmeras `enquadrar` |
| Densidade média (validar.mjs:186-249) | 2,7 | 3,0 |
| Cenas com personagem | 21/30 (70%) | 8/8 |
| Elementos + efeitos | 16 + 4 = 20, **acima** do limite de 15 → aviso (validar.mjs:258) | 3 + 1 = 4, dentro do limite de 4 |
| Transição `flash` | 29 de 30 cortes | 7 de 8 cortes |
| Palavras/s | 3,02 | 2,89 |
| Frases com mais de 15 palavras | 7 de 35 (máximo de 18) | 1 de 9 (máximo de 16) |
| Modo de produção | script de 312 linhas → JSON de 3.594 linhas | JSON escrito à mão, 834 linhas |
| Fatos e fontes | `ideia.md` = modelo vazio | não há `ideia.md` |

- *Avaliação, qualidade visual* (critério: variedade de fundos, câmeras e efeitos): o asfalto é melhor, porque usa chuva, rastros, travelling e três ambientes. A casa é mais simples.
- *Avaliação, retenção* (critério: as regras de roteiro-viral.md):
  - **Os dois** abrem com a pergunta escrita aos 0,2 s.
  - **Casa:** põe a reviravolta ("na maioria das casas elas só dividem os cômodos", 17–21,92 s, ou 53–68% do vídeo; exemplo-casa/frases.json:34-36) com P&B e ícone X (exemplo-casa/storyboard.json:547-571). É um exemplo bem compacto da fórmula.
  - **Asfalto, ganchos internos.** Contei por minha conta, como gancho, as frases de virada, que são problema, pergunta ou "detalhe":

    | Frase | Início | Evidência |
    |---|---|---|
    | "Como isso é possível?" | 7,58 s | frases.json:17 |
    | "Se essa terra ficar fofa…" | 18,84 s | :41 |
    | "Mas terra sozinha vira lama…" | 24,46 s | :53 |
    | "Agora aparece um problema." | 42,7 s | :83 |
    | "Só que o asfalto de verdade ainda nem existe." | 55,06 s | :107 |
    | "Mas essa massa esfria rápido." | 67,34 s | :125 |
    | "Mas ainda está fofo." | 84,02 s | :149 |
    | "E tem um detalhe que quase ninguém repara." | 96,98 s | :173 |
    | "Agora me diz…" | 114,66 s | :203 |

    Os intervalos são 11,3 / 5,6 / 18,2 / 12,4 / 12,3 / 16,7 / 13,0 / 17,7 s, com média de **13,4 s**. Ficam acima dos 8–12 s do guia (roteiro-viral.md:44).
- *Avaliação, custo:*
  - **Casa:** cabe à mão.
  - **Asfalto:** para 120 s, foi preciso um **gerador com helpers** (`casas()`, `rua()`, `talk()`, `fl()`; gerar-storyboard.mjs:7-20) para não errar a continuidade. É uma lição: acima de ~60 s, gerar o storyboard por script.
- *Avaliação, robustez* (critério: limites do próprio validador): a casa respeita todos. O asfalto passa do limite de elementos e tem uma cena de 7,4 s (gerar-storyboard.mjs:23) contra o "nunca > 7 s" (AGENTE.md:99).
- **Portabilidade:** igual nos dois, porque o motor é o mesmo.

**As técnicas (fichas).** *Avaliação*, critérios explícitos:
- **Qualidade visual:** acabamento e movimento na tela.
- **Retenção:** o quanto a técnica cumpre "algo muda a cada cena".
- **Custo:** tempo do agente.
- **Robustez:** testes automáticos existentes.
- **Portar:** esforço para HyperFrames.

| Técnica | Qualidade visual | Retenção | Custo | Robustez | Portar p/ HyperFrames |
|---|---|---|---|---|---|
| Estilo completo (Ficha 1) | alta para low-poly (GTAO + bloom + grade de cor; player.js:526-538) | alta | alto | média (armadilhas de câmera e coordenadas) | portar (pouco) |
| Personagens e clipes (Ficha 2) | média (rosto simples, sem dedos) | alta (ação visível) | baixo | alta (check.mjs mede os pés) | roda |
| Processo visível (Ficha 3) | alta (matéria em movimento) | alta | médio | média (coordenadas por tentativa) | roda |
| Camada 2D de retenção (Ficha 4) | média-alta | alta | baixo | alta (validada em detalhe) | roda; testar filtros CSS |
| Voz + tempo por palavra (Ficha 5) | — | indireta (legenda e boca sincronizadas) | baixo | alta (cobertura medida de 0,97) | outro motor (Python) |

---

## 5. Recomendações para a skill seletora

**Levar (regras, código, checklists).** Copiar regras e ideias pode; copiar código, só com autorização, já que não há licença.
1. **O esquema do storyboard como formato intermediário** do estilo B/E (docs/storyboard.md:9-227):
   - tempos absolutos;
   - cada cena montada do zero;
   - campos fechados e validáveis;
   - câmera `enquadrar` automática pelo tamanho do alvo (player.js:823-855).
2. **A nota de densidade de animação** (validar.mjs:186-249) como regra de QA para **qualquer** estilo animado do estúdio, com 2 ou mais tipos de mudança por cena e média de 2,5 ou mais. A lista de "tipos" pode ser adaptada a cada família.
3. **As tabelas de decisão:** "o que quero mostrar → recurso" (processos.md:22-39) e "fundo por tema" (processos.md:41-50), mais as regras de efeito por emoção (AGENTE.md:108).
4. **O plano de animação por frase** (processos.md:12-20): uma linha por frase com move / flui / transforma / quem faz / cenário. É um passo barato que força cada frase a virar ação, e serve a qualquer família.
5. **As regras de roteiro viral com números** (roteiro-viral.md:5-85), **trocando 2,6 pela taxa medida da voz**.
6. **O alinhador local** `alinhar.py` + `normalizar.mjs` + `frasesDePalavras` para a voz VoxCPM2 (pipeline na Ficha 5).
7. **A lógica de blocos da legenda e as zonas seguras do 9:16** (legendas.js:4-23; storyboard.md:229-231).
8. **QA visual barato:** 2 quadros por cena antes do render (render.mjs:98-113) e a checklist de 10 itens (AGENTE.md:115-126).
9. **Storyboard gerado por script com helpers de continuidade** para vídeos longos (gerar-storyboard.mjs:7-20).
10. **A estrutura do `postagem.md`:** pergunta igual na tela, na fala e no comentário fixado (postagem.md:15-34; roteiro-viral.md:58). Serve para a postagem de Shorts e Reels da marca.

**Adaptar:**
1. **Portar o motor para HyperFrames.** O que muda, ponto por ponto:
   - `player.js:53-55`: os dados vêm por `fetch` com caminho absoluto e `?projeto=`. Passar a embutir ou servir o JSON junto da composição.
   - `player.html:25-29`: o importmap aponta para `/node_modules/three`. Vendorizar o three 0.187 e os addons usados (RoundedBoxGeometry, RoomEnvironment, EffectComposer, GTAO, Bloom, Output, ShaderPass; player.js:15-21; helpers.js:4).
   - `player.js:906`: `window.renderAt(t)` passa a ser a função chamada no seek do HyperFrames (`hf-seek`, segundo MODELO-RELATORIO.md:21-22).
   - `player.js:1138-1171`: desligar o relógio e o áudio do modo prévia, sempre com `render=1`.
   - `player.js:58-59`: fixar 1080×1920 em vez de ler da URL.
   - `tools/render.mjs`: descartado inteiro; o HyperFrames faz captura e MP4. A narração entra como trilha de áudio da composição. *(não verificado: como o HyperFrames recebe o WAV)*
   - `player.css:6`: embutir uma fonte de verdade, a Montserrat ExtraBold, que não vem no kit.
   - *Exige teste:* se a captura inclui `canvas.style.filter`/`transform` (player.js:1114-1115) e as camadas HTML.
2. **Taxa de fala:**
   - medir a do VoxCPM2 com um teste (palavras ÷ duração) e escrever o roteiro com esse número;
   - para o Kokoro, usar ~2,9–3,0 palavras/s (voz.json dos dois exemplos).
3. **Flash só em capítulo** (storyboard.md:50), não em todo corte como no exemplo.
4. **Modelo de projeto:** `palavrasPorBloco: 1` (hoje é 3; templates/storyboard.minimo.json:8).
5. **`anim.pos`:** definir `chavesVec` (player.js:962) ou fazer o validador recusar `anim.pos` (validar.mjs:165).
6. **Escavadeira:** corrigir a direção do despejo em processos.md:95 (é −X).
7. **Som:**
   - trilha e efeitos da biblioteca local, ou sintetizados;
   - mixagem com alvo de loudness, que o kit não tem (render.mjs:121-127);
   - flash com "whoosh" e máquinas com ruído seriam ganho fácil (*Avaliação*).
8. **Vários falantes:** um `palavras.json` por personagem e `fala` apontando para ele (hoje há um só; player.js:997).
9. **Fontes dos fatos:** um lugar só (AGENTE.md:17 diz ideia.md, roteiro-viral.md:62 diz fontes.md), e exigir que o arquivo esteja preenchido.
10. **Licença:** pedir autorização ao autor antes de copiar o código para a skill; sem ela, reimplementar a partir das regras.

**Descartar, e por quê:**
- **ElevenLabs** (`tools/voz/elevenlabs.mjs`, `configurar-paga`): é pago, contra a política LOCAL_GPT.
- **`tools/render.mjs`** (puppeteer + JPEG de qualidade 95 + ffmpeg): o HyperFrames é a base de render do estúdio. Fica só como plano B.
- **A persona e a regra "nunca escreva código próprio"** (AGENTE.md:3, 21): conflitam com o HyperFrames e com a coordenação da `ge-studio-ai`.
- **A instalação automática do Kokoro como caminho principal:** a voz padrão do estúdio é o VoxCPM2. Kokoro fica como plano B local, sem custo.
- **`tools/empacotar.mjs` e `tools/serve.mjs`:** são infraestrutura de distribuição. O `preview/` serve só para olhar os assets.

**Exemplo do pedido "vídeo sobre café"** (*Avaliação*; critério: usar só assets que existem no catálogo e marcar o que falta). Estilo B + E deste kit, tema "como o café chega na sua xícara":
- **Plantação:** fundo `campo`; `arvore_frutifera` com `fruit` vermelho, que vira cereja de café (trees.js:37-58); `homem`/`mulher` andando com `carry` na colheita (clips.js:203-216).
- **Secagem:** `chao` tipo terra e `monte` crescendo (generico.js:185-206), com o servente em `dig` espalhando. O grão "grao" do catálogo é **amarelo** (`#e8c25a`; generico.js:11). Para café torrado, usar `material: 'terra'` (marrom) ou `carvao`; o `monte` não aceita cor livre.
- **Torra:** `fabrica_processo` variante `graos`, com tambor e chama, chaminé e esteira (generico.js:313-385), mais fluxos `fumaca` e `fogo`.
- **Transporte:** `esteira` variante `graos` (generico.js:158-183) e `caminhao_cacamba`.
- **Preparo:** fundo `interior`, a "sala/cozinha" (processos.md:47); `tanque` com `liquido` marrom (generico.js:208-225); fluxos `agua` e `vapor`.
- **Fechamento:** pergunta com opções ("coado ou espresso?") no painel `pergunta`.
- **Falta no catálogo:** xícara, cafeteira, grão de café. Compor com `forma` (cilindro + toro; generico.js:48-79) e avisar a limitação (AGENTE.md:112).

---

## 6. Dados para o seletor

"Pronto para usar?" considera a falta de licença: copiar o código depende de autorização do autor.

| Estilo | Família | Nichos/temas ideais | Gatilho de atenção | Custo (baixo/médio/alto) | Tempo de produção | Motor | Pronto para usar? |
|---|---|---|---|---|---|---|---|
| Explainer 3D low-poly de processo ("Como Funciona 3D") | B + E (+ D) | como é feito/funciona, obra, infraestrutura, indústria, agro, curiosidade técnica; *Avaliação*: café, pão, papel, água tratada | algo se mexe em toda cena (nota ≥ 2,5); pergunta escrita aos 0,2 s; problema → solução; P&B no "erro" | alto | voz ~4× tempo real (29 s para 120 s; voz.json:9); storyboard de 30 cenas por 120 s (o grosso do trabalho, não medido); render "1 a alguns min" para 30 s (README.md:63, não verificado) | Three.js no navegador + puppeteer + ffmpeg | **Não**: portar para HyperFrames (seção 5) e resolver a licença |
| Personagens procedurais + clipes | B | profissões, cotidiano urbano, família | personagem **agindo** (cava, martela, aponta) e boca sincronizada | baixo | pronto | Three.js | parcial: roda em HyperFrames; código sem licença |
| Processo visível (fluxos, rastros, máquinas, etapas, corte) | B + I + E | fabricação, construção, fluidos, energia, cozinha | matéria em movimento; obra "subindo"; vista por dentro | médio | coordenadas por tentativa, com `--quadros` | Three.js | parcial: roda em HyperFrames; corrigir `anim.pos`; sem licença |
| Camada 2D de retenção (legenda palavra a palavra, títulos, ícones, P&B, flash) | D + E | qualquer short narrado e vertical | uma palavra por vez; "pop"; ícone X/V; P&B no problema | baixo | pronto | HTML/CSS | quase: roda em HTML; testar os filtros na captura; comparar com o `hyperframes-registry` |
| Narração + tempo por palavra (Whisper + difflib) | B · D · E (suporte de áudio, não é família visual) | qualquer vídeo narrado | legenda e boca no tempo exato da fala | baixo | ~4× tempo real (Kokoro); o tempo do Whisper não foi medido | Python (faster-whisper) + Node | técnica **sim** (VoxCPM2 + `alinhar.py`); código só com autorização |

---

## 7. Lacunas e dúvidas

**Não verificado (exigiria teste prático):**
1. **Look real.** O material não tem nenhum quadro ou vídeo renderizado (`.gitignore:5`), e o look da Ficha 1 foi inferido do código. Teste: renderizar `--quadros` do exemplo-asfalto na máquina de produção.
2. **Tempo de render.** Não há medida; o README diz "1 a alguns minutos" para 30 s (README.md:63). O render usa `--enable-unsafe-swiftshader` (render.mjs:63): sem GPU no modo sem janela, GTAO + bloom em 1080×1920 podem ficar lentos. *(não verificado)*
3. **Porte para HyperFrames.** Não testado. Falta conferir se a captura inclui os filtros CSS do canvas (player.js:1114-1115) e as camadas HTML, e como entra o áudio.
4. **Voz clonada no alinhador.** A precisão do `alinhar.py` com o VoxCPM2 não foi medida, e a cobertura pode cair com a prosódia diferente. O tamanho de Whisper usado nos exemplos também é desconhecido: `config/voz.json` não vem no pacote (empacotar.mjs:22).
5. **Qualidade do Kokoro em pt-BR:** "deve ser avaliada de ouvido" (README.md:62). Não ouvi os WAV, só li os metadados.
6. **Dependências e Windows.** A versão `puppeteer-core ^25.16.0` (package.json:19) e o funcionamento no Windows não foram testados; não instalei nada.
7. **Fatos dos roteiros.** Não foram conferidos, e o material não traz fonte. Exemplo: "na maioria das casas elas só dividem os cômodos" (exemplo-casa/narracao.txt:1). O `ideia.md` do asfalto é o modelo vazio (exemplo-asfalto/ideia.md:3-19).
8. **Tempo de escrever o storyboard.** É o maior custo do estilo e não foi medido.

**Bug encontrado.** `chavesVec` é chamado e nunca é definido em todo o pack: o grep acha só player.js:962. Mesmo assim:
- `anim.pos` está documentado (storyboard.md:180; RESUMO.md:9);
- o validador aceita o campo (validar.mjs:165);
- usar `anim.pos` daria erro ("chavesVec is not defined") no render.

Os exemplos só usam `oscila` e `gira` (gerar-storyboard.mjs:114, 291; exemplo-asfalto/storyboard.json:1152-1153), por isso o erro não aparece.

**Contradições dentro do material:**

| Assunto | O material diz | Mas... | Evidência |
|---|---|---|---|
| Taxa de fala | 2,6 palavras/s | os exemplos medem 3,02 e 2,89 | roteiro-viral.md:17; AGENTE.md:78; os dois voz.json:4-5 |
| Palavras por legenda | uma palavra por vez | o modelo usa 3, e o exemplo do doc também | AGENTE.md:107; legendas.js:5 × storyboard.minimo.json:8 e storyboard.md:17 |
| Flash | só em corte de capítulo | o exemplo usa em 29 de 30 cortes | storyboard.md:50 × gerar-storyboard.mjs:33-298 |
| Escavadeira | despeja em +X | o código e o asset despejam em −X | processos.md:95 × generico.js:259, 294 |
| Duração da cena | "nunca > 7 s" | o validador só avisa acima de 7,5 s; o exemplo tem 7,4 s | AGENTE.md:99 × validar.mjs:108; gerar-storyboard.mjs:23 |
| Tamanho da frase | no máximo ~15 palavras | o exemplo-padrão tem 7 de 35 acima de 15 (máximo de 18) | roteiro-viral.md:43 |
| Ganchos internos | a cada 8–12 s | no exemplo: 5,6–18,2 s, média de 13,4 s (*Avaliação*; seção 4) | roteiro-viral.md:44 |
| Fontes dos fatos | anotar em `ideia.md` | outro doc manda em `fontes.md` | AGENTE.md:17 × roteiro-viral.md:62 |
| Fundação da casa_obra | 0–0,12 | o código e o CATALOG usam 0–0,1 | construction.js:19 × construction.js:94; CATALOG.md:251 |
| Clipe `think` | mão esquerda no queixo | o código põe a mão direita | CATALOG.md:259 × clips.js:289 |
| Legenda em caixa alta | "em caixa alta" | o padrão é minúscula | legendas.js:1 × legendas.js:6 |
| Altura da legenda | ~66% | 68% | player.css:4 × player.css:13; storyboard.md:27 |
| Limite de elementos | o validador manda pôr poucos | o "padrão de qualidade" gera o próprio aviso: 20 contra 15 | README.md:34 × validar.mjs:258 |

**Licença.** Não há licença: `package.json:4` diz `"private": true`, não há campo `license` nem arquivo LICENSE, e o grep por licença e copyright não achou nada. Antes de copiar código para a skill, perguntar ao autor (WillianIA).

**Dependências externas, mesmo grátis.**
- O Kokoro baixa do GitHub `thewh1teagle/kokoro-onnx` (instalar.mjs:11).
- O Whisper baixa do HuggingFace (instalar.mjs:27, 89).
- Se essas fontes saírem do ar, a voz local do kit para. O estúdio usa VoxCPM2, então o risco fica só no `alinhar.py`, que depende do download do Whisper.

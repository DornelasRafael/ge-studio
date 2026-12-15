# 04 · Kit "shorts-animados-3d" (Fabiano Carvalho), estilo Ricks Clips

Agente 04 · estudo de técnicas de animação · 01/12/2026 · relatório no formato de `MODELO-RELATORIO.md`.

**Como ler as provas (`arquivo:linha`)**
- Caminhos sem prefixo são relativos à raiz do kit:
  `%USERPROFILE%\Downloads\estudos\Shorts aula fabiano\shorts-animados-3d\`.
  Exemplo: `REGRAS.md:30`, `motor/web/visual.js:10`, `scripts/medir.py:61`.
- `ANALISE.md` é a análise e a transcrição do vídeo, fora do inventário:
  `%USERPROFILE%\Downloads\estudos\Shorts Animados Virais com o Claude - Fabiano Carvalho - ANALISE.md`.
- `HF:<arquivo>` é o contexto do estúdio, não material do kit:
  `%USERPROFILE%\.claude\skills\hyperframes\references\<arquivo>`. Usei o `runtimes.md` e o `path-tracing.md`.
- Imagens são citadas pelo nome, sem linha: `referencia-visual/ponte-final-16s.jpg`.
- `motor/web/historia.js` e `exemplos/ponte-1831/historia.js` são **idênticos byte a byte** (sha256 `0dd29550c156…`, conferido com
  `sha256sum` e `cmp`). Cito as linhas pelo exemplo, e elas valem para os dois.
- **Avaliação:** marca conta ou julgamento meu, sempre com o critério e as linhas em que se apoia.
- **(não verificado):** marca o que não tem prova no material ou exigiria um render de teste. Nada do kit foi executado
  (regra de somente leitura).

---

## 0. Resumo executivo

**O que é:** a skill gratuita `shorts-animados-3d` (Fabiano Carvalho). Faz shorts de 1080×1920 a 30 fps no estilo "personagens 2D
chapados num mundo 3D com nanquim" (família A, ref. Ricks Clips), em código Three.js, renderizados quadro a quadro e medidos contra
20 shorts (`SKILL.md:3`; `REGRAS.md:3`). **O melhor:** cada regra tem um número e um botão no código, e o motor (função de t) porta
fácil para o HyperFrames (`main.js:3`). **As 5 lições mais valiosas:**
1. **Roteiro medido** (`REGRAS.md:11-17`): paradoxo de 10 a 16 palavras falado no quadro 0, escalada com piada, "Sabe por quê?" com
   a luz virando azul-noite, fecho irônico, 3,8 p/s (a ponte deu 3,785 p/s e maior pausa de 0,151 s; conta com awk).
2. **Câmera que nunca para** (`camera.js:8-9`, `:16`; `REGRAS.md:49-50`): smoothstep entre chaves, deriva de 0,8 m/s e órbita de
   0,07 rad/s; medir com fluxo óptico, porque a correlação de fase diz "parada" em 25% dos quadros.
3. **"Premium" em números** (`REGRAS.md:30-36`; `visual.js:8-11`; `personagens.js:8-10`): saturação 0,44, menos de 0,2% dos pixels
   abaixo de luma 16, nanquim azul-marinho em ~44% das bordas, fundo a ~15% da nitidez, 4,1 a 4,2 cabeças, membro de 0,053.
4. **Defeito a consertar antes de usar** (`visual.js:109-111`; `personagens.js:168`): o personagem fica fora do passe de
   profundidade, e o desfoque e as linhas do mundo o atravessam (imagens finais de 9, 14 e 16 s e casacas aos 8 s; anexo 2.1.E).
5. **No estúdio** (anexos 2.1.C e 2.1.D; `HF:runtimes.md:24`): VoxCPM2 + Whisper local no lugar do ElevenLabs (`narrar.py:55`),
   efeitos locais, render pelo `hf-seek` e tempos dos planos a partir das palavras (hoje fixos: `historia.js:19`, `:113`).

---

## 1. Inventário de leitura (obrigatório)

Os 53 arquivos do inventário (`inventario/agente-04.txt`) foram lidos. Bytes conferidos com `find -printf %s`: os 53 batem com o
inventário.

| Arquivo | Bytes | Como foi lido | O que tem (1 linha) |
|---|---|---|---|
| `PROMPTS.md` | 2237 | inteiro | Pedidos prontos: configurar, short do zero, teste de 5 s, aprovar com/sem ElevenLabs, estudar referência, "premium", 6 ajustes |
| `README.md` | 3456 | inteiro | Instalação (Node 22+, Python 3.10+, ffmpeg, Chrome), uso, conteúdo e testes feitos (Windows 11 + NVIDIA) |
| `REGRAS.md` | 4727 | inteiro | Livro de regras medido em 20 shorts: roteiro, narração/legenda, visual, personagens, câmera, processo |
| `SKILL.md` | 9758 | inteiro | Processo em 9 passos com comandos, contrato do `historia.js`, checklist de quadros parados, regras gerais |
| `exemplos/casacas-verdes/historia.js` | 3661 | inteiro | Short de 11 s: campo com morros, coluna vermelha (`novoTipo('casaca')`), atiradores verdes nas moitas, 2 planos |
| `exemplos/casacas-verdes/narracao.palavras.json` | 1762 | inteiro (o pedido permitia esquema + amostra; li tudo porque é pequeno e medi com awk) | 38 palavras `{w,s,e}` de 0 a 10,077 s |
| `exemplos/casacas-verdes/roteiro.txt` | 210 | inteiro | Roteiro de 38 palavras com "Sabe por quê?" |
| `exemplos/ponte-1831/efeitos.json` | 324 | inteiro | 5 efeitos `{arquivo, em, vol, corte}`: marcha, estalo, queda, balanço, rio |
| `exemplos/ponte-1831/historia.js` | 13912 | inteiro | O short da ponte (48 s): mundo, 97 placas de elenco, 7 planos, física do balanço e da queda, noite |
| `exemplos/ponte-1831/narracao.palavras.json` | 8502 | inteiro (mesmo motivo do outro JSON) | 177 palavras `{w,s,e}` de 0 a 46,765 s |
| `exemplos/ponte-1831/pedidos.md` | 1895 | inteiro | Os 8 pedidos da rodada real, na ordem |
| `exemplos/ponte-1831/roteiro.txt` | 1004 | inteiro | Roteiro de 177 palavras (ponte de Broughton, 1831) |
| `motor/package.json` | 287 | inteiro | Dependências do motor: `three` 0.187.0 e `puppeteer-core` 25.18.0 |
| `motor/remotion/LEIA.md` | 965 | inteiro | Como renderizar pelo Remotion (áudio em `public/`, comando com `--gl=angle`) |
| `motor/remotion/package.json` | 323 | inteiro | `remotion` e `@remotion/cli` 4.0.544, `react` 18.3.1, `three` 0.187.0 |
| `motor/remotion/remotion.config.js` | 351 | inteiro | Ajuste do webpack para achar `three` |
| `motor/remotion/src/Root.jsx` | 414 | inteiro | Composição de 1080×1920 a 30 fps com duração `DUR × 30` |
| `motor/remotion/src/Short.jsx` | 1401 | inteiro | O motor dentro do Remotion: `desenhar(frame)` e `<Audio>` |
| `motor/remotion/src/index.js` | 96 | inteiro | `registerRoot(Root)` |
| `motor/render.mjs` | 4482 | inteiro | Servidor local, Puppeteer com o Chrome, ffmpeg (H.264 CRF 17) e modo de quadros parados |
| `motor/web/camera.js` | 2017 | inteiro | Planos com chaves, curva smoothstep, deriva de 0,8 m/s e órbita de 0,07 rad/s |
| `motor/web/historia.js` | 13912 | inteiro (idêntico byte a byte ao exemplo da ponte) | A história "ativa" do motor: cópia da ponte |
| `motor/web/index.html` | 338 | inteiro | Página com `canvas#saida` e importmap de `three` |
| `motor/web/main.js` | 3003 | inteiro | O laço: câmera, luz, `atualizar(t)`, pós-processo, legenda e `window.quadro(n)` |
| `motor/web/pecas.js` | 13455 | inteiro | Modelos 3D em código (terreno com rio, casa, árvore, ponte pênsil, balanço, céu, nuvens…) e materiais |
| `motor/web/personagens.js` | 12311 | inteiro | Elenco desenhado em canvas: `PROP`, 8 rostos, 7 tipos, 6 poses, `placa`/`vestir`/`olharCamera` |
| `motor/web/texturas.js` | 5467 | inteiro | Texturas pintadas por código e gerador aleatório com semente (Park–Miller) |
| `motor/web/visual.js` | 7418 | inteiro | `VIS`, luz de dia e de noite, shader de nanquim + desfoque + saturação + piso de preto, legenda |
| `referencia-visual/comparacao-v1-x-final.png` | 130411 | binário: olhei a imagem | Barras: diferença da v1 e da final contra os 20 shorts em 11 medidas (detalhe na Ficha 4) |
| `referencia-visual/elenco-8-personagens-8-rostos.jpg` | 564393 | binário: olhei a imagem | Grade 8×8, fundo azul-claro. Linhas: soldado verde, soldado vermelho, oficial, mulher, homem, feirante, pai, criança. Colunas: os 8 rostos |
| `referencia-visual/ponte-final-14s-depois-da-correcao.jpg` | 140094 | binário: olhei a imagem | Final em 14 s, legenda "das". Tropa no tabuleiro, fundo pouco desfocado. Personagens **borrados e com fantasmas**: só as pernas ficam nítidas |
| `referencia-visual/ponte-final-16s.jpg` | 132191 | binário: olhei a imagem | Legenda "acharam". Oficial rindo em close. **Linhas do mundo cruzam o rosto dele**, a corrente escura fica na frente da câmera e as cabeças estão borradas |
| `referencia-visual/ponte-final-24s.jpg` | 171721 | binário: olhei a imagem | Legenda "rio". A ponta da ponte inclinada no rio, respingos em discos brancos de 10 lados, a torre tombando, cerca, mulher chocada cortada na borda |
| `referencia-visual/ponte-final-2s.jpg` | 152441 | binário: olhei a imagem | Legenda "de". Plano aberto e alto: ponte pênsil, casas coloridas, rio azul com pinceladas brancas, sombra azul da ponte, tropa pequena |
| `referencia-visual/ponte-final-30s.jpg` | 133746 | binário: olhei a imagem | Legenda "exatamente". Noite azul, criança no balanço, janelas acesas. Os postes do balanço mostram o veio da madeira em zigue-zague |
| `referencia-visual/ponte-final-37s.jpg` | 58332 | binário: olhei a imagem | Legenda "ninguém". Noite, soldados sentados no rio com rostos nervoso, tonto e chocado, tabuleiro caído ao fundo |
| `referencia-visual/ponte-final-44s.jpg` | 158654 | binário: olhei a imagem | Legenda "piada:". De volta ao dia. Tabuleiro com veios e vãos escuros, sombra longa das correntes, tropa ao fundo como fantasmas |
| `referencia-visual/ponte-final-9s.jpg` | 94460 | binário: olhei a imagem | Legenda "tropa". Câmera baixa sobre o rio, ponte de lado, **tropa quase transparente contra o céu** |
| `referencia-visual/ponte-v1-14s-antes-da-correcao.jpg` | 263595 | binário: olhei a imagem | v1 em 14 s, legenda "das". Tudo nítido, membros grossos, corpo curto, nanquim fino. Linhas da grade cortam os rostos |
| `referencia-visual/teste-blender-entregador.png` | 1805869 | binário: olhei a imagem | Render do teste no Blender: prédios em caixas com contorno preto grosso, paredes com brilho especular, vaso na sacada, cabeça-ovo do entregador cortada embaixo |
| `referencia-visual/teste-casacas-verdes-2s.jpg` | 103649 | binário: olhei a imagem | Legenda "casaco". Coluna vermelha no campo com sombras longas, pinheiro e morro desfocados, flores na frente, cabeças borradas |
| `referencia-visual/teste-casacas-verdes-8s.jpg` | 73379 | binário: olhei a imagem | Legenda "mato,". Atirador verde atrás da moita: **corpo nítido e cabeça borrada** (a prova mais clara do defeito do desfoque) |
| `scripts/blender/blender_print_janela.py` | 1185 | inteiro | Abre um `.blend`, mostra a câmera com sombreamento renderizado, tira um print e fecha |
| `scripts/blender/teste5s_assets.py` | 3432 | inteiro | Desenha com PIL o entregador (512×1024) e a nuvem (1024×512) em PNG transparente |
| `scripts/blender/teste5s_blender.py` | 9546 | inteiro | Monta e renderiza o teste de 5 s no Blender (EEVEE, contorno por casca invertida, 3 avanços de câmera) |
| `scripts/comparar.py` | 15746 | inteiro | Compara com a referência em 8 frentes; cada frente grava `numeros.json` e `grafico.png` |
| `scripts/folha.py` | 701 | inteiro | Folha de contato com Pillow |
| `scripts/legenda_sem_voz.py` | 1917 | inteiro | Gera o `palavras.json` a 3,8 palavras/s, sem voz |
| `scripts/medir.py` | 7626 | inteiro | Mede um vídeo quadro a quadro com OpenCV: cor, preto, nanquim, nitidez, cortes, fluxo óptico |
| `scripts/mixar.py` | 1630 | inteiro | ffmpeg: voz + efeitos + `loudnorm` a −13 LUFS |
| `scripts/narrar.py` | 2836 | inteiro | ElevenLabs TTS com tempo por caractere, agrupado em palavras |
| `scripts/roteiro.py` | 3601 | inteiro | Fórmula do roteiro a partir de legendas VTT: palavras/s, "you see", gancho, fecho |
| `scripts/sfx.py` | 875 | inteiro | Efeito sonoro pelo ElevenLabs (`sound-generation`) |

Fora do inventário, também li:
- `ANALISE.md` (31.766 bytes), inteiro: é o contexto obrigatório;
- `HF:runtimes.md`, para julgar o porte para o HyperFrames.

**Não há no kit:**
- áudio (`narracao.mp3` e os `sfx/*.mp3` citados em `efeitos.json`);
- MP4 de exemplo;
- as medidas da referência (`medidas-ref.json`, `STYLE_BIBLE.md`);
- arquivo de licença.

---

## 2. Fichas de técnica/estilo

As fichas seguem o modelo `#### Ficha:`. No texto, "Ficha 1" a "Ficha 4" correspondem às marcas F1 a F4 nos títulos.

O material tem **um estilo principal**, a Ficha 1. Os outros 3 itens são:
- a variante abandonada no Blender (Ficha 2);
- duas técnicas que servem a qualquer estilo: a legenda (Ficha 3) e o QA por medição (Ficha 4).

#### Ficha: Shorts "2D no mundo 3D" com nanquim, motor Three.js do kit (F1)

**Família e fonte**
- Família: **A**, com a legenda da família D.
- Fonte: `motor/web/*`, `motor/render.mjs`, `exemplos/*`, `REGRAS.md` e `SKILL.md`.

**Como reconhecer**
- **Personagens de papel.** São placas 2D sempre viradas para a câmera (`motor/web/personagens.js:157-183`):
  - cabeça branca quase redonda, contorno grosso;
  - corpo de "feijão", braços e pernas de palito (`personagens.js:98-145`);
  - pegam a luz do sol e fazem sombra no chão (`personagens.js:163-166`).
- **Mundo 3D de verdade montado em código** (casas, ponte pênsil, árvores, rio, balanço). As texturas parecem pintadas: veio de
  madeira, vão escuro entre tábuas, pincelada na grama e na água (`motor/web/texturas.js:16-93`).
- **Nanquim azul-marinho** nas bordas do mundo, que some com a distância (`motor/web/visual.js:8`, `:53-68`).
- **Cor e luz:** fundo desfocado, cor saturada, nenhum preto puro, sombra azul, luz quente que vira azul-noite no "Sabe por quê?"
  (`REGRAS.md:30-36`).
- **Câmera e legenda:** a câmera nunca para e viaja até o próximo momento. A legenda mostra uma palavra branca e grossa a 74% da
  altura (`REGRAS.md:23`, `:48-50`).

**Motor e HyperFrames**
- **Motor:** Three.js 0.187.0 numa página web (`motor/package.json:8`). Renderiza quadro a quadro de dois jeitos:
  - pelo Chrome via Puppeteer + ffmpeg (`motor/render.mjs:1-3`);
  - ou pelo Remotion 4.0.544 (`motor/remotion/package.json:8-9`).
- **HyperFrames: dá para portar com pouca mudança** (anexo 2.1.C).
  - O motor já é "tudo função do tempo" (`motor/web/main.js:3`; `SKILL.md:75-76`).
  - Ele expõe `criarMotor(canvas, palavras).desenhar(n)` (`main.js:13`, `:34`, `:47`).
  - Basta chamar `desenhar(tempo × 30)` no evento `hf-seek` (`HF:runtimes.md:24`, `:54-69`).
  - Ficam de fora só o invólucro `motor/remotion/*` e o `render.mjs`.

**Pipeline do pedido ao MP4, como o kit manda** (`SKILL.md:20-119`)
0. **Uma vez** (`SKILL.md:20-28`):
   - conferir `node -v` (22+), `python --version` (3.10+), `ffmpeg -version` e o Chrome;
   - `cd motor && npm install`;
   - `pip install numpy opencv-python pillow matplotlib`;
   - chave do ElevenLabs em `~/.elevenlabs.env`.
1. **História e fatos** (`SKILL.md:30-38`):
   - com só o tema, propor 2 ou 3 histórias reais com paradoxo forte;
   - trocar se o canal de referência já contou a história;
   - conferir cada fato em fonte primária; número sem prova sai do texto ("uns setenta");
   - trabalhar na pasta `trabalho/<slug>/`.
2. **Roteiro na fórmula** (`REGRAS.md:9-19`; `SKILL.md:40-42`):
   - palavras = segundos × 3,8 (45 s ≈ 170 palavras);
   - salvar em `trabalho/<slug>/roteiro.txt`;
   - **mostrar à pessoa**.
3. **Narração e tempo por palavra** (`SKILL.md:44-55`):
   - comando: `python scripts/narrar.py trabalho/<slug>/roteiro.txt <voice_id> trabalho/<slug>/narracao --speed 1.0`;
   - saem `narracao.mp3` e `narracao.palavras.json`;
   - mudar `--speed` se ficar fora de 3,4 a 4,1 palavras/s;
   - sem ElevenLabs: `python scripts/legenda_sem_voz.py trabalho/<slug>/roteiro.txt trabalho/<slug>/narracao` (sai só o JSON e o
     vídeo fica mudo).
4. **Teste rápido de 5 s** (`SKILL.md:57-59`): um personagem, um cenário e um avanço de câmera, com `DUR = 5`. Ou no Blender.
5. **Mundo, elenco e planos** (`SKILL.md:61-78`): `cp -r motor/web trabalho/<slug>/web` e editar **só** o `historia.js`. O
   contrato está no anexo 2.1.A.
6. **Quadros parados antes do render** (`SKILL.md:80-87`):
   - `cd motor && node render.mjs ../trabalho/<slug>/web x --palavras ../trabalho/<slug>/narracao.palavras.json --stills 0,90,180,300 ../trabalho/<slug>/stills`;
   - `python scripts/folha.py trabalho/<slug>/folha.jpg 8 200 trabalho/<slug>/stills/*.png`;
   - abrir a folha e procurar os erros da lista: um quadro por plano e um em cada transição.
7. **Render e mixagem** (`SKILL.md:89-95`):
   - `node render.mjs ../trabalho/<slug>/web ../trabalho/<slug>/mudo.mp4 --palavras ../trabalho/<slug>/narracao.palavras.json`;
   - `python scripts/mixar.py trabalho/<slug>/mudo.mp4 trabalho/<slug>/narracao.mp3 trabalho/<slug>/<slug>-v1.mp4 [--efeitos efeitos.json]`;
   - os efeitos vêm do `scripts/sfx.py`.
8. **Comparar e corrigir** (`SKILL.md:97-116`; Ficha 4):
   - medir a referência e a v1 em 360×640 com `medir.py` e `roteiro.py`;
   - rodar as 8 frentes do `comparar.py` em paralelo;
   - corrigir com **uma frente dona de cada arquivo**;
   - conferir os quadros parados, renderizar a final e medir de novo;
   - mostrar a tabela v1 × final × referência.
9. **Entregar** (`SKILL.md:118-119`): MP4 final, folha de contato, roteiro, lista de fatos conferidos e tabela da comparação.
   Dizer o que não bateu.

**Ferramentas e dependências**

| Peça | Versão / como instalar | Windows | Prova |
|---|---|---|---|
| Node.js | 22+ | ok (testado no Windows 11) | `SKILL.md:21`; `README.md:14`, `:48` |
| three | 0.187.0, `cd motor && npm install` (6 s numa cópia limpa) | ok | `motor/package.json:8`; `README.md:49` |
| puppeteer-core | 25.18.0, mesmo `npm install` | ok | `motor/package.json:9` |
| Google Chrome instalado | caminhos padrão do Windows já no código, ou a variável `CHROME` | ok; usa `--use-angle=d3d11` no Windows | `render.mjs:26-31` |
| ffmpeg e ffprobe | no PATH | ok | `SKILL.md:21`; `render.mjs:46`; `mixar.py:17` |
| Python | 3.10+ | ok | `SKILL.md:21` |
| numpy, opencv-python, pillow, matplotlib | sem versão fixada, via `pip install` | ok | `SKILL.md:23` |
| Remotion (opcional) | 4.0.544 + react 18.3.1, `npm install` em 18 s | ok, com `--browser-executable` do Chrome | `motor/remotion/package.json:8-12`; `motor/remotion/LEIA.md:10-13`; `README.md:52` |
| Blender (opcional, só o teste de 5 s) | sem versão fixada; o código trata EEVEE / EEVEE Next e o Blender 5 | (não verificado) | `scripts/blender/teste5s_blender.py:23-28`, `:81` |
| ElevenLabs | API; uso comercial só nos planos pagos | n/a | `SKILL.md:24-27` |
| Fonte da legenda | "Arial Black" / "Segoe UI Black" (fonte do sistema) | Avaliação: as duas vêm no Windows | `visual.js:121` |

Notas de Windows:
- O `SKILL.md` usa sintaxe de bash: `cp -r` e `for … & … wait` (`SKILL.md:64`, `:107-109`). No Windows, rode no Git Bash ou
  reescreva em PowerShell.
- Caminho com espaço e acento funciona (`render.mjs:15-16`; `README.md:51`).
- Mac e Linux não foram testados (`README.md:53`).

**LOCAL_GPT: o que é pago ou nuvem → substituto local**
- **Narração ElevenLabs** (`scripts/narrar.py:55`; licença comercial só paga: `SKILL.md:26-27`, `README.md:23-24`) → voz clonada
  no **VoiceStudio (VoxCPM2)** + tempo por palavra com alinhamento local (anexo 2.1.D).
- **Efeitos ElevenLabs** `sound-generation` (`scripts/sfx.py:13`) → **biblioteca local** de efeitos ou som sintetizado por código.
  O `efeitos.json` continua igual.
- **Shorts de referência baixados do YouTube** (`PROMPTS.md:20-21`) não são pagos, mas são material de terceiro.
  - O kit já limita o uso: "só pra estudo e medição; nunca entra no short" (`SKILL.md:123`).
  - Avaliação: no estúdio, usar só para medir e nunca guardar no projeto.
- **Imagens:** nenhuma é gerada. Elenco e mundo saem do código (`SKILL.md:122`), então a ponte com o ChatGPT (`cine-studio-ai`) não
  é necessária neste estilo.

**Regras medidas (números)**

Meta = o que a referência mediu. "No código" = o botão que ajusta e o valor que o kit usa. A coluna do vídeo serve para comparar
(seção 4.2).

| Item | Meta (`REGRAS.md`) | No código (botão = valor) | No vídeo (`ANALISE.md`) | Prova |
|---|---|---|---|---|
| Gancho | 1ª frase = paradoxo dito como fato, 10 a 16 palavras; a fala começa no quadro 0 | ponte: 14 palavras até 3,541 s, 1ª palavra em 0,0 s; casacas: 16 palavras. **Avaliação:** contei com awk no `narracao.palavras.json` | paradoxo na 1ª frase, sem introdução | `REGRAS.md:11`; `ANALISE.md:105` |
| Virada | "Sabe por quê?" em 16 de 20; logo depois do gancho ou entre 65% e 88% | ponte: "Sabe" em 25,495 s = **54,5%** da fala, fora da faixa da própria regra (**Avaliação:** 25,495 / 46,765) | 14 de 20 (na fala) | `REGRAS.md:14`; `ANALISE.md:108`, `:253` |
| Ritmo | 3,8 palavras/s (3,3 a 4,1), ~230 por minuto, maior pausa 0,8 s | ajustar `--speed` se passar de 4,1 ou ficar abaixo de 3,4. **Avaliação:** ponte 177 palavras / 46,765 s = **3,785** p/s, maior pausa **0,151 s**; casacas 38 / 10,077 s = 3,771 p/s | 3,78 (3,32 a 4,13) | `REGRAS.md:17`; `SKILL.md:48`; `ANALISE.md:111` |
| Duração | 45 a 78 s | ponte `DUR = 48.0`; casacas `DUR = 11.0` | 55 a 78 s (mediana 61,7) | `REGRAS.md:18`; `exemplos/ponte-1831/historia.js:114`; `exemplos/casacas-verdes/historia.js:10`; `ANALISE.md:113` |
| Legenda | uma palavra, branca, grossa, contorno escuro, no centro, a 74% da altura, com pulinho de 0,08 s | `legendaPx = 74`, "Arial Black" peso 900, contorno de 0,2 × 74 = 14,8 px em `#111018`, escala de 1,12 → 1 em 0,08 s, y = 0,74 × altura | ~75%, "minúscula", às vezes 2 ou 3 palavras | `REGRAS.md:23-24`; `visual.js:13`, `:117-127`; `ANALISE.md:141` |
| Saturação | média 0,44 (S do HSV) | `VIS.saturacao = 0.96` é **multiplicador** no shader, não a meta (v1 mediu 0,53; correção 1, 0,41) | ~0,44 | `REGRAS.md:30`; `visual.js:10`, `:81-82`; `scripts/medir.py:61` |
| Preto | menos de 0,2% dos pixels abaixo de luma 16; os 2% mais escuros em luma ~31 | `VIS.pisoPreto = 0.012` (luz linear), aplicado como `c = piso + c·(1−piso)`. **Avaliação:** 0,012 linear ≈ 0,112 sRGB ≈ luma 28,6 | "só 0,2% abaixo de 16" | `REGRAS.md:31`; `visual.js:11`, `:83`; `ANALISE.md:154` |
| Brilho e contraste | luma média ~115/255, desvio ~50 | sol de dia `#ffe0b0` 3,3 → de noite `#a9c2ff` 1,5; hemisfério 1,6 → 2,0 | ~115, contraste alto | `REGRAS.md:32`; `visual.js:34-35` |
| Sombra | azul fria (matiz ~244°), luz quente | `VIS.sombraCor = '#5f8cf2'` (céu do hemisfério), chão `#6b5a40` | sombra **roxa** no pôr do sol | `REGRAS.md:34`; `visual.js:12`, `:24`; `ANALISE.md:156` |
| Luz que conta a história | quente na preparação, azul-noite profundo quando começa a explicação | ponte: `noite` vai de 0 a 1 entre 25,3 e 26,1 s (24 quadros); o "Sabe" começa em 25,495 s; volta seca ao dia em 40,75 s. Casacas: sobe até 0,55 entre 4,5 e 5,3 s | igual | `REGRAS.md:33`; `historia.js:113`, `:216`; `exemplos/casacas-verdes/historia.js:61` |
| Nanquim | linha escura em ~44% das bordas, sumindo com a distância | cor `#2a2246`, força 1,0, raio 1,3 px. Borda por salto relativo de profundidade (0,045 a 0,11) ou por normal (0,32 a 0,70). Some entre 30 e 90 m, até 10% | "~3 de cada 4 bordas" | `REGRAS.md:35`; `visual.js:6-8`, `:53-68`; `ANALISE.md:148` |
| Profundidade | fundo com ~15% da nitidez do centro; fundo desfocado em ~70% dos quadros | `VIS.desfoque = 1.0`. CoC = clamp(max(rel, −0,35·rel)·1,3; 0; 1), com rel = (d − foco)/foco. 16 amostras em espiral (ângulo áureo), raio máximo ≈ 10 px. **Avaliação:** atrás do foco o borrão é total a partir de 1,77× a distância de foco; na frente chega no máximo a 45% | "fundo desfocado" | `REGRAS.md:36`; `visual.js:9`, `:72-79` |
| Textura | nada liso | grama 512² com 2.600 traços; madeira com 8 tábuas e vão de 4 px em `#2a1608`; água com 160 pinceladas | veios e escuro entre tábuas | `REGRAS.md:37`; `texturas.js:16-93` |
| Céu e nuvens | nuvens chapadas contra céu em degradê | 7 nuvens de 36×18 m num anel de raio 170 m, a 55–83 m de altura; céu numa esfera de 400 m, de `#2f7fe0` a `#bfe3ff` | "nuvens chapadas" | `REGRAS.md:38`; `pecas.js:188-225` |
| Altura do personagem | 4,2 cabeças | `PROP.alturaCabecas = 4.1` (v1: 3,0) | **~3,5 cabeças** | `REGRAS.md:42`; `personagens.js:9`; `ANALISE.md:145`, `:290` |
| Cabeça | quase redonda (altura/largura 1,04), contorno grosso | `cabecaA = 1.04`; `cabecaL = 0.42` da largura da placa; contorno de 0,06 da cabeça | a cabeça "ovo" era leitura errada | `REGRAS.md:42`; `personagens.js:7-11`; `ANALISE.md:187` |
| Braço e perna | 0,053 da largura da cabeça | `membro 0.024 × 2,2 = 0,053` (v1: 0,121) | "5× mais grossos" | `REGRAS.md:43`; `personagens.js:10`, `:110`; `ANALISE.md:290` |
| Marcha | a pose alterna a cada passo, 2 passos/s | `fase = t × 2`; pulinho de \|sin(π·fase)\| × 0,06 m; tropa a 0,75 m/s, com 1,1 m entre fileiras | n/a | `REGRAS.md:44-45`; `historia.js:14`, `:116`, `:168-170` |
| Câmera em movimento | nunca parada: mexe em ~96% dos quadros, a ~3,5 px por quadro (1080×1920) | deriva de 0,8 m/s (no máximo 25% da distância ao alvo) e órbita de 0,07 rad/s, com o sentido alternando por plano | "~65% dos quadros" | `REGRAS.md:49-50`; `camera.js:8-9`, `:29-32`; `ANALISE.md:163` |
| Rampa da câmera | ~15 quadros do começo ao pico de velocidade | smoothstep entre chaves, com pico no meio do intervalo. **Avaliação:** nos 16 trechos da ponte a rampa vai de 10,5 a 136,5 quadros, **mediana ~33** (metade do intervalo × 30) | "~23 quadros por deslocamento"; a v1 pulava em 3 | `REGRAS.md:51`; `camera.js:16`, `:22-27`; `historia.js:20-51`; `ANALISE.md:162`, `:180` |
| Cortes | corte seco só com troca de lugar ou de tempo; mediana de 6 por short, contando troca brusca de luz | ponte: 3 cortes planejados (26,2 s, 35,3 s e 40,75 s) e mais um salto calculado em 8,6 s (anexo 2.1.A) | "12 de 20 com 1 corte ou nenhum" | `REGRAS.md:52`; `historia.js:40-48`; `ANALISE.md:160` |
| Plano × palavra | os tempos dos planos batem nas palavras | **Avaliação:** na ponte, cada plano começa de 0,04 a 0,06 s (1 a 2 quadros) antes da 1ª palavra da frase (8,6 → "A" 8,638; 14,4 → "Qualquer" 14,454; 26,2 → "Toda" 26,238; 40,75 → "Depois" 40,809) | n/a | `historia.js:19-51`; `exemplos/ponte-1831/narracao.palavras.json` |
| Lente | n/a | FOV de 36° a 52° na ponte e de 36° a 46° em casacas | n/a | `historia.js:22-50`; `exemplos/casacas-verdes/historia.js:17-22` |
| Saída | 1080×1920, 30 fps, H.264, −13 a −14 LUFS | `libx264 -preset medium -crf 17 -pix_fmt yuv420p`; quadro intermediário em JPEG com qualidade 0,93; mixagem com `loudnorm I=-13 TP=-1 LRA=7` | 1080×1920, 30 fps | `SKILL.md:94`; `render.mjs:46`; `main.js:56`; `scripts/mixar.py:28` |
| Sombras projetadas | n/a | sol com mapa de 4096², área de ±60 m, PCF, bias −0,0004; o mapa acompanha a câmera (0,3 × a posição) | sombra "de verdade" | `visual.js:18-22`; `main.js:39-40`; `ANALISE.md:144` |

**Roteiro: fórmula e ganchos** (`REGRAS.md:9-19`)

| Parte | Regra |
|---|---|
| Gancho | Paradoxo dito como fato, sem introdução, com 10 a 16 palavras e a fala começando no quadro 0 (`:11`) |
| Cenário | 1 ou 2 frases com data, lugar e gente comum, com um detalhe concreto (`:12`) |
| Escalada | 3 a 6 batidas que pioram a situação, com 1 ou 2 piadas de exagero, do tipo "qualquer um ia parar, mas…" (`:13`) |
| Virada | "**Sabe por quê?**" (`:14`) |
| Explicação | O mecanismo real e uma comparação do dia a dia (`:15`) |
| Fecho | Ironia nas 1 ou 2 últimas frases ("Por sorte… Por azar…"); a última frase vira a história (`:16`) |
| Fatos | Todo número vem de fonte primária. Sem prova, o número sai: "uns setenta", "o rio estava baixo" (`:19`) |

- **Ganchos do canal de referência** (`REGRAS.md:11`; `ANALISE.md:115-119`):
  - "Enterraram um homem vivo com um sino amarrado no dedo."
  - "Ele apostou as economias da vida inteira no cavalo mais lento da corrida."
  - "Um cavaleiro pagou um padre para perdoar um crime que ele ainda não tinha cometido."
  - "Tem um botão no meio da cidade e ninguém pode apertar."
- **O exemplo inteiro** (ponte, 177 palavras) está em `exemplos/ponte-1831/roteiro.txt:1`. As batidas:
  1. Gancho: "Uns setenta soldados derrubaram uma ponte de ferro só de andar em cima dela."
  2. Cenário: 1831, Manchester, Broughton.
  3. Escalada com a piada "Qualquer um ia parar, mas eles acharam graça".
  4. "Sabe por quê?"
  5. Explicação: ressonância, "igual dar impulso num balanço de parquinho".
  6. Fecho duplo: "Por sorte, o rio estava baixo… Por azar, o rio estava baixo".
  7. A última frase vira a história: "todo mundo sai do passo".
- **Regra de texto:** sem travessão, e número só com fonte (`SKILL.md:124`).

**Áudio: música, efeitos e mixagem**
- **Música: nenhuma.**
  - O `mixar.py` não tem entrada de música, só voz e efeitos (`scripts/mixar.py:15-30`).
  - O vídeo diz "sem música por cima da fala" (`ANALISE.md:140`).
- **Voz:** masculina, de narrador, firme (`REGRAS.md:22`).
  - Modelo `eleven_multilingual_v2`, com stability 0,42, similarity 0,8, style 0,25, speaker boost e speed 1,0
    (`scripts/narrar.py:52-54`).
  - Saída em MP3 de 44,1 kHz a 128 kbps (`narrar.py:55`).
- **Efeitos:** "efeito só onde algo acontece" (`SKILL.md:95`).
  - Formato de cada item: `{arquivo, em, vol, corte}` (`scripts/mixar.py:4`).
  - Os efeitos da ponte (`exemplos/ponte-1831/efeitos.json:2-6`):

| Efeito | Entra (s) | Volume | Em dB (Avaliação: 20·log10) | Corte | Casa com |
|---|---|---|---|---|---|
| marcha | 8,7 | 0,32 | −9,9 | 13,6 s (até 22,3) | o parafuso estoura em `T_ESTOURO = 22.3` (`historia.js:113`) |
| estalo | 22,25 | 0,9 | −0,9 | n/a | 50 ms antes do estouro |
| queda | 23,05 | 0,8 | −1,9 | n/a | a queda, entre 22,6 e 23,5 s |
| balanço | 26,2 | 0,35 | −9,1 | 9 s (até 35,2) | o plano "sabe por quê: o balanço", de 26,2 a 35,3 s |
| rio | 35,3 | 0,4 | −8,0 | 5,4 s (até 40,7) | o plano "por sorte, por azar", de 35,3 a 40,75 s |

- **Mixagem** (`scripts/mixar.py:19-30`):
  - a narração ganha silêncio até a duração do vídeo (`apad`);
  - cada efeito é cortado em `corte`, com fade-out de 0,5 s, volume linear e atraso (`adelay`);
  - `amix` sem normalizar, depois `loudnorm` I = −13 LUFS (padrão), TP = −1,0 dBTP e LRA = 7;
  - AAC a 192 kbps, vídeo copiado sem recompressão.
- **Meta:** −13 a −14 LUFS (`SKILL.md:94`).
- **Avaliação:** o `loudnorm` roda numa passada só, sem medir antes, e pode errar o alvo em cerca de 1 LU (não verificado). No
  estúdio, use duas passadas.

**QA automático**
- **Quadros parados:** `render.mjs --stills` gera os PNGs, o `folha.py` monta a folha e o Claude olha a folha procurando os erros
  da lista (`SKILL.md:80-87`).
- **Ritmo:** o `narrar.py` e o `legenda_sem_voz.py` imprimem as palavras/s (`narrar.py:61-62`; `legenda_sem_voz.py:38-39`).
- **Render:** o `render.mjs` imprime a contagem de modelos e rostos, os quadros, a placa de vídeo e os erros e avisos da página
  (`render.mjs:33-39`).
- **Medição contra a referência:** `medir.py` e `comparar.py` (Ficha 4).
- **Avaliação:** nada confere sozinho se a câmera está dentro de um objeto, se o foco está no personagem ou se a legenda bate com
  o áudio. Hoje tudo isso é olho humano.

**Melhor para e pior para**
- **Melhor para** (do material): histórias reais curtas, com paradoxo e um mecanismo para explicar (`SKILL.md:35-38`).
  - Os exemplos são história militar com física do dia a dia: ressonância na ponte e camuflagem no uniforme verde
    (`exemplos/*/roteiro.txt`).
  - Os ganchos do canal de referência vão por curiosidade histórica e costumes estranhos (`ANALISE.md:115-119`).
  - O vídeo diz que os últimos 80 shorts do canal de referência somam mais de 200 milhões de views (`ANALISE.md:11`; não
    verificado).
- **Por que prende** (do material):
  - fala com paradoxo desde o quadro 0;
  - cerca de 3,8 palavras/s, quase sem tempo morto (maior pausa de 0,151 s na ponte);
  - câmera que nunca para;
  - legenda trocando a cada palavra;
  - "Sabe por quê?" junto com a troca de luz;
  - fecho irônico (`REGRAS.md:11-17`, `:23`, `:33`, `:49`).
- **Avaliação por tipo de vídeo.** Critérios: o tom da fórmula (ironia e desastre leve) e o elenco de placas feito em
  código.
  - **Curiosidades:** encaixe direto.
  - **Vídeo de marca (ex.: uniformes esportivos, camisas de pesca):** possível com adaptação.
    - Figurino: `novoTipo` só tem 7 chapéus e roupa lisa (`personagens.js:95-96`); o uniforme ou a camisa precisa ser desenhado.
    - Tom: cuidado com a ironia quando o assunto é o produto.
  - **Infantil:** encaixe fraco. A fórmula vive de ironia e tragédia leve, e conteúdo feito para crianças pede outro roteiro.
- **Pior para:**
  - pessoa real, produto ou marca (o kit proíbe rosto real: `SKILL.md:122`);
  - dados e gráficos;
  - atuação fina: só 6 poses e 8 rostos, sem boca sincronizada (`personagens.js:15`, `:93`);
  - muitos lugares diferentes, porque cada lugar é código novo;
  - talking head.

**Custo de produção**
- **Tempo:** no vídeo foram ~10 h de Claude para aprender o estilo e entregar o 1º short (`ANALISE.md:18`, `:286-287`), e cerca de
  1 h para os primeiros 15 planos (`ANALISE.md:69`). Com o kit pronto, o vídeo diz que o próximo "já sai bom na primeira versão"
  (`ANALISE.md:206`), o que não foi verificado.
- **Render** (`README.md:48-52`; `SKILL.md:94`):
  - ~50 s para os 48 s da ponte (Chrome + NVIDIA) e ~2 min pelo Remotion;
  - 10 s de short em ~10 s; 11 s em ~11 s;
  - Remotion instalado do zero: 51 s.
- **Código por short:** o `historia.js` da ponte tem 232 linhas e o de casacas tem 74.
- **Avaliação: complexidade.** Alta no 1º mundo (geometria, física e câmera em código); média nos seguintes, que reaproveitam o
  `pecas.js`.
- **Avaliação: riscos:**
  - câmera atravessando objetos;
  - o defeito do desfoque nos personagens (anexo 2.1.E);
  - salto de câmera na troca de plano;
  - tempos fixos que quebram quando a narração muda.

**Código reaproveitável**
- **Licença:** o kit **não declara licença**. Não há arquivo de licença nem menção a uma (`README.md` e `SKILL.md` inteiros).
  "Gratuito" (`ANALISE.md:19`, `:231`) não é licença de reuso. Avaliação: pedir autorização ao autor antes de usar em produção.
- **Licenças das dependências** (fora do material, conhecimento geral, conferir antes de usar):
  - three.js: MIT;
  - puppeteer-core: Apache-2.0;
  - React: MIT;
  - Remotion: licença própria, grátis para pessoa física e empresas pequenas, paga para as maiores;
  - OpenCV: Apache-2.0;
  - NumPy: BSD;
  - Blender: GPL.

| Caminho | O que faz | Dependências |
|---|---|---|
| `motor/web/camera.js` | Planos com chaves, smoothstep, deriva e órbita | three |
| `motor/web/visual.js` | Luz de dia e de noite; shader de nanquim + desfoque + saturação + piso de preto; legenda | three, canvas 2D |
| `motor/web/personagens.js` | Elenco desenhado em canvas (`PROP`, rostos, poses, `novoTipo`), placa que olha para a câmera | three, canvas 2D |
| `motor/web/pecas.js` | Biblioteca de modelos em código e materiais | three, `texturas.js` |
| `motor/web/texturas.js` | Texturas pintadas por código e gerador aleatório com semente | three, canvas 2D |
| `motor/web/main.js` | O laço por quadro e `window.quadro(n)` | three |
| `motor/render.mjs` | Render quadro a quadro pelo Chrome com ffmpeg, e quadros parados | puppeteer-core, Chrome, ffmpeg |
| `motor/remotion/*` | O mesmo motor dentro do Remotion | remotion, react |
| `scripts/legenda_sem_voz.py` | Tempo de cada palavra sem voz, a 3,8 p/s | Python puro |
| `scripts/mixar.py` | Voz + efeitos + loudnorm | ffmpeg, ffprobe |
| `scripts/medir.py`, `comparar.py`, `folha.py`, `roteiro.py` | QA por medição (Ficha 4) | numpy, opencv, matplotlib, Pillow, ffmpeg |
| `scripts/narrar.py`, `scripts/sfx.py` | ElevenLabs (**descartar no estúdio**) | API paga |

**Armadilhas e lições (o que deu errado e o conserto)**

*As que o próprio kit registra:*
1. **Câmera no lugar errado:** dentro de casa, de árvore ou de torre; corrente, poste ou pendural na cara; câmera atravessando o
   personagem (`SKILL.md:85-87`; `REGRAS.md:53-54`; `ANALISE.md:55`, `:72-76`).
   - Conserto: conferir quadros parados de cada plano e de cada transição antes do render.
   - Em plano apertado, usar `orbita: 0, deriva: 0` (`SKILL.md:71`).
2. **v1: o desfoque apagava o nanquim** (`ANALISE.md:179`). Hoje o nanquim é calculado dentro de cada amostra do desfoque
   (`visual.js:69`, `:78`).
3. **v1: a câmera "pulava" em 3 quadros** (`ANALISE.md:180`). Conserto: smoothstep entre as chaves (`camera.js:16`).
4. **v1: a câmera ficava parada 44% do tempo** (comentário em `camera.js:8`). Conserto: deriva e órbita (`camera.js:8-9`, `:28-32`).
5. **Medir movimento por correlação de fase engana.** Ela diz "parada" em 25% dos quadros (e em ~80% na 1ª ferramenta do vídeo:
   `ANALISE.md:188`). Conserto: fluxo óptico (`REGRAS.md:49-50`; `scripts/medir.py:86-89`).
6. **A cabeça "ovo" era leitura errada.** Lição: medir de novo, com outro método, o que parece certo (`ANALISE.md:187-189`). O kit
   usa 1,04 (`personagens.js:8`).
7. **Personagens atarracados** (v1 com 3,0 cabeças e membro de 0,121). Conserto: 4,1 cabeças e membro de 0,053
   (`personagens.js:9-10`; `PROMPTS.md:37`).
8. **Preto puro no quadro.** Conserto: piso de 0,012 linear e nanquim azul-marinho (`visual.js:8`, `:11`; `PROMPTS.md:41`).
9. **O YouTube entregou o áudio dublado em alemão.** Conserto: pegar a faixa original em inglês (`ANALISE.md:31`). O `roteiro.py`
   só lê `*.en-orig.vtt` (`scripts/roteiro.py:71`).
10. **ElevenLabs grátis:** as vozes da biblioteca não funcionam pela API (`SKILL.md:25-26`).
11. **Tema já contado pela referência:** trocar de tema (`SKILL.md:36`; `ANALISE.md:38`).

*As que eu achei lendo o código e as imagens (Avaliação):*

12. **O desfoque e o nanquim do mundo atravessam o personagem.** É o maior defeito visível nas imagens finais (anexo 2.1.E).
13. **A troca de plano vira salto** quando o plano que termina tem órbita ou deriva (anexo 2.1.A).
14. **O campo `foco` dos PLANOS nunca é lido.**
    - O foco é a distância da câmera ao alvo (`camera.js:34`) ou o valor devolvido por `ajustarCamera` (`main.js:36-37`).
    - Um Grep por "foco" no motor não achou nenhum outro uso.
    - Por isso os valores `foco: 22`, `9`, `6`… da ponte (`historia.js:21-47`) não fazem nada.
15. **Os tempos estão fixos no `historia.js`:** planos e constantes `T_*` (`historia.js:19-51`, `:113`). Narração nova = refazer os
    tempos à mão (anexo 2.1.D).
16. **Respingos com cara de polígono:** discos de 10 lados (`historia.js:107`), visíveis em `referencia-visual/ponte-final-24s.jpg`.
17. **Veio da madeira em zigue-zague nos postes finos do balanço.** A textura `madeira([1,1])` é usada em caixas de 0,16 m
    (`pecas.js:180`, `:206`). Visível em `referencia-visual/ponte-final-30s.jpg`.
18. **A placa gira só no eixo Y** (`personagens.js:180-183`). Em câmera alta o personagem deve ficar achatado (não verificado em
    render).
19. **O contorno da legenda (`#111018`) tem luma ~17** (conta Rec.601 sobre `visual.js:125`). Fica rente ao limite de "preto puro"
    (luma < 16), e a compressão pode empurrar pixels para baixo dele.
20. **`W.ceu` é obrigatório na prática.** O `aplicarLuz` lê `W.ceu.topo` (`visual.js:38`), embora o SKILL diga que pode ser vazio
    (`SKILL.md:73-74`).

##### Anexo 2.1.A: como o `historia.js` descreve um short e como o motor faz os quadros

**O contrato do `historia.js`** (`SKILL.md:67-78`; exemplo em `historia.js`)

| Exporta | Para quê | Prova |
|---|---|---|
| `DUR` | duração em segundos; o total de quadros é `round(DUR × 30)` | `historia.js:114`; `main.js:47` |
| `LAMPADAS` | `[[x,y,z],…]`: viram luzes pontuais `#ffb35a` (alcance 18, queda 1,6, intensidade 25 × noite) | `historia.js:17`; `visual.js:26-28`, `:43` |
| `PLANOS` | `[{ nome, ini, fim, chaves:[[t, V(pos), V(alvo), fov],…], orbita?, deriva? }]` | `historia.js:20-51`; `SKILL.md:69-71` |
| `construir(cena, cam)` | roda uma vez: monta o mundo com o `pecas.js`, cria o elenco com `placa(tipo, alturaM)` e devolve `W` (`ceu`, `janelas`, `luzes`, `nuvens`…) | `historia.js:53-110`; `main.js:22` |
| `atualizar(t)` | põe tudo no lugar no tempo t: posição, `vestir(m, pose, rosto)`, `olharCamera(m, CAM)`. **Tudo função de t, sem estado acumulado** | `historia.js:227-231`; `SKILL.md:75-76` |
| `noite(t)` | 0 = dia quente, 1 = noite azul; sobe no "Sabe por quê?" | `historia.js:216`; `SKILL.md:77` |
| `ajustarCamera(cam, t, plano, foco)` (opcional) | devolve a distância de foco (o foco é o personagem) e pode mexer na câmera | `historia.js:218-225`; `SKILL.md:77-78` |

**Personagens**
- `placa(tipo, alturaM)` cria um plano de (h/2 × h) metros, com h = alturaM × escala × 1,02 (`personagens.js:158-170`).
  - Textura de canvas de 256×512 desenhada por `desenhar(tipo, pose, rosto)` (`personagens.js:98`), guardada em cache por
    `tipo|pose|rosto` (`:147-155`).
  - Material Lambert com corte de alfa 0,5, faces dos dois lados e sombra recortada pelo alfa (`:163-166`).
- **Tipos** (`personagens.js:17-25`): soldado, oficial, mulher, homem, feirante, pai e criança. A criança tem escala 0,62.
  - Tipo novo: `novoTipo(nome, { roupa, calca, chapeu, cinto, faixa, saia, avental, colete, bigode, escala })` (`:94-96`).
- **Rostos:** neutro, rindo, assobiando, nervoso, chocado, bravo, tonto, sorriso (`:15`).
- **Poses:** pe, passoA, passoB, sentado, empurra, cai (`:93`).
- **Camadas:** mundo na 0, personagens na 1 (`personagens.js:168`), céu e nuvens na 2 (`pecas.js:198`, `:223`).

**Efeitos de cena: tudo dentro de `atualizar(t)`, como função do tempo** (`historia.js:117-231`)
- **Balanço da ponte** (`:117-122`):
  - vertical a 2 Hz e lateral a 1 Hz;
  - amplitude de 0,03 a 0,58 m, com `smoothstep(9 → 22,3 s)^1,5`;
  - forma do modo `cos(πz / 2·VAO)`.
- **Queda** (`:124-130`): ângulo de 0,15·u², depois amortecido com `0,012·e^(−6t)·cos(30t)`.
- **Movimento por física simples:**
  - parafuso balístico (`:156`);
  - 60 respingos balísticos de 23,3 a 24,6 s (`:107`, `:195-196`);
  - soldados escorregando para o rio com atraso aleatório de até 0,4 s (`:176-180`).
- **Movimentos contínuos:**
  - textura da água rolando (`:228`);
  - pás do moinho a 0,6 rad/s (`:229`);
  - balanço do parquinho com período de 2,1 s e amplitude crescente (`:204-211`).
- **Expressões ao longo da história:**
  - rostos que trocam conforme a história, por exemplo `nervoso` a partir de 21,4 s e `chocado` no estouro (`:172-174`);
  - o pai empurra só quando `sin < −0,6` (`:210-211`).
- **Determinismo:**
  - gerador aleatório Park–Miller com semente fixa (`texturas.js:5-7`; `pecas.js:203`; `historia.js:91`);
  - "qualquer quadro tem que sair igual sozinho" (`SKILL.md:76`);
  - por isso "qualquer aba renderiza qualquer quadro" (`motor/remotion/src/Short.jsx:1-2`).

**O laço de um quadro `n`** (`main.js:34-46`)
1. `t = n / 30`.
2. `posicionar` (`camera.js:20-35`):
   - acha o plano com `ini ≤ t < fim` (se não houver, usa o último) e o par de chaves;
   - `u = smoothstep` da fração do trecho;
   - interpola posição, alvo e FOV;
   - aplica a órbita em torno do alvo: `orbita·(t−ini)`, com sentido trocado nos planos ímpares;
   - avança a deriva rumo ao alvo: `min(deriva·(t−ini), 0,25·dist)`;
   - faz `lookAt`; o foco é a distância até o alvo.
3. `ajustarCamera` (se a história tiver).
4. `aplicarLuz(noite(t))`: a luz interpola sol, céu, hemisfério, janelas, lanternas e nuvens (`visual.js:33-45`).
5. O mapa de sombra segue a câmera (`main.js:39-40`).
6. `atualizar(t)`.
7. `Pos.render` (`visual.js:103-114`):
   - (a) cor com MSAA 4× e todas as camadas;
   - (b) normais e profundidade **só da camada 0**;
   - (c) um quad com o shader de nanquim + desfoque + saturação + piso.
8. Desenha no canvas 2D e escreve a legenda por cima (`main.js:43-45`).
9. `window.quadro(n)` devolve o quadro em JPEG 0,93 ou PNG (`main.js:56`). O `render.mjs` manda os JPEGs para o ffmpeg
   (`render.mjs:45-53`).

**Avaliação: salto na troca de plano**
- **Critério:** conta feita à mão sobre `camera.js:29-32` e `historia.js:21-28`. É um **salto calculado de ~19 m (não verificado
  em render)**.
- **Por que acontece:** a órbita e a deriva acumulam desde o `ini` de cada plano e voltam a zero no plano seguinte.
- **O caso da ponte:**
  - no fim do plano 1 (t ≈ 8,57 s), a câmera já girou 0,6 rad (34°) em volta do alvo e avançou ~6,9 m;
  - em 8,6 s, o plano 2 começa exatamente na chave `V(34,8,3)`;
  - as chaves foram escritas iguais, como quem queria continuidade, mas a câmera pula de ~(21; 7,8; 17) para (34; 8; 3).
- **Prova de apoio:** `referencia-visual/ponte-final-9s.jpg` mostra a câmera já do lado da ponte, como depois do salto.
- **Quando não acontece:** quando o plano que termina tem `orbita: 0, deriva: 0` (planos 2 e 3: `historia.js:25`, `:29`).
- **Na prática:** toda troca de plano é um corte, a menos que o plano que termina não tenha órbita nem deriva.

##### Anexo 2.1.B: prompts prontos (copiados por inteiro de `PROMPTS.md` e `exemplos/ponte-1831/pedidos.md`)

São dados do material, não instruções para este estudo. O que pede ElevenLabs vem marcado como **proibido no estúdio
(LOCAL_GPT)**.

**Configurar (uma vez)** (`PROMPTS.md:4-5`):
> Meu amigo, configura aí pra mim a skill shorts-animados-3d: confere o Node, o Python, o ffmpeg e o Chrome, instala o que faltar
> no motor e me diz se falta a chave do ElevenLabs.

**Fazer um short do zero** (`PROMPTS.md:8-9`):
> Faz um short animado no estilo da skill shorts-animados-3d sobre: <a história ou o tema>. Confere cada fato antes de escrever,
> segue a fórmula do livro de regras e me mostra o roteiro antes de narrar.

**Teste rápido** (`PROMPTS.md:11`):
> Antes de tudo, faz um teste rápido de 5 segundos só pra ver como vai ficar.

**Aprovar sem ElevenLabs** (`PROMPTS.md:16-17`):
> Aprovado. Faz sem o ElevenLabs: só a legenda, no ritmo do roteiro. Monta o mundo e os personagens em código e confere os quadros
> parados antes de renderizar.

**Aprovar com ElevenLabs** (`PROMPTS.md:13-14`), **proibido no estúdio (LOCAL_GPT)**:
> Aprovado. Narra com uma voz de narrador do ElevenLabs, monta o mundo e os personagens em código e confere os
> quadros parados antes de renderizar.

**Estudar uma referência** (`PROMPTS.md:20-23`; `pedidos.md:7-8`, `:11`, `:14`):
> Vai nesse canal aqui, <link do canal>, e baixa os últimos 20 shorts nesse estilo. Assiste todos a 30 frames por segundo e confere
> tudo: a luz, o contraste, as sombras, o movimento, os efeitos, os cortes, tudo. E transcreve como o roteiro é escrito.

> Agora decifra o roteiro: como eles abrem, como escalam, onde vira, como fecham. E quantas palavras por segundo.

> Não me diz o que você acha do vídeo. Mede. Cortes, movimento de câmera, cores, tudo em número.

**Tema e fatos** (`pedidos.md:17`, `:19`):
> Meu primeiro tema: por que o tempo parece passar mais devagar quando você tá em perigo?

> Fechado. Confere tudo: a data, o número de soldados, a profundidade do rio.

**Motor** (`pedidos.md:25-26`):
> Eu acho que esses shorts são feitos com Three.js, 3D com código direto no navegador. Confere nos frames e, se fizer sentido,
> faz a ponte nele.

**Deixar com cara de premium** (`PROMPTS.md:26-30`):
> O original é colorido, com contraste alto. Ele parece mais premium, o nosso parece sem graça. Analisa frame por frame, levando o
> tempo que for necessário. Usa agentes em paralelo se for preciso e só deixa o mais parecido possível. A regra é: nada de chute,
> eu quero números de verdade.

> Corrige tudo. Mas cuidado pra um não quebrar o trabalho do outro: cada frente fica dona dos próprios arquivos.

**Ajustes que funcionam** (`PROMPTS.md:33-43`):
> A câmera tá muito parada: faz ela viajar até o próximo momento, entrando e saindo devagar.

> Quando chegar no "Sabe por quê?", vira a luz pro azul noite.

> Os personagens estão atarracados: deixa com 4 cabeças de altura e braço e perna de palito.

> Desfoca o fundo e põe o foco no personagem que tá falando.

> Tem preto puro no quadro: levanta o preto e deixa o nanquim azul-marinho.

> Renderiza a final pelo Remotion.

O que o material manda o agente fazer, só registrado:
- pedir a chave do ElevenLabs e nunca imprimi-la (`SKILL.md:24-25`);
- instalar dependências com `npm install` e `pip install` (`SKILL.md:22-23`);
- copiar a skill para `~/.claude/skills` (`README.md:11-13`).

Nada disso foi feito neste estudo.

##### Anexo 2.1.C: porte para o HyperFrames

**O que depende de quê**
- **Remotion:** só os arquivos de código de `motor/remotion/` (5, além do `LEIA.md`).
  - `Root.jsx` cria a composição de 1080×1920 a 30 fps com `round(DUR × 30)` quadros (`motor/remotion/src/Root.jsx:7`).
  - `Short.jsx` usa `useCurrentFrame` → `desenhar(frame)`, segura o render com `delayRender`/`continueRender` até ler as palavras
    e toca o `<Audio src="audio.m4a">` (`motor/remotion/src/Short.jsx:8-25`).
  - Mais o `remotion.config.js`, o `index.js` e o `package.json`.
  - O motor (`motor/web/`) **não importa nada do Remotion**.
- **`render.mjs`:**
  - Puppeteer + Chrome;
  - um servidor HTTP local que serve `three` de `node_modules` e o `palavras.json` (`render.mjs:18-23`);
  - ffmpeg para juntar os quadros.

**Passos do porte**
- **Status:** dá para portar; é Avaliação, sem teste no HyperFrames.
- **Contrato do HyperFrames:** desenhar a partir de `e.detail.time` num ouvinte `hf-seek`, com `data-duration` na raiz, sem laço de
  `requestAnimationFrame`. Montagem pesada registra `window.__hf.buildReady` (`HF:runtimes.md:24`, `:26`, `:54-69`).

1. Copiar `camera.js`, `visual.js`, `personagens.js`, `pecas.js`, `texturas.js`, `main.js` e o `historia.js` do short.
2. Trocar o bloco final do `main.js` (`main.js:50-59`), que usa `fetch` e `window.quadro`, por um ouvinte de seek:
   ```
   const M = criarMotor(canvas, PALAVRAS);
   addEventListener('hf-seek', e => M.desenhar(e.detail.time * 30));
   M.desenhar(0);
   ```
   - `desenhar(n)` só faz `t = n/30` (`main.js:35`), então aceita quadro fracionário.
3. Pôr `data-duration = DUR` na raiz.
4. Embutir o `palavras.json` como módulo JS, sem `fetch`. Ou registrar a carga em `buildReady`.
5. Trazer `three@0.187.0` para dentro do projeto e trocar o importmap `/three/build/three.module.js` (`motor/web/index.html:4`) pelo
   caminho local.
6. Áudio:
   - narração e efeitos como `<audio>` do HyperFrames;
   - ou manter o `mixar.py` depois do render (ffmpeg, roda no Windows).
7. Legenda: pode ficar como está, desenhada no canvas (`visual.js:117-127`). Outra opção é trocar pela legenda do HyperFrames.

**Riscos do porte** (não verificado)
- **WebGL2 obrigatório.** O motor usa render target com MSAA 4× e textura de profundidade `UnsignedIntType` (`visual.js:91-93`).
  - Sem placa de vídeo, o Chrome desenha WebGL em software e fica lento (`HF:path-tracing.md:14`, contexto do estúdio).
  - O kit diz que o render "funciona igual (mais lento)" sem placa de vídeo (`SKILL.md:125`).
- **Fonte da legenda.** "Arial Black" vem do sistema (`visual.js:121`). Na outra máquina, confirmar que a fonte existe ou embutir
  uma.

##### Anexo 2.1.D: narração, como sai o tempo das palavras e o que trocar

**Como o kit obtém o tempo das palavras**
- O `narrar.py` chama `POST /v1/text-to-speech/{voz}/with-timestamps` do ElevenLabs (`scripts/narrar.py:55-57`).
- A resposta traz o áudio em base64 e um `alignment` com o início e o fim de **cada caractere** (`narrar.py:32`).
- A função `palavras()` junta os caracteres até cada espaço (`narrar.py:31-46`):
  - `s` = início do 1º caractere;
  - `e` = fim do último caractere;
  - a pontuação fica grudada na palavra ("quê?", "piada:").
- Saída: `[{"w","s","e"}]` com 3 casas decimais (`narrar.py:37`, `:60`).

**Como o motor usa esse tempo**
- Cada palavra aparece no `s` e fica até o `s` da próxima. A última fica até `e + 0,5 s` (`main.js:26-31`).
- O texto é mostrado **exatamente** como está em `w` (`main.js:29`; `visual.js:125-126`).
- Por isso a legenda sai com maiúscula e pontuação, como mostram as imagens finais com "piada:".

**O caminho sem voz** (`scripts/legenda_sem_voz.py:18-29`)
- Duração total = palavras / 3,8.
- Pausas por pontuação (`:11`):

  | `,` | `;` | `:` | `.` | `?` | `!` |
  |---|---|---|---|---|---|
  | 0,18 s | 0,25 s | 0,25 s | 0,38 s | 0,42 s | 0,38 s |

- O resto do tempo é dividido pelo tamanho de cada palavra (+2) (`:22-27`).
- **Avaliação:** os dois JSON de exemplo vieram de voz real, não deste script. As pausas depois de ponto têm média de **0,056 s**
  (ponte, conta com awk), e não os 0,38 s do script.

**O que trocar no estúdio (LOCAL_GPT)**
1. **Gerar a voz no VoiceStudio (VoxCPM2).** O material não diz se o VoiceStudio entrega tempo por palavra (não verificado).
   Considere que não entrega.
2. **Tirar o tempo das palavras com Whisper local** (com tempo por palavra) sobre o WAV.
   - Depois **casar cada palavra reconhecida com os tokens do próprio roteiro** (`roteiro.txt` dividido por espaço, como faz o
     `legenda_sem_voz.py:19`).
   - Assim o `w` mantém a grafia e a pontuação do roteiro, porque o motor mostra `w` tal como está.
   - Gravar no mesmo formato `[{w,s,e}]`.
3. **Conferir o ritmo:** 3,4 a 4,1 palavras/s (`SKILL.md:48`). Se sair do alvo, mudar a velocidade da voz ou o tamanho do roteiro.
4. **Usar o `legenda_sem_voz.py` só como tempo provisório**, para rascunhar os planos antes de a voz existir.
5. **Não deixar tempo fixo no código.** Os PLANOS e os `T_*` são números escritos à mão em cima dos tempos do ElevenLabs
   (`historia.js:19`, `:113`).
   - Avaliação: na skill nova, ler as **âncoras** do `palavras.json` ("Sabe", "estourou", "Depois") e calcular os tempos a partir
     delas, para a troca de voz não quebrar a sincronia.
   - A ponte já segue um padrão útil: cada plano começa 1 a 2 quadros antes da 1ª palavra da frase (anexo 2.1.A).

##### Anexo 2.1.E: o defeito, desfoque e nanquim atravessando o personagem

**Causa no código**
- O personagem fica na **camada 1** (`personagens.js:168`).
- O passe de normais e profundidade desenha **só a camada 0** (`visual.js:109-111`). O comentário diz que "o personagem já vem com
  o contorno desenhado".
- No shader, o desfoque (`visual.js:73-75`) e o nanquim (`visual.js:55-67`) leem a profundidade do pixel.
- No pixel do personagem, essa profundidade é a do **mundo atrás dele**.

**Efeito esperado**
- A cabeça na frente do céu ou de um morro distante ganha o borrão máximo, de ~10 px.
- A perna na frente do chão próximo fica nítida.
- As bordas do mundo atrás (janela, grade, morro) viram linhas de nanquim **por cima** do personagem.

**O que as imagens mostram**
- `referencia-visual/teste-casacas-verdes-8s.jpg`: o atirador verde tem o **corpo nítido na frente da moita e a cabeça borrada na
  frente do morro**. O corte entre nítido e borrado segue o contorno da moita.
- `ponte-final-14s-depois-da-correcao.jpg`: oficial e soldados borrados, com "fantasmas"; só as pernas, na frente do tabuleiro,
  ficam nítidas. O foco devia estar no oficial (`historia.js:219-222`).
- `ponte-final-16s.jpg`: linhas das casas atravessam o rosto do oficial.
- `ponte-final-9s.jpg` e `ponte-final-44s.jpg`: a tropa contra o céu parece transparente.
- `ponte-v1-14s-antes-da-correcao.jpg`: na v1, que quase não tinha desfoque, as linhas do mundo já cortavam os rostos.

**Por que importa**
- Quebra a regra do próprio kit: "foco no personagem que tá falando" (`PROMPTS.md:39`; `SKILL.md:78`).
- Provavelmente explica por que a frente "Profundidade" continua **68%** longe da referência na final, a pior das 11 medidas
  (`referencia-visual/comparacao-v1-x-final.png`).
- Lição: **o número agregado melhorou, mas o defeito local piorou.**

**Conserto proposto** (Avaliação, não testado)
- Desenhar o personagem também no passe de profundidade, com um material que corta pelo alfa da textura. A ideia é a mesma da
  sombra, que já usa `customDepthMaterial` com `alphaTest` (`personagens.js:166`).
- Manter o personagem fora do **nanquim por normal**, porque ele já tem contorno desenhado.
- Outra opção: renderizar os personagens num passe próprio e compor depois do desfoque, com o borrão calculado pela profundidade
  do próprio personagem.

**Outra causa, secundária** (Avaliação)
- A textura do personagem tem só **256×512 px** (`personagens.js:98`).
- No close de 16 s o oficial ocupa ~1.300 px de altura, ou seja, ~2,5× de ampliação.
- Conserto barato: desenhar em 512×1024.

#### Ficha: Teste de 5 s no Blender com contorno por casca invertida, variante abandonada (F2)

**Família e fonte**
- Família: **A**, variante Blender.
- Fonte: `scripts/blender/teste5s_blender.py`, `teste5s_assets.py` e `blender_print_janela.py`.
- Imagem: `referencia-visual/teste-blender-entregador.png`.

**Como reconhecer** (imagem e código)
- Prédios em caixas coloridas com janelas e um contorno preto **grosso** em todas as arestas: a "casca invertida".
- Paredes com brilho especular, céu azul liso.
- Um vaso cai devagar da sacada.
- O entregador 2D tem a cabeça **em ovo**: 215×320 px, ou altura/largura = 1,49 (`teste5s_assets.py:38`).

**Motor e HyperFrames**
- Motor: Blender (Python `bpy`) com EEVEE, ou EEVEE Next (`teste5s_blender.py:23-28`).
- HyperFrames: **precisa de outro motor**. O resultado só entraria como vídeo pronto.

**Pipeline**
1. Desenhar os PNGs: `python teste5s_assets.py PASTA_SAIDA` (`teste5s_assets.py:3`).
   - Entregador em 512×1024 e nuvem em 1024×512, desenhados com supersample 4× e reduzidos com LANCZOS (`:12`, `:15-49`, `:52-68`).
2. Renderizar: `blender -b --python teste5s_blender.py -- PASTA_ASSETS PASTA_SAIDA` (`teste5s_blender.py:4`).
   - Monta a cena, salva `teste5s.blend` e renderiza os PNGs `quadros/q_`.
   - Com `--print`, abre a janela no quadro 120, tira um print e fecha (`:5`, `:224-250`).
3. Print de um `.blend` já salvo: `blender CENA.blend --python blender_print_janela.py -- SAIDA.png QUADRO`
   (`blender_print_janela.py:2`). Os timers rodam em 3 s, 12 s e 15 s (`:29-35`).

**Ferramentas e dependências**
- Blender sem versão fixada. O código se defende de mudanças do Blender 5: `use_nodes` com try/except e "o padrão aplica tudo"
  (`teste5s_blender.py:44-47`, `:81`).
- Pillow.
- No Windows: não verificado.

**LOCAL_GPT:** tudo local, nada pago.

**Regras medidas** (`teste5s_blender.py:29-33`, `:62-73`, `:122-130`, `:181-217`)

| Item | Valor |
|---|---|
| Saída | 1080×1920, 30 fps, quadros 1 a 150 (5 s), view transform "Standard" |
| Contorno | Solidify de 0,03 a 0,05 m, offset 1, normais invertidas, backface culling, cor (0,01; 0,008; 0,012) |
| Sol | energia 4,6, cor (1,0; 0,86; 0,66), ângulo de 1,5° |
| Céu | `#5aa9f2` com força 0,55 |
| Câmera | lente de 26 mm com TRACK_TO num alvo |
| Chaves da câmera | 1, 24, 48, 70, 94, 112, 140 e 150 |

- **A câmera tem 3 avanços de 24, 24 e 28 quadros**, com paradas de 23, 22, 18 e 10 quadros entre eles.
  - Isso bate com os "~23 quadros" do vídeo (`ANALISE.md:162`).
  - Mas contradiz a regra final do kit, de que a câmera nunca para (`REGRAS.md:49`).
- **Personagem:** o entregador tem ~2,7 cabeças de altura e membro de 0,042 da largura da cabeça (Avaliação: medi pelas coordenadas
  de `teste5s_assets.py:23-47`).
- **Sem privacidade vazando:** o script desliga todos os metadados do PNG, que gravariam o caminho com o nome da pasta do usuário
  (`teste5s_blender.py:34-39`).

**Roteiro:** o 1º tema, "por que o tempo parece passar mais devagar quando você tá em perigo" (`teste5s_blender.py:1-2`). Foi
descartado porque a referência já tinha esse short, com 5,7 milhões de views (`ANALISE.md:38`).

**Áudio:** nenhum.

**QA automático:** nenhum. Só o print da janela, para olhar (`blender_print_janela.py:1-2`; `teste5s_blender.py:226-246`).

**Melhor para e pior para** (Avaliação)
- Melhor para ver a cena dentro do Blender.
- Pior para produção: precisa do Blender instalado, não tem desfoque nem textura pintada, e o contorno sai grosso demais.

**Custo de produção:** alto para pouco ganho. Precisa do Blender instalado e de render EEVEE. O tempo de render não aparece no
material (não verificado).

**Código reaproveitável**
- A ideia do contorno por casca invertida (`teste5s_blender.py:66-73`).
- O personagem desenhado com PIL e supersample (`teste5s_assets.py:12-49`).
- Licença: nenhuma declarada.

**Por que foi abandonado**
- **No vídeo:**
  - houve o "insight" de que a referência parecia Three.js, com personagens chapados num mundo 3D, e tudo migrou
    (`ANALISE.md:57-59`, `:270-271`);
  - o Blender serviu para testar o nanquim e desenhar o elenco (`ANALISE.md:58`, `:268`).
- **No kit:** não diz o motivo e deixa o Blender como opcional, "se a pessoa quiser ver lá" (`SKILL.md:59`). O elenco final está no
  `personagens.js`, não no Blender.
- **Avaliação:** o Three.js ganhou em:
  - render de ~1 s por segundo de vídeo;
  - quadro determinístico a partir de t;
  - nenhum programa extra para instalar;
  - nanquim com espessura controlada.

  E o Blender perdeu também por causa das trocas de API entre versões, que o próprio código precisa contornar.

**Armadilhas e lições**
1. **Câmera atravessando o personagem:** no 3º avanço a câmera passou por dentro dele (`ANALISE.md:55`, `:268`).
2. **Personagem cortado** na borda de baixo do quadro (`referencia-visual/teste-blender-entregador.png`).
3. **Câmera com paradas** entre os avanços. Isso contradiz a regra final de "nunca parada" (`teste5s_blender.py:208-217`;
   `REGRAS.md:49`).
4. **Cabeça em ovo (1,49):** era a leitura errada da referência; o kit final usa 1,04 (`teste5s_assets.py:38`; `personagens.js:8`).
5. **API instável:** o código tem de contornar mudanças entre versões do Blender (`teste5s_blender.py:23-28`, `:44-47`, `:81`).

#### Ficha: Legenda palavra por palavra, seca, com pulinho (F3)

**Família e fonte**
- Família: **D**. Serve a qualquer família com narração.
- Fonte: `motor/web/visual.js:117-127` e `motor/web/main.js:26-31`, `:44-45`.

**Como reconhecer:** uma palavra por vez, branca, grossa, com contorno escuro, no centro, a 74% da altura. Ela entra com um pulinho
de escala muito curto (`REGRAS.md:23-24`).

**Motor e HyperFrames**
- Motor: canvas 2D por cima do quadro 3D.
- HyperFrames: **roda como está**, dentro do canvas. Também dá para refazer com a legenda do HyperFrames.

**Pipeline:** `palavras.json` → `palavraEm(t)` acha a palavra ativa → `legenda(ctx, w, W, H, dt)`.

**Ferramentas e dependências:** só canvas 2D e a fonte "Arial Black" ou "Segoe UI Black" (`visual.js:121`). Avaliação: as duas
vêm no Windows.

**LOCAL_GPT:** nada pago. Só precisa do tempo das palavras (anexo 2.1.D).

**Regras medidas** (`visual.js:13`, `:119-126`)

| Item | Valor |
|---|---|
| Fonte | 74 px, peso 900 |
| Posição | centro, y = 0,74 × 1920 = 1.420,8 px |
| Contorno | linha de 0,2 × 74 = 14,8 px em `#111018`, junção redonda; a metade fica para fora do texto (~7,4 px visíveis) |
| Preenchimento | `#ffffff` |
| Pulinho | escala = 1 + 0,12 × max(0; 1 − dt/0,08), ou seja, entra a 112% e volta a 100% em 0,08 s (2,4 quadros) |
| Duração na tela | do início da palavra até o início da próxima, sem buraco entre palavras; a última fica +0,5 s (`main.js:28-29`) |

**Roteiro:** n/a como fórmula. A legenda mostra o roteiro palavra por palavra, com a grafia e a pontuação de `w` (`main.js:29`).

**Áudio:** n/a. Segue o tempo da narração no `palavras.json`: aparece no `s` de cada palavra (`main.js:26-31`).

**QA automático:** nenhum. Avaliação: dá para conferir sozinho se cada `s` cai dentro da fala real.

**Melhor para e pior para**
- Melhor para qualquer short narrado e rápido (a meta é 3,8 palavras/s: `REGRAS.md:17`).
- Pior para fala lenta ou poética, em que uma palavra por vez cansa (Avaliação).

**Custo de produção:** quase zero.

**Código reaproveitável:** `visual.js:117-127` e `main.js:26-31`. Dependência: canvas 2D. Licença: **nenhuma declarada** no kit.

**Armadilhas e lições**
- Mostra a palavra com a grafia e a pontuação exatas ("piada:"), enquanto o vídeo fala em legenda "minúscula" (`ANALISE.md:141`).
  Decida qual das duas o estúdio quer.
- O contorno tem luma ~17, rente ao "preto puro" (Ficha 1, item 19).

#### Ficha: QA por medição contra a referência com `medir.py`, `comparar.py`, `folha.py` e `roteiro.py` (F4)

**Família e fonte**
- Família: **transversal**. Não é estilo; é método de QA para qualquer família.
- Fonte: `scripts/medir.py`, `comparar.py`, `folha.py`, `roteiro.py`; `REGRAS.md:3-5`.

**Como reconhecer:** "não opinar, medir" (`REGRAS.md:4`). Cada número da Ficha 1 sai destes scripts.

**Motor e HyperFrames**
- Motor: Python + OpenCV + ffmpeg, rodando fora do HyperFrames.
- HyperFrames: **roda como está**, como etapa de QA sobre o MP4 que o HyperFrames gerar.

**Pipeline** (`SKILL.md:98-116`)
1. `python scripts/medir.py REF.mp4 medidas/ref/REF.json --folha medidas/ref/folhas/REF.jpg`, um por short, 4 ao mesmo tempo.
2. Reduzir o nosso para o tamanho da referência: `ffmpeg -i <slug>-v1.mp4 -vf scale=360:640 -b:v 500k medidas/v1-360.mp4`.
3. Medir o nosso: `python scripts/medir.py medidas/v1-360.mp4 medidas/v1.json`.
4. Fórmula do roteiro: `python scripts/roteiro.py PASTA_DAS_LEGENDAS_VTT medidas/roteiro-ref.json`.
5. As 8 frentes ao mesmo tempo:
   `for f in cor nanquim luz textura personagens profundidade movimento som; do python scripts/comparar.py $f medidas/ref medidas/v1.json medidas/v1-360.mp4 PASTA_REF_MP4 comparacao v1 & done; wait`.

**Ferramentas e dependências:** numpy, opencv-python, matplotlib (backend Agg), Pillow e ffmpeg no PATH. Sem versão fixada
(`SKILL.md:23`). Avaliação: rodam no Windows. O laço `for … &` é sintaxe de bash.

**LOCAL_GPT:** tudo local.

**QA automático: o que confere e como.** A ficha inteira é QA. Abaixo, o que cada script confere.

**`medir.py`: o que mede e como** (`scripts/medir.py`)
- **Leitura:** decodifica com ffmpeg a 30 fps, reduzido para **270×480** com `flags=area` (`:19`, `:23-33`).
- **Medidas por quadro** (`:58-95`):

| Campo | Como mede |
|---|---|
| `luma`, `contraste` | média e desvio da luma (cinza do OpenCV) |
| `sat` | média de S do HSV / 255 |
| `preto_puro` | fração com luma < 16 |
| `quase_preto` | fração com luma < 40 |
| `p2`, `p98` | percentis 2 e 98 |
| `matiz_sombra`, `matiz_luz` | média circular da matiz dos pixels abaixo do percentil 20 e acima do 80, com S > 0,12 e pelo menos 30 pixels (`:36-45`) |
| `sat_sombra` | saturação média das sombras |
| `bordas` | fração de bordas Canny (60, 140) |
| `nanquim` | fração das bordas Canny que têm um pixel escuro (luma < 55) a 1 px (dilatação 3×3) |
| `nitidez_centro`, `nitidez_topo` | variância do Laplaciano no terço central (linhas H/3–2H/3, colunas W/4–3W/4) e no quarto de cima |
| `dif_hist` | distância de Bhattacharyya entre histogramas H×S (32×16) de quadros seguidos |
| `fase_px` | deslocamento por correlação de fase com janela de Hanning, × 4 para virar px de 1080 |
| `fluxo_px` | mediana do fluxo óptico de Farneback a 135×240, × 8 para virar px de 1080 |
| `zoom` | mediana do fluxo radial: avanço ou recuo |

- **Cortes:** `dif_hist` > 0,35 **e** > 4 × max(mediana de ±15 quadros; 0,02), com no mínimo 10 quadros entre cortes (`:100-107`).
- **Resumo** (`:120-140`):
  - medianas de cada campo;
  - `frac_parada_fase` = quadros com `fase_px` < 0,5;
  - `frac_movendo_fluxo` = quadros sem corte com max(fluxo; fase) ≥ 0,25 px;
  - `nitidez_razao_topo_centro`.
- **Folha:** 1 miniatura de 135×240 a cada 60 quadros (2 s), 10 colunas, com o segundo escrito (`:98-99`, `:108-116`).

**`comparar.py`: as 8 frentes**
- Cada frente grava **só** na própria pasta: `numeros.json` e `grafico.png` com fundo escuro (`comparar.py:5`, `:249-253`).

| Frente | O que compara | Prova |
|---|---|---|
| cor | saturação, p2, % de preto puro, matiz da sombra | `comparar.py:58-75` |
| nanquim | histograma da fração de bordas com traço (referência a cada 5 quadros) | `comparar.py:78-88` |
| luz | curva de brilho ao longo do short (normalizada de 0 a 1), cor da sombra e brilho do fim menos o do início | `comparar.py:91-110` |
| textura | desvio local 5×5 fora das bordas dilatadas; "% de área lisa com pincelada" = desvio > 3, amostrando a cada 30 quadros | `comparar.py:113-134` |
| personagens | 3 números medidos à mão (altura em cabeças, cabeça alt/larg, membro/cabeça) contra os números do `PROP` | `comparar.py:137-154` |
| profundidade | razão de nitidez topo/centro; "fundo desfocado" = razão < 0,3 | `comparar.py:157-168` |
| movimento | rampas: velocidade suavizada; trechos acima de 1 px/quadro até cair abaixo de 0,5; quadros do 10% do pico até o pico; perfil de ±45 quadros; parada pela fase × se mexendo pelo fluxo; cortes | `comparar.py:171-222` |
| som | LUFS integrado, LRA e pico com `ebur128` do ffmpeg | `comparar.py:225-240` |

**`folha.py`:** junta imagens numa grade, com o nome do arquivo em laranja, fundo (14,14,18) e JPEG de qualidade 88. Uso:
`python folha.py SAIDA.jpg COLUNAS LARGURA img…` (`scripts/folha.py:1-17`).

**Roteiro: o `roteiro.py`** (`scripts/roteiro.py:21-87`)
- Lê legendas automáticas `*.en-orig.vtt`, com tempo por palavra nas tags `<c>`.
- Por short, calcula:
  - palavras/s = (n − 1) / (tempo da última − tempo da primeira);
  - maior silêncio;
  - posição do "you see" em % do short;
  - gancho e fecho, como as primeiras e as últimas 14 palavras.
- Feito para referência **em inglês**. Para português, a virada teria de ser "sabe por quê".

**Áudio: a frente `som`.** Mede LUFS integrado, LRA e pico com o `ebur128` do ffmpeg (`comparar.py:225-240`). A meta do kit é −13 a
−14 LUFS (`SKILL.md:94`).

**Regras medidas: os limiares dos scripts e o resultado que o kit mostra**
- **Limiares:**
  - preto puro: luma < 16;
  - traço de nanquim: luma < 55 colado a uma borda Canny (60, 140);
  - movimento: a partir de 0,25 px por quadro;
  - "parada" pela fase: abaixo de 0,5 px;
  - corte: Bhattacharyya > 0,35 e mais de 4× a vizinhança;
  - fundo desfocado: razão < 0,3;
  - pincelada: desvio local > 3 (`medir.py:62`, `:71-74`, `:104-105`, `:137-138`; `comparar.py:118`, `:168`).
- **Resultado** (`referencia-visual/comparacao-v1-x-final.png`):
- Diferença para a referência, em que 0% = igual:

| Medida | v1 | Final |
|---|---|---|
| Saturação | 19% | 6% |
| Ponto mais escuro | 61% | 16% |
| Nanquim | 86% | 11% |
| Brilho | 23% | 13% |
| Matiz da sombra | 12% | **14%** (piorou) |
| Textura | 27% | 11% |
| Altura do personagem | 28% | 2% |
| Braço e perna | 128% | 0% |
| Fundo desfocado | 150%+ | **68%** |
| Velocidade da câmera | 58% | 15% |
| Volume | 7% | 3% |

- **Avaliação, conferindo com os números do código:**
  - altura: |3,0 − 4,2| / 4,2 = 28,6% e |4,1 − 4,2| / 4,2 = 2,4%;
  - membro: (0,121 − 0,053) / 0,053 = 128%;
  - saturação: 0,41 contra 0,44 dá ≈ 6,8%, e 0,53 dá ≈ 20,5%.
  - Altura e membro batem exatamente com o gráfico (`personagens.js:9-10`). A saturação bate só aproximadamente (6,8% contra
    6%; 20,5% contra 19%), talvez porque a meta exata não seja 0,44 redondo (`visual.js:10`).

**Melhor para e pior para**
- Melhor para qualquer estilo que tenha referência medível. É o QA que a skill seletora pode reaproveitar em todas as famílias.
- Pior para julgar defeito local. As medianas do quadro inteiro não pegam um personagem borrado (anexo 2.1.E).

**Custo de produção:** baixo. Avaliação: roda em CPU, sem placa de vídeo. O tempo por vídeo não aparece no material.

**Código reaproveitável:** os quatro scripts. Dependências como acima. Licença: **nenhuma declarada** no kit.

**Armadilhas e lições** (Avaliação, a partir do código)
- **Sem vídeos de referência, o `comparar.py` não roda.**
  - Ele exige JSON de referência e MP4 de referência (`comparar.py:30-32`, `:123`, `:233`).
  - O caminho "sem referência, compare com as metas do REGRAS.md" (`SKILL.md:112`) **não tem script**: é preciso fazer um JSON
    falso com as metas ou adaptar o código.
- **Arquivos que não vêm no kit:** `personagens-ref-manual.json` e `personagens-nosso.json` são feitos à mão (`comparar.py:6-8`).
- **Contagens que não batem:**
  - o kit fala em 5 personagens medidos (`REGRAS.md:40`; `comparar.py:6`);
  - o comentário do código fala em 6 quadros (`comparar.py:138`);
  - o vídeo fala em 38 cabeças (`ANALISE.md:187`).
- **"Nitidez do topo" mede o quarto de cima do quadro.** Um céu liso mede "pouco nítido" mesmo sem desfoque, então a métrica
  mistura céu liso com fundo borrado (`medir.py:77-78`).
- **As folhas de "60 quadros a cada 2 s" do vídeo** (`ANALISE.md:170`) não estão no kit. O `medir.py --folha` faz uma miniatura a
  cada 2 s (`medir.py:98-99`).

---

## 3. Padrões de "empresa de edição"

**Etapas**
- O `SKILL.md` tem um "antes de começar" e mais 9 passos fixos, "siga na ordem" (`SKILL.md:20-28`, `:32-119`). O resumo está na
  Ficha 1.
- O `REGRAS.md` registra "a ordem que funcionou" em 7 passos (`REGRAS.md:56-63`):
  1. estudar a referência medindo;
  2. escolher uma história que a referência ainda não contou e conferir os fatos;
  3. teste de 5 s;
  4. narração com tempo por palavra;
  5. mundo em código;
  6. **conferir quadros parados antes de renderizar**;
  7. v1 → comparar → corrigir → final.

**Papéis e agentes**
- **No vídeo foram 12 agentes** (`ANALISE.md:90-95`, `:281-284`):
  - 7 estudaram a diferença: cor, nanquim, luz e sombra, textura, personagens, profundidade e enquadramento, movimento;
  - 1 cuidou do som;
  - 4 reconstruíram: câmera, mundo, personagens e visual final;
  - cada um tinha a sua cópia do projeto e era dono dos seus arquivos; no fim, o Claude juntou tudo arquivo por arquivo.
- **No kit**, a mesma ideia virou processo e arquivo:
  - as 8 frentes do `comparar.py` rodam ao mesmo tempo, uma por processo, e cada uma grava só na própria pasta
    (`comparar.py:1-6`; `SKILL.md:105-110`);
  - o conserto segue a regra de **uma frente dona de cada arquivo** (`SKILL.md:114-115`; `PROMPTS.md:30`), conforme a tabela
    abaixo.

| Frente | Dona de | Prova |
|---|---|---|
| câmera | `camera.js` e `PLANOS` | `SKILL.md:114` |
| mundo | `pecas.js` e `texturas.js` | `SKILL.md:114` |
| personagens | `personagens.js` (o código marca: "frente 'personagens' mexe aqui") | `SKILL.md:115`; `personagens.js:5` |
| visual final | `visual.js` | `SKILL.md:115` |
| ninguém | `main.js` ("laço, não mexa") | `SKILL.md:15` |
| cada short | `historia.js`, o **único** arquivo que muda de short para short | `SKILL.md:15`; `historia.js:2` |

**Divisão de arquivos de um short** (`SKILL.md:30`, `:42`, `:46`, `:64`, `:82-83`, `:91-92`, `:100-109`)
- Tudo fica em `trabalho/<slug>/`:
  - `roteiro.txt`;
  - `narracao.mp3` e `narracao.palavras.json`;
  - `web/`, uma cópia do motor com o `historia.js` do short;
  - `stills/` (`q_NNNN.png`) e `folha.jpg`;
  - `mudo.mp4` e `<slug>-v1.mp4`;
  - `medidas/` (`ref/`, `v1.json`, `v1-360.mp4`);
  - `comparacao/<frente>/` (`numeros.json`, `grafico.png`).

**Checklists**
- **Antes de começar:** versões, `npm install`, `pip install`, chave (`SKILL.md:20-28`).
- **Quadros parados:** procurar (`SKILL.md:85-87`):
  - câmera dentro de casa, árvore ou torre;
  - corrente, poste ou pendural na frente;
  - câmera atravessando o personagem;
  - personagem cortado ou fora do quadro;
  - quadro lavado de cinza;
  - personagem borrado (foco errado).

  Pegar um quadro por plano e mais um em cada transição. Corrigir e conferir de novo.
- **Entrega:** MP4 final, folha de contato, roteiro, fatos conferidos, tabela da comparação e "o que não bateu"
  (`SKILL.md:118-119`).
- **Regras fixas** (`SKILL.md:121-125`):
  - nada de pessoa real;
  - material de terceiro só para medir;
  - texto sem travessão;
  - número só com fonte.

**Pontos de aprovação com a pessoa**
1. Escolher entre 2 ou 3 histórias propostas (`SKILL.md:35`).
2. Ouvir o que foi conferido e o que ficou de fora (`SKILL.md:38`).
3. **Ver o roteiro antes de narrar** (`SKILL.md:42`; `PROMPTS.md:9`).
4. **Ver o teste de 5 s** (`SKILL.md:58`; `PROMPTS.md:11`).
5. Dar o "Aprovado." para narrar e montar (`PROMPTS.md:13`, `:16`).
6. Ver a tabela v1 × final × referência e o que não bateu (`SKILL.md:116`, `:119`).

**Versionamento e QA**
- Versões: `<slug>-v1.mp4` → `<slug>-final.mp4` (`SKILL.md:92`; `motor/remotion/LEIA.md:11`).
- Medidas com rótulo, por exemplo `comparacao … v1` (`comparar.py:3`, `:248`).
- Gráfico v1 × final (`referencia-visual/comparacao-v1-x-final.png`).
- O QA está na Ficha 4.
- O próprio kit foi testado (`README.md:47-53`):
  - numa cópia limpa;
  - numa cópia extraída do zip, em pasta com espaço e acento;
  - com o Remotion instalado do zero.

**Lógica de escolha de estilo: nenhuma.** O kit é de um estilo só. As únicas decisões que ele tem:

| Decisão | Regra | Prova |
|---|---|---|
| Qual história | real, com paradoxo forte, que a referência não contou; fatos com fonte primária | `SKILL.md:35-38` |
| Com ou sem voz | sem ElevenLabs, a saída é só a legenda no ritmo de 3,8 p/s e o vídeo fica mudo | `SKILL.md:27-28`, `:51-55` |
| Chrome ou Remotion | o `render.mjs` é o padrão; o Remotion é opcional e "o mesmo quadro" | `SKILL.md:15`; `motor/remotion/LEIA.md:3` |
| Contra o quê comparar | com referência própria, medir; sem ela, comparar com as metas do `REGRAS.md` (que não tem script: Ficha 4) | `SKILL.md:98`, `:112` |
| Plano apertado | `orbita: 0, deriva: 0` (em cima de ponte, dentro de casa) | `SKILL.md:71` |
| Blender | só se a pessoa quiser ver lá | `SKILL.md:59` |

---

## 4. Comparação interna

### 4.1 As variantes dentro do material

**Critérios usados**
- **Qualidade visual:** distância das metas (gráfico v1 × final) mais o que as imagens mostram.
- **Retenção:** quantas das regras de atenção do `REGRAS.md` a variante cumpre. São seis: fala no quadro 0, 3,8 p/s, câmera sempre
  em movimento, legenda por palavra, luz na virada e fecho irônico.
- **Custo:** tempo de render (`README.md:48-52`), instalação e serviço pago.
- **Robustez:** defeitos conhecidos e conferências manuais necessárias.
- **Porte para o HyperFrames:** quanto código muda.

| Variante | Qualidade visual | Retenção | Custo | Robustez | Porte para o HF |
|---|---|---|---|---|---|
| Motor Three.js + `render.mjs` (padrão) | Alta no mundo: nanquim, textura, luz que conta a história, 10 de 11 medidas melhores que a v1. **Personagens borrados e riscados** (anexo 2.1.E) | Cumpre as 6 regras | Baixo: ~50 s de render para 48 s com placa de vídeo; só ferramentas grátis | Média: quadros parados conferidos à mão, tempos fixos no código, salto na troca de plano | **Fácil**: troca 10 linhas do `main.js` |
| Motor Three.js + Remotion | Igual (mesmo motor: `Short.jsx:5`, `:20`) | Igual | ~2× mais lento (~2 min); licença do Remotion (fora do material) | Igual, mais webpack e React | Desnecessário: o HF faz esse papel |
| Teste no Blender (5 s) | Média-baixa: contorno grosso, brilho especular, sem desfoque, personagem cortado (`teste-blender-entregador.png`) | n/a (5 s, sem voz nem legenda) | Alto: Blender + EEVEE | Baixa: API muda entre versões (`teste5s_blender.py:23-28`, `:81`) | Outro motor |
| Voz ElevenLabs × `legenda_sem_voz.py` | Igual na imagem | A voz real dá 3,785 p/s com pausas curtas; sem voz o vídeo sai **mudo** (Avaliação: perde o principal, porque o formato é narrado) | Pago × grátis | Sem voz, o tempo é sintético (pausa de 0,38 s no ponto) | n/a |
| Ponte (48 s) × casacas (11 s) | Ponte: 7 planos, física, noite completa, 97 placas. Casacas: 2 planos, 24 placas, noite a 55% | Ponte tem a fórmula inteira; casacas é demo: gancho e "Sabe por quê?", mas sem escalada nem fecho irônico | 232 × 74 linhas de `historia.js` | Igual | Igual |
| v1 × final | A final melhora 10 de 11 medidas; a matiz da sombra piora (12% → 14%) e o fundo ainda fica 68% longe (`comparacao-v1-x-final.png`) | n/a | n/a | A final trouxe o desfoque, e com ele o defeito no personagem | n/a |

**Avaliação, o melhor e o pior**
- **Melhor:** o motor Three.js com HyperFrames no lugar do `render.mjs`. Mesmo quadro, sem Puppeteer e sem Remotion.
- **Pior:** o caminho do Blender.
- **Ponto fraco comum a tudo:** o tempo da história está escrito à mão (`historia.js:19-51`, `:113`).

### 4.2 O kit contra o vídeo (`ANALISE.md`)

#### 4.2.1 Onde o kit confirma o vídeo

| Ponto | Kit | Vídeo |
|---|---|---|
| Fórmula do roteiro (gancho paradoxal → escalada → "Sabe por quê?" → explicação → fecho irônico) | `REGRAS.md:11-16` | `ANALISE.md:103-110` |
| Ritmo de 3,8 p/s (3,3 a 4,1); a ponte com 177 palavras e 3,785 p/s em 46,77 s | `REGRAS.md:17`; `narracao.palavras.json` (conta com awk) | 3,78 (3,32 a 4,13), 177 palavras, 46,8 s (`ANALISE.md:48-50`, `:111`) |
| "Não opinar, medir" | `REGRAS.md:4` | `ANALISE.md:34`, `:197` |
| Saturação 0,44; nenhum preto puro (0,2% < 16); brilho ~115 | `REGRAS.md:30-32` | `ANALISE.md:153-155` |
| Luz quente que vira azul-noite na explicação | `REGRAS.md:33`; `historia.js:216` | `ANALISE.md:157` |
| Personagem 2D iluminado, com sombra | `REGRAS.md:41`; `personagens.js:163-166` | `ANALISE.md:144` |
| 8 rostos com os mesmos nomes e 6 poses | `personagens.js:15`, `:93` | `ANALISE.md:58` |
| Cabeça redonda, não "ovo" | `personagens.js:8` | `ANALISE.md:187` |
| Quadros parados: câmera em casa ou árvore, corrente na frente | `SKILL.md:85-87` | `ANALISE.md:72-76` |
| Agentes donos dos próprios arquivos | `SKILL.md:114-115` | `ANALISE.md:95`, `:284` |
| Teste de 5 s com entregador desenhado | `SKILL.md:57-59`; `teste5s_assets.py:15-49` | `ANALISE.md:52-55` |
| Fatos conferidos; "uns setenta" em vez de 74 | `roteiro.txt:1`; `REGRAS.md:19` | `ANALISE.md:40`, `:229` |
| Sem música por cima da fala | `mixar.py:15-30` (não tem entrada de música) | `ANALISE.md:140` |
| 1080×1920 a 30 fps | `main.js:11` | `ANALISE.md:60` |
| Ponte com 2 torres, correntes, tabuleiro de 5 m, tropa em 4 lado a lado | `pecas.js:132-140`; `historia.js:14` | `ANALISE.md:67` |
| v1 com 7 planos e 1.440 quadros (48 s) | `historia.js:20-51`, `:114` | `ANALISE.md:78` |

#### 4.2.2 Números diferentes por métrica ou versão (não é contradição de fato)

| Ponto | Kit | Vídeo | Por que difere |
|---|---|---|---|
| Câmera em movimento | ~96% dos quadros, pelo fluxo óptico (`REGRAS.md:49`) | ~65% (`ANALISE.md:163`, `:293`) | Régua diferente; o kit conta movimento a partir de 0,25 px (`medir.py:138`) |
| Câmera "parada" | 25% pela correlação de fase (`REGRAS.md:50`) | ~80% pela 1ª ferramenta (`ANALISE.md:188`, `:259`) | Versões diferentes da ferramenta |
| Rampa | ~15 quadros do começo ao pico (`REGRAS.md:51`) | ~23 quadros por deslocamento (`ANALISE.md:162`) | Um mede a subida até o pico; o outro, o movimento inteiro |
| Cortes | mediana de 6 por short, **contando troca brusca de luz** (`REGRAS.md:52`) | 12 de 20 com 1 corte ou nenhum (`ANALISE.md:160`) | O kit conta troca de luz como corte |
| Tamanho do estudo | 20,8 min e 37.382 quadros (`REGRAS.md:3`); coerente por dentro: 37.382 / 30 = 1.246 s | 18 min e mais de 32 mil quadros (`ANALISE.md:30`) | (não verificado) |
| Palavras | "uns 230 palavras por minuto de short" (`REGRAS.md:17`) | ~232 palavras por short, mediana (`ANALISE.md:112`) | Taxa por minuto × contagem por short; batem se o short tem ~1 min |
| "Sabe por quê?" | 16 de 20 (`REGRAS.md:14`) | 14 de 20 na fala (`ANALISE.md:108`, `:253`) | O próprio vídeo traz os dois números |
| Motor de render | `render.mjs` como padrão (~50 s para 48 s); Remotion opcional (~2 min) (`SKILL.md:15`; `README.md:48`) | "o Remotion transforma tudo em vídeo"; a v1 renderizou em 53 s (`ANALISE.md:12`, `:60`, `:78`) | Avaliação: os 53 s batem mais com o caminho do Chrome |
| Nome dos arquivos | `pecas.js` + `historia.js`; `REGRAS.md` | `mundo.js`; `STYLE_BIBLE.md` (`ANALISE.md:34`, `:61`) | Versão em construção × versão do kit |
| Planos | 7 planos, 1.440 quadros | "15 planos, 2.025 quadros" (`ANALISE.md:69`) | O vídeo fala da versão em construção |

#### 4.2.3 Contradição real (os dois não podem estar certos ao mesmo tempo)

| Ponto | Kit | Vídeo |
|---|---|---|
| Altura do personagem | **4,2** cabeças medidas; o kit usa 4,1 (`REGRAS.md:42`; `personagens.js:9`) | **~3,5** cabeças (`ANALISE.md:145`, `:183`, `:290`) |
| Grossura dos membros na v1 | 0,121 contra 0,053 = **2,3×**; "128%" no gráfico (`personagens.js:10`; `comparacao-v1-x-final.png`) | "**5×** mais grossos" (`ANALISE.md:184`, `:290`) |
| Nanquim na referência | **~44%** das bordas (`REGRAS.md:35`) | "**~3 de cada 4**" bordas (`ANALISE.md:148`, `:178`, `:290`) |
| Rostos | **8** (`personagens.js:15`) | "**14** rostos" (`ANALISE.md:66`, `:274`), mas 8 em `ANALISE.md:58` |
| Duração | **45** a 78 s (`REGRAS.md:18`). Avaliação: a ponte, com 48 s, só cabe na regra do kit | **55** a 78 s, mediana 61,7 (`ANALISE.md:113`) |
| Modelos 3D | **tudo em código, sem arquivo de modelo** (`pecas.js:1-3`; prédios do Blender em cubos: `teste5s_blender.py:138-158`). Avaliação: contei 23 nomes nos `modelos.add` do exemplo da ponte | "**37 modelos 3D grátis**", "prédios 3D grátis" (`ANALISE.md:54`, `:64`, `:274`) |
| Legenda | **uma** palavra, com maiúscula e pontuação, como foi falada (`REGRAS.md:23`; `main.js:26-31`; imagens com "piada:") | "**minúscula**", "às vezes 2 ou 3 palavras" (`ANALISE.md:141`) |
| Sombra roxa no pôr do sol | o kit **não tem pôr do sol** (só dia → noite azul: `visual.js:33-45`), e a matiz da sombra **piora** na final (12% → 14%: `comparacao-v1-x-final.png`) | o vídeo diz que a sombra marrom era um erro a corrigir (`ANALISE.md:156`, `:182`) |
| Elenco no Blender | no kit o Blender só tem o entregador; o elenco está no `personagens.js` | "desenhou o elenco inteiro em código" no Blender (`ANALISE.md:58`, `:268`) |
| Folhas de contato | 1 miniatura a cada 2 s (`medir.py:98-99`); `folha.py` para imagens soltas | "60 quadros numa imagem" a cada 2 s (`ANALISE.md:170`, `:259`) |
| Soldados | 72 soldados + 1 oficial no tabuleiro (`historia.js:14`, `:93-97`); "uns setenta" no roteiro | "74 soldados" (`ANALISE.md:265`, `:274`) |

#### 4.2.4 Onde o kit vai além do vídeo

1. **Os botões com número**, e nos comentários o valor da v1 e de cada correção (`visual.js:5-14`; `personagens.js:6-12`;
   `camera.js:6-10`).
2. **O contrato do `historia.js`** e o motor determinístico, "tudo função de t" (`SKILL.md:67-78`; `main.js:3`).
3. **O caminho sem ElevenLabs** (`scripts/legenda_sem_voz.py`).
4. **Efeitos sonoros e mixagem com números:** `efeitos.json` e `loudnorm` a −13 LUFS (`mixar.py:28`).
5. **Por que a correlação de fase engana** e o fluxo óptico como régua (`REGRAS.md:49-50`; `medir.py:83-95`).
6. **Os scripts inteiros de medição e comparação** (Ficha 4).
7. **Regras de conduta:** nada de rosto real, material de terceiro só para medir, texto sem travessão (`SKILL.md:122-124`).
8. **O ElevenLabs explicado:** voz da biblioteca só funciona pela API nos planos pagos, e a licença comercial é paga
   (`SKILL.md:25-27`).
9. **Testes no Windows** em cópia limpa e em pasta com acento (`README.md:47-53`).
10. **O 2º exemplo** (casacas) e a função `novoTipo` (`exemplos/casacas-verdes/historia.js:49`).
11. **O teste no Blender inteiro:** casca invertida, chaves de câmera e metadados desligados (Ficha 2).
12. **As 14 imagens de referência,** com o elenco 8×8 e o gráfico v1 × final.

---

## 5. Recomendações para a skill seletora

### O que levar

1. **A receita de roteiro do estilo A** (`REGRAS.md:9-19`):
   - gancho-paradoxo de 10 a 16 palavras falado no quadro 0;
   - cenário em 1 ou 2 frases;
   - 3 a 6 batidas de escalada com 1 ou 2 piadas;
   - "Sabe por quê?";
   - mecanismo + comparação do dia a dia;
   - fecho irônico;
   - palavras = segundos × 3,8 (`SKILL.md:42`);
   - checagem de fatos com fonte primária e números sem prova fora do texto.
2. **O "contrato numérico" do estilo A,** a tabela da Ficha 1, como critério de aceite: saturação 0,44, menos de 0,2% dos pixels
   abaixo de luma 16 (`REGRAS.md:31`), nanquim ~44%, fundo a ~15% da nitidez, 4,1 a 4,2 cabeças, membro de 0,053, câmera em movimento em ~96% dos quadros, legenda
   a 74%, −13 a −14 LUFS.
3. **O motor web inteiro como base do estilo A no HyperFrames** (anexo 2.1.C): `camera.js`, `visual.js`, `personagens.js`,
   `pecas.js`, `texturas.js` e `main.js`. Tudo já é função de t, igual ao que o HF exige (`HF:runtimes.md:3`).
4. **O checklist de quadros parados** (`SKILL.md:85-87`), com "um quadro por plano e um em cada transição".
5. **A regra "uma frente dona de cada arquivo"** quando houver agentes em paralelo (`SKILL.md:114-115`).
6. **O QA por medição** (Ficha 4) como etapa de todas as famílias: `medir.py`, `comparar.py` e `folha.py`.
7. **O `legenda_sem_voz.py`** como tempo provisório, e o formato `efeitos.json` + `mixar.py` para efeitos locais.
8. **Os prompts do anexo 2.1.B**, sem os do ElevenLabs, como roteiro de conversa com a pessoa.

### O que adaptar

1. **Consertar o motor antes de usar:**
   - (a) personagem no passe de profundidade, com corte pelo alfa (anexo 2.1.E);
   - (b) troca de plano sem salto: órbita e deriva com rampa, ou a chave inicial do plano seguinte calculada a partir de onde a
     câmera parou (anexo 2.1.A);
   - (c) ler de fato o `foco` dos PLANOS, ou apagar o campo;
   - (d) textura de personagem em 512×1024;
   - (e) respingos com mais lados (`historia.js:107`).
2. **Narração local:** VoxCPM2 → Whisper local com tempo por palavra → tokens do próprio roteiro → `palavras.json` (anexo 2.1.D).
   Conferir 3,4 a 4,1 p/s.
3. **Tempos a partir de âncoras de palavra** em vez de números fixos. Exemplos:
   - "o plano começa 2 quadros antes da 1ª palavra da frase";
   - "a noite sobe nos 0,8 s antes do 'Sabe'";
   - "o efeito entra na palavra-gatilho".

   É o mesmo princípio da `motion-edit-yt`, em que "o tempo das cenas se ajusta sozinho à fala".
4. **Efeitos:** biblioteca local no lugar do `sfx.py`. Mixagem com `loudnorm` em duas passadas (Avaliação).
5. **Windows:** os comandos de bash do `SKILL.md` (`cp -r`, `for … &`) viram PowerShell. Rodar o `roteiro.py` com legendas em
   português exige trocar "you see" por "sabe por quê".
6. **Vídeo de marca:** figurinos novos no `novoTipo` (uniforme de time, camisa de pesca, boné) e tom menos irônico (Avaliação).
7. **QA:** um modo "contra metas", com um JSON das metas do `REGRAS.md`, para quando não houver vídeos de referência
   (`comparar.py:30-32`). E duas checagens locais que hoje faltam:
   - o personagem está nítido?
   - a câmera está dentro de algum objeto? (Avaliação: dá para checar com raycast no próprio Three.js.)
8. **Legenda:** decidir entre maiúscula com pontuação (kit) e minúscula (vídeo), e embutir a fonte.

### O que descartar, e por quê

1. **`scripts/narrar.py` e `scripts/sfx.py`:** ElevenLabs é pago e proibido pela política LOCAL_GPT.
2. **`motor/remotion/*`:** o HyperFrames faz o mesmo papel. Evita React, webpack e a licença do Remotion.
3. **`motor/render.mjs`:** substituído pelo render do HF. Puppeteer e servidor próprio deixam de ser necessários.
4. **`scripts/blender/*`:** outro motor, abandonado pelo próprio autor. Contorno grosso, sem desfoque, API instável entre versões
   (Ficha 2).
5. **Baixar shorts de terceiros como rotina:** só para medir, de vez em quando, sem guardar no projeto (`SKILL.md:123`).
   Avaliação: baixar do YouTube pode ferir os termos do site.
6. **O campo `foco` dos PLANOS como está:** hoje não faz nada (Ficha 1, item 14).

---

## 6. Dados para o seletor

| Estilo | Família | Nichos/temas ideais | Gatilho de atenção | Custo (baixo/médio/alto) | Tempo de produção | Motor | Pronto para usar? |
|---|---|---|---|---|---|---|---|
| 2D chapado em mundo 3D com nanquim (estilo Ricks Clips; kit `shorts-animados-3d`) | A (+D na legenda) | Curiosidade histórica com paradoxo; "por que" de física ou engenharia do dia a dia; costumes e ordens estranhas. **curiosidades** direto; **vídeo de marca** com figurino novo (uniforme, camisa de pesca) e tom ajustado (Avaliação); **infantil** fraco (Avaliação) | Paradoxo falado no quadro 0; 3,8 p/s quase sem pausa; câmera sempre viajando; legenda palavra a palavra; luz vira azul-noite no "Sabe por quê?"; fecho irônico (`REGRAS.md:11-17`, `:23`, `:33`, `:49`) | Médio: mundo e elenco em código para cada história; render de ~1 s por segundo com placa de vídeo (`SKILL.md:94`) | 1º short do estilo: ~10 h de Claude, com o estudo (`ANALISE.md:18`). Shorts seguintes: (não verificado) | Three.js → HyperFrames (portar: anexo 2.1.C) | **Não ainda.** Falta: portar para o HF, trocar o ElevenLabs por VoxCPM2 + Whisper, consertar o desfoque no personagem e tirar os tempos fixos |
| Variante Blender (casca invertida) | A | Nenhum recomendado | n/a | Alto | n/a | Blender | Não: descartar |
| Legenda palavra a palavra seca, com pulinho de 0,08 s | D (sub-técnica) | Qualquer short narrado e rápido | Troca a cada ~0,26 s (1 / 3,8) | Baixo | Minutos | Canvas 2D dentro do HF | **Sim:** copiar `visual.js:117-127` e `main.js:26-31` |
| QA por medição contra a referência | Transversal | Qualquer estilo que tenha referência medível | n/a (é controle de qualidade) | Baixo | (não verificado; roda em CPU) | Python + OpenCV + ffmpeg | **Quase:** falta o modo "contra metas" e as checagens locais (foco, câmera dentro de objeto) |

---

## 7. Lacunas e dúvidas

### O que precisa de teste prático

1. **Nada do kit foi executado** (regra de somente leitura). Os tempos de render vêm do `README.md`, e os números de medição vêm do
   `REGRAS.md` e do gráfico.
2. **Defeito do desfoque e do nanquim no personagem:** a causa está no código e o efeito aparece em 6 imagens, mas o conserto
   proposto não foi renderizado (anexo 2.1.E).
3. **Salto de câmera em 8,6 s:** só a conta (~19 m), sem render (anexo 2.1.A).
4. **Porte para o HyperFrames:**
   - o motor precisa de WebGL2 com MSAA e textura de profundidade (`visual.js:91-93`);
   - a fonte "Arial Black" tem de existir na máquina de produção;
   - o tempo de render no HF é desconhecido.

   Tudo isso exige um teste.
5. **Narração local:**
   - não se sabe se o VoiceStudio (VoxCPM2) entrega tempo por palavra;
   - também não se sabe a precisão do Whisper local em pt-BR para a legenda de uma palavra só;
   - a velocidade do VoxCPM2 tem de dar 3,4 a 4,1 p/s.

### O que falta no kit

6. **As medidas da referência:** `medidas-ref.json`, `STYLE_BIBLE.md`, `personagens-ref-manual.json`. Sem elas não dá para
   reproduzir o gráfico, e o `comparar.py` não roda sem vídeos de referência (Ficha 4).
7. **Os áudios** (`narracao.mp3`, `sfx/*.mp3`). Não dá para ouvir o padrão de voz nem conferir os −13 LUFS.
8. **A licença.** Não há licença declarada, e "grátis" não autoriza reuso.
9. **O que o vídeo cita e o kit não traz:**
   - a ferramenta de folhas de 60 quadros a cada 2 s (`ANALISE.md:170`);
   - o elenco feito no Blender (`ANALISE.md:58`);
   - os "37 modelos 3D grátis" (`ANALISE.md:64`).

### O que está contraditório

10. **Kit × vídeo** (seção 4.2.3): 3,5 × 4,2 cabeças; 5× × 2,3× nos membros; ¾ × 44% de nanquim; 14 × 8 rostos; 55 × 45 s de
    duração mínima; minúscula × maiúscula na legenda. Saber qual número vale exigiria medir a referência de novo.
11. **Dentro do próprio kit:**
    - **Virada:** a regra pede "Sabe por quê?" logo depois do gancho ou entre 65% e 88% (`REGRAS.md:14`), mas a ponte vira em
      54,5% (Avaliação: conta sobre o JSON). A regra está larga demais, ou o exemplo foge dela?
    - **Saturação:** o `REGRAS.md:30` aponta `VIS.saturacao` como o lugar da meta 0,44, mas o botão vale 0,96 e é multiplicador
      (`visual.js:10`, `:82`). São unidades diferentes.
    - **Sombra:**
      - a meta é matiz ~244° (`REGRAS.md:34`);
      - a cor do botão `#5f8cf2` tem matiz ≈ 222° (Avaliação: conta HSV);
      - a medida da sombra piorou na final (`comparacao-v1-x-final.png`).
    - **Personagens medidos à mão:** "5 personagens" (`REGRAS.md:40`; `comparar.py:6`) × "6 quadros" (`comparar.py:138`) ×
      "38 cabeças" no vídeo (`ANALISE.md:187`).
    - **Duração do casacas:** "um de 10 s" (`SKILL.md:17`; `README.md:44`) × `DUR = 11.0` (`exemplos/casacas-verdes/historia.js:10`).
    - **`W.ceu`:** "pode ser vazio" (`SKILL.md:73-74`) × obrigatório no código (`visual.js:38`).

### Outras dúvidas

12. **Placa que gira só em Y** (`personagens.js:180-183`): como fica em câmera alta, olhando de cima? (não verificado).
13. **Tempo real de um short novo** com o kit pronto: não foi medido. O vídeo só promete "bom na primeira versão" (`ANALISE.md:206`).
14. **Termos do YouTube** para baixar shorts de terceiros e medir: fora do material (Avaliação).

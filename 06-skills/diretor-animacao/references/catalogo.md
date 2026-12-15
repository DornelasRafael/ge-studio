# Catálogo de estilos (fichas curtas)

As notas do seletor ficam em `estilos.json`. Os detalhes e as provas, em `C:\GE_Studio\03-pesquisa\estudos-animacao\relatorios\`
(números entre parênteses = relatório).

## a-cartoon-3d — Cartoon 3D com nanquim (A)
- **Look:**
  - personagens-cartão 2D com contorno ameixa grosso-fino, iluminados pela cena e com sombra de contato;
  - mundo 3D com nanquim nas bordas;
  - par laranja × azul, sombra ~0,5× a luz (violeta no pôr do sol), sem preto puro;
  - fundo desfocado só em close e plano médio;
  - texturas pintadas à mão por código.
- **Quando:**
  - curiosidade com causa física visível, história, lenda, "por quê" do dia a dia;
  - vídeo de marca com história e humor visual (ex.: "por que a camisa de pesca tem proteção UV?", o uniforme que aguenta o jogo
    debaixo de chuva), com figurinos próprios (uniforme do time, camisa de pesca, boné);
  - infantil com humor visual (com figurinos próprios).
- **Números:** seção 2 de `qa.md`. Câmera: deslize de 18–40 q, avanço de 0,15–0,35 %/q, corte acima de ½ largura ou 40 % de
  zoom, tranco de 7 q (01, 02, 04).
- **Molde:** `moldes/a-cartoon-3d` (LEIA.md). Custo alto no 1º vídeo de cada mundo; o motor e o elenco-base são
  reaproveitados.

## b-3d-processo — Explainer 3D low-poly de processo (B+E)
- **Look:** bonecos low-poly agindo (cava, carrega, martela), máquinas e partículas mostrando o fluxo, vista em corte,
  legenda palavra a palavra, P&B no "erro".
- **Quando:** "como é feito / como funciona" (obra, indústria, agro, comida, infraestrutura).
- **Números:** densidade ≥ 2,5; pergunta escrita aos 0,2 s; câmera "enquadrar" pelo tamanho do alvo (03).
- **Receita:** storyboard JSON declarativo → `renderAt(t)` em three.js no HyperFrames. Escrever o próprio código: o kit de
  referência não tem licença.

## flat-world — Mundo chapado vetorial (E+C)
- **Look:** formas chapadas com 1 gradiente + luz de borda, viagem de escala, personagens pequenos como referência,
  `sine.inOut` + mola 0,15, trilha de synth ambiente.
- **Quando:** ciência, saúde, educação, "o que tem dentro de X". **Evitar** com pessoas e eventos reais.
- **Receita:** HyperFrames nativo (SVG/GSAP); linguagem do huashu-motion, MIT (07 §2.6).

## whiteboard — Desenho à mão (G)
- **Look:** traço que segue a velocidade da caneta, boil a cada 2–3 q, 1–2 tintas, escrita ~0,5 s depois da frase, foley de
  marcador.
- **Quando:** "por quê", cadeia de causas, ensino; fábulas e histórias com lição.
- **Receita:** HyperFrames SVG (07 §2.6; 10, Ink Theater, só a ideia).

## motion-frases — Motion de frases (D)
- **Executor:** `motion-edit-yt`. Roteiro de 7 frases, ~15 s, estilo fixo medido.
- **Quando:** clientes, frases de impacto.

## kinetic-type — Tipografia cinética livre / pôster editorial (D)
- **Look:** tipo gigante, troca de estilo a cada 2–3 s, grid suíço, régua de cor.
- **Quando:** gancho, manifesto, lista de até ~5 itens.
- **Receita:** HyperFrames + registry; templates `frame-kinetic-type`, `frame-swiss-grid` e `frame-vignelli` do open-design
  (08).

## data-story — Infográfico / dados (E)
- **Look:** número que cresce, linha que se desenha, diagrama que se ramifica, cartões.
- **Quando:** números, finanças, rankings, processos com etapas.
- **Receita:** registry (`data-chart`), `frame-nyt-graph`, `frame-decision-tree` (08, 09, 10). Sempre uma comparação do dia
  a dia por número.

## photo-led — Imagem animada com atmosfera (M)
- **Look:** foto ou ilustração nova com zoom contínuo (Ken Burns), parallax de camadas, fumaça, luz pulsando, título grande
  em 1 s.
- **Quando:** comida (café!), viagem, produto e marca (Reels de Instagram), nostalgia.
- **Receita:** imagens pela `cine-studio-ai` (passo manual) + HyperFrames (07, 08, 09).

## colagem-editorial — Colagem editorial (F+E)
- **Look:** prints e documentos reais, recortes, marca-texto na palavra, "olhe esta linha".
- **Quando:** evidência com material real (notícia, história documentada).
- **Evitar:** conceito sem material, porque "vira evidência falsa" (07).

## papel-recortado — Papel recortado com personagem (F+C)
- **Look:** personagens e cenários de papel com sombra real, boil de stop-motion.
- **Quando:** infantil, fábulas.
- **Receita:** canvas no HyperFrames (07, 08, 09). Molde a construir.

## ink-theater — Teatro de nanquim (G+E+C)
- **Look:** traço vivo, mascote, engenhoca absurda explicando a ideia.
- **Quando:** ideias abstratas, produtividade, finanças, psicologia, infantil simples.
- **Receita:** reescrever a ideia do OpenMontage (AGPL: não copiar) (10).

## cartoon-2d-longo — Cartoon 2D de storyboard, 16:9 longo (C+E)
- **Look:** 14 tipos de plano disparados pela palavra (contador, versus, tabela, mapa, polaroid…), cenários 2D, luz noir.
- **Quando:** vídeo longo (3–15 min) de golpes, negócios, psicologia, história estranha.
- **Receita:** reescrever (referência sem licença) (05).

## pixel-8bit — Pixel art (H)
- **Look:** sprites quantizados a 8–12 fps, paleta curta.
- **Quando:** infantil, games, nostalgia.
- **Receita:** template `8-bit-orbit-video-template` do open-design (08).

## edicao-gravacao — Edição de gravação (L)
- **Executor:** `editar-video`. Só quando houver gravação.

## Fora (pagos ou de outro motor, só com autorização)
- Vídeo de IA (Seedance, Kling, LTX).
- ElevenLabs.
- After Effects (MCP).
- Templates Pro do HyperFrames (`style-sampling`).
- Blender (outro motor, licença GPL do MCP).

## cgi-produto-neon — CGI de produto com neon (B+K)
- **Origem:** vídeo "Curioseable" (carregador do celular, 24 s, espanhol), analisado em 01/12/2026. Só técnica e estrutura.
- **Look:** objetos 3D realistas sob luz de estúdio; fundo degradê roxo → verde-limão; a corrente vira linha neon ciano que percorre o
  caminho real (cabo → ponte de diodos → capacitor → transformador → cabo USB → bateria). Câmera sempre em movimento (órbita,
  empurrão, chicote); só ~3 cortes secos em 24 s; profundidade de campo rasa. Sem legenda queimada; marca no topo.
- **Estrutura:** uma imagem nova por frase, na ordem do caminho da energia. Gancho de curiosidade, "o segredo" no meio, fecho.
- **Quando:** "como funciona / o que tem dentro de" objeto do dia a dia (carregador, fone, micro-ondas, geladeira, bateria).
- **Receita local:** three.js no hospedeiro do molde A (câmera, bloom, grade, legenda), com objetos procedurais (cilindros,
  caixas arredondadas, bobinas) e materiais PBR; linhas neon por emissão + bloom; fumaça e partículas por pontos. Não é
  fotorrealismo: é "tecnológico estilizado".
- **Fora do alcance sem Blender:** modelos de componentes reais com texto legível e acabamento de render de estúdio.

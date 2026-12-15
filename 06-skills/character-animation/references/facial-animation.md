# Rosto, expressões e fala

## Descobrir o que o personagem tem
`inspecionar_glb.py` → `face`: `morphs` (blendshapes), `expressoes`, `visemas`, `mandibula_osso`, `lip_sync` = `visemas` | `osso_mandibula` | `sem_controle`.
**O rig automático do Meshy não cria rosto**: espere `sem_controle` em personagens do Meshy.

## Usar o que existe (contrato)
- Expressões: `"expressoes": [{"nome": "surprise", "start": 1.6, "duration": 1.2, "transition": 0.2, "peso": 1}]` — o nome passa pelo mapa `manifesto.expressoes` (id → morph real).
- Piscar: `"piscar": true` (determinístico; precisa de morph mapeado em `expressoes.blink`).
- Fala: `"fala": {"palavras": [{"ini": 1.0, "fim": 1.4}], "morph": "jawOpen"}` ou `"osso": "Jaw", "angulo": 18`. As palavras vêm do Whisper/WhisperX que o estúdio já usa (`palavras.json`). Também aceita `"visemas": [{"t": 1.0, "v": 0.8}]`.
- Sobrancelhas/olhar/cabeça: `articulacoes` em ossos de cabeça/olhos, quando houver.

## Quando não há controle (`sem_controle`) — soluções, em ordem de custo
1. **Sem boca animada**: gesto de fala (`talk`, `talk_passionate`) + leve aceno de cabeça via `articulacoes`; câmera mais aberta. (grátis)
2. **Rosto 2D por cima (testado num personagem do Meshy)**: `templates/nucleo/rosto2d.js` → `criarRosto2D(ator.raiz, cfg)` logo após `criarPersonagem`, e `rosto.aplicar(t)` depois de `poseEm`. Exemplo pronto: `examples/remotion-rosto2d/src/Raiz.tsx`.
   - Cobre a boca pintada com um remendo da cor da pele (amostrada na textura) e desenha bocas A, E, O, U, M, F e X (repouso) em canvas, projetadas no rosto (DecalGeometry) e presas ao osso da cabeça. Sem arquivos de imagem, sem custo.
   - Formas pela fala: `python scripts/visemas_texto.py <palavras.json> <audio.wav> <saida.json> [--ini s --fim s]` (vogais da palavra + volume da voz).
   - Use um GLB **sem** a forma `boca_aberta` (ela desalinha o adesivo); para piscar, crie só `piscar` (`rosto_formas.py ... - piscar`).
   - Medidas (glTF: Y para cima, frente +Z): centro da boca na superfície, `profundidade` ≥ 0,4 se a boca do modelo for escavada, `remendo` um pouco maior que a boca pintada.
   - Limites: de frente e de leve ótimo; em três quartos aparecem restos da boca original; de perfil não serve.

3. **Criar boca_aberta e piscar no Blender (grátis, testado num personagem do Meshy)**: `scripts/rosto_formas.py`. Funciona em personagem do Meshy com o rosto pintado na textura e a boca desenhada aberta: o queixo desce e o desenho da boca estica; o olho achata até uma linha.
   - Medir: renderize o rosto de frente em ortográfica (câmera em Y=-2, ortho 0.5, centro Z da cabeça) e leia olhos (centro e raio) e boca (lábio de cima, queixo, meia largura) em metros → `rosto_medidas.json` na pasta do personagem.
   - Rodar: `blender -b --factory-startup -noaudio --python scripts/rosto_formas.py -- <v01.glb> <v02.glb> <rosto_medidas.json> [prefixo_prévias]` (nunca sobrescreve; exporta sem normais das formas, que deixavam um risco no queixo).
   - Manifesto: `"expressoes": {"blink": "piscar"}`, `"fala": {"morph": "boca_aberta"}`.
   - Fala pelo áudio (melhor que pelas palavras): curva por quadro do volume da voz (passa-faixa 200–3500 Hz, RMS por quadro, 28 dB abaixo do pico = fechada, abre rápido e fecha mais devagar) → `"fala": {"visemas": [{"t", "v"}]}`.
   - Limites: a boca nunca fecha de todo (o desenho é aberto); sem formatos de vogal; malha esparsa no rosto deixa uma leve sombra no queixo com a boca bem aberta.

Diga a limitação à pessoa antes de prometer lip sync.

Não instale ferramentas de voz ou lip sync sem necessidade: a voz vem das skills do estúdio; aqui só se lê o tempo das palavras.

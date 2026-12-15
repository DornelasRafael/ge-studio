# Aprendizados (vídeo Tendencia Esportiva)

- [x] motion-mapa · a fala no tempo da sequência sai de `05-ferramentas/edicao/scripts/fala_sequencia.py` (frases + tempo exato de cada corte; `--palavras ini fim` para um trecho) · 02/12/2026
- [x] motion-mapa · o Whisper põe a 1ª palavra de vários takes no 0,00 do bruto: gatilho na 1ª palavra de um take usa o tempo exato do corte · 02/12/2026
- [x] motion-mapa · com o limite de 1,5 a 3,5 trocas por 10 s, os cortes já gastam ~1,5; telas cheias de corte a corte e câmera em deriva (não punch) cabem sem estourar · 02/12/2026
- [ ] motion-mapa · assinatura de marca sem a frase na fala vira cauda depois da fala e aumenta o vídeo (perguntar antes) · 02/12/2026 (talvez só deste vídeo)
- [x] motion-render · o Remotion ainda não está instalado na máquina e a instalação pede o OK da pessoa: perguntar junto com a aprovação dos assets, para um "aprova tudo até o rascunho" não parar no render · 02/12/2026
- [x] motion-render · Remotion 4.0.548 instalado por vídeo em `remotion/` (246 MB); o postinstall do esbuild não roda (npm allowScripts), mas o binário `@esbuild/win32-x64` já vem e o bundle funciona; o Chrome Headless Shell baixa sozinho no 1º render · 02/12/2026
- [x] motion-render · Remotion: sobreposição em ProRes 4444 precisa de `--image-format=png --pixel-format=yuva444p10le` (sai yuva444p12le com alfa real); `Config.setOverwriteOutput(false)` garante nunca sobrescrever · 02/12/2026
- [x] motion-render · Remotion: fontes locais com FontFace + delayRender no módulo do tema; composição `previa` (gravação + itens + legenda) para conferir quadros no contexto, e a entrega montada pelo ffmpeg a partir dos renders (`scripts/motion_render.py conferir|rascunho|xml`) · 02/12/2026
- [x] motion-render · tela cheia que começa/termina no meio de um take vai com alfa nas pontas (abre e fecha sobre a gravação), não em MP4 opaco · 02/12/2026
- [x] motion-render · a 1ª página da legenda já entra inteira no quadro 0 (é a capa do gancho); sem isso o 1º quadro sai com a legenda apagada · 02/12/2026
- [x] motion-render · dividir por item entre agentes (base comum congelada: tema, Root, prévia; cada um só no próprio arquivo, sem render final) deixou 7 animações prontas em ~10 min; render final de tudo (8 arquivos, 1080x1920) levou ~3 min com concurrency 14 · 02/12/2026
- [ ] motion-render · consumo de tokens do Remotion neste vídeo: 3 ajudantes Opus de ~180 a 200 mil tokens cada + o agente principal (anotar para comparar com o HyperFrames) · 02/12/2026
- [x] camera · câmera do render final calculada sobre o 4K original (`05-ferramentas/edicao/scripts/camera.py rostos|plano|render`): YuNet no proxy 540x960, plano numerado em `_CLAUDE/camera/plano_vNN.json`, zoom por cv2 (lanczos) no 4K e redução lanczos para 1080x1920; ~3 min para 53 s · 02/12/2026
- [x] camera · neste material a pessoa às vezes está enquadrada alta (IMG_2388: olhos a 25 % da altura): no plano fechado os olhos ficam em ~27 % porque a câmera não pode passar da borda; avisar em vez de forçar · 02/12/2026
- [x] camera · tela cheia com alfa nas pontas (mo03) só esconde a câmera nos quadros realmente opacos: medir o alfa por quadro antes de pôr um salto de escala "escondido" · 02/12/2026
- [x] entrega · cor: iPhone mistura yuvj420p (faixa cheia) e yuv420p (limitada); ler a faixa de cada original e escrever in_range/in_color_matrix=bt709 nas duas pontas do cano rgb. O material já desce abaixo de 16 (bruto com mínimo 3) e a correção leve aprofunda as sombras (~3 % dos pixels abaixo de 16 nos quadros escuros); o corte para a faixa legal acontece na volta RGB→YUV do entrega.py, e depois do H.264 alguns pixels voltam a cair pouco abaixo de 16 (ruído normal do codec) · 02/12/2026
- [x] entrega · as animações do Remotion (ProRes e MP4) saem em BT.601 (conferido pelas cores do tema): compor em RGB lendo cada uma com a matriz certa e voltar para BT.709 limitado · 02/12/2026
- [x] entrega · a correção de cor que a pessoa aprova num comparativo 1080 deve rodar depois da redução para 1080 (hqdn3d e unsharp dependem da resolução) · 02/12/2026
- [ ] sfx · a biblioteca local tem 19 arquivos e só 17 sons diferentes (whoosh = whoosh-short e click = click-soft são o mesmo arquivo); faltam plaquinhas de placar, carimbo, máquina de costura, passos, vapor e neon. Variações por altura (asetrate) para não repetir em 20 s · 02/12/2026
- [x] sfx · loudness final: ganho fixo medido + limitador a -1,5 dBFS, corrigindo o ganho até ±0,15 LU (sem loudnorm dinâmico) · 02/12/2026
- [x] entrega · FFmpeg 9: as opções -color_primaries/-color_trc do codificador não chegam ao arquivo quando há filtro; `setparams=...` no fim do grafo resolve (já no entrega.py). Para corrigir só as marcas: `-c copy -bsf:v h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1` · 02/12/2026
- [x] entrega · intermediário da câmera sem perda (1080x1920 yuv444p) tem 2,2 GB e o .gitignore não pega .mkv/.wav do projeto: apagar depois do render ou ignorar · 02/12/2026
- [x] sfx · trilha só CC0, nunca com crédito obrigatório (CC BY proibido) · 02/12/2026
- [x] sfx · música de fundo mais alta: 14 dB abaixo da voz (20 dB quase não se ouvia) · 02/12/2026

## Decisão da pessoa em 02/12/2026 (aplicada; 6 e 11 a 16 aprovadas em seguida)
- Viram regra: 1 música só CC0 · 2 música 14 dB abaixo da voz · 3 escolher música ouvindo só o áudio · 4 correção leve com nitidez e menos ruído, 1080x1920 do 4K, com antes e depois · 7 (só GE) assinatura fora da fala: perguntar antes, aumenta o vídeo · 8 (só quando pedir para acelerar) dividir animações entre agentes · 9 avisar enquadramento alto em vez de forçar zoom · 10 próximos vídeos com WhisperX, YuNet, MediaPipe, BEN2, Depth Anything, CLAP, SAM 2 (instalar só com OK)
- Não vira regra: 5 assinatura só escrita (cada vídeo tem assinatura personalizada)

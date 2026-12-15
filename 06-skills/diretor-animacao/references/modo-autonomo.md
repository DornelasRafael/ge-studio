# Modo autônomo: do prompt ao vídeo pronto (lições de 01/12/2026)

Objetivo do usuário: "jogar um prompt e receber o vídeo pronto". Nos testes do café (v1, v2) e do carregador, isto funcionou. Aqui
estão a ordem, os contratos e as armadilhas, para repetir sem tentativa e erro.

## Ordem (cada passo com o arquivo que prova)
1. **Pedido → perfil → seletor** (`selecao.md`, `scripts/selecionar.py`) → `direcao/DIRECAO.md`. Padrão: parar para o OK de estilo e roteiro;
   no modo "direto" (pedido explícito do usuário), registre isso na `ficha.md`.
2. **Roteiro** na fórmula do estilo (`roteiro.md`), com fontes (`roteiro/FONTES.md`) — pesquise na web os fatos citados.
   Palavras = segundos × palavras/s da voz medida (voz de referência do estúdio no VoxCPM2 ≈ 3,4 p/s).
3. **Voz:** `python scripts/producao_voz.py --projeto <pasta> --ref <wav>` (narra frase por frase, destrava o motor, alinha as palavras e confere).
4. **Beats e história:** um `historia.json` com `planos: [{cena, ini, fim, luz, kicks}]`, tempos ancorados nas palavras. **Os ids dos beats
   e o `historia.json` são o contrato com o áudio:** o mesmo áudio serve para vários estilos do mesmo vídeo se ids e tempos não mudarem
   (foi assim que o café ganhou 3 estilos sem refazer a trilha).
5. **Áudio:** `gerar_cues_*.py` → `sintetizar_*.py` → `mixar.py` (−14 a −14,5 LUFS, pico ≤ −1,5 dBTP).
6. **Imagem:** motor do estilo (3D: hospedeiro do molde A; vetorial: HTML/SVG/GSAP; neon: `host-neon.ts`). Stills de TODOS os beats antes do render.
7. **Render** com 2 workers e **QA** (`moldes/a-cartoon-3d/qa/qa_video.py --ritmo legivel|denso`): deve PASSAR nas regras.
8. **Entrega:** `ficha.md`, `INDICE.md`, `POSTAGEM.md` (se for para publicar), commit.

## Armadilhas que custaram horas
- **Whisper do VoiceStudio disputa a placa de 6 GB com o VoxCPM2** e deixa a geração ~10x mais lenta: descarregar (`POST /model/unload/transcription-asr`) e
  narrar com `--sem-transcricao`. Se uma frase passar de ~7 min, matar o processo `voxcpm2_subprocess` (ele reinicia sozinho) e repetir.
- **Render e narração ao mesmo tempo na GPU** travam um ao outro. Narre primeiro; renderize depois. Render de 3D vetorial/neon é leve (0,07 s por quadro);
  o 3D com nanquim da v1 custa 0,36 s por quadro.
- **faster-whisper + `av` novo** falha ao abrir o arquivo (`metadata_errors`): o `alinhar_palavras.py` lê o áudio pelo ffmpeg.
- **Repetição de cenário** foi a causa do "vídeo repetitivo e bugado" da v1: 35 planos sobre 12 cenários. Regra: **cada beat é uma imagem diferente**.
- **Cortes demais** (feedback de 02/12/2026): os 35 planos em 65 s (7–10 cortes/10 s) cansam em vídeo com texto. A regra "≥ 3 cortes/10 s" é de infantil/
  colorido. Para curiosidade/explicação e qualquer vídeo com texto use o ritmo `legivel` (1,5–3,5 cortes/10 s, plano de 3–6 s, uma ideia por plano); ver `qa.md`.
- **Legenda a 74 % da altura** fica sob os botões dos apps: usar ~62 % (borda de baixo acima de y 1248).
- **Caminho de arquivo com mais de 260 caracteres** quebra o clone de repositórios grandes no Windows (`git config core.longpaths true`).
- **Agentes em paralelo:** um dono por arquivo e contrato de interfaces antes; **no máximo 1 Opus + 1 Sonnet** (pedido do usuário). O limite de uso do plano
  derrubou 7 agentes ao mesmo tempo: peça a cada agente para salvar tudo e listar "FALTOU" ao parar.
- **Preço, números e datas** do roteiro: confirmar na fonte no dia de publicar.

## Tempos reais (RTX 4050 6 GB)
Narração de 65 s ≈ 30 min (com o motor saudável ≈ 1 min por frase); render do café v1 (3D nanquim) 3 min; v2 (vetorial) 1,5 min; carregador (3D neon) 1,2 min.

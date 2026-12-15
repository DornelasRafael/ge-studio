# Instalar o GE Studio numa máquina

Revisar este arquivo sempre que entrar programa, modelo ou biblioteca nova.

## Passo a passo (pedir ao Claude)
> Siga 05-ferramentas/maquina/MIGRACAO.md e RECRIAR-AMBIENTES.md deste repositório. Confira antes de instalar, simule primeiro,
> me avise o que eu preciso fazer à mão e pare se algo falhar.

1. Programas básicos e `git clone` do repositório em `C:\GE_Studio` (RECRIAR-AMBIENTES.md, partes 1 e 2).
2. `preparar-maquina.ps1 -Simular`, conferir, depois sem `-Simular` (partes 3 e 4).
3. VoiceStudio + VoxCPM2 para a narração (parte 5).
4. Conferência final (parte 6).
5. Abrir uma sessão nova do Claude Code em `C:\GE_Studio` (as skills só carregam numa sessão nova).

## O que só a pessoa faz
- Instalar o Claude Code e entrar na conta; `gh auth login`.
- Adobe Creative Cloud + Premiere Pro (testado com o Premiere Pro 2026). Testar o XML: `05-ferramentas\edicao\validacao-xml.md`.
- Chave do Meshy, se for usar personagens 3D (colar só no add-on do Blender e no MCP; nunca no Git).
- Instalar o add-on dentro do Blender (Preferences > Add-ons) e clicar em Connect, se for usar o Blender.
- No app VoiceStudio, salvar a voz da GE a partir da referência `05-ferramentas\voicestudio\referencias\limpas\ref-antonio-edge.wav`.

## Backup (opcional)
O Git não leva gravações, renders nem áudios gerados. Para guardar esses arquivos num HD externo:
`powershell -ExecutionPolicy Bypass -File 05-ferramentas\maquina\backup-hd.ps1 -Destino E:\Backup-GEStudio -Simular` (conferir) e
depois sem `-Simular`. Numa máquina nova, copie `E:\Backup-GEStudio\GEStudio\*` por cima de `C:\GE_Studio\` depois do clone.

## O que é baixado de novo (não vai no Git nem precisa ir no HD)
Ambientes Python e node_modules; runtime do VoiceStudio (~12 GB); modelos de IA (VoxCPM2, Whisper); Blender; recursos do Poly Haven (baixados pelo add-on quando usados).

## Atenção: placa de vídeo
Se a máquina tiver placa AMD: não há CUDA. VoxCPM2 e Whisper rodam no processador (bem mais lentos) e o
`preparar-maquina.ps1` roda **sem** `-VoiceStudio` (RECRIAR-AMBIENTES.md, parte 1). **Testar o tempo de narração antes de contar com ela.**

## Edição de gravações (`/editar`)
- **Já vem no `preparar-maquina.ps1`** (venv do motion-edit-yt): faster-whisper, WhisperX, OpenCV e o detector de rosto YuNet
  (`%USERPROFILE%\.motion-edit-yt\modelos\face_detection_yunet_2023mar.onnx`). Se o venv já existia na máquina, conferir se o
  arquivo do YuNet está lá; se não, rodar `06-skills\motion-edit-yt\scripts\instalar-windows.ps1`.
- **Remotion + three/R3F/drei (desde 03/12/2026):** instalados uma vez na raiz (`C:\GE_Studio\package.json` + `package-lock.json`,
  versões travadas; `node_modules` fora do Git). O `preparar-maquina.ps1` roda `npm ci` na raiz. Projetos de vídeo usam
  esses pacotes com um `package.json` mínimo, sem instalar nada. Projetos antigos com `node_modules` próprio continuam usando o deles.
- **Não vai no Git:** gravações (`bruto/`), renders (`out/`, menos os XML) e áudios gerados. O XML só abre completo depois de
  copiar as gravações e os renders.

## Visão e áudio (parte 3b do `preparar-maquina.ps1`)
Entra no venv do motion-edit-yt: mediapipe 1.2.3 e timm 1.0.31. Os modelos (~1,4 GB) são baixados pelo
`baixar-modelos-visao-audio.py`, com revisão travada (Hugging Face) ou SHA256 conferido (MediaPipe).
Para só conferir: `& "$env:USERPROFILE\.motion-edit-yt\venv\Scripts\python.exe" 05-ferramentas\maquina\baixar-modelos-visao-audio.py --conferir`.

| Ferramenta | Modelo | Licença | Para quê |
| --- | --- | --- | --- |
| MediaPipe | rosto, mãos, pose e silhueta | pacote Apache-2.0 (fichas dos 4 modelos ainda não conferidas) | achar pessoa e partes do corpo |
| BEN2 | `PramaLLC/BEN2` (Base) | MIT | recortar o fundo |
| Depth Anything V2 | **só a Small** | Apache-2.0 (Base e Large são CC-BY-NC: nunca em vídeo comercial) | profundidade |
| CLAP | `laion/larger_clap_general` | Apache-2.0 | achar e classificar sons por descrição em inglês |
| SAM 2.1 | `facebook/sam2.1-hiera-small` | Apache-2.0 | recortar um objeto apontado |

**Testado em 03/12/2026 no PC AMD (processador), só com uma foto e alguns efeitos:** BEN2 ~11 s por imagem (10 s de vídeo a
30 qps seriam ~55 min), Depth Anything ~1 s, SAM 2.1 ~2 s. Vídeo ainda não foi testado. Na máquina NVIDIA, nada foi testado.

Cuidados:
- MediaPipe: copie a máscara (`np.array(..., copy=True)`) antes de fechar o segmentador, senão o Python cai.
- BEN2: o código vem junto com o modelo (`BEN2.py`, revisão travada): `BEN_Base()` + `load_state_dict` do `model.safetensors`.
- SAM 2.1: uma caixa em volta do objeto funciona melhor que um clique; o aviso `sam2_video` não atrapalhou.
- `opencv-python` e `opencv-contrib-python` dividem o mesmo `cv2`: mantenha os dois na mesma versão. Se desinstalar um,
  reinstale o outro.
- Os scripts de uso dessas ferramentas nascem no primeiro vídeo real que precisar delas.

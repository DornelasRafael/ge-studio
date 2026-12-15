# Voz (narração)

## Já aprovado (não reabra a escolha)
| Motor | Referência de voz | Pausa entre frases | Aprovado em |
| --- | --- | --- | --- |
| VoiceStudio (app local), motor **VoxCPM2** (Apache-2.0, 48 kHz, no processador) | `C:\GE_Studio\05-ferramentas\voicestudio\referencias\limpas\ref-antonio-edge.wav` (+ `.txt` com a transcrição) | 0,35 s | 01/12/2026 |

- Narração aprovada de referência: `C:\GE_Studio\05-ferramentas\voicestudio\referencias\aprovadas\narracao-ge-fishing-voxcpm2-antonio-v2.wav`.
- Sem motor de reserva. O edge-tts e o Kokoro foram removidos do estúdio (01/12/2026): não use nem sugira. O OmniVoice do
  VoiceStudio é CC-BY-NC: nunca em vídeo comercial.
- Se a pessoa mandar a narração gravada, use a dela (não sintetize).
- Detalhes do VoiceStudio (instalação, ajustes, motores testados): `C:\GE_Studio\05-ferramentas\maquina\RECRIAR-AMBIENTES.md` (parte 5).

## Regras
- O VoiceStudio tem que estar aberto (API em `http://127.0.0.1:3900`). Se não responder ou falhar, avise a pessoa e espere.
- Velocidade: ~2 a 3 minutos para cada 10 s de fala (roda no processador). Gere em segundo plano e siga com outras etapas.
- Uma narração, uma voz: nunca misture duas vozes numa narração.
- Texto com acento e a grafia certa ("Olá", "vídeos"); nome de marca escrito como se fala ("Gê É Fishing"). Para a
  motion-edit-yt, as 7 frases do `roteiro.json` vão **exatamente** como estão, uma por linha, UTF-8 (`pecas/roteiro-voz.txt`).
- Cada frase é gerada separada; o script põe maiúscula no começo (sem ela, o VoxCPM2 fala um "ponto" no início).
- Não prometa emoção, ênfase ou SSML: o script só tem referência, motor e pausa.
- Uso comercial: o motor é Apache-2.0, mas a referência é áudio gerado pela Microsoft (voz Antonio do edge-tts), cujos termos
  de uso comercial não estão confirmados. Avise na entrega de vídeo comercial.

## Comando
```powershell
$PY = "$env:USERPROFILE\.motion-edit-yt\venv\Scripts\python.exe"
$N  = "$env:USERPROFILE\.claude\skills\ge-studio-ai\scripts\narrar.py"
& $PY $N --projeto "C:\GE_Studio\01-projetos\<projeto>"                 # motion-edit-yt: roteiro.json -> pecas/narracao.wav
& $PY $N --projeto <projeto> --usar "<gravação da pessoa>"                # só valida e confere
& $PY $N --arquivo texto.txt -o "<projeto>\pecas\narracao.wav"            # outras rotas
```
O `narrar.py` chama `C:\GE_Studio\05-ferramentas\voicestudio\narrar_voicestudio.py` (pode ser usado sozinho, com qualquer
Python 3) e: confere código de saída, ffprobe (duração positiva), se não está em silêncio (volumedetect) e uma **transcrição
independente** (`npx hyperframes transcribe --model small --language pt`, em cópia temporária). Grava tudo em
`pecas/narracao.json`, com a transcrição de cada frase feita pelo VoiceStudio. Não sobrescreve narração existente sem
`--substituir`.

## Conferir antes de seguir
- O alinhamento forçado do `voz.py` não prova que a fala está certa: valem a transcrição independente e ouvir.
- Diferenças de grafia típicas do Whisper: "Par" por "Pra", "Chire" por "Tire" (ti chiado), vogais emendadas. Diferença em
  palavra de conteúdo, sigla ou nome: ouça o trecho, corrija o texto e gere de novo só se precisar.
- Motion: depois de `voz.py --audio pecas/narracao.wav --repausar`, confira `hf/voz/`, `assets/audio-original.m4a`,
  `refs/palavras.json` (palavras = palavras do roteiro), `src/projeto.json` (duração) e as frases impressas. O `--repausar`
  troca as pausas pelas do estilo: a pausa de 0,35 s é só da narração bruta. A fala não é esticada.

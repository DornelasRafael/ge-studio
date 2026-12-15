# GE Studio: leia primeiro

Este repositório é a central de produção de vídeos da GE (GE Uniformes e GE Fishing). Com ele, o Claude Code edita gravações,
faz motions e animações, narra com a voz da GE e entrega o vídeo pronto (MP4 e, quando pedido, XML para o Premiere).

## 1. Instalar (uma vez por computador)
1. Instale o **Claude Code** e entre na conta. Instale o **Git** e o **GitHub CLI** e rode `gh auth login`.
2. Clone este repositório em `C:\GE_Studio` (os scripts esperam essa pasta):
   ```
   git clone <endereço do repositório> C:\GE_Studio
   ```
3. Abra o Claude Code em `C:\GE_Studio` e peça:
   > Siga 05-ferramentas/maquina/MIGRACAO.md e RECRIAR-AMBIENTES.md deste repositório. Confira antes de instalar, simule primeiro,
   > me avise o que eu preciso fazer à mão e pare se algo falhar.

   Ele roda o `05-ferramentas\maquina\preparar-maquina.ps1`, que instala só o que faltar: Python, FFmpeg, Node, Remotion,
   ferramentas de visão e áudio, o VoiceStudio (narração) e liga as skills à pasta do Claude.
4. Feche e abra uma **sessão nova** do Claude Code em `C:\GE_Studio`: as skills só carregam numa sessão nova.

O que só você faz: Premiere Pro (se for usar o XML), a chave do Meshy (só se for usar personagens 3D) e salvar a voz da GE no
app VoiceStudio (o passo a passo está no MIGRACAO.md).

## 2. Dia a dia
- Ao começar: `git pull`. Ao terminar: peça ao Claude "faz commit e push".
- Gravação nova vai em `00-entrada/`. Depois é só pedir, por exemplo:
  - **"/editar"**: edita uma gravação em etapas (cortes, motion, câmera, sons, entrega), parando para você aprovar cada uma;
  - **"faz o vídeo com esse roteiro"**: a skill `ge-studio-ai` escolhe o caminho, narra com a voz da GE e entrega;
  - **"qual estilo de animação usar para…"**: a skill `diretor-animacao` sugere o estilo, o ritmo e o som.
- Todo vídeo para em dois momentos para você aprovar: estilo + roteiro, e o rascunho com som antes do render final.

## 3. Onde está cada coisa
- `CLAUDE.md`: as regras que o Claude segue (marca, narração, música só CC0, aprovações).
- `INDICE.md`: a lista de projetos e a situação de cada um.
- `01-projetos/`: um projeto por vídeo. Os dois que já estão lá são exemplos prontos (GE Fishing e Reels da GE).
- `02-biblioteca/marca/ge-fishing/`: logo, camisas e o brief da marca.

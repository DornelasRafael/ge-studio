---
name: editar-video
description: Edita uma gravação com cortes, legenda e motion, usando FFmpeg, Whisper e HyperFrames e seguindo as regras do CLAUDE.md da pasta. Use quando a pessoa pedir para editar, cortar, legendar ou pôr motion numa gravação, ou disser "edita a minha gravação nova".
---

# Editar vídeo

Siga as regras do CLAUDE.md da pasta e fale em português simples. Nunca altere a gravação original.

## 1. Abrir o projeto

- A gravação nova fica em 00-entrada/. Se houver mais de uma, pergunte qual.
- Dê ao projeto um nome no formato <assunto>-<formato>, por exemplo receita-bolo-reels.
- Em 01-projetos/, crie o projeto com o HyperFrames, já com a gravação e a transcrição em português:
  npx hyperframes init <nome> --video ../00-entrada/<gravação> --model small --language pt --non-interactive
  - Se o áudio for ruim ou tiver música, use --model medium.
  - Nunca use os modelos do Whisper terminados em .en: eles traduzem a fala para o inglês.
- Dentro do projeto, crie ficha.md, gravacao/, pecas/ e out/. Depois, mova a gravação original de 00-entrada/ para gravacao/.
- Confira a gravação com o ffprobe: duração, tamanho, fps e áudio.
- Adicione a linha do projeto no INDICE.md, com a situação "em edição".

## 2. Ficha de edição: espere a aprovação

Escreva a ficha de edição no ficha.md e mostre para a pessoa. Ela lista cada corte e cada entrada de motion, com o tempo, o que é e o porquê:
- cortes: pausas, erros e repetições. O Whisper às vezes some com um começo de frase errado, então confira o áudio dos trechos suspeitos (por exemplo, com o silencedetect do FFmpeg);
- motion: o que entra e em que palavra;
- formato e duração final.

Não monte nada antes do ok.

## 3. Montar

- Faça os cortes com o FFmpeg, sempre no silêncio. Depois de cortar, transcreva de novo e prove que nenhuma palavra sumiu.
- Faça o motion com o HyperFrames, seguindo as skills dele, preso às palavras da fala.
- Use a marca, as trilhas, os efeitos e os moldes de 02-biblioteca/, se houver.
- Siga as regras de qualidade:
  - nada vazio, nada parado: nenhum quadro só com o fundo;
  - nenhuma cena passa de 3 a 4 segundos sem algo mudar;
  - legenda fiel à fala, palavra por palavra;
  - movimento sempre com curva suave, nunca linear;
  - nenhuma letra cortada na tela.
- Se a pessoa mandar um vídeo de referência:
  - faça a análise em 03-pesquisa/<tema>/;
  - leve só a técnica;
  - nunca copie o visual, a marca, o logo ou o texto de ninguém.
- Se faltar foto, voz, som ou filmagem, siga a política LOCAL_GPT do CLAUDE.md (skill ge-studio-ai), nesta ordem:
  - material aprovado do usuário ou de 02-biblioteca/, com direitos conferidos;
  - o que dá para compor no computador: textos, gráficos, máscaras, ícones, motion e efeitos (HyperFrames);
  - foto nova: pedido ao ChatGPT pela ponte da skill cine-studio-ai (pecas/gpt-bridge/<lote>/), validada antes de entrar;
  - voz nova: a narração padrão do CLAUDE.md (voz clonada no VoiceStudio: VoxCPM2 + referência Antonio), pelo narrar.py da ge-studio-ai;
  - som: biblioteca local com licença conferida (02-biblioteca/ e os efeitos do media-use), sem gerar nem baixar substitutos
    quando a pessoa pedir só as gravações dela;
  - se nada disso resolver, registre a pendência na ficha.md e peça o arquivo.
  - Higgsfield, ElevenLabs, Kling ou qualquer serviço com créditos: só com autorização da pessoa para este projeto, com o custo
    informado antes. Nunca como saída automática.

## 4. Renderizar e conferir

- Renderize em out/<projeto>-v1.mp4, na qualidade original: mesmo tamanho e fps da gravação, sem grão nem compressão a mais.
- Cada versão nova vira -v2, -v3. Nunca sobrescreva uma versão.
- Confira o arquivo exportado, não a prévia:
  - tire quadros dele com o FFmpeg nos momentos principais e olhe cada um;
  - confira se a legenda bate com a fala;
  - confira se não ficou nenhum quadro vazio ou parado.
- Anote no ficha.md o que entrou nesta versão. Atualize a linha do projeto no INDICE.md, com a situação e o vídeo final.
- Entregue em poucas linhas: onde está o arquivo, a duração e o que foi feito.

## 5. Ajustes e estilos

- Quando pedirem mudança, mude só o que foi pedido e gere a próxima versão.
- Quando a pessoa aprovar um jeito de editar e quiser repetir, ofereça transformar esse jeito numa skill própria, com nome (por exemplo, meu-estilo-01), em ~/.claude/skills/.
- Projeto anulado vai para 04-arquivo/, e a linha no índice muda para "Anulado".

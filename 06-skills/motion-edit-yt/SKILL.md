---
name: motion-edit-yt
description: "Motion Edit YT: edição de motion de frases para o YouTube (vertical 9:16, ~15 s), feita aqui no Claude com HyperFrames, a partir de um ROTEIRO de 7 frases. No GE Studio vale a política LOCAL_GPT (coordenada pela skill ge-studio-ai): narração local (voz clonada no VoiceStudio) ou a gravada pelo usuário, imagens novas geradas no ChatGPT pela ponte da skill cine-studio-ai, trilha e efeitos da biblioteca local; Higgsfield, ElevenLabs e Kling só no modo legado, com autorização registrada. É o estilo da réplica replica-ideias: poltrona com zoom de saída e retângulo verde-água, empurrão para o rapaz comemorando com caixas, fundo verde-água com a palavra piscando, preto com disco e silhueta, íris para a pessoa de costas com manuscrita e palavra vertical, faixa com o objeto girando e palavras uma a uma, chicote para a personalidade que sorri com a palavra final digitada e sublinhada. Tudo do vídeo sai de um roteiro.json (frases, texto de cada lugar, palavras-âncora) e o tempo das cenas se ajusta sozinho à fala. Use quando o usuário pedir \"Motion Edit YT\", \"motion edit\", \"edição pro YouTube nesse estilo\", \"aquele estilo das ideias com narração\", ou mandar um roteiro curto de frases (ou uma narração) para virar vídeo nesse estilo, mesmo sem dizer HyperFrames. Não use para: réplica idêntica de outro vídeo (FHclaude02), talking head (FHclaude03, FHclaude04, FHookMotion01), edição no CapCut (FHmotion01, FHmotion02, FHCapHookm01)."
---

# Motion Edit YT

Entrada: um roteiro de 7 frases curtas (ou uma narração pronta com o mesmo texto) e, se o vídeo pedir, o que as imagens mostram.
Saída: `out/<nome>-vN.mp4` (1080x1920, 30 qps, desfoque de movimento) com narração + trilha + efeitos e a prévia edição | estilo.

Escreva e responda tudo em português, inclusive recap e progresso. Leia `references/roteiro.md` antes do primeiro projeto.
No GE Studio, siga também o `C:\GE_Studio\CLAUDE.md` e a skill **ge-studio-ai** (coordenadora): ela decide a rota e cuida
da voz e do som; esta skill é o editor executor do estilo.

## Política LOCAL_GPT (padrão)
- **Sem serviço pago.** Não chame Higgsfield (CLI ou MCP), ElevenLabs, Kling, HeyGen nem API com créditos; não faça login neles.
  Os scripts que chamam esses serviços (`voz.py` sem `--audio` ou com `--job`, `hf/gerar.py`, `hf/baixar.py`,
  `hf/gerar_audio.py`) **param antes de qualquer chamada** pela trava `tools/local/politica.py`.
- **Narração:** local, pela ge-studio-ai (`narrar.py`: voz clonada no VoiceStudio, VoxCPM2 + referência Antonio, pausa
  0,35 s; sem motor de reserva; ~2-3 min por 10 s de fala) ou a gravação do usuário. Entra com `voz.py --audio pecas/narracao.wav --repausar`.
- **Imagens novas:** pela ponte GPT (skill cine-studio-ai), validadas e importadas em `hf/out/<lugar>.png`.
- **Som:** trilha e efeitos locais com licença conferida, declarados em `hf/audio/sfx_fontes.json` (modelo na ge-studio-ai).
- **Cenas 6 e 7** (objeto girando e personalidade que sorri) dependem de sequências de vídeo do Kling. Os do molde só entram
  com decisão registrada na `ficha.md` (reuso aprovado, aproximação aprovada ou bloqueio); nunca em silêncio.

## Antes do primeiro uso
- Windows (este computador): já instalado. FFmpeg, Node, o Python da skill com WhisperX em `~/.motion-edit-yt/venv` e o
  HyperFrames 0.9.27 (fixado pelos scripts; não troque por outra versão sem teste e autorização). **Não é preciso login em nada.**
- Reinstalar no Windows: `powershell -ExecutionPolicy Bypass -File "$env:USERPROFILE\.claude\skills\motion-edit-yt\scripts\instalar-windows.ps1"`
  (ele também instala a CLI da Higgsfield, que só serve ao modo legado).
- macOS: `bash ~/.claude/skills/motion-edit-yt/scripts/instalar.sh`.
- Fontes: Inter e Allura (livres, OFL).

## No Windows (adaptado)
- Onde o fluxo diz `~/.motion-edit-yt/venv/bin/python`, use `~/.motion-edit-yt/venv/Scripts/python.exe`; onde diz `python3`
  (novo_projeto.py, entregar.py), use esse mesmo Python. Rode os `.sh` no Git Bash (a ferramenta Bash): o `_comum.sh`
  já troca o `python3` pelo Python da skill e tira o `\r` do fim das linhas.
- Se o PATH ainda não tiver o FFmpeg (app aberto antes da instalação), recarregue o PATH do usuário no comando ou peça para
  fechar e abrir o app do Claude.
- `tools/local/rosto` e `tools/local/lift` são do Mac (Vision). No Windows, `imagens.py` acha o rosto pelo OpenCV (sem rosto,
  usa o contorno, como no Mac); para recortar, use `npx hyperframes remove-background` (local) no lugar do `lift` e confira
  as bordas na folha.

## Regras
- **7 frases, uma por cena, na ordem do estilo** (`references/roteiro.md`). As pausas entre as frases viram as da narração aprovada
  (é nelas que acontecem as trocas de cena); a fala nunca é esticada.
- **Textos curtos em cada lugar**, presos a uma palavra falada (âncora). A fonte encolhe sozinha se passar da largura.
- **Nada travando, nada seco.** O movimento vem das curvas lisas do estilo; não volte a ligar pontos medidos à mão. Antes de entregar,
  `travadas.py` não pode marcar parada nem salto fora dos cortes do estilo.
- **Som leve:** trilha ~15 dB abaixo da voz (com abaixamento enquanto fala), efeitos 23–29 dB abaixo, mestre -14 LUFS.
- **Técnica sim, cópia não.** Nada das imagens da referência: pessoas novas nas mesmas poses. Personalidade conhecida só quando o
  vídeo é sobre ela ou o usuário pede (sem logo de cliente).
- **Projeto em `C:\GE_Studio\01-projetos\<nome>`** (o padrão do `novo_projeto.py` quando a pasta existe). Entregue no `out/` do
  próprio projeto; atualize a `ficha.md` e o `INDICE.md` a cada versão.

## Fluxo

### 1. Criar o projeto
```bash
~/.motion-edit-yt/venv/Scripts/python.exe ~/.claude/skills/motion-edit-yt/scripts/novo_projeto.py <nome-em-kebab-case> --destino "C:\GE_Studio\01-projetos" [--roteiro meu_roteiro.json]
```
Copia o molde (o vídeo aprovado "ideias" com tudo medido), deixa um `roteiro.json` de exemplo, a `ficha.md` (com as pendências
das fotos e das cenas 6/7) e a pasta `pecas/`.

### 2. Roteiro
Escreva o `roteiro.json` (`references/roteiro.md`): as 7 frases, o texto de cada lugar das cenas e a palavra-âncora de cada um.
Mostre ao usuário o mapa "frase -> cena -> textos" antes de seguir.

### 3. Narração (local)
```bash
# ge-studio-ai: escreve pecas/roteiro-voz.txt (as 7 frases, uma por linha) e gera pecas/narracao.wav (VoiceStudio aberto)
~/.motion-edit-yt/venv/Scripts/python.exe ~/.claude/skills/ge-studio-ai/scripts/narrar.py --projeto .
~/.motion-edit-yt/venv/Scripts/python.exe tools/local/voz.py --audio pecas/narracao.wav --repausar
```
Alinha as palavras ao roteiro (WhisperX) e reposiciona as frases nas pausas do estilo (a pausa de 0,35 s é da narração bruta).
Confira a transcrição independente (o `narrar.py` faz) e as frases impressas. Narração gravada pelo usuário: `--audio <arquivo>`.

### 4. Imagens (ponte GPT) — só quando o vídeo pede outras pessoas/objeto
`references/imagens.md` e skill cine-studio-ai: pedido em `pecas/gpt-bridge/<lote>/`, o usuário gera no ChatGPT, o
`gpt_bridge.py` valida (nome, decodificação, dimensões, **alfa real**) e importa em `hf/out/<lugar>.png`; depois
`tools/local/imagens.py <lugar>` (posição pelo rosto ou pelo contorno). Cenas 6 e 7: ver a política acima.

### 5. Montar e conferir
```bash
~/.motion-edit-yt/venv/Scripts/python.exe tools/local/montar.py
./tools/snap.sh s1 <quadros>        # quadros de 30 qps do vídeo novo; a folha mostra edição | estilo esticado no tempo novo
```
Confira: cada texto inteiro e legível, entrando com a palavra dele; fotos no lugar; trocas de cena caindo nas pausas.

### 6. Som (biblioteca local) e mixagem
```bash
# hf/audio/sfx_fontes.json: copie o modelo da ge-studio-ai (references/sfx_padrao.json) e ajuste trilha/efeitos
~/.motion-edit-yt/venv/Scripts/python.exe tools/local/mixar_audio.py        # --sem-trilha só com a ausência aprovada
```
Os efeitos caem sozinhos nas trocas de cena e nas palavras (mapas de tempo). O `work/audio/mix_log.json` registra o que entrou,
o que foi omitido e o ganho. O mix fica pronto antes do rascunho porque só depende da narração e dos mapas de tempo.

### 7. Rascunho e OK (padrão; nunca pule)
```bash
./tools/rascunho.sh v1        # ~1 min: draft a 30 qps (hyperframes@0.9.27 --quality draft) + o mix por cima
```
Saída: `out/<nome>-rascunho-v1.mp4`. Mande o caminho para a pessoa ver e **ouvir** a edição e **espere o OK**. Ajuste pedido:
mude só o que foi pedido, refaça montar/mix e gere `rascunho-v2`. Com o OK, anote na `ficha.md` (data e qual rascunho foi
aprovado) e só então siga para o render final. Não rode o `render_final.sh` sem esse OK.

### 8. Render final (segundo plano; um render por vez no computador)
```bash
./tools/render_final.sh v1     # 4 passes a 240 qps com 8 workers (--no-low-memory-mode) + desfoque de movimento
ffmpeg -y -i work/audio/mix_final.wav -c:a aac -b:a 256k assets/audio-final.m4a
ffmpeg -y -i out/<nome>-v1.mp4 -i assets/audio-final.m4a -map 0:v -map 1:a -c:v copy -c:a copy -movflags +faststart out/<nome>-v2.mp4
```
Enquanto renderiza, não rode geradores, `montar.py`, build nem snap neste projeto. Sem `-shortest` no remux (corta quadros do
fim); confira no ffprobe que o áudio não passa do vídeo.

### 9. Conferência
```bash
~/.motion-edit-yt/venv/Scripts/python.exe tools/local/travadas.py out/<nome>-v2.mp4 refs/referencia.mp4
~/.motion-edit-yt/venv/Scripts/python.exe tools/local/folha_final.py out/<nome>-v2.mp4 out/conferencia-v2.jpg
./tools/previa.sh v2
```
Olhe a folha. O único salto aceito é o corte seco da cena 5 para a 6 (o estilo tem esse corte).

### 10. Entregar
Entregue o caminho de `out/<nome>-vN.mp4`, a duração, o que foi para cada cena, o que ficou diferente e as pendências; atualize
`ficha.md` e `INDICE.md`. Cópia extra só se pedirem: `entregar.py <projeto> --para <pasta>` (fora do projeto, nunca dentro dele).
Vídeo comercial: lembre que a voz clonada usa como referência um áudio da Microsoft (voz Antonio do edge-tts), cujos termos
de uso comercial não estão confirmados.

## Modo legado (pago) — só com autorização
Higgsfield (voz Sterling/ElevenLabs, GPT Image, Kling, ElevenLabs Music, Seed Audio) continua instalada, mas bloqueada. Para
usar num projeto: o usuário autoriza aquela ação com o custo informado, você registra em `<projeto>/autorizacao-paga.json`
(veja `tools/local/politica.py`) e roda o script com `--legado-pago`. Login (`higgsfield auth login`) só nesse caso, feito pelo
usuário. Os detalhes do caminho antigo estão em `references/imagens.md` (seção Legado) e nos próprios scripts `hf/`.

## Arquivos
- `scripts/novo_projeto.py`: cria o projeto a partir do molde. `scripts/entregar.py`: copia as entregas e confere.
- `scripts/instalar-windows.ps1` (Windows) e `scripts/instalar.sh` (Mac): preparam o computador (uma vez).
- `scripts/molde/`: o projeto-base (o vídeo aprovado).
  - `exemplo/exemplo.mp4` + `exemplo/roteiro.json`: o vídeo de prova feito pela skill original (voz Sterling, trilha e efeitos
    da Higgsfield). Fica só na skill (não vai para os projetos).
  - `roteiro.json`: o roteiro do vídeo aprovado (exemplo), com a voz local.
  - `tools/local/voz.py`: narração + alinhamento + pausas. `tempo.py`: os mapas de tempo (WARP e TW).
  - `tools/local/politica.py`: a trava LOCAL_GPT.
  - `tools/local/gen_n01..07.py`: as cenas, com o movimento medido no estilo; textos do roteiro, tempo pelos mapas.
  - `tools/local/montar.py`, `ref_esticada.py`, `imagens.py`, `mixar_audio.py`, `travadas.py`, `folha_final.py`, `sim_borrao.py`.
  - `hf/refs/` (poses do estilo, referência para os pedidos ao GPT); `hf/gerar.py`, `hf/baixar.py`, `hf/gerar_audio.py` (legado pago).
  - `refs/estilo.mp4` (o exemplo, usado como referência nas folhas), `refs/estilo_tempo.json` (o tempo da narração aprovada),
    `refs/img_padrao/`.
  - `src/common.js` (diretor), `src/projeto.json` (eco do obturador na abertura), `tools/rascunho.sh` (prévia com som para o OK),
    `tools/render_final.sh`, `tools/misturar.sh`.
- `references/roteiro.md`: as 7 cenas, os lugares de texto, limites, âncoras e exemplo.
- `references/imagens.md`: as imagens de cada cena, o pedido ao GPT e o passo do objeto e da personalidade.
- `references/estilo.md`: o estilo (cenas, peças, fontes, cores) e como o tempo se ajusta à fala.
- `references/armadilhas.md`: o que já deu errado e como foi resolvido.

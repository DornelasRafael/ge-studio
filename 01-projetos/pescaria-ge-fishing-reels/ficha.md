# pescaria-ge-fishing-reels

Criado em 27/11/2026 (pasta original `PESCARIA`, renomeada com o ok do usuário). Marca: **GE Fishing** — seguir
`02-biblioteca/marca/ge-fishing/BRIEF-GE-FISHING.md` e a análise `03-pesquisa/ge-fishing-instagram/ANALISE.md`.

## Pedido
Reels vertical (1080x1920), ~20 s, campanha das camisas de pesca personalizadas, qualidade de campanha publicitária.
Rota: HyperFrames com motion próprio da marca (ge-studio-ai, Fluxo C), não o molde da motion-edit-yt.

## Decisões do usuário
- 27/11/2026: as 2 camisas animadas juntas (mockup frente+costas como uma peça só).
- 27/11/2026: close de tecido/estampa bem rápido, com blur (mascara a resolução de 1312 px dos mockups).
- 27/11/2026: **narração com edge-tts, voz masculina `pt-BR-AntonioNeural`** ("mais realista"), no lugar da Thalita (padrão do
  estúdio). Avisado antes: o edge-tts manda o texto para a Microsoft e os termos de uso comercial dessa voz não estão confirmados.
- 27/11/2026: renomear a pasta e copiar os mockups para a biblioteca da marca.

## Material
- `pecas/referencias/Duas camisas de pesca com tucunaré.png` — preto→verde, tucunaré pintado; logo GE branco; "SUA LOGO".
- `pecas/referencias/Mockup de camisas de pesca sobrepostas.png` — amarelo/preto, escamas, retícula, peixe dourado; logo GE preto.
- Os dois: PNG 1312x1199 com fundo transparente, frente e costas juntas. Cópias em `02-biblioteca/marca/ge-fishing/camisas/`.
- Fidelidade: estampa, logo GE, cores, modelagem e o espaço "SUA LOGO" não mudam, exceto na cena de personalização.

## Roteiro (proposta inicial; o que entrou no vídeo está em "Montagem")
| # | Cena | Imagem | Texto na tela | Narração |
| --- | --- | --- | --- | --- |
| 1 | Água escura, tucunaré saltando (splash) | ChatGPT (camadas: água + peixe recortado) | FEITO PARA QUEM AMA **PESCAR!** | Pra quem vive a pescaria de verdade, |
| 2 | As 2 camisas entram flutuando no azul-marinho, selos verde-limão | mockups | — | a GE Fishing criou a camisa certa. |
| 3–4 | Closes rápidos com whip-blur: estampa do tucunaré, gola com zíper | mockups | ESTAMPA TOTAL · GOLA ALTA COM ZÍPER | Estampa total, gola alta com zíper, |
| 5 | Pescador no barco ao amanhecer, camisa preto/verde, vara na mão | ChatGPT (camadas: rio + pescador recortado) | — | feita pra acompanhar você do amanhecer ao último lance |
| 6 | Grupo de amigos com a camisa amarela, beira do rio | ChatGPT | VISTA SUA **TURMA** | e vestir a sua turma inteira. |
| 7 | "SUA LOGO" pisca e vira o nome de um grupo de exemplo (cena de personalização) | mockups | COM A MARCA DO SEU **GRUPO** | Com a marca do seu grupo. |
| 8 | Logo GE + assinatura + contato | logo | Vem pra maior, vem pra melhor, vem pra GE! · @ge.fishing · WhatsApp | Vem pra maior, vem pra melhor, vem pra GE! |
Sem promessas técnicas sobre o tecido (UV, secagem etc.) até o usuário confirmar.

## Narração
- `pecas/roteiro-voz.txt` (texto para a voz; a marca escrita como se fala: "Gê É Fishing", "vem pra Gê É!") ->
  `pecas/narracao.wav` (17,95 s, Antonio, +0%, 0,35 s; registro em `pecas/narracao.json`).
- Teste de pronúncia: escrito "GE Fishing" a voz lia "Jeffishin"; com "Gê É" o Whisper ouviu "GE" como letras. No meio da
  narração completa o Whisper ainda grafou a marca errado ("GF-Fiche") — confirmar de ouvido.

## Assinatura animada (cena 8)
- `compositions/assinatura.html`: a vara envergada puxa a mão GE de fora da cena como um peixe e compõe a logo (SVG original,
  vara deformada pelo próprio vetor), gotas, isca com onda, tagline em 3 linhas; som: whoosh, impacto, pop, brilho (Pixabay).
- Rascunho `out/assinatura-rascunho-v1.mp4` (5,5 s). **Ideia aprovada pelo usuário em 27/11/2026** ("gostei muito da ideia").
  No vídeo final, sincronizar o puxão com "vem pra maior, vem pra melhor" e a logo fechando no "GE!".

## Aprovações
- 27/11/2026: narração aprovada pelo usuário (ouviu `pecas/narracao.wav`, incluindo "GE Fishing").
- 27/11/2026: animação da assinatura aprovada como ideia.
- 27/11/2026: **rascunho v1 do vídeo completo aprovado** ("ok"), incluindo os textos acrescentados, o nome de exemplo
  "TURMA DO RIO" e o fecho sem número de WhatsApp.

## Lote b001 — histórico
- 27/11/2026, entrega 1: o ChatGPT devolveu um zip com cópias dos arquivos do projeto e o relatório marcando os 5 ativos como
  "Pendente" (nenhuma imagem gerada). Guardado em `pecas/gpt-bridge/b001/revisoes/entrega-1-sem-imagens-2026-11-27.zip`.
- 27/11/2026, entrega 2: as 5 imagens (1024x1536; tucunaré 1254x1254). O tucunaré veio como `c1- tucunare.png` (espaço no
  nome): conferido visualmente e renomeado pelo Claude para `c1-tucunare.png` antes da validação.
  - **Aprovados e importados em `pecas/gpt/`:** c1-agua, c1-tucunare (+ `c1-tucunare-limpo.png`, halos das bordas tirados;
    original guardado), c5-rio-fundo.
  - **Reprovado:** c5-pescador — estampa diferente do mockup (corpo quase todo preto com riscos diagonais e o tucunaré deitado,
    no lugar do degradê preto->verde com o peixe subindo na vertical) e brilho semitransparente em volta da pessoa.
  - c6-grupo — muito próximo do mockup amarelo/preto, mas o desenho do logo GE e detalhes do peixe saíram diferentes.
    **Aprovado pelo usuário em 27/11/2026 com a correção do logo:** os 4 logos do peito trocados pela mão oficial do SVG
    (`pecas/gpt/c6-grupo-logo-oficial.png`; só as 4 áreas mudaram, 0,13% dos pixels). Original em `pecas/gpt/c6-grupo.png`.
  - Revisão r1 pedida só para o c5-pescador: `pecas/gpt-bridge/b001/para-gpt-b001-revisao-1.zip`.
- 27/11/2026, revisão r1 (recebida pela conversa, guardada em `revisoes/r1-entrega/`): pescador com a camisa certa (preto ->
  verde, tucunaré na vertical, respingos, "SUA LOGO"), em fundo branco. **Recorte feito no estúdio**: máscara de pessoa
  (`hyperframes remove-background`, que cortava a vara) + máscara pelo branco (recupera vara, passadores e linha) +
  descontaminação do branco nas bordas. Aprovado com a mesma regra do grupo e importado em `pecas/gpt/c5-pescador.png`.
  Logo do peito trocado pela marca completa em branco (mão + vara + linha, como no mockup verde):
  `pecas/gpt/c5-pescador-logo-oficial.png`. **Lote b001 CONCLUIDO.**

## Imagens para a montagem (`pecas/gpt/`)
c1-agua.png · c1-tucunare-limpo.png · c5-rio-fundo.png · c5-pescador-logo-oficial.png · c6-grupo-logo-oficial.png
(+ os mockups em `pecas/referencias/` para as cenas 2, 3–4 e 7, e a logo SVG para a cena 8)

## Montagem (27/11/2026) — vídeo de 20,6 s
Voz em 0,25 s do vídeo; cortes nas pausas da fala (medidas com silencedetect + transcrição).
| Cena | Arquivo | Tempo | Texto na tela |
| --- | --- | --- | --- |
| 1 | `compositions/abertura.html` | 0–2,45 | FEITO PARA QUEM AMA / **PESCAR!** (no "pescaria") |
| 2 | `compositions/camisas.html` | 2,45–5,15 | logo GE no "GE Fishing"; A CAMISA **CERTA.**; selo "PERSONALIZADA" |
| 3 | `compositions/estampa.html` | 5,15–6,20 | ESTAMPA **TOTAL** (close das costas da preto/verde) |
| 4 | `compositions/gola.html` | 6,20–7,80 | GOLA ALTA · **COM ZÍPER** (close da amarela; zíper acende) |
| 5 | `compositions/rio.html` | 7,80–11,20 | DO AMANHECER / **AO ÚLTIMO LANCE** (rio + pescador em camadas; sai num clarão) |
| 6 | `compositions/grupo.html` | 11,20–13,25 | VISTA SUA **TURMA** |
| 7 | `compositions/personaliza.html` | 13,25–15,10 | COM A MARCA DO SEU **GRUPO**; "SUA LOGO" das costas vira "TURMA DO RIO" (nome de exemplo) |
| 8 | `compositions/assinatura.html` | 15,10–20,60 | puxão no "vem pra melhor", logo fecha no "GE!" (17,7 s); @ge.fishing · "Peça pelo WhatsApp · link na bio" |
- Imagens: `tools/preparar_assets.py` -> `assets/img/` (closes ampliados dos mockups com Lanczos + nitidez leve; pescador com tom
  quente leve e luz de contorno do lado do sol). Rascunho anterior da assinatura guardado em `pecas/historico/`.
- Som (tudo no `index.html`, mix do próprio HyperFrames): trilha "Future Inspiration" (CC BY 3.0, crédito obrigatório) a partir de
  1,85 s da faixa, para a virada cair no "GE!"; abaixada sob a voz (0,085) e subindo no fecho (0,3), some no fim. Efeitos do
  media-use (Pixabay): impacto no salto, whoosh nos chicotes, pop/clique nos selos, riser no clarão, glitch na troca do nome,
  puxão/impacto/pop/brilho na assinatura. Respingo e carretilha do Openverse (Freesound, CC0) recusaram o download (403): ficaram de fora.

## Pendências
- Nenhuma para a v1. Opcional: número do WhatsApp no fecho, se o usuário mandar (nova versão v2).

## Versões
- 27/11/2026 — **rascunho v1**: `out/pescaria-ge-fishing-reels-rascunho-v1.mp4` (draft, 30 qps, 1080x1920, 20,6 s, com som;
  render de 1 min 20 s com 8 workers). Áudio medido: -15,2 LUFS integrado, pico -1,0 dBFS (no final: -14 LUFS e pico <= -1,5).
  Enviado ao usuário. **Aprovado pelo usuário em 27/11/2026 ("ok")** -> render final a partir deste rascunho, sem mudanças.
- 27/11/2026 — **v1 (entrega)**: `out/pescaria-ge-fishing-reels-v1.mp4` — H.264 1080x1920, 30 qps, 20,6 s (vídeo e áudio),
  13,4 Mb/s, 35 MB; AAC 48 kHz estéreo 256 kb/s. Render `--quality delivery --workers 8` (1 min 12 s) em
  `work/render-v1-bruto.mp4`, depois o áudio normalizado (loudnorm em 2 passadas, vídeo copiado): **-14,1 LUFS, pico real
  -1,7 dBTP**. Quadros conferidos (todas as cenas e o fecho); o único trecho parado é o cartão final (18,97 s até o fim),
  de propósito. Som medido, não ouvido pelo Claude.
- 27/11/2026 — o usuário comparou com outra voz sintética e manteve o Edge (Antonio): "fica muito mais realista".
  Entrega oficial: `out/pescaria-ge-fishing-reels-v1.mp4`. (01/12/2026: os arquivos dessa comparação foram apagados a pedido
  do usuário.)
- Para o post: crédito obrigatório da trilha na legenda — *Música: "Future Inspiration" de Soundrider/Dope (Jamendo), licença
  CC BY 3.0*. Voz do edge-tts (Microsoft): termos de uso comercial não confirmados.

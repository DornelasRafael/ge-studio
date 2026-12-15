# QA: o que conferir, com números

**Ordem:**
1. Stills de cada plano, antes do render longo.
2. Rascunho com som.
3. MP4 final, conferido pelo `moldes/a-cartoon-3d/qa/qa_video.py --ritmo legivel|denso` (régua própria: `--regua arquivo.json`).

Conferir é **abrir o arquivo exportado**: quadros, som e ffprobe. A prévia não conta.

## 1. Régua de publicação (Shorts/Reels verticais; padrão do `qa_video.py`, troque com `--regua arquivo.json`)
| Item | Alvo | Bloqueia? |
|---|---|---|
| Resolução | 1080×1920 | sim |
| Duração | ≤ 180 s | sim |
| Áudio presente | sim | sim |
| Cortes de cena por 10 s | **depende do ritmo (ver abaixo)**: `denso` ≥ 3; `legivel` 1,5 a 3,5 (nota de cena do FFmpeg ≥ 0,06, juntando < 0,3 s) | aviso |
| Silêncio no meio | 0 trechos > 0,6 s a −35 dB | aviso |
| Volume | −14 LUFS ± 1,5; pico ≤ −1 dBTP (meta do estúdio: −1,5) | aviso |
| 1º quadro | não escuro; gancho visível no quadro 0 | aviso |

### Ritmo de cortes: denso x legível (decisão de 02/12/2026)
A régua "≥ 3 cortes por 10 s" veio do estudo de vídeos **coloridos, de poucas palavras** (infantil, cartoon). Em vídeo de
**curiosidade/explicação com texto na tela**, isso deixou difícil de acompanhar nos testes do café e do carregador (7–10 cortes/10 s).
| Ritmo | Quando | Cortes/10 s | Plano | Texto na tela |
|---|---|---|---|---|
| `denso` | infantil, muito colorido, quase sem texto, história por imagem | ≥ 3 (até 6) | 1,5–3 s | só 1 palavra de destaque |
| `legivel` (**padrão para qualquer vídeo com texto**) | curiosidade, mecanismo, lista, explicação, vídeo de marca com legenda | 1,5–3,5 | 3–6 s | uma ideia por plano; dá tempo de ler a legenda e o rótulo (mín. ~0,35 s por palavra) |
Regras do `legivel`: o movimento continua (câmera, partículas, o desenho se montando), mas **a imagem só troca quando a ideia troca**; rótulos
e números ficam parados na tela por pelo menos 2 s; nada de legenda E rótulo trocando juntos. Rode `qa_video.py --ritmo denso|legivel`.

## 2. Metas do estilo A (relatórios 01, 02 e 04)
| Medida | Meta |
|---|---|
| Pixels com luma < 16 | < 0,2 % (nenhum preto puro; ponto de preto quente ≈ 35,19,20) |
| Saturação média | ~0,44 (0,27–0,61) |
| Mediana de luma (dia) | ~0,57 |
| Nanquim | 2–2,6 % dos pixels; linha de 5,1 → 3,3 px (6 → 90 m) a 1080×1920 |
| Câmera | em movimento em ~65–96 % dos quadros. Medir com fluxo óptico: a correlação de fase diz "parada" quando o movimento é lento |
| Troca de enquadramento | a cada ~1,9–2 s |
| Legenda | 1 palavra por vez, a ~74 % da altura, dentro da zona segura |
| Personagem | nítido: o desfoque e o nanquim do mundo nunca passam por cima dele (defeito do kit do Fabiano, relatório 04) |
| Som | −14 LUFS (o original usa −15); trilha 9,5–12 LU abaixo da voz; silêncio na piada |

## 3. Checagens de quadro parado (antes do render)
Um quadro por plano e um em cada transição. Conferir:
- câmera dentro de casa, árvore ou objeto;
- objeto (corrente, galho) na frente da câmera;
- personagem cortado ou fora do 9:16;
- texto espelhado;
- cor errada (árvore azulada, preto puro);
- salto de câmera na troca de plano.

## 4. Anti-padrão ("cara de IA") — relatórios 07 e 12
- Gradiente roxo ou azul corporativo sem motivo.
- A mesma transição em todo corte.
- Glow em tudo.
- Infantil e temas familiares caindo sempre em creme + serifa + luz de abajur.
- **"Teste da troca de título":** o vídeo serviria a qualquer tema? Então está genérico.
- Movimento:
  - salto > 2 px entre quadros onde deveria deslizar;
  - crossfade escurecendo, com a soma de opacidades fora de 0,95–1,05.

## 5. Densidade de animação (relatório 03; vale para estilos animados)
- Cada cena com ≥ 2 tipos de mudança: movimento, fluxo, transformação, máquina, ação.
- Média do vídeo ≥ 2,5.

## 6. Como medir um estilo novo (método dos estudos)
- Folhas de contato com todos os quadros: 60 quadros por imagem, cada 2 s.
- Fluxo óptico para a câmera.
- Corte por nota de cena.
- Brilho, contraste e saturação por short.
- Folha lado a lado (nosso × referência) por tema: cor, nanquim, luz, textura, personagens, profundidade, movimento.
- Um número por diferença, e o conserto no código.
- Ferramentas: `moldes/a-cartoon-3d/qa/` e as skills `reverse-any-video` e `style-sampling` (só a técnica).

# O estilo

O estilo foi medido quadro a quadro num motion de frases de 9 s (269 quadros a 30 qps); as medidas estão no molde (`work/`, geradores).
O molde é um vídeo pronto nesse estilo com narração em português (`scripts/molde/exemplo/`).

## Peças
- Foto recortada (P&B; o homem de terno é colorido) com uma peça verde-água atrás: retângulo (c1), círculo (c2), disco (c4),
  faixa vertical (c5), faixa horizontal (c6).
- Frase em 2–3 linhas: palavra fina + palavra gigante; legenda pequena de 2–3 linhas embaixo.
- Letras que PISCAM em ordem aleatória até completar (c2, c3, c6) e letras DIGITADAS em ordem (c1, c2 linha 1, c7).
- Toda cena "parada" continua com um zoom lento em volta do centro da tela. Fundo branco #fdfdfd.

## Cores e fontes
- Verde-água #0eac95; retângulo da c1 em degradê rgb(15,182,156) -> rgb(9,112,98); etiqueta amarela #f8f50a; disco rgb(13,185,161).
  As cores passam pela matriz BT.601 -> 709 (`cc.py: corrige_cores`, as medidas vieram de quadros JPG).
- Fontes livres (OFL) em `assets/fonts/`: Inter ExtraBold (título da c1), Inter Medium (palavras fortes), Inter Light (palavras finas e
  legendas), Inter Regular (legenda da c7), Allura (manuscrita da c5). As chaves de família do código (SFH, NHM...) vêm do estilo
  original; `cc.py: FONTES` diz o arquivo de cada uma.

## Trocas de cena (quadros da referência, tocadas 1:1)
| Troca | Quadros | O que é |
| --- | --- | --- |
| abertura | 0–14 | zoom de saída puro em volta do centro (medido pelas bordas do retângulo); a cabeça entra pela esquerda com rastro |
| c1 -> c2 | 44–63 | empurrão para a esquerda (as duas cenas juntas, separação 828 px de medida) |
| c2 -> c3 | 92–100 | círculo verde-água que explode (corte seco atrás dele) |
| c3 -> c4 | 117–125 (+125–140) | escurece para o preto e o disco entra |
| c4 -> c5 | 155–168 | íris branca que cresce da esquerda |
| c5 -> c6 | 186–192,5 | corte seco no movimento (a c6 entra com o zoom da faixa) |
| c6 -> c7 | 229–246 | chicote para cima |

## Movimento
- Câmeras e trocas: curvas medidas no original, passadas por `cc.py: liso()` (spline de suavização) — ponto medido à mão vira
  tranco de velocidade. Cúbica monotônica (`Q`) para tudo que é curva.
- Desfoque de movimento: 4 passes a 240 qps defasados (32 amostras por quadro) + obturador de 180° (`tools/misturar.sh`); na abertura,
  um rastro de ~1,9 quadro com peso maior no presente (`src/projeto.json: eco`), como o original.
- Entradas de texto: rampa em S + desfoque (`rampa`, `suave` em `src/common.js`); nada aparece seco.

## Como o tempo se ajusta à fala
- `WARP` (tempo novo -> quadro da referência) dirige câmeras e trocas: cada troca termina no começo da frase seguinte + delta.
- `TW` (tempo novo -> tempo da narração aprovada) dirige os textos: os quadros dos geradores foram escritos na narração aprovada.
- Os dois saem de `tools/local/tempo.py` -> `work/tempo.json`; `cc.py` lê e entrega `warp_js()`, `tw_js()`, `t_novo()`, `tw_inv()`.

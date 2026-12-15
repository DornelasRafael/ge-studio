# Roteiro da Motion Edit YT

O `roteiro.json` na raiz do projeto define o vídeo. `voz.py` lê as frases, `tempo.py` as âncoras e os geradores os textos.
No GE Studio (LOCAL_GPT) o `narrar.py` da ge-studio-ai escreve as 7 frases, sem mudar nenhuma palavra, em
`pecas/roteiro-voz.txt` (UTF-8, uma por linha) para a narração local; `imagens` serve de descrição para os pedidos ao GPT
(cine-studio-ai). `trilha` e o bloco `voz` com modelo/voice_id só são lidos no modo legado pago (`gerar_audio.py`, `voz.py` sem
`--audio`). Mexa nos geradores só para mudar o estilo de todos os vídeos (e aí mude também no molde da skill).

```json
{
 "nome": "meu-video",
 "voz": {"fonte": "voicestudio", "nome": "voxcpm2 + ref-antonio-edge.wav", "pausa": 0.35},
 "frases": ["frase 1", "frase 2", "frase 3", "frase 4", "frase 5", "frase 6", "frase 7"],
 "cenas": {
  "c1": {"titulo": "...", "linha2": "...", "etiqueta": "...", "palavra": "...", "legenda": ["linha 1", "começo da linha 2 ", "fim da linha 2 (verde)"],
         "ancoras": {"linha2": "...", "etiqueta": "...", "palavra": "..."}},
  "c2": {"linha1": "...", "caixa": "...", "linha3": "...", "caixa2": "...", "ancoras": {"linha1": "...", "caixa": "...", "linha3": "...", "caixa2": "..."}},
  "c3": {"linha1": "...", "palavra": "...", "legenda": ["...", "..."], "ancoras": {"linha1": "...", "palavra": "..."}},
  "c4": {"linha1": "...", "linha2": "..."},
  "c5": {"manuscrita": "...", "palavra": "...", "legenda": ["...", "...", "... (verde)"], "ancoras": {"manuscrita": "...", "palavra": "..."}},
  "c6": {"palavras": "...", "palavra": "...", "legenda": ["...", "..."], "ancoras": {"palavra": "..."}},
  "c7": {"linha1": "...", "palavra": "...", "legenda": ["...", "..."], "ancoras": {"linha1": "...", "palavra": "..."}}
 },
 "trilha": "prompt opcional da trilha (inglês)",
 "imagens": {"poltrona": "prompt opcional", "terno": "...", "silhueta": "...", "costas": "...", "objeto": "...", "personalidade": "..."}
}
```

## As 7 cenas (uma frase cada, nesta ordem)

| Cena | O que aparece | Lugares de texto (largura máx. em px de medida 720) | Exemplo aprovado |
| --- | --- | --- | --- |
| c1 | zoom de saída: pessoa na poltrona com notebook, retângulo verde-água atrás | `titulo` degradê verde SF Heavy (560) · `linha2` preta SF Heavy (400, alinhada à direita) · `etiqueta` pílula amarela (260) · `palavra` gigante digitada (preenche 560, até ~11 letras) · `legenda` 2 linhas, o fim da 2ª em verde | Essa Ideia / Você / *quase* / **Descartou** |
| c2 | empurrão: homem comemorando (colorido) com círculo verde e faixa nos olhos | `linha1` fina digitada (400) · `caixa` palavra com contorno, letras piscando (330) · `linha3` fina (400) · `caixa2` caixa verde-água (300) | foi a que / [Alguém] / precisa / [ver.] |
| c3 | círculo verde explode, fundo verde-água | `linha1` fina (560; a última palavra entra com a fala) · `palavra` grande branca, letras piscando (560) · `legenda` 2 linhas | tire do / **papel** |
| c4 | preto, disco verde-água e silhueta de perfil olhando para cima | `linha1` fina branca (470) · `linha2` verde-água (570); cada palavra entra quando é falada | faça a / primeira versão |
| c5 | íris branca: pessoa de costas, faixa vertical com o fantasma dela | `manuscrita` (Allura, preenche 600, escreve com a fala) · `palavra` verde-água (480) e ela em maiúsculas na vertical dos dois lados · `legenda` 3 linhas, a 3ª verde | mesmo que saia / **torta** |
| c6 | corte + zoom de entrada: faixa verde-água com o objeto girando | `palavras` finas, uma a uma com a fala, do cinza ao preto (preenche 540) · `palavra` verde-água grande, letras piscando (preenche 400) · `legenda` 2 linhas | alguém pode olhar para ela e / **pensar** |
| c7 | chicote para cima: personalidade, séria, que sorri de leve | `linha1` preta (520, termina na ponta da palavra) · `palavra` verde-água gigante digitada + sublinhado (560) · `legenda` 2 linhas | isso muda / **tudo** |

Regras:
- **Uma frase por cena.** A frase falada é dita enquanto a cena dela está na tela. Frases de 3 a 8 palavras (0,6–2,5 s faladas)
  funcionam; o total fica em ~25–35 palavras (~13–16 s).
- **O texto resume a frase.** Não precisa ser literal, mas os lugares presos a uma palavra falada (âncoras) devem conter essa palavra
  ou o sentido dela: a palavra grande entra quando é dita.
- **Âncoras** (`ancoras`): para cada lugar, a palavra FALADA na frase da cena em que ele cai (minúscula, sem pontuação). Se a palavra
  não estiver na frase, `tempo.py` avisa e usa a posição proporcional da referência.
- **Cena 4 e 6** não precisam de âncoras: cada palavra das linhas é casada com a fala, na ordem.
- **Letras que piscam** (c2 `caixa`, c3 `palavra`, c6 `palavra`): com palavra diferente da do exemplo, o padrão de piscar é gerado
  (`cc.pisca`) e termina no mesmo ponto da fala.
- **Escrita:** a grafia da fala, com acentos. Maiúscula só onde a frase pede (o `titulo` da c1 é em maiúsculas iniciais).
- **Legendas** são frases de apoio (não repetem a fala), curtas: até ~38 caracteres por linha.

## Tempo
`voz.py` deixa a primeira palavra em 0,28 s, as pausas entre as frases iguais às da narração aprovada (0,46 · 0,98 · 0,70 · 0,56 ·
0,72 · 0,68 s) e 0,52 s depois da última palavra. `tempo.py` faz o resto:
- **WARP** (câmera e transições): cada troca de cena toca 1:1 e termina no começo da frase seguinte (+ o delta aprovado); as
  seguradas entre elas esticam ou encolhem. Se uma segurada ficar sem tempo, ele avisa: aumente a pausa (`refs/estilo_tempo.json`).
- **TW** (textos): leva o tempo novo ao da narração aprovada, preso nos começos/fins de frase e nas âncoras. Os quadros de texto dos
  geradores continuam valendo.

# Tendencia Esportiva (Reels Instagram GE)

Reels 9:16 (1080x1920) da GE: curiosidade sobre peças esportivas na moda, com a camisa XV de Setembro, e assinatura
"Vem pra maior, vem pra melhor, vem pra GE!". Fluxo de edição de gravação (/editar), perfil `reels`. Estado em `_CLAUDE/projeto.json`.

## Pedido
- Briefing em `_CLAUDE/briefing.md`: legenda o vídeo todo, efeitos discretos, trilha baixa, camisa recortada em 4 momentos.
- Gravação: 9 clipes do iPhone em `bruto/` (HEVC 4K deitado, 6 a 30 qps e 3 a 60 qps; IMG_2387 e 2388 em faixa cheia). Nunca alterar.

## Etapas
| Etapa | Situação | Arquivo |
| --- | --- | --- |
| cortes | aprovado (v02) | `out/Tendencia_Esportiva_cortes_v02.mp4` / `.xml` |
| motion (mapa, assets, render) | aprovado (rascunho v01) | `out/Tendencia_Esportiva_rascunho_v01.mp4`, `out/motion_v01/` |
| câmera | concluída por delegação (02/12/2026) | `_CLAUDE/camera/plano_v01.json` (cam01 a cam16) |
| sfx | concluída por delegação (02/12/2026) | `_CLAUDE/som/plano_sfx_v01.json` (sfx01 a sfx36), `pecas/sfx_v01/` |
| entrega | aguardando aprovação | `out/Tendencia_Esportiva-v3.mp4` + `out/Tendencia_Esportiva_final_v02.xml` |

## Versões
### v1 e v2 · 02/12/2026
**Entrega atual: v3 (ver o fim da ficha).** A v1 tem a mesma imagem e o mesmo som (conferido quadro a quadro), mas saiu só com a marca da matriz de cor;
a v2 é a v1 regravada sem recodificar, com as marcas BT.709 completas (primárias, transferência, matriz, faixa limitada).

Pedido da pessoa: "pode prosseguir pra finalizar e entrar o resto das coisas e fazer o render final", depois de aprovar o
rascunho de motion; escolheu "Correção leve" e "1080x1920 do 4K". Câmera, som e entrega feitos em sequência, sem parada
para aprovação entre elas (delegação dela). O rascunho com o mix de som por cima (regra do `CLAUDE.md`) não foi gerado à parte:
o render final já é a peça para ela conferir.

- **Imagem:** sai dos originais 4K (não do proxy 540x960). Faixa de cada original lida e normalizada (2387 e 2388 são faixa cheia),
  matriz BT.709 explícita. Zoom da câmera calculado no 4K (lanczos) e redução lanczos para 1080x1920.
- **Correção leve** (a do comparativo `_CLAUDE/cor_antes_depois.png`), só na gravação, depois da redução:
  `hqdn3d=1.2:1:2:2, curves 0.25->0.235 / 0.5->0.505 / 0.75->0.77, saturação 1.03, unsharp 5:5:0.45`.
- **Animações:** as do rascunho aprovado (Remotion v01), compostas em RGB com a matriz certa (o Remotion sai em BT.601).
- **Câmera** (plano em `_CLAUDE/camera/plano_v01.json`): alternância aberto/fechado a cada corte, aproximação lenta, rosto
  seguido (YuNet) com suavização de 0,6 s; cam02/cam10/cam14 chegam de baixo depois das sobreposições que saem para cima;
  cam06 chega da direita depois do mo02; cam03 punch em "vem cá" e cam05 acelera até o corte da tela cheia; cam11 recua
  revelando a camisa ("estilo... mesma peça"); cam15 deriva de aproximação até a pergunta final. Escala de 100 % a 145 %.
- **Som:** voz refeita dos originais (mesmos cortes, fades de 1 quadro); 36 efeitos da biblioteca local do media-use
  (Pixabay, uso comercial sem crédito), todos abaixo da voz; trilha baixa o vídeo todo (20 dB abaixo da voz) que sobe na
  assinatura (6 dB abaixo da média da fala). Mix a -14 LUFS, pico -1,4 dBTP.
- **Arquivo:** H.264 High, VBR 2 passadas (16 Mbps, máx. 20), 30 qps, Rec.709 SDR limitado com marcas; AAC 320 kbps 48 kHz.
- **XML** (`out/Tendencia_Esportiva_final_v01.xml`): **não testado** no Premiere (a pessoa não vai abrir agora). Novidades sem
  teste: keyframes de centro (posição), efeitos e trilha em trilhas estéreo extras. A correção de cor está só no MP4.

### Trilha (v3, sem crédito)
Música: "Free Uplifting Music" de Seth_Makes_Sounds (freesound), CC0 1.0, sem crédito obrigatório. https://freesound.org/people/Seth_Makes_Sounds/sounds/670819
(página: https://www.jamendo.com/track/1671033). A mesma do Reels da GE Fishing. Plataformas podem reivindicar por Content ID
mesmo com licença livre: guarde a página da faixa como prova.

### Sons que faltam na biblioteca (ficaram sem som ou com um parecido)
Plaquinhas de placar virando (só o "clac" final), carimbo (batida grave no lugar), máquina de costura (a costura do mo07 ficou
sem som), passos da camiseta, vapor, zumbido de neon (brilho no lugar).

## Conferências (v2)
- Arquivo: 1080x1920, 30 qps, 1738 quadros = 57,93 s (52,93 s de fala + 5 s de assinatura); H.264 High ~15,8 Mbps; AAC 320 kbps.
- Cor: marcas bt709/bt709/bt709, faixa tv. A imagem sai do grafo dentro de 16-235; a compressão espalha alguns pixels pouco
  abaixo de 16 nos pretos mais fundos (normal do H.264). Animações conferidas pelas cores do tema (ex.: #060a1f e #0b1230 exatos).
- Áudio: -14,1 LUFS integrado, pico -1,4 dBTP, LRA 3,9 LU. Voz sincronizada com os cortes aprovados (0 ms em 2 s, 20 s e 45 s).
  Efeitos abaixo da voz em todas as janelas (o único aviso do script, sfx04, é a cauda do carimbo sfx03 na pausa entre takes,
  10 dB abaixo da média da fala). Cauda da assinatura: efeitos+trilha no máximo -27,4 dB contra -23,7 dB da média da fala.
- Quadros conferidos (folha de contato): emendas de todos os cortes, punch e aceleração do "vem cá", chegadas de baixo e da
  direita, recuo do s05, todas as sobreposições do topo e a legenda sem encostar no rosto, cor igual entre os takes de faixa
  cheia (2387/2388) e os outros.
- Atenção: no IMG_2388 (7,13 a 10,97 s) ela foi gravada alta no quadro; no plano fechado os olhos ficam a ~27 % da altura (o
  ideal seria ~35 %), porque a câmera não pode passar da borda. Não corta a cabeça.


## v3 (02/12/2026)
Trilha trocada a pedido: só CC0 (nunca CC BY). Entrega atual: `out/Tendencia_Esportiva-v3.mp4` e `out/Tendencia_Esportiva_final_v02.xml` (XML não testado). v1 e v2 (música CC BY) apagadas a pedido em 02/12/2026. O XML final_v01 ainda aponta para a música CC BY: não usar.

## v4 (02/12/2026)
Música mais alta a pedido: 14 dB abaixo da voz (era 20), 5 dB na assinatura. Entrega atual: `out/Tendencia_Esportiva-v4.mp4` (mesma imagem da v3). O XML final_v02 ainda tem o volume antigo.

## Limpeza (02/12/2026)
v4 aprovada. XML atual: out/Tendencia_Esportiva_final_v03.xml. Apagadas as versoes antigas (v3, XML v01/v02, rascunho, cortes v01, teste do Premiere, previas e sons v01 a v05).

## Limpeza (02/12/2026)
v4 aprovada. XML atual: out/Tendencia_Esportiva_final_v03.xml. Apagadas as versoes antigas (v3, XML v01/v02, rascunho, cortes v01, teste do Premiere, previas e sons v01 a v05).

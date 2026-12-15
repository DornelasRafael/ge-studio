# Fluxo modular: corpo + mão + cabeças por expressão (piloto 03/12/2026)

Serve para ter **dedos de verdade** (mão gerada sozinha, com os dedos separados) e **expressões por troca de cabeça** (cada expressão é uma cabeça 3D inteira).
Trabalho de cada personagem em `02-biblioteca/personagens/<id>/modular_v1/`. O piloto (corpo, mão e 6 cabeças) custou **138 créditos**.

## ETAPA 1: Meshy (custa créditos; peça OK antes)
| Peça | Ferramenta | Créditos |
|---|---|---|
| Corpo | `meshy_multi_image_to_3d` com as 4 vistas da folha (frente, esq., costas, dir.), meshy-7.1 + meshy-7, `pose_mode t-pose`, `should_remesh`, `topology quad`, ~40 mil | 30 |
| Mão (imagem) | `meshy_image_to_image` nano-banana-2 a partir de um recorte da mão da folha: *single isolated hand, open palm facing camera, fingers up, five fingers spread wide, clear gaps, cut at the wrist, no sleeve, white background* | 6 |
| Cabeça Neutra (imagem) | `meshy_image_to_image` nano-banana-2 a partir do retrato do rosto: *exact same character… head and neck only, cut at the base of the neck, no body, front view, neutral expression* | 6 |
| Outras expressões (imagem) | **a partir da imagem da Neutra**, seguindo a REGRA OBRIGATÓRIA abaixo | 6 cada |
| Mão e cabeças (3D) | `meshy_image_to_3d` com `input_task_id` da imagem, meshy-7.1 + meshy-7, `topology quad` (mão ~10 mil, cabeça ~20 mil) | 30 cada |

- **Antes de gerar**, prepare no computador (cv2, grátis): recorte as vistas sem as legendas, deixe cada uma quadrada e tire o logo do tênis. Confira as imagens geradas antes de virar 3D.
- Baixe com `save_to` em `modular_vN/meshy/` (corpo_meshy.glb, mao_meshy.glb, cabeca_<expr>_meshy.glb).

## REGRA OBRIGATÓRIA: várias cabeças = só muda a expressão (pedido do usuário, 03/12/2026)
Quando gerar mais de uma cabeça (expressões), é **estritamente obrigatório**:
- **Mudar SOMENTE a expressão facial:** sobrancelhas, olhos (abertura e direção), boca e bochechas.
- **NÃO mexer em mais nada:**
  - formato do rosto, nariz, orelhas, sardas e cor da pele;
  - cabelo (cada mecha, volume e cor);
  - boné, acessórios e logotipos;
  - pescoço, enquadramento, ângulo da câmera e luz.
- **Como pedir:**
  - `meshy_image_to_image` com a **imagem da cabeça Neutra já aprovada** como referência, nunca o retrato da folha nem outra expressão;
  - o mesmo modelo (nano-banana-2);
  - o texto abaixo, trocando só `<EXPRESSÃO>`:
  > Edit ONLY the facial expression of this exact character to: <EXPRESSÃO>. Keep EVERYTHING else pixel-identical: same face shape, nose, ears, skin marks, skin tone, same hair (every strand, volume and color), same headwear and accessories, same neck cut, same camera angle, framing, scale and lighting. Do not add, remove or restyle any feature. Head and neck only, plain pure white background.
- **Conferir antes de virar 3D:**
  - ponha a nova ao lado da Neutra e compare cabelo, boné e contorno;
  - se mudou algo além da expressão, **não gere o 3D**: refaça a imagem e mostre o custo de novo.
- **Depois do 3D:** o `montar` encaixa a cabeça nova na Neutra e imprime `erro_mediano`. Acima de ~1,5% da altura da cabeça, a forma mudou e a troca vai "pular".

## ETAPA 2: montar (Blender sem janela; o MCP do Blender só funciona com a janela aberta e o addon ligado)
```
blender -b --python scripts/modular.py -- montar --corpo corpo.glb --mao mao.glb \
  --cabecas Neutra=neutra.glb,Surpresa=surpresa.glb --saida montagem_vN.blend [--tenis-liso] [--previa pasta]
```
- **Cortes pela cor da textura** (limpos, sem cortar roupa):
  - cabeça = tudo acima do pescoço, menos o azul do capuz. O pescoço é a fatia de pele mais estreita e pode ser forçado com `--pescoco Z`;
  - mãos = pele além do punho. O punho é onde a fatia do braço vira pele e pode ser forçado com `--pulso X`.
- **Mão:**
  - a gerada (dedos para cima, palma para a câmera, polegar à esquerda) é uma mão esquerda;
  - ela gira para a pose T (palma para baixo, polegar para a frente), escala pelo tamanho da mão original e entra 3 cm no punho;
  - `Mao_R` é o espelho em X, com as faces invertidas.
- **Cabeças:**
  - a primeira é encaixada na cabeça original por ICP com escala, descartando os 30% piores pares;
  - as outras são encaixadas na primeira, para a troca não "pular";
  - ficam na coleção `Heads_Expressions`.
- `--tenis-liso` repinta de azul o amarelo dos tênis (logo e etiqueta) na textura.
- **Pescoço:** apaga os restos do corpo original dentro do círculo do pescoço (camiseta, pele, borda interna da gola e ilhas soltas). Esses restos apareciam como um "segundo pescoço" ou um risco atravessando o pescoço novo.
- Grava as medidas na cena (`scene['modular']`).

## ETAPA 3: dedos + rig + ação de teste
```
blender -b --python scripts/modular.py -- silhueta --entrada montagem_vN.blend --pasta dedos
<python com cv2> scripts/dedos.py achar dedos          # pontas e vãos pelo contorno (confira dedos/mao_*.png)
blender -b --python scripts/modular.py -- rig --entrada montagem_vN.blend --dedos dedos --saida rig_vN.blend --glb nome_vN.glb [--previa pasta]
```
- **Esqueleto próprio** (não é o do Meshy):
  - Hips, Spine, Spine1, Spine2, Neck, `Head_Bone`;
  - Shoulder, UpperArm, ForeArm e Hand com `_L`/`_R`;
  - 3 ossos por dedo: `Polegar1..3_L`, `Indicador`, `Medio`, `Anelar`, `Minimo`;
  - UpLeg, Leg, Foot e Toe.
- **Eixos:**
  - dedos: X local negativo fecha;
  - `Head_Bone`: X = acenar, Y = virar, Z = inclinar.
- **Pesos:** Automatic Weights (bone heat) no corpo e nas duas mãos. Vértice que fica sem peso vai para o osso mais perto (no piloto foram 109 de 22 mil).
- **Corpo do Meshy multi-image em lâminas abertas (04/12/2026):** o bone heat falha no corpo inteiro (todo vértice sem peso),
  mesmo numa cópia por voxel (`--pesos-proxy`, que ficou como opção). Use `rig --pesos-distancia --raio-braco 0.075`: peso por distância aos ossos
  com regiões (braço = perto do eixo do braço acima do quadril; tronco só coluna; perna do lado). Confira a linha `PESOS`: `sem_peso_corrigidos`
  igual ao total de vértices do Body = bone heat falhou.
- **Mãos do próprio corpo (04/12/2026):** se a mão gerada à parte sair com outro tom ou mais fina que o antebraço (degrau no
  punho), use `montar --maos-do-corpo` (sem `--mao`): as mãos do corpo viram Mao_L/Mao_R, com o mesmo tom e encaixe exato, e o Body fica
  idêntico ao da montagem sem essa opção. Antes, confira num close se os dedos do corpo vêm separados. No rig, essas mãos ganham pesos por
  distância aos ossos da mão e dos dedos, com passagem suave do ForeArm no punho (sem fresta). Use também `rig --base-dedo 0.3` (a base achada
  no contorno fica funda na palma, e a palma dobrava junto) e `narracao --fechar 0.85` (dobra dos dedos a 85%: em 100% o anelar e o mínimo
  amassam, e em 60% o "apontar" parece um V). Confira com um close dos dedos coloridos pelo osso.
- **Limpeza do Meshy:** `scripts/tapar_furos.py` fecha furinhos (até 12 arestas) com o UV dos vizinhos, e eles deixam de mostrar o escuro de
  dentro (pontinhos pretos no forro e na camiseta). `scripts/limpar_farelos.py` apaga ilhas minúsculas soltas (cabelo). Rode os dois depois de
  `prender_acessorios`, que confere a contagem de faces do Body.
- **Juntas de brinquedo NÃO servem para roupa larga com calça comprida**: sobraram pedaços de manga soltos e bolas de joelho enormes.
  Nesse caso fique com os pesos por distância (sem `brinquedo`). `brinquedo` ganhou `--cor-ombro`/`--cor-joelho` (hex) para roupa que não é azul/pele.
- **`montar` novas opções:** `--pele-bmin 0.3` (laranja não é pele), `--raio-pescoco R`, `--ilha-min 3` (malha picotada: o padrão 40 abre furos);
  meça antes o pescoço e o pulso (render de perto) quando a manga for dobrada (antebraço de pele) ou houver relógio.
- **O corpo nunca tem peso de `Neck` nem de `Head_Bone`.** Esse peso vai todo para o `Spine2`. Sem isso, a gola, o capuz e os cordões giravam com a cabeça, e parecia um segundo pescoço com ombros mexendo junto. Só a cabeça, que tem o próprio pescoço, gira por dentro da gola.
- **Cabeças:** filhas do `Head_Bone` (bone parent), mantendo o lugar.
- **Ação `Teste_60f`** (30 fps):
  - mãos explicando (palmas para cima), mão direita levantando, as duas mãos abertas de surpresa, a esquerda mostrando;
  - a cabeça inclina;
  - **troca de expressão no quadro 30, constante.**
- **Como a troca funciona:**
  - `hide_render` com chave constante: esconde no render do Blender;
  - escala 1 ↔ 0,001 com chave constante: esconde no viewport e sai como **STEP** no GLB (three.js);
  - as chaves das cabeças ficam na **mesma ação** do esqueleto (um slot por objeto), então o GLB sai com **um clipe só**.
- **Armadilhas já resolvidas:**
  - não chavear `hide_viewport`: tira a cabeça do cálculo, e o exportador grava valores velhos;
  - não usar escala 0: quebra a decomposição no exportador;
  - exportar com `export_animation_mode='ACTIONS'` + `export_merge_animation='ACTION'` + `export_anim_slide_to_zero=True` (quadro 1 do Blender = tempo 0).

## Teste de gestos de mão (fase `gestos`)
```
blender -b --python scripts/modular.py -- gestos --entrada rig_vN.blend --saida gestos_mao_vN.blend --glb nome_gestos_mao_vN.glb [--previa pasta]
```
- **Ação `Gestos_Mao`** (220 quadros, 30 fps), feita com a mão direita; a esquerda fica relaxada:
  - **positivo**: mão fechada, polegar para cima, palma para dentro, com um "toque" para cima;
  - **negativo**: dedos para a frente e palma para fora, o que deixa o polegar para baixo; o antebraço gira junto;
  - **negar**: indicador em pé, palma para a frente, balançando ±16° 8 vezes, com a cabeça negando no mesmo ritmo;
  - **acenar**: mão aberta no alto, o antebraço balançando ±22°.
- **Poses de mão** (`POSES_MAO`, em graus por falange, positivo fecha): `aberta`, `relaxada`, `positivo` (mão fechada com o polegar esticado) e `indicador`.
- **Como orientar a mão:** use `mao_absoluta(eixo='polegar'|'dedos', para, palma)`. Ela calcula a direção do polegar a partir dos ossos, então serve para qualquer personagem.
- **Pulso:** o antebraço deve acompanhar a mão. Se o pulso dobra ou torce muito, aparece o toco da mão saindo do punho da blusa.
- **Conferência:** quadros de cada gesto num projeto Remotion de teste (veja "Conferência" no fim).

## Expressões guiadas pela narração (fase `narracao`)
- Comando: `blender -b --python scripts/modular.py -- narracao --entrada rig.blend --palavras palavras.json --ini 0 --fim 20 --saida narracao.blend --glb saida.glb --plano plano.json`.
- Usa as frases e a emoção do `gestos_narracao.py` (mesmo léxico). Cada emoção vira **cabeça + gesto de mão direita/esquerda** (`MAPA_EMOCAO` no script):
  negação/raiva → Sério + negar; tristeza → Sério; afirmação → Feliz + positivo; carinho → Feliz; saudação/despedida → Feliz + acenar;
  pergunta → Pensativo + explicar; dúvida/pensamento/segredo → Pensativo; explicação → Neutra + explicar (2 mãos);
  ênfase/alegria → Empolgado + positivo; celebração → Empolgado + surpresa; surpresa → Surpresa; neutro → Neutra.
- A cabeça troca 0,1 s antes da frase (chave CONSTANT). O gesto começa 0,5 s antes da palavra forte, dura pelo menos 1 s,
  termina antes da frase seguinte e precisa de 0,6 s de folga do gesto anterior (senão a frase fica só com rosto e cabeça).
- Cabeça viva o tempo todo (alvo da frase + balanço suave, tremida no negar) e respiração em Spine1/Spine2 (3,8 s).
- O plano (`--plano`) lista frase, emoção, cabeça e tempos do gesto: revise por ele.
- Precisa das cabeças Head_Neutra, Head_Feliz, Head_Pensativo, Head_Serio, Head_Empolgado e Head_Surpresa no rig (falta uma → usa a Neutra).

## Juntas de boneco de brinquedo (fase `brinquedo`) — PADRÃO depois do `rig`
Pedido do usuário (03/12/2026): o tronco "bugava" quando o braço mexia (alça e capuz esticando, mancha amarela, risco cinza),
porque as peças eram uma malha só com pesos misturados. Agora braço e perna são **peças rígidas encaixadas em bolas**, como boneco de brinquedo.
- Comando: `blender -b --python scripts/modular.py -- brinquedo --entrada rig.blend --saida rig_brinquedo.blend [--teste] [--glb x.glb] [--previa pasta --quadros 1,20,60,80] [--fundo 0.6] [--raio 1.02]`.
- **Ombro:** corta onde a fatia da manga já não tem nada do tronco; bola da cor do moletom (`Junta_Moletom`) com centro afundado no tronco (`--fundo` × raio da manga) para aparecer pouco.
- **Cotovelo:** corta no osso do cotovelo; bola do tamanho do anel da manga, no centro da manga. Braço de cima 100% UpperArm, antebraço 100% ForeArm (a mão já é peça separada).
- **Joelho:** corta no joelho; bola cor de pele (`Junta_Pele`). Canela rígida perto do joelho; tornozelo e pé continuam macios (tênis).
- **Quadril:** moletom, cinto e mochila só no tronco (sem peso de perna). A bermuda larga NÃO é cortada (abriria buraco no meio):
  da altura do quadril até 60% do caminho para o joelho ela passa aos poucos do Hips para a coxa, e dali para baixo é rígida com a coxa.
- Mochila e alças (amarelo/marrom, só do quadril para cima) ficam sempre no tronco; o tênis também tem amarelo/marrom, por isso o limite de altura.
- **Cada osso gira exatamente no centro da sua bola** (o script confere): bola centrada no pivô não abre buraco em nenhum giro.
- Eixo de cada membro: centro da caixa de 2 fatias (a média era puxada por dobras da manga e entortava o eixo).
- `--teste` cria a ação `Teste_Juntas` (120 quadros: cotovelo 90°, braço dobrado para cima, chute com joelho dobrado, passos).
- Depois rode `gestos`/`narracao` com o rig novo (mesmos comandos).
- Limites: no chute alto a barra da bermuda levanta e mostra o lado de dentro; a bola do joelho aparece como joelho redondo de boneco.
- Próximos personagens: usar desde o início. Roupa justa nas pernas (calça) pode ganhar corte e bola no quadril também; bermuda/saia larga fica como aqui.
  Se a bola do ombro ficar aparente demais, aumente `--fundo` (0,8) antes de pensar em gerar braços separados no Meshy (custa créditos).

## Textura das cabeças: manchas do Meshy (04/12/2026)
- O Meshy só vê a cabeça de frente e inventa o alto e a parte de trás: saem manchas pretas no boné/faixa e manchas de pele no cabelo,
  em lugares diferentes em cada geração. **Sempre confira as 4 vistas (frente, 2 lados de cima, costas) antes de aceitar uma cabeça.**
- **Reforço obrigatório ao gerar cabeça** (`meshy_image_to_3d`, meshy-7.1 + meshy-7, remesh quad 20k): `texture_prompt` em inglês descrevendo
  o rosto igual à imagem + acessórios em cores lisas, sem manchas. Modelo (troque o que está entre `< >`):
  `Same cartoon <character> head as the input image, keep the face, expression, eyes and skin exactly as in the image. <Accessory>: the whole <accessory part> is clean solid <color>, no dark stains, no black or brown patches, no skin-colored spots anywhere on the <accessory>. <Detail> in solid <color 2>, no black spots on it. Hair is uniform <hair color> everywhere (front, sides and back), no skin-colored patches inside the hair. Clean flat cartoon colors, no dirt, no noise, no stains.`
  Mesmo assim é sorte: 1ª rodada 2 de 4 limpas (Empolgado, Surpresa); 2ª rodada (texto mais forte, "Sharp clean borders... no color bleeding") Feliz limpa, Neutra pior (e veio com ombros/camiseta). Cada tentativa = 30 créditos (pedir OK).
  Julgue pela câmera do vídeo (`remotion still` com a cabeça trocada), não só pela prévia do Blender: pontos na parte de trás do boné podem não aparecer.
- **Limpeza automática NO UV DO MESHY não funciona** (testado 04/12: ilhas de cor, camada externa, rugosidade, consenso entre as 6 cabeças). Depois do `refazer_uv` (UV sem sobreposição) a limpeza funciona: ver "Cabeças com casca única".
  Motivos: as manchas grandes encostam no cabelo, há cabelo escondido embaixo do boné, e a malha vem em ~1000 pedaços que misturam boné e cabelo. Não tente de novo.
- Cabeça nova sem refazer nada: `blender -b --python scripts/modular.py -- trocar_cabecas --entrada rig.blend --cabecas Empolgado=nova.glb,... --saida rig_novo.blend`
  (encaixa na Neutra atual com ICP e troca só a malha; osso pai, ação e juntas ficam). Depois rode `narracao`/`gestos` de novo.
- **Pintar à mão (grátis, preferido pelo usuário em vez de gastar créditos):**
  1. `blender -b --python scripts/modular.py -- preparar_pintura --entrada rig.blend --cabeca Neutra --saida pintura/pintar_neutra.blend --png pintura/Head_Neutra_textura.png`
     (arquivo só com a cabeça, tamanho 1, na origem, textura ligada ao PNG de fora).
     **Logo em seguida, obrigatório:** `refazer_uv --entrada pintura/pintar_neutra.blend --cabeca Neutra --saida pintura/pintar_neutra_v2.blend --png pintura/Head_Neutra_textura_v2.png`.
     O UV do Meshy usa o mesmo pedaço da imagem em 2 lugares (~3% na Neutra): pintar o cabelo manchava o boné e o rosto.
     A fase faz UV novo (smart project 30° + pack CONCAVE margem 0,0015, 4096 px: 0 sobreposição e ~2,4× a nitidez), passa a textura por bake
     e preenche os pixels que eram compartilhados com a cor vizinha de cada lugar. Com 66° ainda sobrava dobra (mechas de cabelo).
  2. A pessoa abre o `_v2.blend` com janela, aba **Texture Paint**, cor pelo código Hex (no quadradinho de cor do pincel; o `S` na tela 3D pega a cor com sombra, prefira `S` sobre a imagem da esquerda), pinta por cima das manchas e salva a imagem com **Image > Save (Alt+S)**.
  3. `blender -b --python scripts/modular.py -- aplicar_pintura --entrada rig.blend --cabeca Neutra --png pintura/Head_Neutra_textura_v2.png --uv-de pintura/pintar_neutra_v2.blend --saida rig_novo.blend`
     (copia o UV novo para a cabeça do rig e embute a imagem; sem `--uv-de` a textura sai embaralhada). Depois rode `narracao`/`gestos` de novo. Serve também para outras cabeças e para a alça da mochila (com outra fase, se precisar).

## Cabeças com casca única — PADRÃO (aprovado 04/12/2026)
**Regra:** todas as cabeças de expressão de um personagem usam a MESMA casca (boné/chapéu, tira, cabelo, crânio, orelhas, pescoço),
tirada de uma cabeça doadora. De cada expressão fica só o ROSTO (olhos, sobrancelhas, boca, bochechas, sardas).
Motivo: o Meshy esculpe cada expressão de novo, então topete, franja, tira e altura do boné mudam de forma e "pulam" na troca de rosto.
Pintura nenhuma resolve diferença de forma. Com a casca única, a troca muda só o rosto e o boné nunca mais mancha.

Passo a passo com `scripts/casca_unica/rodar.sh <config_<id>.json> [etapas]` (tudo num `config_<id>.json` feito a partir do
`config_exemplo.json`, um Blender por vez, barba e cabelo separado opcionais; ver o `LEIA.md` de lá):
1. **UV sem sobreposição** em cada cabeça (etapa `prep`): `modular.py preparar_pintura` + `refazer_uv` (o UV do Meshy reaproveita pixels em 2 lugares).
2. **Cores iguais e limpas** (etapas `dados`, `medir`, `rotular`, `limpeza`, `pintar`, `empacotar`): mapa de regiões numa cabeça molde limpa, transferido para as outras pelo ponto
   mais próximo em 3D (só superfície visível); boné e acessórios em cor lisa (o usuário prefere o boné TODO na cor principal; a cor
   secundária só no detalhe fixo, ex.: tira com ilhós); ilhas pequenas absorvidas na superfície 3D; cabelo mantém fios e brilho.
   Saída também do **mapa de cores** de conferência: cabelo #00FF00, boné #0000FF, pele #FF0000, detalhe azul #FFFF00, metal #FF00FF,
   olhos #00FFFF, sobrancelhas #FF8000, boca #800080, bochechas #FFC0CB.
3. **Casca única** (etapas `casca`, `tom` e, se ligado, `cabelo`): escolher a doadora (acessório regular, sem furo na malha, boca fechada,
   rosto compacto; no piloto foi a Pensativo). Remendo do rosto de cada cabeça = máscara de frente (plano xz) do rosto ∩ a da doadora;
   apagar da doadora as faces da frente dentro da máscara encolhida (mesmo atrás, por causa de boca aberta funda);
   **deformar de leve a borda do remendo até encostar na pele da doadora** (não basta empurrar para fora: deixava "caroço" com luz);
   casar o tom da pele perto da emenda (`tom.py`). Nunca mexer em olho, sobrancelha ou boca (regra do usuário: só a expressão muda).
4. **Conferir com LUZ** (etapa `conferir`; não só cor chapada): renders 1000 px com luz da esquerda e da direita, 8 vistas, vídeos de troca de frente e 3/4,
   teste de furos na linha do cabelo.
5. **Pôr no rig** (etapa `rig`, que roda isto e o `conferir_cabecas`): `blender -b --python scripts/modular.py -- trocar_malhas --entrada rig.blend --pasta <trab>/casca_unica --saida rig_novo.blend`
   (troca a malha, os materiais e as texturas das cabeças; osso pai, ação e chaves ficam; a textura da casca entra uma vez só).
   Depois `narracao`/`gestos` de novo e o vídeo.
- **Próximos personagens:** planejar assim desde o início. Gerar as expressões no Meshy normalmente (só o rosto importa) e montar a casca
  única no Blender. Se a emenda não ficar boa, plano B: gerar as cabeças carecas no Meshy (≈36 créditos cada, pedir OK).
- Defeitos que sobraram no piloto (aceitos): risquinhos finos na têmpora perto da sobrancelha, fresta mínima vista de 3/4,
  franja da doadora cobrindo 1/4 da sobrancelha da Neutra, pescoço igual em todas.

## Ferramentas extras e conferência automática (04/12/2026)
- **Bibliotecas Python do Blender** em `C:/GE_Studio/05-ferramentas/blender-pylibs` (instaladas com `pip install --target`, Python 3.13 do Blender 5.3):
  **xatlas** 0.0.11 (MIT) e **pymeshlab** 2025.7 (GPL, só ferramenta). O `modular.py` acha sozinho (`libs_extras()`). Para reinstalar:
  `"C:/Program Files/Blender Foundation/Blender 5.3/5.3/python/bin/python.exe" -m pip install --target "C:/GE_Studio/05-ferramentas/blender-pylibs" --no-deps xatlas pymeshlab`.
- **`refazer_uv` usa xatlas por padrão** (`--metodo xatlas`, `--folga-px 12`): na Neutra, 59% da imagem aproveitada contra 38% do smart project
  (≈1,6× mais pixels na cabeça), 759 cartas, 0 sobreposição. Exige malha só de triângulos (a do Meshy é). `--metodo smart` volta ao antigo
  (30°, pack CONCAVE, `--margem 0.003`; a margem 0,0015 de antes deixava a sangria curta). Sangria do preenchimento: 16 px.
- **Trava de textura:** `preparar_pintura`, `refazer_uv` e `aplicar_pintura` param se o material tiver mais de 1 nó de imagem
  (se o Meshy mandar normal/rugosidade, a cor iria para o lugar deles).
- **`conferir_cabecas`** (não altera nada): `blender -b --python scripts/modular.py -- conferir_cabecas --entrada rig.blend --saida pasta [--ref Neutra]`.
  Renderiza todas as `Head_*` com a MESMA câmera em 8 vistas (cor chapada) e mede o **pulo**: % de pixels diferentes na faixa de cima (30% da altura:
  boné/cabelo) contra a referência; aprova até 1%. Gera `pulo_<Nome>.png` (cinza = igual, ciano = só na referência, amarelo = só na cabeça,
  vermelho = cor diferente) e `conferencia.json`, mais números de malha: normais viradas, arestas de borda, pedaços, vértices duplicados,
  materiais sem imagem. Referência medida no piloto: cabeças direto do Meshy 26–60% de pulo; com a casca única 0,2–0,5%.
- **Regra de conferência (ideia do cc-blender-skill, MIT):** comparar igual com igual, uma conferência para cada coisa:
  forma = silhueta/sobreposição; regiões = mapa de cores; emenda e relevo = render COM LUZ dos dois lados. Cor chapada sozinha deixa passar degrau.
- **Teste do barro (obrigatório para emendas e relevo, regra de 04/12/2026):** renderize também com **material cinza, sem textura,
  e luz rasante** (sol forte de lado, de cada lado). Foi assim que apareceram o caroço da bochecha e os vincos que a textura escondia.
- **Não ajustar luz ou material para esconder defeito de UV ou de malha.** Corrigir a causa.
- Avaliados e NÃO adotados por enquanto: o pacote cc-blender-skill inteiro (30 skills de cena/objeto; sem rig nem personagem), repintura por IA
  (Hunyuan3D-Paint e StableGen pedem >6 GB ou têm licença não comercial; a placa aqui é RTX 4050 6 GB), auto-rig por IA (UniRig: esqueleto
  próprio, 8 GB), gestos por IA a partir da fala (nada comercial que caiba em 6 GB). A testar quando surgir a necessidade: Robust Weight Transfer
  (pesos de um personagem pronto para outro) e retarget dos 20 gestos do Meshy pelo `SkeletonUtils.retargetClip` do three.js (sem instalar nada).

## Conferência
- Prévias do Blender (`--previa`): quadros 1, 15, 29, 30, 45 e 60, de frente e 3/4, mais closes da mão e do ombro.
- **three.js:** num projeto Remotion de teste (monte um com `scripts/montar_exemplo.mjs remotion <pasta>`, fora da skill), carregue o GLB e use `AnimationMixer.setTime(frame/fps)`. No `Teste_60f`, quadro 28 = Neutra e quadro 29 = Surpresa: confira os dois.

## Limites conhecidos (piloto)
- **Alça da mochila:** corrigida no `rig`. Os vértices amarelos e marrons do tronco vão para `Spine1`/`Spine2` e não esticam mais com o braço (`--sem-mochila` desliga). Ainda aparece um pedaço da alça na axila com o braço bem alto.
- **Polegar:** dobra no mesmo eixo dos outros dedos (simplificado), sem oposição. Na mão fechada, ele fica esticado a 45° dos dedos.
- **Pulso muito dobrado:** aparece a boca do toco da mão. Mantenha o antebraço alinhado com a mão.
- **Clipes do Meshy:** os 20 de `clips/meshy-biped` usam outro esqueleto e precisam de retarget para este. O modo Narration-Driven Gestures ainda não lê este esqueleto. Por enquanto, os gestos vêm de ações feitas no Blender.
- **Boné:** a parte de trás tem manchas na textura das cabeças, que vêm do Meshy.

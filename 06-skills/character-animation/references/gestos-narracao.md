# Modo Narration-Driven Gestures (gestos guiados pela narração)

O personagem **não fala** (sem lip sync): ele reage ao que a narração diz com o corpo: gestos, cabeça, olhar,
respiração e piscadas. É o modo padrão para colocar personagem em vídeo narrado. É rápido e gasta poucos tokens:
o script decide e você só revisa o plano.

## Passo a passo (3 comandos)
1. Palavras com tempo da narração: `palavras.json` (o mesmo das skills de vídeo: `palavra/ini/fim`, ou `p/i/f`, ou `word/start/end`).
2. `python scripts/gestos_narracao.py <palavras.json> <personagem_id> <saida/contrato.json> [--ini 0 --fim 20] [--intensidade 1] [--densidade calma|normal|agitada]`
   - grava `contrato.json` (vai direto para o núcleo) e `contrato_plano.json` (uma linha por frase: emoção, gesto, intensidade, olhar).
   - imprime um resumo curto e os clipes que melhorariam o resultado (`clipes_que_melhorariam`).
3. Leia **só o plano**. Para mudar uma frase, edite no plano o `gesto` (ou `"nenhum"`), a `intensidade` (multiplica) ou o `olhar` (`{"yaw": 15, "pitch": 0}`)
   e rode de novo com `--plano-fixo plano.json` e uma saída nova. Não edite o contrato à mão.
4. Use o contrato no adaptador de sempre (Remotion `Character3D` ou HyperFrames `personagem-hf.js`). Se o contrato listar
   `arquivos_clipes`, passe esses GLBs em `clipesExtras`. Modelo: `modelo_gestos` do `personagem.json` (ex.: `<id>_v03.glb`, com piscar).

## O que o script faz (determinístico: mesma entrada = mesmo contrato)
- **Frases:** pelo campo `frase`, pela pontuação ou por pausa > 0,45 s. Frase > 4,5 s é partida na maior pausa ou vírgula do meio.
- **Emoção:** um léxico pt-BR (saudação, despedida, afirmação, negação, pergunta, dúvida, pensamento, surpresa, alegria, celebração,
  tristeza, raiva, carinho, explicação, ênfase, segredo) mais `?` e `!`. A **palavra forte** é a de maior peso, e o gesto começa 0,25 s antes dela.
- **Gesto:** `02-biblioteca/movimentos/gestos.json` → `emocoes` lista os candidatos em ordem: **clipe do Meshy primeiro**
  (só se estiver `local` no catálogo e no manifesto do personagem), procedural de reserva.
  - **Contra repetição:** nunca repete um dos 2 últimos gestos e prefere o menos usado.
  - **Intervalo mínimo** entre gestos, que depende da densidade.
  - **Frases fracas** ficam só com vida.
- **Intensidade:** `0,55 + 0,45 × importância` da frase, vezes `--intensidade`. Escala os giros e o `peso` das camadas.
- **Corpo:** clipe `superior` → `camadas` a partir de `Spine02`, sobre a base. Clipe `inteiro` → bloco na `sequencia` com transição de 0,35 s.
  Procedural → `articulacoes`; `osc` em Hz faz o movimento ir e voltar, como em concordar e negar.
- **Base / repouso:** `idle`, se o personagem já tiver. Senão, `"repouso"` (sem clipe), com a `pose_repouso` do manifesto, por exemplo os braços do T abaixados.
  A pose de repouso some sozinha na medida em que um clipe assume o corpo.
- **Olhar** (`vida.olhar`, em graus, dividido 40% para o pescoço e 60% para a cabeça):
  - "lá", "ali", "esquerda" e "direita" → olha para o lado;
  - pensamento → olha para cima e para o lado;
  - frase longa sem gesto → olhadinha rápida de lado, alternando os lados.
- **Vida** (`vida`), no núcleo, sempre ligada:
  - respiração: peito e ombros, período de 3,8 s;
  - balanço leve da cabeça: ruído suave determinístico, para ela nunca ficar parada;
  - piscar automático (`piscar: true`) e uma piscada extra em parte das trocas de frase.

## Biblioteca de gestos
- **Clipes do Meshy** (fonte principal, ids do `catalogo.json`). Locais desde 03/12/2026, em `clips/meshy-biped/gestos_1.glb` e `gestos_2.glb` (só esqueleto e clipes, 0,7 MB cada):
  - idle, talk, present, talk_passionate, nod_yes, shake_no, shrug, think, surprise, wave;
  - thumbs_up, celebrate, cheer, fist_pump, happy_sway, heart_gesture, scheming, headache, angry, bow.
  - Servem para todo personagem com rig do Meshy: no `"movimentos"` do `personagem.json`, ponha cada id com o mesmo `arquivo` e `clipe` do `catalogo.json`
    (ex.: `"idle": {"clipe": "Idle", "arquivo": "clips/meshy-biped/gestos_1.glb", "loop": true}`) e passe os arquivos em `clipesExtras`.
  - **`"sem_giro": true` no manifesto (obrigatório com esses clipes).** Os presets viram o quadril (até 80°), torcem o tronco (35°) e giram a cabeça (90°), e o personagem acabava de lado ou de costas. O núcleo tira o giro do quadril, limita o tronco a `giro_tronco_max` (padrão 10°) e a cabeça a `giro_cabeca_max` (20°). Para andar e correr, use `"sem_giro": false` no movimento. Teste: `scripts/teste_giro.mjs`.
  - Movimento novo: `movimentos.py faltando` → custo e OK → `meshy_animate` → baixar → tirar a malha (Blender sem janela: importar, apagar os objetos MESH, exportar GLB com `export_animation_mode='ACTIONS'`) → `movimentos.py registrar` → manifesto.
- **Procedurais:** concordar, aceno_cabeca, negar, inclinar_curioso, pensar, surpresa, triste, animado, ombros, enfase e explicar.
  - Só tronco, ombros e cabeça. Braço feito à mão ficou robótico no teste e não deve ser usado.
  - Eixos do meshy-biped (conferidos em prévia): `Head` x+ = abaixa; y+ = vira para a esquerda do personagem; z+ = inclina.
- **Novo gesto:**
  1. Entrada em `gestos` com `tipo`, `dur` e `corpo` (ou `giros`).
  2. O id na lista da emoção em `emocoes`.
  3. Nunca reprogramar um movimento que já existe como clipe.

## Campos novos do contrato (núcleo)
- `sequencia[].animation: "repouso"`: bloco sem clipe, que usa a `pose_repouso`.
- `articulacoes[].osc`: frequência em Hz do vai-e-volta.
- `vida`:
  - `{respirar: {amplitude, periodo} | false, cabeca: {amplitude, periodo} | false, olhar: [{start, duration, transition, yaw, pitch}], semente, pose_repouso?, ossos?}`;
  - no manifesto: `pose_repouso`, `sinal_olhar` ([sinal do pitch, sinal do yaw]) e `ossos_vida` (outros nomes de ossos).

## Validação (antes de entregar)
- **Estáticas:** 6 imagens (`remotion still`) nos tempos dos gestos do plano. Confira:
  - mãos e braços sem atravessar o corpo;
  - nada de quebra no pescoço ou nos ombros;
  - a pose de repouso.
- **Piscada:** 6 quadros seguidos a partir de `expressoes[0].start` (o olho fecha e abre).
- **Transições:** uma folha de contato do vídeo (`fps=1.5,tile=10x3`) para ver se não há saltos.

## Lip sync depois (opcional)
O contrato sai com `"fala": null`. Para boca, some `fala` (opção 1 de `references/facial-animation.md`, com um modelo que tenha `boca_aberta`).
Nada mais muda.

## Dedos (experimental, 03/12/2026)
- `scripts/dedos.py` cria 2 ossos por dedo (silhueta da mão vista de cima → pontas e vãos pelo contorno → ossos com X local = dobrar → pesos só pela posição, máximo 4 ossos por vértice). As poses de mão ficam em `contrato.maos: [{lado, pose, start, duration}]` e `manifesto.poses_mao` (giro negativo em X fecha), com `eixo_dedos` opcional.
- **Situação:**
  - pesos conferidos em números: 95% ou mais em cada dedo, menos o polegar;
  - a dobra aparece no teste isolado, mas no gesto de negar ainda não ficou clara na câmera;
  - não usar em produção sem nova prévia.
- Por isso a emoção `negacao` usa primeiro o `negar` (cabeça). O clipe `shake_no` (Finger_Wag_No) com a mão aberta parecia tchau.

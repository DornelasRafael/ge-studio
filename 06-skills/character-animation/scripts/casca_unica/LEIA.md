# Casca única para qualquer personagem (04/12/2026)

Deixa todas as cabeças de expressão de um personagem com a mesma casca (cabelo, crânio, orelhas, pescoço e acessórios de uma
cabeça doadora) e só o rosto de cada uma. Tudo sai de um **config por personagem** (`config_<id>.json`).
Ponto de partida: copie `config_exemplo.json` para `config_<id>.json` e troque o id (veja a `_nota` dentro dele).
Método explicado em `references/fluxo-modular.md`, na seção "Cabeças com casca única".

## Como rodar
```bash
bash "C:/GE_Studio/06-skills/character-animation/scripts/casca_unica/rodar.sh" config_<id>.json            # tudo
bash ".../casca_unica/rodar.sh" config_<id>.json prep dados medir   # só algumas etapas
```
- Roda **um Blender por vez**, sem nada em paralelo. Se existir `05-ferramentas/blender-fila/blender1.sh`, cada Blender passa por essa trava (atenção: a trava apaga qualquer trava com mais de 40 min, mesmo com o Blender ainda rodando; se `rotular` ou `casca` passarem de 40 min, rode por partes: `rotular.py ... cabecas=A,B` e `casca.py ... A B`). Por isso demora: conte de 1 a 1,5 hora para 6 cabeças.
- Logs ficam em `<trab>/logs/`. Quando o Python dá erro, o Blender para (`--python-exit-code 1`).
- Antes de começar, o `rodar.sh` confere o config: a pasta de trabalho tem que estar dentro de `02-biblioteca/personagens/<id>/modular_v1/casca/` e não pode ficar no scratchpad nem no Temp.
- Ele também não refaz `casca_unica/` nem `final/` se já existirem; para refazer, use `FORCAR=1`. O `rig_saida` nunca é sobrescrito.

**Ordem recomendada para um personagem novo:**
1. Rode `prep dados medir`.
2. Abra `dat/medir.json` e `dat/medir_cores_<molde>.png` e acerte o config (veja "O que conferir no medir").
3. Rode `rotular` e confira os `dat/mapa2k_*.png`.
4. Rode `limpeza pintar empacotar casca tom cabelo conferir`.
5. Olhe as grades e os vídeos. Se estiver bom, rode `rig`.

## Etapas e o que cada uma grava (`<trab>` = `pasta_trabalho` do config)
| etapa | o que faz | sai em |
|---|---|---|
| prep | `modular.py preparar_pintura` + `refazer_uv` de cada cabeça do `rig_entrada` | `prep/p1_*.blend`, `prep/p2_*.blend`, `prep/Head_*_v2.png` |
| dados | posição, normal, visibilidade e cor por texel (`dados.py` a 2048, `dados4.py` a 4096) | `dat/<nome>.npz`, `dat/pos4_*.npy`, `dat/medidas.json` |
| medir | não altera nada: caixa, olhos, boca e queixo de cada cabeça nas unidades do config, e as cores dominantes da molde | `dat/medir.json`, `dat/medir_cores_<molde>.png` |
| rotular | mapa de regiões na molde, passado para as outras pelo ponto 3D mais próximo | `dat/rot_*.npz`, `dat/mapa2k_*.png` |
| limpeza | `limpar.py` (ilhas pequenas na superfície 3D). Só com boné, tira e metal no config: `so_tira`, `furo` e `abrir_azul` | atualiza `dat/rot_*` |
| pintar | paleta igual em todas as cabeças; cabelo e barba mantêm fios e brilho | `pintura/Head_*_pintada.png`, `pintura/Head_*_mapa.png`, `dat/paleta.json` |
| empacotar | cabeça com a textura pintada | `pintura/pintar_*.blend` |
| casca | casca da doadora + remendo do rosto de cada cabeça (`casca.py`) | `casca_unica/pintar_*.blend`, `Casca_<doadora>.png`, `Head_*_rosto.png` |
| tom | acerta o tom da pele do remendo perto da emenda | `casca_unica/Head_*_rosto.png` |
| cabelo | só com `cabelo_separado.ativo`: o cabelo vira peça separada (veja abaixo) | `final/Cabelo.blend`, `final/pintar_*.blend` |
| conferir | grade de 8 vistas, luz da esquerda e da direita, teste do barro dos dois lados, vídeos de troca e teste de furos | `conferencia/` |
| rig | `modular.py trocar_malhas` (com `--cabelo`, se ligado) e `conferir_cabecas` com a faixa de baixo | `rig_saida`, `conferencia/pulo/` |

## Campos do config (`config_<id>.json`)
- **Pastas e rig**
  - `personagem` e `pasta_personagem`.
  - `pasta_trabalho`: caminho relativo ao personagem; tem que ficar dentro de `modular_v1/casca/`.
  - `rig_entrada` e `rig_saida`.
- **Cabeças**
  - `cabecas`: os nomes, como em `Head_<Nome>`.
  - `molde`: cabeça mais limpa, de onde sai o mapa de regiões.
  - `doadora`: cabeça que dá a casca. Prefira uma com boca fechada, rosto compacto e sem furo na malha.
  - `ref_conferencia`: cabeça de referência na conta do pulo.
- **Argumentos extras de cada etapa** (`args`): `refazer_uv` (ex.: `--metodo smart --margem 0.0015` para repetir o UV antigo; vazio = xatlas, o padrão), `so_tira`, `limpar` (`n=120`), `pintar` e `casca`.
- **Regiões** (`regioes`): cabelo, pele, olho, sobrancelha, boca, bochecha, barba, orelha, pescoço, e também boné, tira e metal (as regras de boné, tira e metal só rodam se essas regiões estiverem aqui). Cada região pode ter:
  - `mapa`: a cor no mapa de conferência.
  - `cor`: um hex, ou `"auto"`, que usa a mediana dessa região na molde.
  - `pintura`:
    - `lisa`: cor chapada;
    - `fios`: cor da paleta com o brilho próprio;
    - `pele`: ajuste de tom.
  - `cores`: as classes de cor que contam como fio.
  - `brilho`: faixa do brilho próprio.
  - `manchas`: só na pele; são as cores que viram pele lisa.
  - Orelha e pescoço só aparecem no mapa de conferência. Na pintura e na casca, continuam sendo pele.
- **Regras de cor**
  - `cores`: lista em ordem `[região, regra]`; a regra de baixo ganha. A regra é escrita com h (0 a 360), s e v (0 a 1), por exemplo `"(v<0.5)&(s>0.3)"`.
  - `cor_branco` e `cor_escuro`: olhos e sobrancelhas.
  - `cor_boca`: o que pode ser boca. Com bigode, use só lábio e dente, sem o escuro. Se não, a boca engole o bigode.
- **Barba e resto**
  - `barba.cor_propria_na_frente`: na frente do rosto, a barba segue a cor da própria cabeça, porque anda junto com a boca.
  - `grupo_resto`: para onde vai o que não tem região.
  - `min_texels_traco`: trava. A etapa para se não achar olho, sobrancelha ou boca.
- **Casca e remendo** (`casca`)
  - `classes_rosto`: o que forma a máscara do remendo.
  - `classes_casca`: o que é sempre da doadora.
  - `tracos`: o que nunca se mexe.
  - `barba_no_remendo`: liga a barba no remendo.
  - `queixo_z`: `{"Nome": z}`, para quando o queixo não for achado.
  - `params`: chaves `k=v` do `casca.py`, nas unidades da cabeça.
- **Cabelo separado** (`cabelo_separado`): `ativo` e `classes`.
- **Conferência** (`conferencia`):
  - `faixa` e `limite`: faixa de cima.
  - `faixa_baixo` e `limite_baixo`: faixa de baixo, que mede só a silhueta.
- **Geometria** (`geo`, `geo_ref`, `geo_normalizar`): todos os números de posição. O prefixo diz o que cada um é:
  - `x_`, `y_`, `z_`: coordenadas;
  - `d_`: comprimentos;
  - `p_`: pontos;
  - `n_` e `f_`: números puros.

  Os números estão nas unidades da cabeça de referência em que foram afinados (`geo_ref`).
  - Com `geo_normalizar: true` (o padrão do `config_exemplo.json`), eles são levados para a doadora do personagem pelo centro e pelo raio da caixa dela.
  - Com `false`, valem como estão. Use só quando os números já foram afinados nas unidades desta mesma cabeça.

  Itens importantes da barba e do remendo:
  - `z_barba_max` e `y_barba_max`: zona da barba (abaixo e na frente);
  - `d_barba_remendo_x`: até que distância do meio a barba vai no remendo; o resto (as laterais) fica na casca;
  - `z_tom_limpa_min`: a limpeza das têmporas não desce até a barba.
  - `z_cabelo_remendo_max` (opcional): acima desta altura o cabelo de cada cabeça não entra no remendo, e na testa fica o cabelo da doadora. Isso evita o "pulo" na linha do cabelo. Ponha logo acima da sobrancelha mais alta;
  - `d_hb` (opcional, 0 desliga): faixa junto da borda que encosta na raiz do cabelo da doadora, quando ali ela não tem pele (linha do cabelo na testa).

## O que conferir no medir (antes do rotular)
- `brancos_z_ref` e `cor_boca_z_ref` de cada cabeça têm que cair dentro de `z_olho_min` a `z_olho_max` e de `z_boca_min` a `z_boca_max`.
- `queixo_z_ref` tem que ser achado. Se não for, ponha `casca.queixo_z`.
- `z_barba_max` tem que ficar logo abaixo do nariz, acima do bigode.
- Confira as `CORES` da molde e o `medir_cores_<molde>.png`: cabelo, barba e pele não podem se misturar. Se misturarem, ajuste as regras em `cores`.

## Cabelo separado (`cabelo.py`)
- `final/Cabelo.blend` traz a cópia das faces de cabelo da doadora, com o mesmo UV e a mesma textura da casca.
- O recuo é calculado uma vez na doadora e aplicado pela posição em todas as cabeças, então a casca continua idêntica.
- Nas cabeças, o cabelo da casca **fica**, assim o crânio continua fechado, sem furo. Ele só recua um pouco para dentro (`d_cabelo_recuo`, que vai de 0 na borda com a pele até o máximo em `d_cabelo_faixa`).
- No rig, `trocar_malhas --cabelo final/Cabelo.blend` prende o cabelo no mesmo osso das cabeças (o `Head_Bone`), com escala 1, sempre visível e sem ação.

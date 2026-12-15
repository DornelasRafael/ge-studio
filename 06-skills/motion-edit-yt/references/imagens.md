# Imagens da Motion Edit YT

O molde já traz as imagens do vídeo aprovado (`assets/img/`, pessoas fictícias). Troque quando o assunto pedir outras pessoas ou
outro objeto, e registre na `ficha.md` quando decidir manter as do molde. As poses e enquadramentos são do estilo (a câmera e as
peças foram medidas em volta delas): a pessoa muda, a pose não.

| Lugar | Cena | O que é | Tratamento |
| --- | --- | --- | --- |
| `poltrona` | c1 | pessoa sentada numa poltrona com notebook, corpo inteiro, 3/4 | P&B, `imagens.py` (rosto) |
| `terno` | c2 | homem de terno comemorando, punho erguido, da cintura para cima | colorido, borda repetida (60 esq., 600 embaixo), `imagens.py` (rosto) |
| `silhueta` | c4 | perfil escuro olhando para cima, quase silhueta | P&B, `imagens.py` (contorno) |
| `costas` | c5 | pessoa de costas, mãos na cintura, da cintura para cima | P&B, `imagens.py` (contorno); o fantasma da faixa é a mesma foto |
| `objeto` | c6 | o objeto que gira na faixa (no aprovado: um cérebro 3D) | sequência de recortes de um vídeo girando (ver abaixo) |
| `personalidade` | c7 | rosto conhecido do assunto, sério, que sorri de leve | sequência de recortes de um vídeo (ver abaixo) |

## Fotos de pessoas (poltrona, terno, silhueta, costas) — ponte GPT (padrão LOCAL_GPT)
1. Pedido: skill **cine-studio-ai**. Um lote em `pecas/gpt-bridge/<lote>/` só com os lugares que faltam, cada um com:
   arquivo `<lugar>.png`, **PNG com fundo transparente de verdade**, a pose do estilo como referência (`hf/refs/<lugar>_ref.jpg`,
   finalidade "pose e enquadramento"), pessoa **completamente diferente** da referência (só pose, enquadramento, estilo de roupa e
   luz seguem a referência), corpo inteiro onde o estilo pede, sem texto, logo ou marca d'água. Proporção do ativo como a da
   referência (não forçar 9:16). Os prompts do vídeo aprovado (dicionário `J` em `hf/gerar.py`) servem de base para a descrição.
2. O usuário gera no ChatGPT (projeto Cine Studio), salva em `pecas/gpt-bridge/<lote>/entrega/` e diz `OK GPT <lote>`.
3. `gpt_bridge.py validar`: nome pedido, tipo real do arquivo, decodificação, dimensões mínimas e **alfa real** (pixels
   transparentes e opacos). PNG RGB convertido para RGBA opaco **não é recorte**: reprove e peça revisão só desse ativo (ou use
   `npx hyperframes remove-background` local e confira as bordas, registrando no manifesto).
4. `gpt_bridge.py importar`: copia o validado para `hf/out/<lugar>.png` (sem sobrescrever aprovado).
5. `~/.motion-edit-yt/venv/Scripts/python.exe tools/local/imagens.py <lugar>`: P&B quando a cena pede, borda do terno, e a
   posição no palco casando o rosto (ou o contorno) com a foto aprovada -> `work/imagens.json`. Confira `assets/img/<lugar>_novo.png`,
   rode `montar.py` e confira no `snap.sh`.

## Objeto girando (cena 6) e personalidade (cena 7)
Os scripts `tools/local/cerebro_suave.py` e `tools/local/jobs_seq.py` dependem de **sequências de vídeo** e de medidas feitas na
referência (ângulo por quadro, encaixe fixo, rosto e ombros do original). Não são geradores de movimento: não os alimente com
uma foto só ou com quadros quaisquer. O ChatGPT gera imagens, não vídeo. Opções, sempre com decisão registrada na `ficha.md`:
- **Reusar as do molde** (`assets/img/cer/`, `assets/img/jobs/`): só com aprovação explícita (são do vídeo aprovado).
- **Aproximação** (2.5D/parallax, pose estática com movimento de câmera, giro simples de uma imagem): muda a ação da cena;
  descreva a diferença e peça aprovação antes.
- **Objeto 3D** (Blender ou modelo 3D): avaliar se houver; não está instalado neste computador.
- **Vídeo generativo local:** só depois de inventariar GPU/VRAM (aqui: RTX 4050, 6 GB) e o modelo; nada pesado instalado sem ok.
- **Bloquear** a cena até haver material.
Preserve os sete movimentos e as âncoras sempre que possível.

## Legado (pago, Higgsfield) — só com autorização registrada
Era o caminho original da skill; os scripts continuam no molde, travados por `tools/local/politica.py`.
- Fotos: GPT Image 2.6 na Higgsfield, `--quality max --resolution 2k`, a pose do estilo em
  `--image-references hf/refs/<lugar>_ref.jpg` e `--background transparent`, com a frase "completely different person ... only
  the pose, framing, clothing style and lighting follow the reference". `hf/gerar.py <lugar> --legado-pago` e
  `hf/baixar.py --legado-pago` (vai para `hf/out/<lugar>.png`); a geração era mostrada com `show_generation_by_ids` (MCP).
- Objeto (c6): GPT Image 2.6 com duas vistas (lado e trás) e Kling 3.0 pro com `--start-image` (lado) e `--end-image` (trás),
  `--sound off --duration 5`. Os quadros do Kling eram recortados (Vision, `tools/local/lift`; no Windows,
  `npx hyperframes remove-background`) e casados com o ângulo do original pelo perfil de largura; `cerebro_suave.py` monta a
  sequência lisa (`assets/img/cer/n_<q>.png`, um por quadro do tempo aprovado, ângulo por curva seno, quadros fracionários
  misturados, transformação fixa). Conferir na folha que ele gira sem tranco e sem mudar de tamanho.
- Personalidade (c7): foto séria (GPT Image 2.6, fundo branco) + Kling 3.0 pro (sério -> sorriso leve), recorte quadro a quadro
  e `jobs_seq.py` (posição pelo rosto do original, ombros continuados pela inclinação medida, sorriso no tempo da palavra
  final). Prompt do Kling: o rosto não muda, sem boca nova, câmera parada; refazer se o Kling inventar algo (conferir ampliado).

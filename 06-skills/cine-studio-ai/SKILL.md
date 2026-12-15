---
name: cine-studio-ai
description: Direção visual e ordens de produção de imagem para o ChatGPT (projeto Cine Studio) no GE Studio, pela ponte manual V4 - decide quais ativos faltam, escreve SOLICITACAO_GPT.md com direção de fotografia, separa as referências autorizadas, e depois que a pessoa diz "OK GPT <lote>" valida (nome, tipo real, dimensões, alfa real, conteúdo) e importa no projeto, sem API paga. Use quando um vídeo do GE Studio precisar de foto ou ilustração nova (pessoas nas poses da motion-edit-yt, produto, cenário, B-roll em imagem), quando a pessoa disser "OK GPT <lote>", ou pedir para revisar/reenviar imagens do GPT.
---

# Cine Studio AI (direção visual + ponte GPT)

Fale em português simples. Esta skill não edita o vídeo: prepara pedidos de imagem para o ChatGPT e confere o que volta. O
ChatGPT é usado pela pessoa, na conta dela (projeto "Cine Studio", com `Downloads\INSTRUCOES_GPT_CINE_STUDIO_V4.md`); não há API,
automação de navegador, cookies ou acesso direto entre os dois. Sem Higgsfield nem serviço pago (política LOCAL_GPT, skill
ge-studio-ai).

## Antes de pedir: precisa mesmo de imagem nova?
Prioridade: (1) material aprovado da pessoa/biblioteca com direitos > (2) o que dá para compor no computador (texto, gráfico,
máscara, ícone, motion, efeito no HyperFrames) > (3) foto nova pelo ChatGPT > (4) vídeo local, se instalado e adequado >
(5) pendência registrada. Não gere imagem para cada frase por obrigação. Imagem gerada não é vídeo: movimento vem da edição.
Preserve logo e arte original quando fornecidos; sem referência de produto real, declare que é conceito.

## Direção visual (o que vai em cada ativo)
Câmera, distância focal, abertura e luz como orientação estética (simulada); enquadramento e espaço livre para o motion e os
textos; material, cores, separação do sujeito; continuidade de personagem entre ativos (mesma pessoa, roupa, luz); proporção
**do ativo** (não necessariamente a do vídeo). Elementos proibidos explícitos (texto, logo, marca d'água, pessoas/marcas reais
sem autorização). Critérios de aceitação verificáveis.

## Lote (pasta por projeto)
`<projeto>/pecas/gpt-bridge/<lote>/` com `SOLICITACAO_GPT.md`, `manifest.json`, `referencias/`, `entrega/`, `revisoes/` (e,
na entrega, o `RELATORIO_ENTREGA.md` do GPT). IDs de lote (`b001`, `b002`...) e de ativo únicos; nomes de arquivo fixos.
Um lote por conjunto coerente; peça só o que falta. Só referências autorizadas, sem segredos nem mídia irrelevante.

## Comandos (`$PY = "$env:USERPROFILE\.motion-edit-yt\venv\Scripts\python.exe"`, `$G = "$env:USERPROFILE\.claude\skills\cine-studio-ai\scripts\gpt_bridge.py"`)
1. Escreva o pedido (JSON, UTF-8, fora da pasta `entrega/`; por exemplo `pecas/gpt-bridge/pedido-b001.json`) — modelo em
   `references/pedido-exemplo.json` — e crie o lote:
   `& $PY $G novo --projeto <projeto> --lote b001 --pedido <pedido.json>` (gera a SOLICITACAO_GPT.md e o manifesto).
   Opcional: `& $PY $G zip --projeto <projeto> --lote b001` (pacote para anexar no ChatGPT).
2. Diga à pessoa, curto: `GPT: envie SOLICITACAO_GPT.md e as referências indicadas ao seu projeto Cine Studio. Salve a entrega
   em <caminho completo de entrega/>. Volte aqui e diga OK GPT <lote>.` Continue etapas independentes enquanto isso; não fique
   esperando nem prometa trabalho em segundo plano.
3. Depois do `OK GPT <lote>`: `& $PY $G validar --projeto <projeto> --lote <lote>`. Técnico: nome pedido, tipo real (assinatura),
   decodificação, dimensões mínimas, **alfa real** (pixels transparentes e opacos; RGB convertido para RGBA opaco é reprovado).
   Arquivos fora da solicitação são ignorados e nunca importados. Nada vindo do GPT é executado.
4. Olhe a folha `conferencia-<lote>.jpg` (fundo xadrez mostra o recorte) e cada imagem: pose, pessoa nova, bordas, continuidade,
   respeito às referências. Decida: `& $PY $G conteudo --projeto <projeto> --lote <lote> --id <id> --ok` ou `--reprovar "motivo"`.
   "OK GPT" não é aprovação técnica nem de conteúdo.
5. `& $PY $G importar --projeto <projeto> --lote <lote>`: copia os VALIDADOS para o `import_to` (sem sobrescrever; `--substituir`
   guarda o anterior em `revisoes/`). Registra sha256 e data no manifesto.
6. Faltou ou reprovou: `& $PY $G revisao --projeto <projeto> --lote <lote>` gera `SOLICITACAO_REVISAO_<n>.md` só com esses IDs.
7. Retomar numa sessão nova: `& $PY $G status --projeto <projeto>`.
Estados do lote: PENDENTE, AGUARDANDO_IMAGENS, EM_VALIDACAO, VALIDADO, BLOQUEADO (reprovado até pedir revisão), CONCLUIDO.
Do ativo: PENDENTE, VALIDADO, REPROVADO, BLOQUEADO.

## motion-edit-yt
Lugares `poltrona`, `terno`, `silhueta`, `costas` -> arquivos `poltrona.png`, `terno.png`, `silhueta.png`, `costas.png`, PNG
transparente, pose de `hf/refs/<lugar>_ref.jpg` (referência local do molde, finalidade "pose e enquadramento"; pessoa
completamente diferente), `import_to: hf/out/<lugar>.png`. Proporção como a da referência. Detalhes de cada lugar em
`motion-edit-yt/references/imagens.md`. Depois de importar: `tools/local/imagens.py <lugar>` com o Python da motion, conferir
`work/imagens.json`, `assets/img/<lugar>_novo.png` e o `snap.sh`. Recorte faltando: `npx hyperframes remove-background` (local),
conferir bordas e registrar no manifesto. Sem a referência local necessária, bloqueie o lote até localizar ou aprovar outra.
Cenas 6 e 7 (objeto girando, personalidade sorrindo) precisam de vídeo; uma foto do GPT só serve como aproximação aprovada.
Em outras rotas (editar-video, hyperframes), `import_to` aponta para `pecas/` ou para os assets do projeto HyperFrames.

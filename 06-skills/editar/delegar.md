# Rodar motion-mapa e motion-render (inclusive ajustes) no Opus

Vale para **todo** pedido sobre essas duas etapas: a primeira execução e cada ajuste ("mo04 mais lento"), mesmo sem repetir o
comando. Você (Sonnet) não faz o trabalho de animação: delega ao agente `edit-motion`.

1. Rode `python "C:\GE_Studio\05-ferramentas\edicao\scripts\limites.py" ler`, **antes de cada delegação**.
   - `OPUS`: delegue direto, sem perguntar.
   - `PERGUNTAR` (5 horas >= 75 % ou semana >= 90 %): mostre os números e pergunte (AskUserQuestion): "Rodar com Opus mesmo assim"
     ou "Usar Sonnet para não parar".
   - `DESCONHECIDO`: diga que não conseguiu ler os limites, peça para a pessoa olhar o `/usage` e pergunte Opus ou Sonnet.
     Não chute os números.
2. Delegue com a ferramenta Agent, `subagent_type: "edit-motion"`. Se a escolha for Sonnet, passe também `model: "sonnet"`.
   No pedido, escreva: a etapa, a pasta do vídeo (caminho completo) e o pedido da pessoa **com as palavras dela**.
3. Um agente por vez. Espere o resultado; não faça o mesmo trabalho em paralelo. Se ele devolver uma pergunta, faça-a à pessoa e
   delegue de novo com a resposta.
4. Repasse o resultado curto, dizendo qual modelo foi usado.

## Regras aprendidas (02/12/2026)
- **Só quando a pessoa pedir para acelerar:** dividir as animações por item entre agentes (base comum congelada, cada um só no próprio arquivo, sem render final). Gasta bem mais limite.

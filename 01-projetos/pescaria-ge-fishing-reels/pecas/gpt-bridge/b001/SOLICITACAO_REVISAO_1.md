# SOLICITACAO_GPT — REVISÃO 1

- **Projeto:** pescaria-ge-fishing-reels
- **Lote:** b001
- **Objetivo:** Imagens para um Reels publicitário da GE Fishing (camisas de pesca personalizadas): cenas de abertura, pescador e grupo, em camadas para motion graphics.
- **Contexto do roteiro:** Narração: "Pra quem vive a pescaria de verdade, a GE Fishing criou a camisa certa. Estampa total, gola alta com zíper, feita pra acompanhar você do amanhecer ao último lance e vestir a sua turma inteira. Com a marca do seu grupo. Vem pra maior, vem pra melhor, vem pra GE!"
- **Estilo global:** Fotografia publicitária cinematográfica e realista de pescaria em rio brasileiro (Amazônia/Araguaia), luz de amanhecer/fim de tarde, cores ricas, contraste alto, nitidez de campanha. A identidade da marca é azul-marinho + verde-limão + branco; as camisas reais são a prioridade absoluta e não podem mudar. Sem texto, logos extras, marcas d'água ou marcas de terceiros.
- **Proporção final do vídeo:** 9:16 vertical (Reels 1080x1920) (a proporção de cada ativo é a da tabela abaixo; não transforme em 9:16 por conta própria)

## Referências autorizadas (anexadas)

- `camisa-tucunare-preto-verde.png`: PRODUTO REAL (prioridade máxima): estampa, cores, logo e modelagem da camisa preto/verde. A peça da esquerda é a frente.
- `camisa-peixe-amarelo-preto.png`: PRODUTO REAL (prioridade máxima): estampa, cores, logo e modelagem da camisa amarela/preta. A peça da esquerda é a frente.
- `ig-pesca-real.jpg`: Instagram da marca: clima da pesca real (água, barco, peixe). Só ambiente e cor.
- `ig-camisa-vestida.jpg`: Instagram da marca: caimento da camisa sublimada no corpo. Só caimento; não copiar a pessoa nem a estampa desta foto.

## Ativos

### c5-pescador → `c5-pescador.png`

- Cena / destino: c5 (frente) — cena do pescador, camada da pessoa
- Formato: PNG; proporção vertical 2:3; mínimo 1024x1536 px
- Fundo: **TRANSPARENTE de verdade (PNG com alfa)**, sem brilho, halo ou névoa em volta da pessoa. Se a ferramenta não conseguir, entregue sobre **fundo liso branco, sem sombra**, e diga isso no relatório: o recorte é feito no estúdio.
- Pose / composição: pescador em pé, corpo em 3/4 virado para a direita, dos joelhos para cima, segurando com as duas mãos uma vara de pesca com carretilha apontada para cima e para a direita, olhando para o horizonte, confiante; a estampa da frente da camisa bem visível
- Iluminação: amanhecer, luz quente lateral da direita, combinando com c5-rio-fundo
- Personagem / produto: homem brasileiro adulto (30 a 45 anos), barba curta, boné escuro liso (sem marca), bermuda escura. A camisa é EXATAMENTE a do mockup camisa-tucunare-preto-verde.png (FRENTE): preto em cima com degradê para verde embaixo, respingos verdes nos ombros, pinceladas verdes nas mangas, tucunaré pintado subindo na frente, gola alta preta com zíper, manga longa, logo GE (mão) branco no peito esquerdo e o retângulo "SUA LOGO" no peito direito. Não redesenhar nem simplificar a estampa.
- Proibido: fundo (transparente), mudar a estampa/cores/logo da camisa, outras marcas, texto
- Continuidade: vai sobre c5-rio-fundo; mesma luz
- Referências: camisa-tucunare-preto-verde.png, ig-camisa-vestida.jpg
- Critérios de aceitação:
  - PNG com fundo transparente de verdade
  - camisa IGUAL ao mockup preto/verde (estampa, logo GE, "SUA LOGO", gola com zíper)
  - vara e carretilha inteiras no quadro
  - mãos naturais (5 dedos)
- **Motivo da revisão:** Estampa diferente do mockup camisa-tucunare-preto-verde.png (FRENTE): no mockup o corpo é PRETO em cima com degradê para VERDE na metade de baixo, e o tucunaré pintado SOBE NA VERTICAL com a boca para cima, saindo de baixo; na imagem o corpo ficou quase todo preto com riscos verdes diagonais e o peixe ficou deitado na horizontal. Também veio um brilho laranja/verde semitransparente em volta da pessoa: o fundo precisa ser 100% transparente (ou liso branco, para recorte local).

## Como entregar

1. Gere os arquivos de verdade com a ferramenta nativa de imagens do ChatGPT (não só o prompt). Uma imagem por ativo,
   separadas, sem colagem. Se a ferramenta ou a cota impedir um ativo, marque BLOQUEADO e explique; não use API paga.
2. Use exatamente os nomes de arquivo pedidos. Se não conseguir renomear, diga qual arquivo corresponde a cada nome.
3. Para PNG transparente, confira se há pixels transparentes e opacos de verdade (fundo branco não é transparência).
4. Inclua o RELATORIO_ENTREGA.md (tabela: ID, nome solicitado, arquivo entregue, formato/dimensões reais, alfa verificado,
   status, observação), com desvios e o que não pôde ser verificado.
5. O usuário salva os arquivos em `pecas/gpt-bridge/b001/entrega/` do projeto e diz `OK GPT b001` ao Claude.
   O Claude valida e importa; "entregue" não é aprovação.

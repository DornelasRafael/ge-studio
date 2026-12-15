# GE Fishing — briefing de referências (obrigatório em todo vídeo da marca)

Recebido do usuário em 27/11/2026. O texto dele vem primeiro, sem mudanças; depois, como o estúdio aplica.

---

## REFERÊNCIAS VISUAIS OBRIGATÓRIAS – GE FISHING

Antes de iniciar a produção, acessar e analisar o Instagram oficial da GE Fishing:

https://www.instagram.com/ge.fishing/

Utilizar as publicações, fotografias, Reels e materiais publicitários existentes como referência para:

- Identidade visual da marca.
- Paleta de cores.
- Modelos, estampas e acabamentos das camisas de pesca.
- Tipografia e elementos gráficos.
- Linguagem publicitária.
- Estilo de fotografia e iluminação.
- Posturas dos modelos.
- Cenários e ambientes de pescaria.
- Estilo de edição e motion graphics.
- Posicionamento dos logotipos.

### Geração de imagens com o Cine Studio AI (ChatGPT)

O Claude deverá selecionar as referências visuais mais relevantes do Instagram e encaminhá-las ao Cine Studio AI, juntamente com as fotografias das camisas anexadas ao projeto.

O Cine Studio AI deverá utilizar essas referências para gerar:

- Modelos utilizando as camisas em diferentes poses e ângulos.
- Pescadores segurando varas de pesca.
- Grupos de amigos uniformizados.
- Camisas flutuantes com fundo transparente.
- Close-ups de tecidos, costuras e estampas.
- Cenários cinematográficos de pescaria.
- Recursos visuais separados em camadas para composição de motion graphics.
- Variações de enquadramento necessárias para as transições.

### Regras de fidelidade visual

As fotografias originais das camisas fornecidas pelo usuário possuem prioridade sobre qualquer outra referência.

Não modificar as estampas, logotipos, cores, modelagem ou características reais dos produtos, exceto nas cenas destinadas especificamente a demonstrar as possibilidades de personalização.

Não inventar uma nova identidade visual para a GE Fishing. O objetivo é elevar a qualidade cinematográfica e publicitária da identidade existente.

Caso o Instagram bloqueie o acesso automatizado, utilizar capturas de tela e materiais oficiais fornecidos pelo usuário.

### Autonomia criativa

O Claude deverá analisar o roteiro, identificar os recursos visuais necessários para cada cena e solicitar sua geração ao Cine Studio AI.

Não se limitar às imagens inicialmente previstas no storyboard. Caso uma transição, composição ou animação necessite de recursos adicionais, solicitar sua geração automaticamente.

O resultado final deve apresentar qualidade de campanha publicitária profissional, com motion graphics personalizados, fotografia cinematográfica, sound design e identidade visual consistente.

Manter obrigatoriamente a assinatura tradicional da empresa no encerramento:

**"Vem pra maior, vem pra melhor, vem pra GE!"**

---

## Como o estúdio aplica (notas do Claude)

- **Análise já feita:** `03-pesquisa/ge-fishing-instagram/ANALISE.md` (perfil, paleta azul-marinho + verde-limão + branco, títulos
  condensados em caixa-alta, selos serrilhados, camisas de gola com zíper). O acesso automático trouxe só as capas: para o estilo
  de edição dos Reels, usar os vídeos ou gravações de tela que o usuário mandar. Atualizar a análise a cada material novo.
- **Pastas:** fotos originais das camisas em `02-biblioteca/marca/ge-fishing/camisas/` (uma subpasta por modelo/cliente); logo e
  fontes em `02-biblioteca/marca/ge-fishing/logo/`. Referências só de um vídeo: `01-projetos/<projeto>/pecas/referencias/`.
- **Rota:** campanha de produto vai pela rota HyperFrames (ge-studio-ai, Fluxo C), com motion próprio da marca; o molde da
  motion-edit-yt tem cenas fixas (poltrona, terno...) e só entra se o usuário pedir aquele estilo.
- **Fidelidade das camisas (prioridade máxima):**
  - closes de tecido, costura e estampa, e camisas flutuantes: das **fotos reais** (recorte local com
    `npx hyperframes remove-background`, conferindo bordas), não de geração;
  - geração no ChatGPT para pessoas, grupos e cenários, sempre com a foto real da camisa como referência; geradores de imagem
    costumam alterar estampas, logos e letras pequenas, então a validação compara com a foto original e **reprova** qualquer
    mudança de estampa, logo, cor ou modelagem (fora das cenas de personalização);
  - quando a geração não conseguir manter a estampa, compor em camadas: cena gerada + camisa real recortada.
- **Pedidos ao Cine Studio:** recursos extras que a edição precisar entram nos lotes sem perguntar antes ("automaticamente"),
  agrupados para poucas idas ao ChatGPT; cada lote ainda passa pelo usuário (ponte manual, sem API).
- **Encerramento obrigatório:** a assinatura **"Vem pra maior, vem pra melhor, vem pra GE!"**, exatamente assim, na tela final
  (e na narração, se o vídeo tiver narração), com o logo.

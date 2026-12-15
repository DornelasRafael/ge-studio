# Armadilhas (o que já deu errado e como foi resolvido)

## Tempo e movimento
- **Cúbica do WARP começa parada.** Sem pontos fantasmas antes do 0 e depois do fim, a cúbica monotônica tem inclinação zero nas
  pontas: o zoom de abertura atrasava 1–1,6 quadro e depois corria (uma "travadinha" visível). `cc.py: warp_js` já põe os fantasmas.
- **Curva medida liga ruído.** Pontos medidos quadro a quadro têm ±1–2 px de erro, e a cúbica que passa por todos vira tranco de
  velocidade (o zoom da faixa do cérebro pulava 25% por quadro; a escala da personalidade andava aos degraus de 1%). Imprima as
  velocidades e passe `liso()`. Escala: em log.
- **Íris com borda fora da tela:** centro e raio se compensam na medida. Medir ajustando um círculo ao arco visível e desenhar liso.
- **Abertura:** a câmera do original é zoom puro em volta do centro; a cabeça entra pela esquerda por estar fora do centro. O rastro
  forte vem do `eco` do obturador (só nos quadros 2–15). Simule antes com `sim_borrao.py` / `sim_eco.py`, sem renderizar.
- **Corte seco do estilo (c5 -> c6) fica seco.** Dissolvência ali vira dupla exposição; a faixa da c6 tem que ser larga o bastante
  para a escala pequena do primeiro quadro.

## Voz e som
- **Narração local (GE Studio).** Texto com acento ("Olá", não "Ola": sem acento a voz muda a sílaba forte). No VoiceStudio
  (VoxCPM2), frase começando em minúscula sai com um "ponto" falado no começo: o `narrar_voicestudio.py` já põe a maiúscula.
  O Whisper pode escrever o "ti" chiado como "chi"
  ("Chire") e juntar vogais ("saia a torta"): é grafia, não erro de fala. O alinhamento forçado não prova que a fala está certa:
  confira com uma transcrição independente. Não misture duas vozes numa narração.
- **Efeitos da biblioteca não têm as janelas dos originais.** As janelas do `EV` foram medidas nos efeitos da Higgsfield; num
  arquivo diferente use `trecho: "ativo"` no `sfx_fontes.json` (encaixa a duração no trecho com som) e confira o log.
- **(Legado Higgsfield) Voz pronta, nunca clone.** Clone de voz ocupa vaga na conta (limite de 3) e não vai junto com a skill. A
  voz era a Sterling (preset da Higgsfield). As vozes prontas falam português certo, mas ficam mais agudas que nas prévias em inglês.
- **(Legado Higgsfield) Link errado do resultado.** O JSON do job de voz traz também a PRÉVIA da voz (inglês, "I'm Sterling...").
  Use sempre `result_url` (`voz.py` e `gerar_audio.py` já fazem); confira o texto da narração com o Whisper.
- **Alinhador estica a última palavra até o fim do arquivo.** O fim da fala vem da energia (`voz.py`, `tempo.py`).
- **WhisperX pode errar uma palavra solta** (no aprovado, "isso" caiu 0,6 s antes): na dúvida, olhe o envelope de energia.
- **(Legado Higgsfield) Sonilo e Mirelo são "só para jogos"** na descrição do MCP: trilha avulsa no ElevenLabs Music v2.5, efeitos no Seed Audio.
  O Seed Audio pode falar o prompt: termine os prompts de efeito com "No music, no voice, no speech." e confira com o Whisper.
- **Remux sem `-shortest`:** cortava os 4 últimos quadros. A imagem do vídeo com som novo tem que ser idêntica (framemd5).
- **Volumes:** efeitos sutis e trilha baixa; medir em LUFS (voz -14, trilha ~-31, efeitos momentâneo ~-35).

## Ambiente
- Um render HyperFrames por vez no computador: o segundo espera na fila ("Waiting for another render"). Nunca matar render de
  outra sessão. Enquanto renderiza, não rodar geradores nem build no projeto.
- zsh: `rm` com curinga sem arquivo falha e derruba a corrente `&&`.
- Quadros JPG extraídos de vídeo BT.709 precisam de `in_color_matrix=bt709` (senão as cores medidas saem erradas).
- `from cc import *` não exporta nomes com `_`: o tempo é `TEMPO`, as fotos `IMGS`/`foto()`.

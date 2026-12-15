# Regras desta pasta

Central de produção de vídeos da GE (GE Uniformes e GE Fishing). Nada solto na raiz: tudo entra numa das pastas abaixo.
Responda sempre em português do Brasil, em linguagem simples, um passo de cada vez.

| Pasta | O que entra |
| --- | --- |
| `00-entrada/` | Gravação nova, do jeito que chegou. Daqui ela vai para um projeto |
| `01-projetos/<projeto>/` | Um projeto por vídeo, com tudo dele dentro |
| `02-biblioteca/` | O que se reaproveita: `marca/` (logo, camisas, brief), `trilhas/`, `sfx/`, `efeitos/`, `moldes/`, `movimentos/` e `personagens/` |
| `03-pesquisa/<tema>/` | Análise de vídeo ou perfil de referência e estudos de técnica. Sem edição |
| `04-arquivo/` | Projeto anulado ou fora de uso |
| `05-ferramentas/` | Scripts usados em mais de um projeto (VoiceStudio, Openverse, edição). `maquina/` prepara um computador novo |
| `06-skills/` | As skills do Claude. A pasta `%USERPROFILE%\.claude\skills\<skill>` é um atalho (junção) para cá |

Na raiz também ficam `LEIA-PRIMEIRO.md` (guia para quem chega), `CLAUDE.md`, `INDICE.md`, `.gitignore` (Git), `package.json` e `package-lock.json` (Remotion e three.js).

## Git
- Esta pasta é um repositório Git. **Pull antes, push depois.** Ao começar, `git pull`. Ao terminar, commit + push (mensagem em
  pt-BR dizendo o que mudou). Conflito: pare e resolva com a pessoa.
- **Não sobem** (ver `.gitignore`): venv, node_modules, modelos de IA, runtime e instalador do VoiceStudio, vídeos renderizados
  (`out/`, `work/`, `*.mp4`), gravações de `00-entrada/` e qualquer segredo. Em máquina nova ou depois de mudar ferramentas:
  `05-ferramentas\maquina\preparar-maquina.ps1` (guia: `05-ferramentas\maquina\MIGRACAO.md`).
- Antes de cada commit, olhe o `git status`: nada de senha, token, chave nem arquivo acima de 50 MB.

## Dentro de cada projeto
- `ficha.md`: o pedido, a ficha de edição e o que mudou em cada versão. Leia antes de mexer no projeto.
- `gravacao/` ou `bruto/`: a gravação original. Nunca altere.
- `pecas/`: tudo que entra no vídeo: imagens, B-roll, voz e sons.
- `out/`: o vídeo pronto, com versão no nome: `<projeto>-v1.mp4`, `<projeto>-v2.mp4`. Nunca sobrescreva uma entrega: versão nova
  ganha nome novo.
- Os arquivos da edição (os do HyperFrames ou do Remotion, por exemplo) ficam na raiz do projeto.

## Regras de organização
- Nome do projeto em kebab-case: `<assunto>-<formato>`, ex. `camisa-pesca-reels`.
- A situação do projeto fica no `INDICE.md`: em edição, teste, pronto, publicado ou anulado. O projeto não muda de pasta por causa dela.
- Projeto anulado vai para `04-arquivo/`, e a linha no índice muda para "Anulado".
- A cada versão nova, atualize o `ficha.md` do projeto e a linha dele no `INDICE.md`.
- Script usado em mais de um projeto vai em `05-ferramentas/`; script de um projeto só fica em `<projeto>/tools/`.
- **Nada só no scratchpad:** no fim de cada etapa, scripts, dados e resultados necessários para refazer o trabalho vão para a
  pasta do projeto (ou da biblioteca). A pasta temporária some num reinício.
- De vídeo de referência, leve só a técnica: o ritmo, o tipo de movimento, a hierarquia. O visual, a marca, o logo e o texto são
  de quem fez. Nunca copie. Não use logo de outras marcas.

## Marca
- **GE Fishing:** todo vídeo da marca segue `02-biblioteca/marca/ge-fishing/BRIEF-GE-FISHING.md` (referências obrigatórias,
  fidelidade das camisas e a assinatura "Vem pra maior, vem pra melhor, vem pra GE!" no encerramento). Análise do Instagram:
  `03-pesquisa/ge-fishing-instagram/ANALISE.md`.
- **Reels da GE (uniformes):** exemplo completo do fluxo de edição de gravação em `01-projetos/Reels Instagram GE/Tendencia Esportiva`
  (perfil `05-ferramentas/edicao/perfis/reels/`).
- **Padrão Brasil:** ideia ou vídeo trazido de fora é refeito no padrão brasileiro (unidades, reais, padrões daqui). Antes de citar
  um valor ou preço, pesquise a média no Brasil e anote a fonte e a data na `ficha.md`.
- Cores sempre em hexadecimal (ex.: `#0EAC95`).

## Narração
- **A narração é feita com o VoxCPM2 (VoiceStudio)**: local, licença Apache-2.0.
  - edge-tts e Kokoro foram aposentados: não use, não ofereça e não reinstale, mesmo que uma skill oficial (media-use) os ofereça.
    O OmniVoice do VoiceStudio é CC-BY-NC: nunca em vídeo comercial.
- **Abrir:** pelo app VoiceStudio ou por `05-ferramentas/voicestudio/abrir-voicestudio.ps1`. O servidor responde em
  `http://127.0.0.1:3900/health`. Na máquina nova, siga `05-ferramentas/maquina/RECRIAR-AMBIENTES.md` (parte 5).
  Se o VoiceStudio estiver fechado ou falhar, avise a pessoa e espere: não há motor de reserva.
- **Placa de vídeo:** com NVIDIA (CUDA), roda na placa. Sem NVIDIA, roda no processador: ~2 a 3 min para cada 10 s de fala, então
  gere em segundo plano.
- **Voz da GE: voz do Antonio**: VoxCPM2 + a referência `05-ferramentas/voicestudio/referencias/limpas/ref-antonio-edge.wav`,
  pausa de 0,35 s. Narração aprovada de referência: `05-ferramentas/voicestudio/referencias/aprovadas/narracao-ge-fishing-voxcpm2-antonio-v2.wav`.
  Gere com `python 05-ferramentas\voicestudio\narrar_voicestudio.py "<texto ou .txt, uma frase por linha>" -o 01-projetos\<projeto>\pecas\narracao.wav`
  (nas skills, pelo `narrar.py` da ge-studio-ai, que chama esse script e confere).
- **Uso comercial da voz do Antonio:** o motor é Apache-2.0, mas a referência é áudio gerado pela Microsoft (voz Antonio do
  edge-tts), com termos de uso comercial não confirmados: avise na entrega de vídeo comercial.
- Gere frase por frase (texto longo com instrução de estilo travou nos testes). Confira a transcrição de cada frase (o
  `narrar_voicestudio.py` grava no `.json` ao lado da narração) e ouça antes de usar, sobretudo "Gê É" (o Whisper às vezes ouve "G").
- Escreva o texto com acento ("Olá", "vídeos"), porque sem acento a pronúncia muda.
- Se a pessoa mandar a narração gravada, use a dela.
- Na skill motion-edit-yt, use essa narração no lugar da voz da Higgsfield: `voz.py --audio <narracao.wav> --repausar`.

## Integração (LOCAL_GPT)
- **Quem coordena:** a skill `ge-studio-ai`. A pessoa entrega um roteiro ou uma gravação; ela escolhe a skill executora
  (`motion-edit-yt` para roteiro de 7 frases no estilo dela, `editar-video` ou o fluxo `/editar` para gravação, `hyperframes` para
  outro estilo), cuida da narração e do som, e confere o render. Para vídeo animado pedido por tema, ela chama o `diretor-animacao`.
- **Política padrão LOCAL_GPT:** sem Higgsfield (CLI ou MCP), ElevenLabs, Kling, HeyGen ou qualquer serviço com créditos, e sem
  login neles. Modo pago (inclusive créditos do Meshy) só com autorização da pessoa para aquele projeto e aquela ação, com o custo
  informado antes, registrada em `<projeto>/autorizacao-paga.json`. A skill oficial `media-use` só com `--local-only`.
- **Instalar programa, biblioteca ou modelo novo:** só com o OK da pessoa. O que entrar vai para as listas travadas e para o
  `preparar-maquina.ps1`.
- **Imagens novas:** pelo ChatGPT da pessoa, na ponte manual da skill `cine-studio-ai`: `<projeto>/pecas/gpt-bridge/<lote>/`
  (`SOLICITACAO_GPT.md`, `manifest.json`, `referencias/`, `entrega/`). Depois do "OK GPT <lote>", validar e importar.
- **Projetos da motion-edit-yt** também ficam em `01-projetos/<nome>` (`novo_projeto.py --destino "C:\GE_Studio\01-projetos"`),
  com a estrutura do molde mais `ficha.md` e `pecas/`. Entrega no `out/` do projeto.

## Som
- **Música só CC0** (sem obrigação de crédito na legenda ou no título). Nunca CC BY nem trilha que exija crédito. Trilhas novas
  vêm do **Openverse** (`05-ferramentas/openverse/buscar_trilhas.py`), filtrando só CC0; a origem e a licença ficam registradas
  ao lado do arquivo (`.licenca.json`) e em `02-biblioteca/trilhas/CREDITOS.md`.
- **Efeitos sonoros:** a biblioteca `02-biblioteca/sfx/` tem efeitos CC0 que podem ser usados livremente. Procure nela primeiro
  (o `sfx.py` de `05-ferramentas/edicao/scripts` já faz isso). Todo efeito novo que for baixado vai para essa pasta, e só se for CC0.

## Aprovações e ritmo
- **Duas paradas em todo vídeo:** (1) aprovação do estilo + roteiro; (2) aprovação do **rascunho com som** antes do render final.
  "Direto até o fim" só quando a pessoa pedir para aquele vídeo.
- **Rascunho antes do render final (sempre):** depois de montar e conferir, gerar um rascunho rápido a 30 qps com o mix de som
  (`out/<projeto>-rascunho-vN.mp4`; na motion-edit-yt, `./tools/rascunho.sh vN`), mandar o caminho e **esperar o OK**. A data e
  o rascunho aprovado ficam anotados na `ficha.md`.
- **Ritmo legível:** vídeo com texto na tela usa 1,5 a 3,5 cortes a cada 10 s (plano de 3 a 6 s, uma ideia por plano). Muitos
  cortes em poucos segundos só em vídeo muito colorido e com pouco texto.

## Personagens 3D (skill character-animation)
- Ao gerar várias cabeças (expressões) de um personagem, **mude só a expressão** (sobrancelhas, olhos, boca, bochechas). Nunca
  outro traço, o cabelo ou os acessórios. Parta sempre da cabeça Neutra aprovada e compare lado a lado antes de virar 3D.
- Animação de personagem é feita no Remotion. Exemplo genérico com licença: `02-biblioteca/personagens/robo-expressivo`.

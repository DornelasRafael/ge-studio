# Política LOCAL_GPT (padrão do GE Studio)

Vale para todo projeto, a não ser que a pessoa autorize outra coisa **para aquele projeto**.

## Proibido sem autorização específica
- Chamar Higgsfield (CLI `higgsfield`/`higgs`/`hf`, ou o MCP `https://mcp.higgsfield.ai/mcp`), ElevenLabs, Kling, HeyGen, Seed
  Audio ou qualquer API/serviço que gaste créditos ou cobre por uso.
- Autenticar, conectar ou instalar esses serviços (inclui `higgsfield auth login` e `npx hyperframes auth login`).
- Usar a assinatura do ChatGPT Plus como API (não há API incluída), automação de navegador não autorizada, cookies/credenciais de
  sessão ou scraping como ponte.
- Enviar referências, gravações ou dados confidenciais a terceiros.

## Como liberar o modo legado (pago)
1. Diga à pessoa o que vai gerar e quanto custa (créditos), e espere o ok **para este projeto**.
2. Registre em `<projeto>/autorizacao-paga.json`:
   `{"acoes": {"<ação>": {"autorizado_por": "usuário", "data": "AAAA-MM-DD", "custo_informado": "...", "motivo": "...", "usos": 1}}}`
   Ações reconhecidas pela trava: `voz.py (gerar narração)`, `voz.py --job`, `hf/gerar.py`, `hf/baixar.py`, `hf/gerar_audio.py`.
3. Rode o script com `--legado-pago`. Cada uso é descontado e registrado (`work/politica.log`).
Não existe liberação global. Não remova o legado nem desinstale a Higgsfield sem um vídeo final aprovado no modo local.

## Skills oficiais que podem chamar serviço pago
- **media-use**: o padrão dela é a HeyGen (assinatura/créditos). Aqui: só `--local-only`, ou os arquivos locais dela (efeitos em
  `media-use/audio/assets/sfx/`, licença Pixabay em `CREDITS.md`). Nada de `media-use generate`, `resolve` sem `--local-only`,
  `--provider heygen`/`codex`, catálogo ou busca da HeyGen.
- **hyperframes-cli**: sem `cloud`, `lambda`, `cloudrun`, `share`, `publish` nem `auth`. Render local.
- **style-sampling / reverse-any-video / figma**: só com material autorizado; sem gerar mídia paga.
Antes de rodar um comando dessas skills, confira o provider que ele usaria.

## Serviços on-line gratuitos
- **VoiceStudio** (voz padrão): local, nada sai do computador. A referência da voz é áudio do edge-tts (Microsoft): termos de
  uso comercial dessa voz não confirmados; avise em vídeo comercial. O edge-tts não é mais usado (removido em 01/12/2026).
- **ChatGPT** (imagens): pela ponte manual da cine-studio-ai; só referências autorizadas, sem segredos.
- **Openverse** (trilhas): API pública oficial, sem login, pela ferramenta `05-ferramentas/openverse/buscar_trilhas.py`. Só CC0,
  domínio público e CC BY (com crédito). A busca manda só palavras de clima (ex.: "inspiring"), nada do projeto ou da pessoa.

## Telemetria
A do HyperFrames está como a pessoa deixou (ligada por padrão). Não ligue nem desligue em nome dela; se perguntar:
`npx hyperframes telemetry disable`.

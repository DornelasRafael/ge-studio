# Economia (tokens, créditos, tempo)

- Leia só o SKILL.md e a referência da etapa. Scripts devolvem JSON de uma linha; não peça `--ossos`/`--json-completo` sem motivo.
- Nunca abra GLB, FBX, PNG ou WAV como texto. Nunca imprima `catalogo.json`/`meshy_presets.json` inteiros.
- Não chame `meshy_list_animations` (cache local). `check_balance` só antes de gastar.
- Reuse: personagem (registro) → movimento (catálogo) → template (núcleo/adaptadores). Mude só o contrato da cena.
- Prévias: 2–5 quadros (`snapshot --at` / `remotion still`), resolução menor (720×1280) para testar; render completo só no fim.
- Testes do núcleo sem navegador (rápido, ~2 s):
```
node scripts/empacotar.mjs scripts/teste_nucleo.mjs %TEMP%\t.mjs node
node %TEMP%\t.mjs <glb> <personagem.json>
```
  Espera: `determinismo: ok`, `transicao_suave: true`.
- `empacotar.mjs` usa o esbuild + three já instalados no molde A (`06-skills/diretor-animacao/moldes/a-cartoon-3d/node_modules`); se faltar na outra máquina: `npm ci` lá dentro (já previsto no preparar-maquina).

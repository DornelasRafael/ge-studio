// Derivado de claude-animated-shorts (MIT, (c) 2026 Mr omi). Ver LICENSE-claude-animated-shorts-MIT.txt
// build-neon.mjs: variante do build.mjs para o estilo cgi-produto-neon (hospedeiro src/host-neon.ts). O build.mjs e o
// host.ts do café ficam intactos. Diferenças: entrada host-neon.ts; o projeto precisa só de video/mundo.ts e
// video/historia.json (o mesmo arquivo que o SOM lê; a câmera é de cada beat no mundo); legenda a ~62 % da altura
// (borda de baixo acima de y 1248, área segura do Shorts/TikTok/Reels); palavras provisórias em assets/palavras.json
// enquanto pecas/palavras.json não existe.
// Empacotador do molde A: junta src/ do molde + <projeto>/video/*.ts em <projeto>/assets/motor.js (IIFE, tudo
// embutido: three, postprocessing, o núcleo; nada vem da rede no render) e prepara o projeto HyperFrames:
//   - cria index.html / hyperframes.json / package.json / meta.json se faltarem (nunca sobrescreve);
//   - grava o data-duration da HISTORIA na raiz, na legenda e no áudio do index.html;
//   - gera compositions/legenda.html a partir de pecas/palavras.json (ou assets/palavras.json);
//   - copia a fonte local (Montserrat 700/900, OFL) para assets/fonts/;
//   - cria assets/mix.wav em silêncio se ainda não existir (PROVISÓRIO: o som de verdade vem do SOM).
// Uso: node build.mjs --projeto <pasta do projeto>
import { build } from "esbuild";
import { existsSync, mkdirSync, readFileSync, writeFileSync, copyFileSync, rmSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { tmpdir } from "node:os";

const MOLDE = dirname(fileURLToPath(import.meta.url));
const SRC = join(MOLDE, "src");
const NM = join(MOLDE, "node_modules");
const HF_VERSAO = "0.10.6";

const args = process.argv.slice(2);
const arg = (n) => { const i = args.indexOf(n); return i >= 0 ? args[i + 1] : undefined; };
const projetoArg = arg("--projeto");
if (!projetoArg) { console.error("uso: node build.mjs --projeto <pasta do projeto>"); process.exit(2); }
const P = resolve(projetoArg);
const VIDEO = join(P, "video");

// ---- aliases @nucleo/*, @molde/*, @video/* (plugin próprio: caminhos do Windows com espaço) ----
const alias = {
  name: "aliases-molde",
  setup(b) {
    b.onResolve({ filter: /^@(nucleo|molde|video)\/(.+)$/ }, (a) => {
      const [, ns, rest] = a.path.match(/^@(nucleo|molde|video)\/(.+)$/);
      const base = ns === "nucleo" ? join(SRC, "nucleo") : ns === "molde" ? SRC : VIDEO;
      const semExt = /\.[a-z]+$/i.test(rest);
      return { path: join(base, semExt ? rest : rest + ".ts") };
    });
  },
};
const comum = { bundle: true, plugins: [alias], nodePaths: [NM], logLevel: "warning", absWorkingDir: MOLDE };

// ---- carrega um módulo TS no Node (para ler HISTORIA e usar o gerador de legenda) ----
async function carregarNoNode(entrada, nome) {
  const out = join(tmpdir(), `molde-a-${nome}-${process.pid}.mjs`);
  await build({ ...comum, entryPoints: [entrada], platform: "node", format: "esm", outfile: out, write: true, external: ["three", "postprocessing"] });
  try { return await import(pathToFileURL(out).href + `?v=${Date.now()}`); } finally { rmSync(out, { force: true }); }
}

// ---- 1. esqueleto do projeto (só o que falta) ----
const nomeProjeto = P.split(/[\\/]/).filter(Boolean).pop();
const INDEX = join(P, "index.html");
const escrever = (f, s) => { if (!existsSync(f)) { mkdirSync(dirname(f), { recursive: true }); writeFileSync(f, s); console.log(`+ criado ${f}`); } };
escrever(INDEX, `<!doctype html>
<html lang="pt-BR" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <!-- GSAP: o HyperFrames serve esta URL exata do pacote dele (sem rede no render) -->
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      /* estilo cgi-produto-neon (hospedeiro host-neon.ts) */
      @font-face { font-family: "Montserrat Studio"; src: url("assets/fonts/montserrat-latin-900-normal.woff2") format("woff2"); font-weight: 900; font-display: block; }
      @font-face { font-family: "Montserrat Studio"; src: url("assets/fonts/montserrat-latin-700-normal.woff2") format("woff2"); font-weight: 700; font-display: block; }
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #2a1450; }
      #motor { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; display: block; z-index: 0; }
      #legenda { z-index: 2; }
      /* pré-carrega a fonte local (o motor também escreve em canvas com ela) */
      #fonte-pre { position: absolute; left: -9999px; top: 0; font-family: "Montserrat Studio"; font-weight: 900; }
    </style>
  </head>
  <body>
    <!-- Estilo cgi-produto-neon: canvas do motor (assets/motor.js, gerado pelo build-neon.mjs do molde),
         camada de legenda (compositions/legenda.html, gerada de palavras.json) e a mixagem (assets/mix.wav, do SOM).
         Os data-duration abaixo são reescritos a cada build a partir de video/historia.json. -->
    <div id="root" data-composition-id="main" data-start="0" data-duration="10" data-fps="30" data-width="1080" data-height="1920">
      <canvas id="motor" width="1080" height="1920" data-layout-ignore></canvas>
      <span id="fonte-pre" data-layout-ignore>Ãç</span>
      <div id="legenda" data-composition-id="legenda" data-composition-src="compositions/legenda.html"
        data-start="0" data-duration="10" data-track-index="2" data-track-kind="captions" data-width="1080" data-height="1920"></div>
      <audio id="mix" class="clip" src="assets/mix.wav" data-start="0" data-duration="10" data-track-index="10" data-volume="1"></audio>
    </div>
    <script src="assets/motor.js"></script>
    <script>
      window.__timelines["main"] = gsap.timeline({ paused: true });
    </script>
  </body>
</html>
`);
escrever(join(P, "hyperframes.json"), JSON.stringify({
  $schema: "https://hyperframes.heygen.com/schema/hyperframes.json",
  registry: "https://raw.githubusercontent.com/heygen-com/hyperframes/main/registry",
  paths: { blocks: "compositions", components: "compositions/components", assets: "assets" },
  media: { autoProxy: true },
  authoringSkill: "hyperframes",
}, null, 2) + "\n");
escrever(join(P, "package.json"), JSON.stringify({
  name: nomeProjeto, private: true, type: "module",
  scripts: {
    motor: `node "${join(MOLDE, "build-neon.mjs")}" --projeto .`,
    dev: `npx --yes hyperframes@${HF_VERSAO} preview`,
    check: `npx --yes hyperframes@${HF_VERSAO} check`,
    render: `npx --yes hyperframes@${HF_VERSAO} render`,
  },
}, null, 2) + "\n");
escrever(join(P, "meta.json"), JSON.stringify({ id: nomeProjeto, name: nomeProjeto, createdAt: new Date().toISOString() }, null, 2) + "\n");

// sem video/mundo.ts ou video/historia.json ainda: fica só o esqueleto
const faltam = ["historia.json", "mundo.ts"].filter((f) => !existsSync(join(VIDEO, f)));
if (faltam.length) {
  console.warn(`! esqueleto pronto em ${P}; faltam video/${faltam.join(", video/")} — rode o build de novo quando existirem`);
  process.exit(0);
}

// ---- 2. duração da história (video/historia.json) ----
const HJ = JSON.parse(readFileSync(join(VIDEO, "historia.json"), "utf8"));
const duracao = Number(HJ.duracao), fps = Number(HJ.fps ?? 30), nPlanos = HJ.planos?.length ?? 0;
if (!(duracao > 0)) { console.error("✗ historia.json: duracao inválida"); process.exit(1); }
if (fps !== 30) console.warn("! historia.json: fps diferente de 30: o motor trabalha a 30 qps fixos");
const D = +duracao.toFixed(3);

// ---- 3. legenda ----
const ASSETS = join(P, "assets");
mkdirSync(ASSETS, { recursive: true });
const pecasPal = join(P, "pecas", "palavras.json"), assetsPal = join(ASSETS, "palavras.json");
let palavrasSrc = null;
if (existsSync(pecasPal)) { copyFileSync(pecasPal, assetsPal); palavrasSrc = pecasPal; }
else if (existsSync(assetsPal)) palavrasSrc = assetsPal;
const leg = await carregarNoNode(join(SRC, "legenda.ts"), "legenda");
// legenda mais alta que a do café: centro a 61,5 % -> borda de baixo ~1245 px (< 1248, área segura)
leg.LEGENDA.y = 0.615;
const palavras = palavrasSrc ? leg.lerPalavras(JSON.parse(readFileSync(palavrasSrc, "utf8"))) : [];
if (!palavrasSrc) console.warn("! sem palavras.json (pecas/ ou assets/): legenda vazia");
mkdirSync(join(P, "compositions"), { recursive: true });
writeFileSync(join(P, "compositions", "legenda.html"), leg.gerarComposicao(palavras, D));

// ---- 4. fontes locais ----
mkdirSync(join(ASSETS, "fonts"), { recursive: true });
for (const w of [700, 900]) copyFileSync(join(NM, "@fontsource", "montserrat", "files", `montserrat-latin-${w}-normal.woff2`), join(ASSETS, "fonts", `montserrat-latin-${w}-normal.woff2`));
copyFileSync(join(NM, "@fontsource", "montserrat", "LICENSE"), join(ASSETS, "fonts", "OFL-Montserrat.txt"));

// ---- 5. mix.wav provisório (silêncio) ----
const MIX = join(ASSETS, "mix.wav");
const silencio = (s) => { const b = readFileSync(s); return b.length > 44 && !b.subarray(44).some((x) => x !== 0); };
if (!existsSync(MIX)) {
  const n = Math.round(D * 48000), dados = n * 4, b = Buffer.alloc(44 + dados);
  b.write("RIFF", 0); b.writeUInt32LE(36 + dados, 4); b.write("WAVE", 8); b.write("fmt ", 12); b.writeUInt32LE(16, 16);
  b.writeUInt16LE(1, 20); b.writeUInt16LE(2, 22); b.writeUInt32LE(48000, 24); b.writeUInt32LE(192000, 28); b.writeUInt16LE(4, 32); b.writeUInt16LE(16, 34);
  b.write("data", 36); b.writeUInt32LE(dados, 40);
  writeFileSync(MIX, b);
  console.warn("! assets/mix.wav não existia: criado PROVISÓRIO em silêncio (substitua pela mixagem do SOM)");
} else if (silencio(MIX)) console.warn("! assets/mix.wav é SILÊNCIO (provisório): substitua pela mixagem do SOM antes do render final");

// ---- 6. data-duration no index.html (só os atributos) ----
let html = readFileSync(INDEX, "utf8");
const marcar = (id) => {
  const re = new RegExp(`(<(?:div|audio|canvas)\\b[^>]*\\sid="${id}"[^>]*?)\\bdata-duration="[^"]*"`, "s");
  if (re.test(html)) html = html.replace(re, `$1data-duration="${D}"`);
  else console.warn(`! index.html: elemento #${id} sem data-duration (não alterado)`);
};
for (const id of ["root", "legenda", "mix"]) marcar(id);
writeFileSync(INDEX, html);

// ---- 7. motor.js ----
const t0 = Date.now();
const res = await build({
  ...comum,
  entryPoints: [join(SRC, "host-neon.ts")],
  outfile: join(ASSETS, "motor.js"), write: false,
  platform: "browser", format: "iife", target: ["chrome120"], minify: true, legalComments: "none",
});
// Determinismo das bibliotecas: three e postprocessing chamam o relógio, o aleatório e o requestAnimationFrame em
// código fora do caminho do render (uuid, Clock/Timer, setAnimationLoop). Trocamos por versões fixas: uuids sempre
// iguais (semente fixa), relógio parado em 0 e rAF que nunca roda. O lint do HyperFrames deixa de acusar.
const CABECALHO = "/* motor.js (molde A, hospedeiro neon, GE Studio) — contém código derivado de claude-animated-shorts (MIT, (c) 2026 Mr omi), three.js (MIT, (c) three.js authors) e postprocessing (Zlib, (c) Raoul van Rüschen). Gerado por build.mjs: não edite. */\n"
  + "var __motorAleatorio=(function(){var s=1779033703;return function(){s=s+1831565813|0;var t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}})(),__motorRelogio=function(){return 0};\n"
  + "window.__motorRAF=function(){return 0};window.__motorCAF=function(){};\n";
let codigo = res.outputFiles[0].text
  .replaceAll("Math.random()", "__motorAleatorio()")
  .replaceAll("performance.now()", "__motorRelogio()")
  .replaceAll("cancelAnimationFrame", "__motorCAF")
  .replaceAll("requestAnimationFrame", "__motorRAF");
writeFileSync(join(ASSETS, "motor.js"), CABECALHO + codigo);
console.log(`✓ motor.js em ${Date.now() - t0} ms -> ${join(ASSETS, "motor.js")}`);
console.log(`✓ duração ${D} s (${Math.round(D * 30)} quadros, ${nPlanos} planos) · legenda ${palavras.length} palavras${palavrasSrc ? " de " + palavrasSrc : ""}`);

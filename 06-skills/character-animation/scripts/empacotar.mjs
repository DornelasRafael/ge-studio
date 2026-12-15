// Empacota um arquivo do núcleo/adaptador com o esbuild + three já instalados no molde A (sem instalar nada).
// Uso: node scripts/empacotar.mjs <entrada> <saida> [node|iife]
import { createRequire } from "node:module";
import { resolve, dirname } from "node:path";
import { fileURLToPath } from "node:url";
const AQUI = dirname(fileURLToPath(import.meta.url));
const NM = process.env.CA_NODE_MODULES || resolve(AQUI, "../../diretor-animacao/moldes/a-cartoon-3d/node_modules");
const require = createRequire(resolve(NM, "x.js"));
const { build } = require("esbuild");
const [, , entrada, saida, alvo = "node"] = process.argv;
await build({
  entryPoints: [entrada], outfile: saida, bundle: true, logLevel: "warning", nodePaths: [NM],
  platform: alvo === "node" ? "node" : "browser", format: alvo === "node" ? "esm" : "iife", minify: alvo !== "node",
});
console.log("ok", saida);

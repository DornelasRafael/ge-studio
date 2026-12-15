// Monta um exemplo funcionando FORA da skill (a skill não guarda GLB nem node_modules).
// Uso: node scripts/montar_exemplo.mjs <remotion|hyperframes> <pasta-destino-vazia> [personagem-id]
//   remotion: copia src/, nucleo, Character3D, manifesto e GLB; depois: npm install (versões fixas) e npx remotion still ... --gl=angle
//   hyperframes: copia index.html/hyperframes.json, GLB, e empacota assets/personagens.js; depois: snapshot (ver references)
import { cpSync, existsSync, mkdirSync, readdirSync } from "node:fs";
import { resolve, dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { execFileSync } from "node:child_process";
const K = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const BIB = resolve(process.env.GE_STUDIO || "C:/GE_Studio", "02-biblioteca/personagens");
const [, , tipo, destino, id = "robo-expressivo"] = process.argv;
if (!tipo || !destino) { console.error("uso: node scripts/montar_exemplo.mjs <remotion|hyperframes> <pasta> [personagem]"); process.exit(2); }
const D = resolve(destino);
if (existsSync(D) && readdirSync(D).length) { console.error("a pasta de destino precisa estar vazia (nunca sobrescrevo)"); process.exit(1); }
mkdirSync(D, { recursive: true });
const man = JSON.parse((await import("node:fs")).readFileSync(join(BIB, id, "personagem.json"), "utf8"));
const glb = join(BIB, id, man.modelo);
if (tipo === "remotion") {
  cpSync(join(K, "examples/remotion-teste"), D, { recursive: true });
  cpSync(join(K, "templates/nucleo/personagem.js"), join(D, "src/nucleo/personagem.js"));
  cpSync(join(K, "templates/remotion/Character3D.tsx"), join(D, "src/Character3D.tsx"));
  cpSync(join(BIB, id, "personagem.json"), join(D, "src/personagem.json"));
  mkdirSync(join(D, "public"), { recursive: true }); cpSync(glb, join(D, "public/personagem.glb"));
  console.log(`ok: ${D}\n  cd "${D}" && npm install --no-audit --no-fund && npx remotion still src/index.ts teste out/q66.png --frame=66 --gl=angle`);
} else if (tipo === "hyperframes") {
  for (const f of ["index.html", "hyperframes.json"]) cpSync(join(K, "examples/hyperframes-teste", f), join(D, f));
  mkdirSync(join(D, "assets"), { recursive: true }); cpSync(glb, join(D, "assets/personagem.glb"));
  execFileSync(process.execPath, [join(K, "scripts/empacotar.mjs"), join(K, "examples/hyperframes-teste/cena.js"), join(D, "assets/personagens.js"), "iife"], { stdio: "inherit" });
  console.log(`ok: ${D}\n  cd "${D}" && node "C:/GE_Studio/06-skills/hyperframes/scripts/plugin-cli.mjs" --cli-version 0.10.6 snapshot --at 2.2,0,2.2 --no-end`);
} else { console.error("tipo: remotion ou hyperframes"); process.exit(2); }

// Exemplo do molde A (dono: MOTOR): um personagem-cartão (figurino Outfit do toon.ts) com piscada e sombra de contato.
import * as THREE from "three";
import type { Elenco, Mundo } from "@molde/host";
import { Palco, novoStage, camInfo, pessoa, sombraContato, lidAt } from "@molde/elenco-base";
import type { Outfit } from "@nucleo/toon";

const AGRICULTOR: Outfit = { jacket: "#c9663a", pants: "#3b4a6b", boots: "#5a3b2a", hat: "cap", cap: "#2f6a43", skin: "#f5c9a0" };

export function criarElenco(cena: THREE.Scene, _mundo: Mundo): Elenco {
  const palco = new Palco(cena, { atores: 4, efeitos: 8 });
  return {
    atualizar(_cenaId, _u, t, cam) {
      const st = novoStage(), ci = camInfo(cam);
      const expr = t < 1.5 ? "neutral" : t < 2.5 ? "grin" : "nervous";
      st.places.push(pessoa(ci, { i: 3, o: AGRICULTOR, okey: "agri" }, 0, 0, -2, { side: false, mirror: false },
        { mode: "stand", expr, blink: lidAt(t, 3, [1.5, 2.5]), wave: t >= 1.5 && t < 2.5 ? Math.round(Math.sin(t * 9) * 30) / 30 : undefined }, {}));
      sombraContato(st, 0, 0, -2);
      palco.montar(st, cam);
    },
  };
}

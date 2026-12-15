// Exemplo do molde A (dono: MOTOR): chão de grama pintada, 2 casas do build.ts e 2 árvores de bolas.
import * as THREE from "three";
import type { Mundo } from "@molde/host";
import { Batch, house, lam, prop } from "@nucleo/build";
import { grassHD, rep } from "@nucleo/paint";

export function construirMundo(_cena: THREE.Scene): Mundo {
  const raiz = new THREE.Group();
  raiz.name = "quintal";
  const chao = new THREE.Mesh(new THREE.PlaneGeometry(400, 400).rotateX(-Math.PI / 2), lam("gramaExemplo", () => ({ map: rep(grassHD(), 100, 100) })));
  chao.receiveShadow = true;
  raiz.add(chao);
  const b = new Batch();
  house(b, -4.5, -9, 0, 7, 8, 7, 0, 0);
  house(b, 5, -10, -0.25, 9, 8, 8.4, 1, 0);
  prop(b, {}, "tree_oak", 11, 0, -6, 7.5, 0.3);
  prop(b, {}, "tree_fat", -11, 0, -4, 6, 1.1);
  prop(b, {}, "plant_bushLarge", 2.2, 0, -3.2, 1.1, 0.2);
  b.build(raiz);
  return {
    raiz,
    ancoras: {
      geral: { pos: [7, 4.2, 13], alvo: [0, 2.6, -6] },
      medio: { pos: [1.2, 1.7, 2.6], alvo: [0, 1.25, -2] },
      perto: { pos: [0.5, 1.75, 0.4], alvo: [0, 1.65, -2] },
      casas: { pos: [-6, 2.2, 7], alvo: [1, 3.2, -9] },
    },
    atualizar(_t: number) { /* mundo parado */ },
  };
}

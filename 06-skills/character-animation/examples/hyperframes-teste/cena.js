// Exemplo mínimo: robô de teste com idle -> aceno (com surpresa) -> caminhada -> pausa -> joinha.
// Montagem: ver ../../references/hyperframes-integration.md (copia o GLB e o manifesto para assets/ e empacota).
import { montarPersonagensHF } from "../../templates/hyperframes/personagem-hf.js";
import manifesto from "C:/GE_Studio/02-biblioteca/personagens/robo-expressivo/personagem.json";

montarPersonagensHF({
  canvas: "#personagens", largura: 720, altura: 1280, fundo: "#20242c",
  camera: { fov: 32, chaves: [{ t: 0, pos: [0, 1.3, 6.5], alvo: [0, 0.85, 0] }, { t: 7.5, pos: [1.2, 1.2, 5.5], alvo: [0.6, 0.85, 0] }] },
  personagens: [{
    modelo: "assets/personagem.glb", manifesto,
    roteiro: {
      scale: 0.37,
      sequencia: [
        { animation: "idle", start: 0, duration: 1.5, loop: true },
        { animation: "wave", start: 1.5, duration: 2, transition: 0.4 },
        { animation: "walk", start: 3.5, duration: 2, loop: true, transition: 0.3, position: [-0.8, 0, 0], to: [0.8, 0, 0], face_direction: true },
        { animation: "pausa", start: 5.5, duration: 0.5 },
        { animation: "thumbs_up", start: 6, duration: 1.5, transition: 0.3, rotation: [0, 0, 0] },
      ],
      expressoes: [{ nome: "surprise", start: 1.6, duration: 1.2, transition: 0.2 }],
      articulacoes: [{ osso: "Head", rot: [0, 25, 0], start: 6.2, duration: 1.3 }],
    },
  }],
});

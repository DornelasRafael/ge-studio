import React from "react";
import { Composition, staticFile, AbsoluteFill } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import { Character3D } from "./Character3D";
import manifesto from "./personagem.json"; // copiado por scripts/montar_exemplo.mjs

const roteiro = {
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
};

const Cena: React.FC = () => (
  <AbsoluteFill style={{ backgroundColor: "#20242c" }}>
    <ThreeCanvas width={720} height={1280} camera={{ fov: 32, position: [0, 1.3, 6.5] }}
      onCreated={({ camera }) => camera.lookAt(0, 0.85, 0)}>
      <hemisphereLight args={[0xffffff, 0x444444, 1.2]} />
      <directionalLight position={[3, 6, 4]} intensity={2.2} />
      <Character3D modelo={staticFile("personagem.glb")} manifesto={manifesto} roteiro={roteiro} />
    </ThreeCanvas>
  </AbsoluteFill>
);

export const Raiz: React.FC = () => (
  <Composition id="teste" component={Cena} durationInFrames={225} fps={30} width={720} height={1280} />
);

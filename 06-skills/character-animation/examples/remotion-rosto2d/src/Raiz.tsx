import React, { useLayoutEffect, useMemo } from "react";
import { Composition, staticFile, AbsoluteFill, Audio, useCurrentFrame, useVideoConfig } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import { useGLTF } from "@react-three/drei";
import { criarPersonagem, normalizarRoteiro } from "./nucleo/personagem.js";
import { criarRosto2D } from "./nucleo/rosto2d.js";
import visemas from "./visemas.json";

const manifesto = { expressoes: { blink: "piscar" } };

const roteiro: any = {
  sequencia: [], rotation: [0, 0, 0],
  piscar: true,
  expressoes: [{ nome: "blink", start: 1.9, duration: 0.14, transition: 0.06 }, { nome: "blink", start: 4.4, duration: 0.14, transition: 0.06 }],
  articulacoes: [
    { osso: "LeftArm", rot: [0, 0, -70], start: 0, duration: 999, transition: 0 },
    { osso: "RightArm", rot: [0, 0, 70], start: 0, duration: 999, transition: 0 },
    { osso: "Head", rot: [-4, 8, 3], start: 1.5, duration: 2.5, transition: 0.6 },
  ],
};
const rostoCfg = {
  osso: "Head",
  boca: { centro: [0.005, 0.835, 0.2215], largura: 0.17, altura: 0.09, profundidade: 0.40, remendo: [0.235, 0.11],
          amostras_pele: [[0.0, 0.785, 0.215], [0.0, 0.875, 0.235], [-0.085, 0.84, 0.205], [0.09, 0.84, 0.205]] },
  visemas, transicao: 0.05,
};

const Personagem: React.FC = () => {
  const frame = useCurrentFrame(); const { fps } = useVideoConfig();
  const gltf = useGLTF(staticFile("personagem.glb")) as any;
  const R = useMemo(() => normalizarRoteiro(roteiro as any), []);
  const { ator, rosto } = useMemo(() => {
    const ator = criarPersonagem(gltf, manifesto, { clonar: true });
    const rosto = criarRosto2D(ator.raiz, rostoCfg);
    return { ator, rosto };
  }, [gltf]);
  useLayoutEffect(() => () => { rosto.liberar(); ator.liberar(); }, [ator, rosto]);
  const t = frame / fps;
  useLayoutEffect(() => { ator.poseEm(t, R); rosto.aplicar(t); }, [t]);
  ator.poseEm(t, R); rosto.aplicar(t);
  return <primitive object={ator.raiz} />;
};

const Cena: React.FC<{ perto?: boolean }> = ({ perto }) => (
  <AbsoluteFill style={{ backgroundColor: "#cfe3f5" }}>
    <Audio src={staticFile("fala.wav")} />
    <ThreeCanvas width={720} height={1280} camera={perto ? { fov: 14, position: [0, 0.9, 2.4] } : { fov: 24, position: [0, 0.8, 3.4] }}
      onCreated={({ camera }) => camera.lookAt(0, perto ? 0.88 : 0.78, 0)}>
      <hemisphereLight args={[0xffffff, 0x8899aa, 1.5]} />
      <directionalLight position={[1.5, 3, 3]} intensity={2.0} />
      <Personagem />
    </ThreeCanvas>
  </AbsoluteFill>
);

export const Raiz: React.FC = () => (<>
  <Composition id="teste" component={Cena} durationInFrames={180} fps={30} width={720} height={1280} />
  <Composition id="perto" component={Cena} defaultProps={{ perto: true }} durationInFrames={180} fps={30} width={720} height={1280} />
</>);

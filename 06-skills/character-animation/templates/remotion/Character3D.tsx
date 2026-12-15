// Adaptador Remotion: personagem GLB animado pelo núcleo, sincronizado por useCurrentFrame()/useVideoConfig().
// Determinístico: a pose vem só de frame/fps (nada de useFrame com delta, relógio ou estado acumulado).
// Uso (dentro de <ThreeCanvas> do @remotion/three, que segura o render até o GLB carregar):
//   <Character3D modelo={staticFile("personagens/x.glb")} manifesto={man} roteiro={contrato} inicio={0} />
// Copie este arquivo para src/ do projeto Remotion junto com nucleo/personagem.js (ver references/remotion-integration.md).
import React, { useLayoutEffect, useMemo } from "react";
import { useCurrentFrame, useVideoConfig } from "remotion";
import { useGLTF } from "@react-three/drei";
import { criarPersonagem, normalizarRoteiro } from "./nucleo/personagem.js";

export type Character3DProps = {
  modelo: string;                      // URL (staticFile) do .glb
  manifesto?: Record<string, unknown>; // personagem.json
  roteiro: unknown;                    // contrato universal (references/contrato.md)
  inicio?: number;                     // segundos em que o personagem "começa" dentro da composição
  clipesExtras?: string[];             // GLBs só com movimentos (biblioteca local), mesmo esqueleto
};

export const Character3D: React.FC<Character3DProps> = ({ modelo, manifesto = {}, roteiro, inicio = 0, clipesExtras = [] }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const gltf = useGLTF(modelo) as any;
  const extras = useGLTF(clipesExtras.length ? clipesExtras : [modelo]) as any;
  const R = useMemo(() => normalizarRoteiro(roteiro as any), [roteiro]);
  // clonar sempre: o useGLTF devolve a mesma cena em cache para todas as instâncias
  const ator = useMemo(() => {
    const anims = clipesExtras.length ? (Array.isArray(extras) ? extras : [extras]).flatMap((g: any) => g.animations) : [];
    return criarPersonagem(gltf, manifesto, { clonar: true, clipesExtras: anims });
  }, [gltf, extras, manifesto, clipesExtras.length]);
  useLayoutEffect(() => () => ator.liberar(), [ator]);
  const t = Math.max(0, frame / fps - inicio);
  // aplica a pose antes do canvas desenhar este quadro (efeitos do filho rodam antes do do ThreeCanvas)
  useLayoutEffect(() => { ator.poseEm(t, R); }, [ator, t, R]);
  ator.poseEm(t, R);
  return <primitive object={ator.raiz} />;
};

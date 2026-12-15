// Exemplo do molde A (dono: MOTOR): 3 s para provar nanquim, luz em dois tons, lente, grade, cartão e as 3 luzes.
import type { Historia } from "@molde/host";

export const HISTORIA: Historia = {
  fps: 30,
  duracao: 3,
  planos: [
    { cena: "quintal", ini: 0, fim: 1, luz: "dia", cam: { de: { ancora: "geral" }, para: { ancora: "geral" }, tipo: "push" } },
    { cena: "quintal", ini: 1, fim: 2, luz: "dia", cam: { de: { ancora: "medio", fov: 38 }, para: { ancora: "perto", fov: 34 }, tipo: "corte", em: 1.5 }, kicks: [1.5] },
    { cena: "quintal", ini: 2, fim: 2.5, luz: "dourado", cam: { de: { ancora: "casas" }, para: { ancora: "casas", deslocamento: [1.2, 0, 0] }, tipo: "dolly" } },
    { cena: "quintal", ini: 2.5, fim: 3, luz: "noite", transicaoLuz: 0.25, cam: { de: { ancora: "medio", fov: 40 }, para: { ancora: "medio", deslocamento: [0.5, 0.1, -0.4], fov: 38 }, tipo: "glide" } },
  ],
};

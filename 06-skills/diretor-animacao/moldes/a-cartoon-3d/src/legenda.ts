// Legenda palavra a palavra do estilo A (gerada pelo build.mjs a partir de palavras.json).
// Regras: uma palavra por vez, branca, grossa (Montserrat 900), contorno escuro quente (≈ ponto de preto do estilo,
// (35,19,20), nunca preto puro), centro a ~74 % da altura, troca SECA e um "pulinho" de escala 1,12 -> 1 em 0,08 s.
// A palavra fica do seu início até o início da próxima (sem buraco); numa pausa longa (> 0,6 s) some 0,3 s depois de
// falada; a última fica +0,5 s. Largura máxima 820 px (x 130–950): dentro do quadro seguro de título (80 %) e longe da
// coluna de botões à direita do Shorts/TikTok.
// AVISO: a referência do HyperFrames (captions.md) pede a borda de baixo da legenda acima de y 1248 no 9:16; o
// estilo A mede ~74 % (centro em y ≈ 1421). Mantido 74 % por contrato; para subir, mude LEGENDA.y (ex.: 0,63).
// Este arquivo roda no Node (build.mjs): gera compositions/legenda.html, uma sub-composição HyperFrames com um clip
// por palavra (o HyperFrames mostra cada uma só na sua janela) e um tween GSAP do pulinho.

export const LEGENDA = {
  y: 0.74,              // centro da palavra, fração da altura (1920)
  tamanho: 80,          // px a 1080×1920 (base; encolhe para caber)
  minimo: 44,           // px
  larguraMax: 820,      // px
  contorno: 0.2,        // espessura do traço = 0,2 × tamanho (metade fica para fora: ~8 px visíveis)
  corContorno: "#231314",
  cor: "#ffffff",
  pulo: 0.12,           // escala extra no 1º instante
  puloDur: 0.08,        // s
  pausaLonga: 0.6,      // s
  sobraPausa: 0.3,      // s
  sobraFinal: 0.5,      // s
  fonte: "Montserrat Studio",
  arquivoFonte: "assets/fonts/montserrat-latin-900-normal.woff2",
};

export type Palavra = { palavra: string; ini: number; fim: number };

/** aceita [{palavra,ini,fim}], o formato do Whisper/HyperFrames [{text|word,start,end}] e o do kit original {s,e,w} */
export function lerPalavras(dados: unknown): Palavra[] {
  const lista = Array.isArray(dados) ? dados : (dados as { words?: unknown[]; palavras?: unknown[] })?.palavras ?? (dados as { words?: unknown[] })?.words ?? [];
  const out: Palavra[] = [];
  for (const x of lista as Record<string, unknown>[]) {
    const palavra = String(x.palavra ?? x.text ?? x.word ?? x.w ?? "").trim();
    const ini = Number(x.ini ?? x.start ?? x.s), fim = Number(x.fim ?? x.end ?? x.e);
    if (!palavra || !Number.isFinite(ini) || !Number.isFinite(fim)) continue;
    if (/^[♪�\s]+$/.test(palavra)) continue;
    out.push({ palavra, ini, fim: Math.max(fim, ini + 0.05) });
  }
  return out.sort((a, b) => a.ini - b.ini);
}

/** janela de tela de cada palavra (troca seca, sem buraco) */
export function janelas(ps: Palavra[], duracao: number) {
  return ps.map((p, i) => {
    const prox = ps[i + 1];
    let fim = !prox ? p.fim + LEGENDA.sobraFinal : prox.ini - p.fim > LEGENDA.pausaLonga ? p.fim + LEGENDA.sobraPausa : prox.ini;
    fim = Math.min(fim, duracao);
    const ini = Math.max(0, Math.min(p.ini, duracao - 1 / 30));
    return { texto: p.palavra, ini: +ini.toFixed(3), fim: +Math.max(fim, ini + 1 / 30).toFixed(3) };
  });
}

const esc = (s: string) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");

/** HTML da sub-composição `legenda` (data-track-kind="captions" fica no host do index.html) */
export function gerarComposicao(ps: Palavra[], duracao: number): string {
  const L = LEGENDA, js = janelas(ps, duracao);
  const top = Math.round(L.y * 1920 - L.tamanho * 0.6);
  const itens = js.map((j, i) =>
    `    <div id="lg-w${i}" class="clip lg-palavra" data-start="${j.ini}" data-duration="${+(j.fim - j.ini).toFixed(3)}" data-track-index="0"><span class="lg-p"><span class="lg-c">${esc(j.texto)}</span><span class="lg-f">${esc(j.texto)}</span></span></div>`).join("\n");
  const tempos = JSON.stringify(js.map((j) => [j.ini, j.fim]));
  return `<template>
  <style>
    @font-face { font-family: "${L.fonte}"; src: url("${L.arquivoFonte}") format("woff2"); font-weight: 900; font-style: normal; font-display: block; }
    #root { position: absolute; inset: 0; pointer-events: none; }
    .lg-palavra { position: absolute; left: 0; top: ${top}px; width: 1080px; text-align: center; overflow: visible; }
    .lg-p { position: relative; display: inline-block; transform-origin: 50% 55%; font-family: "${L.fonte}", sans-serif; font-weight: 900;
      font-size: ${L.tamanho}px; line-height: 1.2; white-space: nowrap; letter-spacing: 0.005em; }
    .lg-c { color: ${L.corContorno}; -webkit-text-stroke: ${(L.contorno * L.tamanho).toFixed(1)}px ${L.corContorno}; }
    .lg-f { position: absolute; left: 0; top: 0; color: ${L.cor}; }
  </style>
  <div id="root" data-composition-id="legenda" data-width="1080" data-height="1920" data-layout-allow-caption-zone>
${itens}
  </div>
  <script>
    (function () {
      var T = ${tempos};
      var MAXW = ${L.larguraMax}, BASE = ${L.tamanho}, MIN = ${L.minimo};
      function montar() {
        // mede uma vez (fonte já carregada) e encolhe as palavras que passam da largura máxima
        // (mede no canvas: o clip pode estar escondido agora e devolver largura 0)
        var g = document.createElement("canvas").getContext("2d");
        g.font = '900 ' + BASE + 'px "${L.fonte}"';
        for (var i = 0; i < T.length; i++) {
          var p = document.querySelector("#lg-w" + i + " .lg-p");
          if (!p) continue;
          var w = g.measureText(p.querySelector(".lg-f").textContent).width + ${(L.contorno * L.tamanho).toFixed(1)};
          if (w > MAXW) {
            var s = Math.max(MIN, Math.floor(BASE * MAXW / w));
            p.style.fontSize = s + "px";
            p.querySelector(".lg-c").style.webkitTextStroke = (${L.contorno} * s).toFixed(1) + "px ${L.corContorno}";
          }
        }
        var tl = gsap.timeline({ paused: true });
        for (var j = 0; j < T.length; j++) {
          var el = "#lg-w" + j;
          tl.fromTo(el + " .lg-p", { scale: ${1 + L.pulo} }, { scale: 1, duration: ${L.puloDur}, ease: "none" }, T[j][0]);
          tl.set(el, { opacity: 0 }, T[j][1]);
        }
        window.__timelines["legenda"] = tl;
      }
      var f = document.fonts && document.fonts.load ? document.fonts.load('900 ${L.tamanho}px "${L.fonte}"') : Promise.resolve();
      f.then(montar, montar);
    })();
  </script>
</template>
`;
}

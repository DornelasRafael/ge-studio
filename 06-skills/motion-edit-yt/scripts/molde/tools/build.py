"""Gera compositions/*.html e index.html a partir de src/sNN.html (fonte da verdade; o HyperFrames reescreve os gerados).
Cabeçalho de cada src: primeira linha 'META <id> <inicio> <duracao> [z]'; blocos ===CSS=== ===HTML=== ===JS===
Marcadores: {{ch:texto}} (letras em spans .ch, agrupadas por palavra)  {{svg:arquivo}} (conteúdo de assets/svg/arquivo.svg)
Arquivos do projeto:
  src/projeto.json  {"duracao": s, "largura": 1080, "altura": 1920, "fundo": "#ffffff", "fonte_base": "Familia"}
  src/fontes.css    @font-face de todas as fontes (arquivos em assets/fonts/)
  src/global.css    (opcional) regras que valem em todas as cenas, escritas com #root (ex.: #root .disp{font-family:'X'})
  src/common.js     diretor (K, Q, L, E, P, dirigir, digitar, abrir, trim, caminho)
Variáveis de ambiente: SO=s01,s02 (monta só essas cenas, nos tempos reais)  DESLOC=0.25 (desloca o tempo em fração de quadro de 240 qps, para o desfoque de movimento)"""
import re, glob, os, sys, html, json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
PRJ = json.load(open('src/projeto.json'))
TOTAL = float(PRJ['duracao'])
W, H = int(PRJ.get('largura', 1080)), int(PRJ.get('altura', 1920))
FUNDO = PRJ.get('fundo', '#ffffff')
BASE_FONTE = PRJ.get('fonte_base', 'sans-serif')
COMMON_JS = open('src/common.js').read()
FONTES = open('src/fontes.css').read() if os.path.exists('src/fontes.css') else ''
GLOBAL = open('src/global.css').read() if os.path.exists('src/global.css') else ''
AUDIO = 'assets/audio-original.m4a'


def marcadores(s):
    def chs(txt):
        out = []
        for i, w in enumerate(txt.split(' ')):
            if i: out.append('<span class="ch"> </span>')
            out.append('<span style="white-space:nowrap">' + ''.join(f'<span class="ch">{html.escape(c)}</span>' for c in w) + '</span>')
        return ''.join(out)
    s = re.sub(r'\{\{ch:([^}]*)\}\}', lambda m: chs(m.group(1)), s)
    s = re.sub(r'\{\{svg:([\w.-]+)\}\}', lambda m: open(f'assets/svg/{m.group(1)}.svg').read(), s)
    return s


SO = [c for c in os.environ.get('SO', '').split(',') if c]
DESLOC = float(os.environ.get('DESLOC', '0'))
os.makedirs('compositions', exist_ok=True)
cenas = []
for f in sorted(glob.glob('src/s*.html')):
    txt = open(f).read()
    meta, rest = txt.split('\n', 1)
    p = meta.split(); cid, ini, dur = p[1], p[2], p[3]; z = int(p[4]) if len(p) > 4 else None
    if SO and cid not in SO: continue
    blocos = dict(re.findall(r'===(CSS|HTML|JS)===\n(.*?)(?====(?:CSS|HTML|JS)===|\Z)', rest, re.S))
    out = f"""<template>
<style>
{FONTES}
#root{{position:absolute;inset:0;overflow:hidden;font-family:'{BASE_FONTE}',sans-serif}}
#root *{{box-sizing:border-box}}
#root .abs{{position:absolute}}
#root .ch{{display:inline-block;white-space:pre}}
#root .t{{position:absolute;white-space:nowrap;line-height:1}}
#root svg{{position:absolute;overflow:visible}}
{GLOBAL}
{blocos.get('CSS','')}
</style>
<div id="root" data-composition-id="{cid}" data-width="{W}" data-height="{H}" data-layout-allow-overflow data-layout-allow-overlap>
{marcadores(blocos.get('HTML',''))}
</div>
<script>
(function(){{
const DESLOC={DESLOC}/240;
{COMMON_JS}
{blocos.get('JS','')}
}})();
</script>
</template>
"""
    open(f'compositions/{cid}.html', 'w').write(out)
    cenas.append((cid, float(ini), float(dur), z))
hosts = '\n'.join(f'      <div id="{c}" class="clip" data-composition-id="{c}" data-composition-src="compositions/{c}.html" data-start="{i}" data-duration="{d}" data-track-index="{k+1}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:{z if z is not None else k+2}"></div>' for k, (c, i, d, z) in enumerate(cenas))
audio = (f'      <audio id="narracao" class="clip" src="{AUDIO}" data-start="0" data-duration="{TOTAL}" data-track-index="0" data-volume="1"></audio>'
         if os.path.exists(AUDIO) else '')
if os.path.exists('assets/sfx-mix.wav'):                     # efeitos sonoros mixados (tools/sfx.py), embaixo da voz
    audio += f'\n      <audio id="sfx" class="clip" src="assets/sfx-mix.wav" data-start="0" data-duration="{TOTAL}" data-track-index="0" data-volume="1"></audio>'
idx = f"""<!doctype html>
<html lang="pt-BR" data-resolution="{'portrait' if H > W else 'landscape'}">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: {FUNDO}; }}
      #main {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; background: {FUNDO}; }}
    </style>
  </head>
  <body>
    <div id="main" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="{W}" data-height="{H}">
{hosts}
{audio}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
"""
open('index.html', 'w').write(idx)
print('cenas:', ', '.join(f'{c}@{i}+{d}' for c, i, d, z in cenas))

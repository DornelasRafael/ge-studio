"""tempo.py: os dois mapas de tempo do vídeo novo -> work/tempo.json (lido por cc.py e pelos geradores).

- WARP (tempo novo -> quadro da referência): câmera e transições. As 6 transições do estilo tocam 1:1 e cada uma termina no
  começo da frase seguinte + o delta aprovado (refs/estilo_tempo.json); as seguradas entre elas esticam ou encolhem.
- TW (tempo novo -> tempo da narração aprovada): textos. Os quadros de texto dos geradores foram medidos na narração aprovada;
  o TW prende cada frase e cada palavra-âncora do roteiro (roteiro.json: cenas.cN.ancoras) à palavra correspondente dela.
Entradas: roteiro.json, refs/palavras.json (palavras da narração nova, alinhadas com o roteiro), refs/estilo_tempo.json,
assets/audio-original.m4a (só para achar onde a fala termina)."""
import json, os, re, subprocess, sys, unicodedata
import numpy as np

R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
rot = json.load(open(f'{R}/roteiro.json'))
pal = json.load(open(f'{R}/refs/palavras.json'))
est = json.load(open(f'{R}/refs/estilo_tempo.json'))


def norm(s):
    s = unicodedata.normalize('NFKD', s.lower()); s = ''.join(c for c in s if not unicodedata.combining(c))
    return re.sub(r'[^a-z0-9]', '', s)


def toks(frase):
    return [w for w in re.findall(r"[\w'’-]+", frase) if norm(w)]


# ---- palavras de cada frase (o alinhamento devolve as palavras do roteiro, na ordem)
contagem = [len(toks(f)) for f in rot['frases']]
if sum(contagem) != len(pal):
    sys.exit(f'refs/palavras.json tem {len(pal)} palavras e o roteiro {sum(contagem)}: alinhe com o texto do roteiro (voz.py)')
grupos, i = [], 0
for n in contagem: grupos.append(pal[i:i + n]); i += n

# fim real da fala (o alinhador estica a última palavra até o fim do arquivo)
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{R}/assets/audio-original.m4a', '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'],
                     capture_output=True).stdout
a = np.frombuffer(raw, np.float32)
env = np.array([np.sqrt((a[k:k + 320] ** 2).mean()) for k in range(0, len(a) - 320, 160)])
db = 20 * np.log10(env + 1e-9); ativo = np.nonzero(db > db.max() - 35)[0]
fim_fala = (ativo[-1] * 160 + 320) / 16000
dur = round(len(a) / 16000, 4)
frases = [[g[0]['t'], g[-1]['e']] for g in grupos]
frases[-1][1] = min(frases[-1][1], fim_fala)

# ---- âncoras: a palavra do roteiro dentro da frase da cena (senão a posição proporcional da referência)
def acha(k, palavra, desde=0):
    alvo = norm(palavra)
    for j in range(desde, len(grupos[k])):
        if norm(grupos[k][j]['w']) == alvo: return j
    return None

anc = {}
for c in range(1, 8):
    for slot, palavra in rot['cenas'].get(f'c{c}', {}).get('ancoras', {}).items():
        chave = f'c{c}.{slot}'; k = c - 1
        j = acha(k, palavra)
        if j is not None: anc[chave] = grupos[k][j]['t']
        elif chave in est['ancoras']:
            fo = est['frases'][k]; u = (est['ancoras'][chave] - fo[0]) / max(fo[1] - fo[0], 1e-3)
            anc[chave] = frases[k][0] + u * (frases[k][1] - frases[k][0])
            print(f'aviso: "{palavra}" ({chave}) não está na frase {k + 1}; usei a posição proporcional')

# ---- TW: frases + âncoras (novo -> aprovado), monotônico
pts = [(0.0, 0.0)]
for k in range(7):
    pts.append((frases[k][0], est['frases'][k][0]))
    for chave, t in anc.items():
        if chave.startswith(f'c{k + 1}.') and chave in est['ancoras']: pts.append((t, est['ancoras'][chave]))
    pts.append((frases[k][1], est['frases'][k][1]))
pts.append((dur, est['dur']))
pts.sort()
tw = [pts[0]]
for p in pts[1:]:
    if p[0] > tw[-1][0] + 1e-3 and p[1] > tw[-1][1] + 1e-3: tw.append(p)
    elif abs(p[0] - tw[-1][0]) > 0.02 or abs(p[1] - tw[-1][1]) > 0.02: print(f'aviso: âncora fora de ordem ignorada {p}')


def tw_py(t):
    xs, ys = zip(*tw); return float(np.interp(t, xs, ys))


# ---- palavra a palavra (cena 4: as duas linhas; cena 6: a linha de palavras), no tempo aprovado
def por_palavra(k, texto):
    out, j0 = [], 0
    ws = toks(texto)
    for n, w in enumerate(ws):
        j = acha(k, w, j0)
        if j is None:                                    # não falada: reparte o resto da frase
            t = frases[k][0] + (n + 0.5) / len(ws) * (frases[k][1] - frases[k][0])
        else:
            t = grupos[k][j]['t']; j0 = j + 1
        out.append(round(tw_py(t), 4))
    return out

c4 = rot['cenas']['c4']; c6 = rot['cenas']['c6']
c4p = por_palavra(3, c4['linha1'] + ' ' + c4['linha2'])
c6p = por_palavra(5, c6['palavras'])

# ---- WARP: transições 1:1 presas ao começo da frase seguinte
warp = [(0.0, 0.0), (14 / 30, 14.0)]
for nome in ('t2', 't3', 't4', 't5', 't6', 't7'):
    qa, qb, kf, delta = est['transicoes'][nome]
    te = frases[kf][0] + delta; ts = te - (qb - qa) / 30
    warp += [(ts, qa), (te, qb)]
    if nome == 't4': warp.append((te + 0.5, 140.0))       # entrada do preto + disco, 1:1
warp.append((dur, float(est['ref_fim'])))
ok = all(b[0] > a_[0] + 0.05 for a_, b in zip(warp, warp[1:]))
if not ok:
    for a_, b in zip(warp, warp[1:]):
        if b[0] <= a_[0] + 0.05: print(f'ERRO: segurada sem tempo entre {a_} e {b}: aumente a pausa entre as frases (voz.py --pausas)')
    sys.exit(1)

json.dump({'dur': dur, 'fim_fala': round(fim_fala, 3), 'frases': [[round(x, 4) for x in f] for f in frases],
           'ancoras': {k: round(v, 4) for k, v in anc.items()}, 'tw': [[round(x, 4), round(y, 4)] for x, y in tw],
           'warp': [[round(x, 4), round(y, 3)] for x, y in warp], 'c4_palavras': c4p, 'c6_palavras': c6p},
          open(f'{R}/work/tempo.json', 'w'), ensure_ascii=False, indent=1)
print(f'work/tempo.json: {dur:.2f} s, {len(tw)} pontos no TW, WARP {[(round(x, 2), y) for x, y in warp]}')

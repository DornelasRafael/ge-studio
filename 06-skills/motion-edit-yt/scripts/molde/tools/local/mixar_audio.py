"""mixar_audio.py: voz + trilha + efeitos sonoros -> work/audio/mix_final.wav (e as faixas voz, trilha e efeitos).
- Trilha: EQ que abre espaço para a voz (corta < 60 Hz, -3 dB em 2,2 kHz), ~15 dB abaixo da voz em LUFS e mais
  3 dB de abaixamento automático enquanto a voz fala (envelope suave), entrada e saída em fade.
- Efeitos: cada um com o PICO no quadro do movimento (digitação e caneta: o começo no começo do gesto),
  volume pela sonoridade momentânea (janela de 400 ms, ponderação K) 22–29 dB abaixo da voz: sutis, sem disputar com a fala.
- Mestre: -14 LUFS integrado, pico <= -1,5 dBFS.

Fontes (GE Studio, LOCAL_GPT): hf/audio/sfx_fontes.json diz de onde vem cada som (o nome "hf" é só compatibilidade com o
molde, não é fornecedor). Sem esse arquivo, vale o jeito antigo: hf/audio/trilha.* e hf/audio/<nome>.{wav,mp3,m4a}.
  {"trilha": {"arquivo": "C:/GE_Studio/02-biblioteca/trilhas/x.mp3", "origem": "...", "licenca": "..."}
             ou {"omitir": true, "motivo": "decisão registrada"},
   "efeitos": {"<nome>": {"arquivo": "...", "trecho": "evento" | "inteiro" | "ativo" | [ini, fim], "ativo": [a, b] (opcional),
                          "origem": "...", "licenca": "..."}  ou {"omitir": true, "motivo": "..."}}}
  trecho "evento": as janelas medidas nos efeitos originais (EV); "inteiro": o arquivo todo; [ini, fim]: fixo;
  "ativo": encaixa a duração de cada evento dentro do trecho com som do arquivo (medido sozinho ou dado em "ativo").
Opções: --sem-trilha (ausência da trilha aprovada) e --permitir-sfx-ausente (efeito ausente/curto/vazio é omitido e
registrado, em vez de parar). Tudo o que entrou, foi omitido e o ganho vão para work/audio/mix_log.json."""
import argparse, json, os, shutil, subprocess, sys
import numpy as np
from scipy.signal import lfilter

ap = argparse.ArgumentParser(description='Mixa voz, trilha e efeitos do projeto.')
ap.add_argument('--sem-trilha', action='store_true', help='a ausência da trilha foi aprovada (fica registrada)')
ap.add_argument('--permitir-sfx-ausente', action='store_true', help='omite e registra efeito ausente/curto/vazio')
args = ap.parse_args()

R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
SR = 48000; A = f'{R}/hf/audio'; OUT = f'{R}/work/audio'; os.makedirs(OUT, exist_ok=True)
DUR = json.load(open(f'{R}/src/projeto.json', encoding='utf-8-sig'))['duracao']; N = int(round(DUR * SR))
FFMPEG = shutil.which('ffmpeg')
if not FFMPEG:
    sys.exit('não achei o ffmpeg no PATH (feche e abra o terminal ou o app do Claude depois de instalar)')
MAPA_ARQ = f'{A}/sfx_fontes.json'
MAPA = json.load(open(MAPA_ARQ, encoding='utf-8-sig')) if os.path.exists(MAPA_ARQ) else {}
LOG = {'mapa': MAPA_ARQ if MAPA else None, 'trilha': None, 'efeitos_usados': {}, 'omitidos': [], 'avisos': []}


def caminho(p):
    """aceita ~ e %VARIAVEL% nos caminhos do sfx_fontes.json"""
    return os.path.expanduser(os.path.expandvars(p)) if p else p


def le(p):
    """decodifica para 48 kHz estéreo; erro claro se o arquivo não abre ou não tem áudio"""
    p = caminho(p)
    if not p or not os.path.isfile(p):
        raise FileNotFoundError(f'arquivo não existe: {p}')
    r = subprocess.run([FFMPEG, '-v', 'error', '-i', p, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True)
    if r.returncode != 0:
        raise ValueError(f'o ffmpeg não decodificou {p}: {r.stderr.decode(errors="replace")[-300:]}')
    x = np.frombuffer(r.stdout, np.float32)
    if x.size < 2:
        raise ValueError(f'sem áudio: {p}')
    return x[: x.size // 2 * 2].reshape(-1, 2).astype(np.float64)


def kfilt(x):
    b1, a1 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1, -1.69065929318241, 0.73248077421585]
    b2, a2 = [1.0, -2.0, 1.0], [1, -1.99004745483398, 0.99007225036621]
    return lfilter(b2, a2, lfilter(b1, a1, x, axis=0), axis=0)


def blocos(x):
    if len(x) == 0: return np.zeros(0)
    y = kfilt(x); w, h = int(0.4 * SR), int(0.1 * SR)
    if len(y) < w: y = np.vstack([y, np.zeros((w - len(y), 2))])
    return np.array([(y[i:i + w] ** 2).mean(axis=0).sum() for i in range(0, len(y) - w + 1, h)])


def lufs(x):
    """LUFS integrado; -inf para silêncio (em vez de NaN)"""
    z = blocos(x)
    if z.size == 0: return -np.inf
    z = z[-0.691 + 10 * np.log10(z + 1e-12) > -70]
    if z.size == 0: return -np.inf
    lr = -0.691 + 10 * np.log10(z.mean() + 1e-12)
    z = z[-0.691 + 10 * np.log10(z + 1e-12) > lr - 10]
    if z.size == 0: return -np.inf
    return -0.691 + 10 * np.log10(z.mean() + 1e-12)


def lufs_mom(x):
    z = blocos(x)
    if z.size == 0 or z.max() <= 1e-12: return -np.inf
    return -0.691 + 10 * np.log10(z.max() + 1e-12)


def biquad_pico(f0, g_db, q):
    A_ = 10 ** (g_db / 40); w = 2 * np.pi * f0 / SR; al = np.sin(w) / (2 * q)
    b = [1 + al * A_, -2 * np.cos(w), 1 - al * A_]; a = [1 + al / A_, -2 * np.cos(w), 1 - al / A_]
    return np.array(b) / a[0], np.array(a) / a[0]


def passa_alta(f0):
    w = 2 * np.pi * f0 / SR; al = np.sin(w) / (2 * 0.707); c = np.cos(w)
    b = [(1 + c) / 2, -(1 + c), (1 + c) / 2]; a = [1 + al, -2 * c, 1 - al]
    return np.array(b) / a[0], np.array(a) / a[0]


def fade(x, ini, fim):
    x = x.copy(); n0, n1 = min(int(ini * SR), len(x)), min(int(fim * SR), len(x))
    if n0: x[:n0] *= np.linspace(0, 1, n0)[:, None] ** 2
    if n1: x[-n1:] *= np.linspace(1, 0, n1)[:, None] ** 2
    return x


def pico_de(x):
    env = np.sqrt(np.convolve((x ** 2).mean(axis=1), np.ones(480) / 480, 'same')); return int(env.argmax())


def regiao_ativa(x):
    """trecho do arquivo com som (acima de pico - 30 dB), em segundos"""
    env = np.sqrt(np.convolve((x ** 2).mean(axis=1), np.ones(480) / 480, 'same')); db = 20 * np.log10(env + 1e-9)
    idx = np.nonzero(db > db.max() - 30)[0]
    return (idx[0] / SR, idx[-1] / SR) if idx.size else (0.0, len(x) / SR)


# ---------- voz
voz = le(os.environ.get('VOZ', f'{R}/assets/audio-original.m4a'))[:N]   # VOZ=<outra narração já no tempo do vídeo>
voz = np.vstack([voz, np.zeros((N - len(voz), 2))])
Lv = lufs(voz)
if not np.isfinite(Lv):
    sys.exit('a voz está em silêncio (ou vazia): confira assets/audio-original.m4a')
print(f'voz {Lv:.1f} LUFS')
LOG['voz_lufs'] = round(Lv, 2)

# ---------- trilha
cfg_tr = MAPA.get('trilha') if MAPA else None
if cfg_tr and cfg_tr.get('omitir'):
    _tr, motivo_tr = None, f'omitida no mapa: {cfg_tr.get("motivo", "sem motivo registrado")}'
elif cfg_tr:
    _tr = caminho(cfg_tr.get('arquivo'))
    motivo_tr = None if _tr else 'o sfx_fontes.json não informa o arquivo da trilha'
else:
    _tr = next((f'{A}/{n}' for n in ('trilha.mp3', 'trilha.wav', 'trilha.m4a', 'trilha_a.m4a') if os.path.exists(f'{A}/{n}')), None)
    motivo_tr = None if _tr else 'nenhum arquivo de trilha encontrado'
tr = None
if _tr:
    try:
        tr = le(_tr)[:N]
        if not np.isfinite(lufs(tr)):
            motivo_tr, tr = f'trilha em silêncio: {_tr}', None
    except (OSError, ValueError) as e:
        motivo_tr, tr = str(e), None
if tr is None:
    aprovada = args.sem_trilha or bool(cfg_tr and cfg_tr.get('omitir'))
    if not aprovada:
        sys.exit(f'falta a trilha ({motivo_tr}). Ponha uma trilha licenciada (02-biblioteca/trilhas) no sfx_fontes.json, '
                 'ou use --sem-trilha só se a ausência foi aprovada.')
    tr = np.zeros((N, 2))
    LOG['trilha'] = {'omitida': True, 'motivo': motivo_tr or 'ausência aprovada (--sem-trilha)'}
    print(f'trilha: OMITIDA ({LOG["trilha"]["motivo"]})')
else:
    tr = np.vstack([tr, np.zeros((N - len(tr), 2))])
    for b, a in (passa_alta(60), biquad_pico(2200, -3.0, 1.0)): tr = lfilter(b, a, tr, axis=0)
    tr *= 10 ** ((Lv - 15 - lufs(tr)) / 20)
    tr = fade(tr, 0.25, 1.1)
    env = np.sqrt(np.convolve((voz ** 2).mean(axis=1), np.ones(2400) / 2400, 'same')); edb = 20 * np.log10(env + 1e-9)
    alvo = -3.0 * np.clip((edb - (-48)) / 12, 0, 1)                       # até -3 dB quando a voz fala
    g = np.empty_like(alvo); g[0] = alvo[0]; at, rl = np.exp(-1 / (0.04 * SR)), np.exp(-1 / (0.30 * SR))
    for i in range(1, len(alvo)):
        k = at if alvo[i] < g[i - 1] else rl; g[i] = k * g[i - 1] + (1 - k) * alvo[i]
    tr *= (10 ** (g / 20))[:, None]
    LOG['trilha'] = {'arquivo': _tr, 'origem': (cfg_tr or {}).get('origem'), 'licenca': (cfg_tr or {}).get('licenca')}

# ---------- efeitos. Tempo: 'ref' = quadro da referência (transições; vai ao tempo novo pelo WARP) | 'txt' = segundo da narração
# aprovada (textos; vai ao tempo novo pelo TW). (base, tempo, som, trecho do arquivo (ini, fim) s ou None, âncora 'pico'|'ini',
# dB abaixo da voz, pan -1..1). Digitação: o trecho tem o tamanho da palavra digitada (letras x passo do gerador).
import sys as _sys
_sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cc as _cc
def novo(base, t): return _cc.t_novo(t) if base == 'ref' else _cc.tw_inv(t)
def digita(t0, n, passo, desde=0.08):
    """trecho da digitação com a duração da palavra (n letras, passo em quadros) no tempo aprovado"""
    dur = n * passo / 30 + 0.04
    return (desde, desde + dur)
C1, C2, C3, C6, C7 = (_cc.cena(i) for i in (1, 2, 3, 6, 7))
n_pal1 = len(C1.get('palavra', 'Descartou')); n_l2 = len(C2.get('linha1', 'foi a que')); n_tudo = len(C7.get('palavra', 'tudo'))
n_do = len(C3.get('linha1', 'tire do').split()[-1])
EV = [
    ('ref', 6.6, 'whoosh_curto', None, 'pico', 23, 0.0),            # zoom de saída da abertura
    ('txt', 21.5 / 30, 'pop', None, 'pico', 24, 0.0),                # linha 2 da abertura ("Você")
    ('txt', 1.13, 'swish', (0.75, 1.35), 'pico', 26, 0.25),          # etiqueta amarela entrando pela direita
    ('txt', 1.77, 'digitacao', digita(1.77, n_pal1, 1.6), 'ini', 25, 0.0),   # palavra grande digitada
    ('ref', 53.3, 'whoosh_curto', None, 'pico', 23, -0.15),          # empurrão cena 1 -> 2
    ('txt', 2.74, 'digitacao', digita(2.74, n_l2, 1.2, 0.58), 'ini', 26, 0.0),  # linha 1 da cena 2
    ('txt', 3.05, 'pop', None, 'pico', 24, 0.0),                     # caixa com a palavra
    ('txt', 3.83, 'pop', None, 'pico', 24, 0.1),                     # caixa verde-água
    ('ref', 93.9, 'whoosh_transicao', (0.75, 1.9), 'pico', 23, 0.0),  # círculo cena 2 -> 3
    ('txt', 5.36, 'digitacao', digita(5.36, n_do, 1.2, 0.95), 'ini', 27, 0.0),  # última palavra da linha 1 da cena 3
    ('txt', 5.55, 'tique', None, 'pico', 27, 0.0),                   # palavra piscando
    ('ref', 120.4, 'whoosh_curto', None, 'pico', 24, 0.0),           # cena 3 -> preto
    ('txt', 6.70, 'pop', None, 'pico', 26, 0.0),                     # linha 1 da cena 4
    ('txt', 7.05, 'pop', None, 'pico', 25, 0.0),                     # linha 2 da cena 4
    ('ref', 160.6, 'whoosh_transicao', (0.75, 1.9), 'pico', 23, 0.15),  # íris
    ('txt', 8.00, 'caneta', (0.10, 0.10 + max(0.4, novo('txt', 265 / 30) - novo('txt', 240 / 30))), 'ini', 26, 0.0),  # manuscrita
    ('txt', 8.86, 'pop', None, 'pico', 25, 0.0),                     # palavra verde-água da cena 5
    ('ref', 193.1, 'whoosh_curto', None, 'pico', 25, 0.0),           # corte para a cena 6 + zoom
    ('ref', 194.0, 'brilho', (0.65, 1.80), 'ini', 27, 0.0),          # objeto aparecendo (sound design leve)
    ('txt', 11.05, 'tique', None, 'pico', 28, -0.1),                 # palavra grande piscando
    ('txt', 11.17, 'tique', None, 'pico', 29, 0.1),
    ('ref', 233.2, 'whoosh_transicao', (0.75, 1.9), 'pico', 23, 0.0),  # chicote para a cena 7
    ('txt', 13.05, 'digitacao', digita(13.05, n_tudo, 1.8, 1.12), 'ini', 25, 0.0),  # palavra final digitada
    ('txt', 13.13, 'swish', (0.85, 1.30), 'pico', 27, 0.0),          # sublinhado
    ('txt', 13.25, 'brilho', (0.75, 1.60), 'pico', 28, 0.0),         # brilho leve na palavra final
]
# cena 6: um toque curtinho por palavra que entra (no tempo da fala nova)
_off = [1.10, 0.30, 0.62, 0.20, 1.00, 0.45]
for i, tp in enumerate(_cc.TEMPO.get('c6_palavras') or [10.03, 10.38, 10.57, 10.80, 11.00, 11.16]):
    o = _off[i % len(_off)]; EV.append(('txt', tp - 0.01, 'digitacao', (o, o + 0.12), 'ini', 29, 0.0))


def fonte(nome):
    """(arquivo, config) do efeito; arquivo None se omitido no mapa ou ausente"""
    cfg = (MAPA.get('efeitos') or {}).get(nome) if MAPA else None
    if cfg is not None:
        return (None if cfg.get('omitir') else caminho(cfg.get('arquivo'))), cfg
    return next((f'{A}/{nome}.{e}' for e in ('wav', 'mp3', 'm4a') if os.path.exists(f'{A}/{nome}.{e}')), None), {}


def omitir(nome, motivo, t=None):
    LOG['omitidos'].append({'efeito': nome, 'tempo_s': None if t is None else round(t, 3), 'motivo': motivo})


# confere todas as fontes antes de mixar
cache, problemas = {}, []
for nome in sorted({e[2] for e in EV}):
    arq, cfg = fonte(nome)
    if cfg.get('omitir'):
        continue
    if not arq:
        problemas.append(f'{nome}: arquivo não encontrado'); continue
    try:
        x = le(arq)
        if not np.isfinite(lufs_mom(x)): raise ValueError(f'em silêncio: {arq}')
        cache[nome] = (x, cfg, arq)
    except (OSError, ValueError) as e:
        problemas.append(f'{nome}: {e}')
if problemas and not args.permitir_sfx_ausente:
    sys.exit('efeitos com problema (ponha o arquivo no sfx_fontes.json, ou use --permitir-sfx-ausente para omitir e registrar):\n  '
             + '\n  '.join(problemas))
LOG['avisos'] += problemas

sfx = np.zeros((N, 2))
for base, t, nome, trecho, ancora, rel, pan in EV:
    t = novo(base, t)
    arq, cfg = fonte(nome)
    if cfg.get('omitir'):
        omitir(nome, f'omitido no mapa: {cfg.get("motivo", "sem motivo registrado")}', t); continue
    if nome not in cache:
        omitir(nome, 'arquivo ausente ou inválido', t); continue
    x, cfg, arq = cache[nome]
    dur_x = len(x) / SR; modo = cfg.get('trecho', 'evento')
    if isinstance(modo, (list, tuple)) and len(modo) == 2:
        ini, fim = float(modo[0]), float(modo[1])
    elif modo == 'inteiro':
        ini, fim = 0.0, dur_x
    elif modo == 'ativo':
        a_ini, a_fim = cfg.get('ativo') or regiao_ativa(x)
        quer = (trecho[1] - trecho[0]) if trecho else (a_fim - a_ini)
        d = min(quer, a_fim - a_ini)
        folga = max(1e-3, (a_fim - a_ini) - d)
        ini = a_ini + ((trecho[0] if trecho else 0.0) % folga); fim = ini + d
    else:                                                   # "evento": a janela medida no efeito original
        ini, fim = trecho if trecho else (0.0, dur_x)
    i0, i1 = int(max(0.0, ini) * SR), int(min(fim, dur_x) * SR)
    if i1 - i0 < int(0.01 * SR):
        if not args.permitir_sfx_ausente:
            sys.exit(f'efeito {nome}: o trecho {ini:.2f}-{fim:.2f} s não cabe no arquivo ({dur_x:.2f} s): {arq}. '
                     'Ajuste "trecho" no sfx_fontes.json ou use --permitir-sfx-ausente.')
        omitir(nome, f'trecho {ini:.2f}-{fim:.2f} s fora do arquivo ({dur_x:.2f} s)', t); continue
    s = fade(x[i0:i1], 0.004, min(0.08, (i1 - i0) / SR / 4))
    lm = lufs_mom(s)
    if not np.isfinite(lm):
        if not args.permitir_sfx_ausente:
            sys.exit(f'efeito {nome}: trecho {ini:.2f}-{fim:.2f} s em silêncio ({arq})')
        omitir(nome, f'trecho {ini:.2f}-{fim:.2f} s em silêncio', t); continue
    s = s * 10 ** ((Lv - rel - lm) / 20)
    s = s * np.array([np.sqrt((1 - pan) / 2), np.sqrt((1 + pan) / 2)]) * np.sqrt(2)
    p0 = int(t * SR) - (pico_de(s) if ancora == 'pico' else 0)
    a0, b0 = max(0, p0), min(N, p0 + len(s))
    if b0 > a0: sfx[a0:b0] += s[a0 - p0:b0 - p0]
    u = LOG['efeitos_usados'].setdefault(nome, {'arquivo': arq, 'origem': cfg.get('origem'), 'licenca': cfg.get('licenca'),
                                                'trecho': modo if not isinstance(modo, tuple) else list(modo), 'eventos': 0})
    u['eventos'] += 1

# ---------- mestre
mix = voz + tr + sfx
Lm = lufs(mix)
if not np.isfinite(Lm):
    sys.exit('a mixagem saiu em silêncio')
ganho = 10 ** ((-14 - Lm) / 20); mix *= ganho
pk = np.abs(mix).max(); lim = 10 ** (-1.5 / 20)
if pk > lim:                                              # limitador suave só nos picos
    mix = np.sign(mix) * np.where(np.abs(mix) > lim * 0.8, lim * 0.8 + (lim * 0.2) * np.tanh((np.abs(mix) - lim * 0.8) / (lim * 0.2)), np.abs(mix))
if not np.isfinite(mix).all():
    sys.exit('a mixagem tem valores inválidos (NaN/inf)')
PFX = os.environ.get('SAIDA', '')
for nome, x in ((PFX + 'mix_final', mix), (PFX + 'voz', voz * ganho), (PFX + 'trilha', tr * ganho), (PFX + 'efeitos', sfx * ganho)):
    subprocess.run([FFMPEG, '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_s24le', f'{OUT}/{nome}.wav'],
                   input=x.astype(np.float32).tobytes(), check=True)


def _fmt(v): return f'{v:.1f}' if np.isfinite(v) else 'silêncio'


final = {'mix_lufs': lufs(mix), 'pico_dbfs': 20 * np.log10(np.abs(mix).max() + 1e-12), 'trilha_lufs': lufs(tr * ganho),
         'efeitos_mom_max_lufs': lufs_mom(sfx * ganho), 'voz_lufs': lufs(voz * ganho), 'ganho_db': 20 * np.log10(ganho)}
LOG['resultado'] = {k: (round(float(v), 2) if np.isfinite(v) else None) for k, v in final.items()}
with open(f'{OUT}/{PFX}mix_log.json', 'w', encoding='utf-8') as f:
    json.dump(LOG, f, ensure_ascii=False, indent=1)
print(f'mix {_fmt(final["mix_lufs"])} LUFS  pico {_fmt(final["pico_dbfs"])} dBFS  trilha {_fmt(final["trilha_lufs"])} LUFS  '
      f'efeitos (momentâneo máx) {_fmt(final["efeitos_mom_max_lufs"])} LUFS  voz {_fmt(final["voz_lufs"])} LUFS')
if LOG['omitidos']:
    print(f'omitidos: {len(LOG["omitidos"])} eventos ({", ".join(sorted({o["efeito"] for o in LOG["omitidos"]}))}) -> {OUT}/{PFX}mix_log.json')

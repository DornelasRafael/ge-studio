"""voz.py: a narração do vídeo -> assets/audio-original.m4a + refs/palavras.json + src/projeto.json (duração).

    voz.py --audio <arquivo> [--repausar]   PADRÃO no GE Studio (LOCAL_GPT): usa a narração (voz clonada no VoiceStudio,
                                            feita pelo ge-studio-ai/narrar.py) ou a gravada pelo usuário
    voz.py / voz.py --job <id>              LEGADO PAGO (Higgsfield/ElevenLabs): bloqueado pela trava tools/local/politica.py;
                                            só roda com --legado-pago e autorizacao-paga.json no projeto

As palavras são alinhadas ao texto do roteiro (WhisperX, alinhamento forçado). Na voz gerada, as pausas entre as frases viram as
da narração aprovada (refs/estilo_tempo.json: "pausas"), porque as trocas de cena do estilo acontecem nelas: a fala não é esticada,
só as frases são reposicionadas. Na narração pronta (--audio) o tempo dela é mantido, a não ser com --repausar."""
import argparse, json, os, re, shutil, subprocess, sys, unicodedata, urllib.request
import numpy as np

R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
HF = shutil.which('higgsfield') or next((p for p in map(os.path.expanduser, ('~/.npm-global/bin/higgsfield', '~/.local/bin/higgsfield', '~/.local/bin/higgsfield.exe', '/opt/homebrew/bin/higgsfield', '/usr/local/bin/higgsfield')) if os.path.exists(p)), 'higgsfield')
PY = os.environ.get('MOTION_EDIT_PY') or next((p for p in map(os.path.expanduser, ('~/.motion-edit-yt/venv/bin/python', '~/.motion-edit-yt/venv/Scripts/python.exe')) if os.path.exists(p)), sys.executable)
ALINHAR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'alinhar_palavras.py')
SR = 48000
ap = argparse.ArgumentParser()
ap.add_argument('--audio'); ap.add_argument('--repausar', action='store_true')
ap.add_argument('--job', help='LEGADO PAGO: reaproveita uma narração já gerada na Higgsfield (id do job)')
ap.add_argument('--legado-pago', action='store_true', help='modo legado pago (exige autorizacao-paga.json no projeto)')
a = ap.parse_args()
if not a.audio:                                   # trava LOCAL_GPT: antes de qualquer chamada externa
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import politica
    politica.exigir('voz.py --job' if a.job else 'voz.py (gerar narração)', R, liberado=a.legado_pago)
rot = json.load(open(f'{R}/roteiro.json')); est = json.load(open(f'{R}/refs/estilo_tempo.json'))
V = os.path.join(R, 'hf', 'voz'); os.makedirs(V, exist_ok=True)
texto = ' '.join(f.strip() for f in rot['frases'])
open(f'{V}/roteiro.txt', 'w').write(texto)

# ---------- 1. a narração bruta
def resultado(job):
    """link do áudio GERADO (o job também traz a prévia da voz, que não serve)"""
    u = job.get('result_url') or (job.get('results') or {}).get('rawUrl')
    if not u:
        us = [x for x in re.findall(r'https://[^"\s]+\.(?:mp3|wav|m4a)', json.dumps(job)) if str(job.get('id')) in x]
        u = us[0] if us else None
    if not u: sys.exit('o job não trouxe o link do áudio gerado')
    return u


if a.audio:
    bruta = os.path.abspath(os.path.expanduser(a.audio)); repausar = a.repausar
elif a.job:
    job = json.loads(subprocess.run([HF, 'generate', 'get', a.job, '--json'], capture_output=True, text=True, check=True).stdout)
    job = job[0] if isinstance(job, list) else job; url = resultado(job)
    bruta = f'{V}/narracao_bruta.' + url.rsplit('.', 1)[-1]; urllib.request.urlretrieve(url, bruta); repausar = True
    print('narração reaproveitada:', bruta)
else:
    voz = rot.get('voz') or {}
    modelo = voz.get('modelo', 'elevenlabs_v4'); vid = voz.get('voice_id', 'dc382508-c8bd-443c-8cb2-46e57b8d2e6f')
    dj = f'{V}/dialogo.json'
    json.dump([{'text': texto, 'voice_type': voz.get('voice_type', 'preset'), 'voice_id': vid}], open(dj, 'w'), ensure_ascii=False)
    print(f'gerando a narração na Higgsfield ({modelo}, voz {voz.get("nome", vid)})...', flush=True)
    r = subprocess.run([HF, 'generate', 'create', modelo, '--dialogue', f'@{dj}', '--wait', '--wait-timeout', '10m', '--json'],
                       capture_output=True, text=True)
    if r.returncode != 0: sys.exit(f'a Higgsfield recusou: {(r.stderr or r.stdout)[-600:]}')
    job = json.loads(r.stdout); job = job[0] if isinstance(job, list) else job
    url = resultado(job)
    bruta = f'{V}/narracao_bruta.' + url.rsplit('.', 1)[-1]
    urllib.request.urlretrieve(url, bruta)
    json.dump({'id': job.get('id'), 'modelo': modelo, 'voz': voz, 'url': url}, open(f'{V}/job.json', 'w'), ensure_ascii=False, indent=1)
    repausar = True
    print('narração gerada:', bruta, '(job', job.get('id'), ')')

# ---------- 2. palavras alinhadas ao texto do roteiro
pj = f'{V}/palavras_brutas.json'
subprocess.run([PY, ALINHAR, bruta, pj, '--texto', f'{V}/roteiro.txt'], check=True)
pal = json.load(open(pj))


def norm(s):
    s = unicodedata.normalize('NFKD', s.lower()); s = ''.join(c for c in s if not unicodedata.combining(c))
    return re.sub(r'[^a-z0-9]', '', s)


cont = [len([w for w in re.findall(r"[\w'’-]+", f) if norm(w)]) for f in rot['frases']]
if sum(cont) != len(pal): sys.exit(f'o alinhador devolveu {len(pal)} palavras e o roteiro tem {sum(cont)}')
grupos, i = [], 0
for n in cont: grupos.append(pal[i:i + n]); i += n

raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', bruta, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
x = np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64)
mono = x.mean(axis=1)
env = np.sqrt(np.convolve(mono ** 2, np.ones(480) / 480, 'same')); edb = 20 * np.log10(env + 1e-9)
fim_fala = (np.nonzero(edb > edb.max() - 35)[0][-1]) / SR          # o alinhador estica a última palavra até o fim do arquivo

# ---------- 3. frases reposicionadas com as pausas da narração aprovada
PRE, POS = 0.06, 0.12
if repausar:
    pausas = est['pausas']; t_cab = est['entrada']
    segs = []
    for k, g in enumerate(grupos):
        ini = max(0.0, g[0]['t'] - PRE)
        fim = (fim_fala if k == len(grupos) - 1 else g[-1]['e']) + POS
        if k + 1 < len(grupos): fim = min(fim, grupos[k + 1][0]['t'] - 0.02)
        segs.append((ini, fim))
    lugar = [t_cab - PRE]
    for k in range(1, len(grupos)):
        fala_fim = (grupos[k - 1][-1]['e'] - segs[k - 1][0]) + lugar[k - 1]
        lugar.append(fala_fim + pausas[k - 1] - PRE)
    fim_ult = (fim_fala - segs[-1][0]) + lugar[-1]
    dur = round(fim_ult + est['cauda'], 3)
    out = np.zeros((int(dur * SR) + 1, 2))
    novas = []
    for k, (g, (ini, fim)) in enumerate(zip(grupos, segs)):
        s = x[int(ini * SR):int(min(fim, len(x) / SR) * SR)].copy()
        n0, n1 = int(0.008 * SR), int(0.04 * SR); s[:n0] *= np.linspace(0, 1, n0)[:, None]; s[-n1:] *= np.linspace(1, 0, n1)[:, None]
        p0 = int(round(lugar[k] * SR)); out[p0:p0 + len(s)] += s[:len(out) - p0]
        d = lugar[k] - ini
        novas += [{'w': w['w'], 't': round(w['t'] + d, 3), 'e': round(min(w['e'], fim_fala if k == len(grupos) - 1 else w['e']) + d, 3)} for w in g]
else:
    out = x; dur = round(len(x) / SR, 3)
    novas = [{'w': w['w'], 't': w['t'], 'e': w['e']} for w in pal]

# ---------- 4. gravar
wav = f'{V}/narracao.wav'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_s24le', wav],
               input=out.astype(np.float32).tobytes(), check=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', wav, '-c:a', 'aac', '-b:a', '256k', f'{R}/assets/audio-original.m4a'], check=True)
json.dump(novas, open(f'{R}/refs/palavras.json', 'w'), ensure_ascii=False, indent=1)
pp = f'{R}/src/projeto.json'; pj_ = json.load(open(pp)); pj_['duracao'] = dur; json.dump(pj_, open(pp, 'w'))
k0 = 0
for k, n in enumerate(cont):
    g = novas[k0:k0 + n]; k0 += n
    print(f'frase {k + 1}: {g[0]["t"]:5.2f}-{g[-1]["e"]:5.2f}s  {rot["frases"][k]}')
print(f'narração: {dur:.2f} s -> assets/audio-original.m4a, refs/palavras.json, src/projeto.json')

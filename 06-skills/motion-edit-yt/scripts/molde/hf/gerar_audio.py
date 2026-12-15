"""gerar_audio.py: LEGADO PAGO. Trilha e efeitos sonoros do vídeo, criados na Higgsfield (CLI `higgsfield`), em paralelo.
Trilha: ElevenLabs Music v2.5 (instrumental, duração do vídeo + 2 s). Efeitos: Seed Audio 1.0 (WAV 48 kHz).
Resultado em hf/audio/<nome>.<ext> e hf/audio/jobs_audio.json (id do job, modelo, prompt, link) para mostrar as gerações.
    gerar_audio.py [nome ...] --legado-pago   (sem nomes: tudo; o prompt da trilha pode vir de roteiro.json: "trilha")
No GE Studio (LOCAL_GPT) trilha e efeitos vêm da biblioteca local (hf/audio/sfx_fontes.json, ver mixar_audio.py); este script
fica bloqueado pela trava tools/local/politica.py sem autorização registrada no projeto."""
import json, os, re, subprocess, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor

AQUI = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(AQUI)
sys.path.insert(0, os.path.join(R, 'tools', 'local'))
import politica
politica.exigir('hf/gerar_audio.py', R)                    # trava LOCAL_GPT: antes de qualquer chamada externa
OUT = f'{AQUI}/audio'; os.makedirs(OUT, exist_ok=True)
import shutil
HF = shutil.which('higgsfield') or next((p for p in map(os.path.expanduser, ('~/.npm-global/bin/higgsfield', '~/.local/bin/higgsfield', '~/.local/bin/higgsfield.exe', '/opt/homebrew/bin/higgsfield', '/usr/local/bin/higgsfield')) if os.path.exists(p)), 'higgsfield')
DUR = json.load(open(f'{R}/src/projeto.json'))['duracao']
ROT = json.load(open(f'{R}/roteiro.json')) if os.path.exists(f'{R}/roteiro.json') else {}
NADA = ' No music, no voice, no speech.'
TRILHA = ROT.get('trilha') or ('Minimal inspirational tech underscore for a short motivational video. Soft felt piano motif, warm airy pads, '
                              'gentle pulsing synth arpeggio, light clean percussion, hopeful and uplifting, modern and clean like a product '
                              'keynote, steady 100 BPM, subtle build toward the end, smooth ending, no vocals, no drops, no loud hits.')
PEDIDOS = {
    'trilha': ('elevenlabs_music_v2_5', TRILHA, {'duration': round(DUR + 2), 'force_instrumental': 'true'}),
    'whoosh_curto': ('seed_audio', 'A single very soft, subtle air whoosh, short and smooth, a gentle swish of air passing by, clean, '
                     'no impact, about half a second long.' + NADA, None),
    'whoosh_transicao': ('seed_audio', 'A soft, smooth cinematic whoosh transition, airy and gentle, rising and falling over about one '
                         'second, clean, no impact, no boom.' + NADA, None),
    'digitacao': ('seed_audio', 'Very soft, subtle typing on a modern laptop keyboard, quick light key taps, quiet and close, clean '
                  'studio recording, about one and a half seconds.' + NADA, None),
    'pop': ('seed_audio', 'A single soft, subtle UI pop, a gentle bubble-like pop, short and clean, quiet.' + NADA, None),
    'tique': ('seed_audio', 'A single tiny soft click, a minimal UI tick sound, very short and clean.' + NADA, None),
    'caneta': ('seed_audio', 'Soft pencil writing on paper, a short gentle handwriting scribble, quiet and close, about one second.' + NADA, None),
    'swish': ('seed_audio', 'A quick soft swish, a light fast movement of air like a card sliding in, subtle and clean, very short.' + NADA, None),
    'brilho': ('seed_audio', 'A very soft airy shimmer, subtle gentle sparkle sound design, short and delicate, quiet.' + NADA, None),
}


def url_de(job):
    u = job.get('result_url') or (job.get('results') or {}).get('rawUrl')
    if u: return u
    us = [x for x in re.findall(r'https://[^"\s]+\.(?:wav|mp3|ogg|opus|m4a|flac)', json.dumps(job)) if str(job.get('id')) in x]
    return us[0] if us else None


def gera(nome):
    modelo, prompt, extra = PEDIDOS[nome]
    cmd = [HF, 'generate', 'create', modelo, '--prompt', prompt, '--wait', '--wait-timeout', '15m', '--json']
    for k, v in (extra or {}).items(): cmd += [f'--{k}', str(v)]
    if modelo == 'seed_audio': cmd += ['--format', 'wav', '--sample_rate', '48000']
    for tentativa in range(4):
        r = subprocess.run(cmd, capture_output=True, text=True)
        try: obj = json.loads(r.stdout.strip())
        except Exception: obj = None
        if obj is None or r.returncode != 0:
            err = (r.stderr or r.stdout)[-400:]
            if '429' in err or 'rate' in err.lower(): time.sleep(20 * (tentativa + 1)); continue
            return nome, {'erro': err}
        job = obj[0] if isinstance(obj, list) else obj
        url = url_de(job)
        if not url: return nome, {'erro': 'sem link do resultado', 'job': job.get('id')}
        ext = re.search(r'\.(wav|mp3|ogg|opus|m4a|flac)', url).group(1)
        dest = f'{OUT}/{nome}.{ext}'; urllib.request.urlretrieve(url, dest)
        return nome, {'id': job.get('id'), 'modelo': modelo, 'prompt': prompt, 'url': url, 'arquivo': dest}
    return nome, {'erro': 'limite de pedidos'}


nomes = sys.argv[1:] or list(PEDIDOS)
res_path = f'{OUT}/jobs_audio.json'
res = json.load(open(res_path)) if os.path.exists(res_path) else {}
with ThreadPoolExecutor(max_workers=10) as ex:
    for nome, info in ex.map(gera, nomes):
        res[nome] = info
        print(nome, '->', info.get('arquivo') or info.get('erro'), flush=True)
json.dump(res, open(res_path, 'w'), ensure_ascii=False, indent=1)

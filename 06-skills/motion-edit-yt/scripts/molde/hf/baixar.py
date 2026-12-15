"""baixar.py [chave ...] --legado-pago: LEGADO PAGO. Espera os jobs da Higgsfield (jobs.json) e baixa o resultado em
out/<chave>.png (ou .mp4/.glb). Bloqueado pela trava tools/local/politica.py sem autorização registrada no projeto."""
import json, os, subprocess, sys, urllib.request, concurrent.futures as cf
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(AQUI), 'tools', 'local'))
import politica
politica.exigir('hf/baixar.py', os.path.dirname(AQUI))      # trava LOCAL_GPT: antes de qualquer chamada externa
import shutil
HF = shutil.which('higgsfield') or next((p for p in map(os.path.expanduser, ('~/.npm-global/bin/higgsfield', '~/.local/bin/higgsfield', '~/.local/bin/higgsfield.exe', '/opt/homebrew/bin/higgsfield', '/usr/local/bin/higgsfield')) if os.path.exists(p)), 'higgsfield')
os.makedirs(f'{AQUI}/out', exist_ok=True)
jobs = json.load(open(f'{AQUI}/jobs.json'))


def um(k):
    jid = jobs[k]
    r = subprocess.run([HF, 'generate', 'wait', jid, '--timeout', '20m', '--json'], capture_output=True, text=True)
    try:
        d = json.loads(r.stdout)
    except Exception:
        return k, 'ERRO ' + (r.stdout + r.stderr)[-400:]
    d = d[0] if isinstance(d, list) else d
    st = d.get('status')
    url = d.get('result_url') or ((d.get('results') or [{}])[0].get('url') if d.get('results') else None)
    if not url:
        return k, f'sem url (status {st}): ' + json.dumps(d)[:400]
    ext = os.path.splitext(url.split('?')[0])[1] or '.png'
    dst = f'{AQUI}/out/{k}{ext}'
    urllib.request.urlretrieve(url, dst)
    return k, f'{st} -> {dst}'


ks = sys.argv[1:] or list(jobs)
with cf.ThreadPoolExecutor(8) as ex:
    for k, msg in ex.map(um, ks):
        print(k, msg, flush=True)

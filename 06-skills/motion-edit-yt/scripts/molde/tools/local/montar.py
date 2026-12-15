"""montar.py: do roteiro e da narração às cenas prontas para o render (Motion Edit YT).
Ordem: tempo.py (mapas de tempo) -> ref_esticada.py (referência no tempo novo, para as folhas) -> gen_n01..07 (cenas) -> build.py
-> hyperframes lint. Rode depois de voz.py (narração + palavras) e, se houver fotos novas, de imagens.py."""
import os, shutil, subprocess, sys

R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
PY = os.environ.get('MOTION_EDIT_PY') or next((p for p in map(os.path.expanduser, ('~/.motion-edit-yt/venv/bin/python', '~/.motion-edit-yt/venv/Scripts/python.exe')) if os.path.exists(p)), sys.executable)
NPX = shutil.which('npx') or 'npx'   # no Windows o npx é npx.cmd e só é achado pelo which
L = os.path.join(R, 'tools', 'local')


def roda(*cmd, quieto=False):
    r = subprocess.run(cmd, cwd=R, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stdout[-1500:], r.stderr[-1500:]); sys.exit(f'falhou: {" ".join(cmd[-2:])}')
    if not quieto: print(r.stdout.strip().splitlines()[-1] if r.stdout.strip() else 'ok')


for k in ('palavras.json',):
    if not os.path.exists(f'{R}/refs/{k}'): sys.exit('falta refs/palavras.json: rode tools/local/voz.py antes')
roda(PY, f'{L}/tempo.py')
roda(PY, f'{L}/ref_esticada.py')
for n in range(1, 8): roda(PY, f'{L}/gen_n0{n}.py', quieto=True)
roda(PY, 'tools/build.py')
r = subprocess.run([NPX, '--yes', 'hyperframes@0.9.27', 'lint'], cwd=R, capture_output=True, text=True)
print((r.stdout.strip().splitlines() or ['lint ?'])[-1])
print('cenas prontas: confira com ./tools/snap.sh <nome> <quadros> e renderize com ./tools/render_final.sh v1')

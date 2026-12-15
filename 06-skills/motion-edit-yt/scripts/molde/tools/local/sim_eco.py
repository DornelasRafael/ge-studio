"""sim_eco.py <nome> <q1,q2,...> <atras> <peso_antigo> [largura=220]
Simula o rastro (obturador largo, com peso maior no presente) que o original tem na entrada: amostras de q-atras até q+0,25
quadro, a cada 1/8 de quadro, com peso linear de <peso_antigo> (a mais antiga) até 1 (a mais nova). Mostra 180° | rastro | original."""
import os, sys, glob, re, shutil, subprocess
import numpy as np
from PIL import Image, ImageDraw

R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
nome = sys.argv[1]; qs = [int(v) for v in sys.argv[2].split(',')]
atras = float(sys.argv[3]); p0 = float(sys.argv[4]); LW = int(sys.argv[5]) if len(sys.argv) > 5 else 220
out = f'{R}/work/sim/{nome}'; os.makedirs(out, exist_ok=True)
ks = list(range(-int(round(atras * 8)), 3))                     # em oitavos de quadro
subprocess.run([sys.executable, 'tools/build.py'], cwd=R, check=True, stdout=subprocess.DEVNULL)
ts = [q / 30 + k / 240 for q in qs for k in ks]
cap = f'{out}/cap'; os.makedirs(cap, exist_ok=True)
for f in glob.glob(f'{cap}/*'): os.remove(f)
r = subprocess.run([shutil.which('npx') or 'npx', '--yes', 'hyperframes@0.9.27', 'snapshot', '--at', ','.join(f'{max(0, t):.5f}' for t in ts), '--no-end', '-o', cap],
                   cwd=R, capture_output=True, text=True)
fr = sorted(glob.glob(f'{cap}/frame-*.png'), key=lambda p: int(re.search(r'frame-(\d+)', p).group(1)))
if len(fr) != len(ts):
    print(r.stdout[-2000:], r.stderr[-2000:]); sys.exit(f'capturas {len(fr)} != {len(ts)}')
wa = {-2: 0.5, -1: 1, 0: 1, 1: 1, 2: 0.5}
wb = {k: p0 + (1 - p0) * (k - ks[0]) / (ks[-1] - ks[0]) for k in ks}
linhas = []
for i, q in enumerate(qs):
    A = B = None; sa = sb = 0
    for k, p in zip(ks, fr[i * len(ks):(i + 1) * len(ks)]):
        a = np.asarray(Image.open(p).convert('RGB'), dtype=np.float32)
        if k in wa: A = a * wa[k] if A is None else A + a * wa[k]; sa += wa[k]
        B = a * wb[k] if B is None else B + a * wb[k]; sb += wb[k]
    ia = Image.fromarray((A / sa).clip(0, 255).astype(np.uint8)); ib = Image.fromarray((B / sb).clip(0, 255).astype(np.uint8))
    ib.save(f'{out}/eco_{q}.png')
    ref = f'{out}/ref_{q}.png'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{R}/refs/referencia.mp4', '-vf',
                    f"select='eq(n,{q})',scale=in_color_matrix=bt709:out_color_matrix=bt601:out_range=full", '-frames:v', '1', ref], check=True)
    h = int(LW * ia.height / ia.width)
    ims = [ia.resize((LW, h), Image.LANCZOS), ib.resize((LW, h), Image.LANCZOS), Image.open(ref).convert('RGB').resize((LW, h), Image.LANCZOS)]
    par = Image.new('RGB', (3 * LW + 8, h + 18), (90, 90, 90))
    for j, im in enumerate(ims): par.paste(im, (j * (LW + 4), 18))
    ImageDraw.Draw(par).text((4, 3), f'q{q}  180 | rastro | original', fill=(255, 60, 60))
    linhas.append(par)
cols = 3; W0, H0 = linhas[0].size
folha = Image.new('RGB', (cols * (W0 + 6), ((len(linhas) + cols - 1) // cols) * (H0 + 6)), (60, 60, 60))
for i, im in enumerate(linhas): folha.paste(im, ((i % cols) * (W0 + 6), (i // cols) * (H0 + 6)))
folha.save(f'{R}/work/sim/{nome}.jpg', quality=88)
print(f'work/sim/{nome}.jpg', folha.size)

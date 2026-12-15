"""sim_borrao.py <nome> <q1,q2,...> [amostras=8] [largura=240]
Simula o desfoque de movimento do render final sem renderizar o filme: captura N instantes dentro do obturador de 180°
de cada quadro (q/30 ± 1/120 s), tira a média (como o tmix do misturar.sh) e monta a folha nosso | original.
Saída: work/sim/<nome>.jpg (e os quadros médios em work/sim/<nome>/med_<q>.png)."""
import os, sys, glob, re, shutil, subprocess
import numpy as np
from PIL import Image, ImageDraw

R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
nome = sys.argv[1]; qs = [int(v) for v in sys.argv[2].split(',')]
N = int(sys.argv[3]) if len(sys.argv) > 3 else 8
LW = int(sys.argv[4]) if len(sys.argv) > 4 else 240
out = f'{R}/work/sim/{nome}'; os.makedirs(out, exist_ok=True)
for f in glob.glob(f'{out}/*.png'): os.remove(f)

subprocess.run([sys.executable, 'tools/build.py'], cwd=R, check=True, stdout=subprocess.DEVNULL)
ts = [q / 30 + ((j + 0.5) / N - 0.5) / 60 for q in qs for j in range(N)]
cap = f'{out}/cap'; os.makedirs(cap, exist_ok=True)
r = subprocess.run([shutil.which('npx') or 'npx', '--yes', 'hyperframes@0.9.27', 'snapshot', '--at', ','.join(f'{t:.5f}' for t in ts), '--no-end', '-o', cap],
                   cwd=R, capture_output=True, text=True)
fr = sorted(glob.glob(f'{cap}/frame-*.png'), key=lambda p: int(re.search(r'frame-(\d+)', p).group(1)))
if len(fr) != len(ts):
    print(r.stdout[-2000:], r.stderr[-2000:]); sys.exit(f'capturas {len(fr)} != {len(ts)}')

linhas = []
for i, q in enumerate(qs):
    acc = None
    for p in fr[i * N:(i + 1) * N]:
        a = np.asarray(Image.open(p).convert('RGB'), dtype=np.float32)
        acc = a if acc is None else acc + a
    med = Image.fromarray((acc / N).clip(0, 255).astype(np.uint8)); med.save(f'{out}/med_{q}.png')
    ref = f'{out}/ref_{q}.png'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{R}/refs/referencia.mp4', '-vf',
                    f"select='eq(n,{q})',scale=in_color_matrix=bt709:out_color_matrix=bt601:out_range=full", '-frames:v', '1', ref], check=True)
    h = int(LW * med.height / med.width)
    a = med.resize((LW, h), Image.LANCZOS); b = Image.open(ref).convert('RGB').resize((LW, h), Image.LANCZOS)
    par = Image.new('RGB', (2 * LW + 4, h + 18), (90, 90, 90)); par.paste(a, (0, 18)); par.paste(b, (LW + 4, 18))
    ImageDraw.Draw(par).text((4, 3), f'q{q}  nosso | original', fill=(255, 60, 60))
    linhas.append(par)
cols = 4; W0, H0 = linhas[0].size
folha = Image.new('RGB', (cols * (W0 + 6), ((len(linhas) + cols - 1) // cols) * (H0 + 6)), (60, 60, 60))
for i, im in enumerate(linhas): folha.paste(im, ((i % cols) * (W0 + 6), (i // cols) * (H0 + 6)))
folha.save(f'{R}/work/sim/{nome}.jpg', quality=88)
print(f'work/sim/{nome}.jpg', folha.size)

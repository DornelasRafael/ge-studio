"""ref_esticada.py: refs/referencia.mp4 = o vídeo de estilo (refs/estilo.mp4, o exemplo da skill) esticado no tempo da fala nova
pelo WARP (work/tempo.json), um quadro de estilo por quadro novo (o mais próximo). É o lado direito das folhas (snap.sh) e da prévia.
refs/estilo_quadros.json diz o quadro da referência de cada quadro do vídeo de estilo (o exemplo tem o próprio tempo); sem ele, o
vídeo de estilo é tomado como já estando no tempo da referência."""
import json, os, subprocess, glob
import numpy as np

R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
F = f'{R}/work/estilo_f30'
if not glob.glob(f'{F}/*.jpg'):
    os.makedirs(F, exist_ok=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{R}/refs/estilo.mp4', '-vf', 'fps=30', '-q:v', '2', '-start_number', '0', f'{F}/%04d.jpg'], check=True)
nq_est = len(glob.glob(f'{F}/*.jpg'))
t = json.load(open(f'{R}/work/tempo.json'))
xs, ys = zip(*t['warp'])
_mq = f'{R}/refs/estilo_quadros.json'
mapa = json.load(open(_mq)) if os.path.exists(_mq) else None
n = int(round(t['dur'] * 30))
lista = f'{R}/work/ref_warp.txt'
with open(lista, 'w') as f:
    for q in range(n):
        r = float(np.interp(q / 30, xs, ys))                         # quadro da referência neste instante
        k = float(np.interp(r, mapa, range(len(mapa)))) if mapa else r
        k = int(min(nq_est - 1, max(0, round(k))))
        f.write(f"file '{F}/{k:04d}.jpg'\nduration {1 / 30:.6f}\n")
    f.write(f"file '{F}/{k:04d}.jpg'\n")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lista, '-vf', 'fps=30,format=yuv420p', '-c:v', 'libx264',
                '-crf', '16', '-r', '30', f'{R}/refs/referencia.mp4'], check=True)
print(f'refs/referencia.mp4: {n} quadros ({t["dur"]:.2f} s) a partir de {nq_est} quadros do estilo')

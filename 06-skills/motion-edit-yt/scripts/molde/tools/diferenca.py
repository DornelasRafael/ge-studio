"""diferenca.py <nosso.mp4> <ref.mp4> : diferença média por quadro (em 360x640, borrado de leve) e os piores trechos."""
import sys, subprocess
import numpy as np
def ler(p):
    w, h = 180, 320
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-vf', f'scale={w}:{h},gblur=sigma=1.5', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3).astype(np.float32)
a = ler(sys.argv[1]); b = ler(sys.argv[2]); n = min(len(a), len(b))
d = np.abs(a[:n] - b[:n]).mean((1, 2, 3))
print('quadros', n, 'diferença mediana', round(float(np.median(d)), 2), 'média', round(float(d.mean()), 2))
blocos = [(round(float(d[i:i+15].mean()), 1), i) for i in range(0, n, 15)]
print('por meio segundo:', ' '.join(f'{i}:{v}' for v, i in blocos))
print('piores:', sorted(blocos, reverse=True)[:12])

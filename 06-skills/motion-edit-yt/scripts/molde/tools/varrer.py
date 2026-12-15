"""varrer.py <video.mp4>: trechos VAZIOS (só fundo: desvio de luminância baixo) e PARADOS (quase nenhuma mudança
entre quadros) — o que não pode ficar no vídeo. Saída em s:qq (segundos:quadro, como o CapCut mostra)."""
import sys, subprocess
import numpy as np
W, H = 180, 320
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', sys.argv[1], '-vf', f'scale={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], capture_output=True).stdout
f = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.float32)
n = len(f); dp = f.reshape(n, -1).std(1); dif = np.r_[99, np.abs(np.diff(f, axis=0)).mean((1, 2))]
def tc(q): return f'{q // 30}:{q % 30:02d}'
def trechos(mask, minimo):
    out, i = [], 0
    while i < n:
        if mask[i]:
            j = i
            while j + 1 < n and mask[j + 1]: j += 1
            if j - i + 1 >= minimo: out.append((i, j))
            i = j + 1
        else: i += 1
    return out
lim_vazio = float(sys.argv[2]) if len(sys.argv) > 2 else 12
print('VAZIOS (desvio <', lim_vazio, '):')
for a, b in trechos(dp < lim_vazio, 3): print(f'  {tc(a)} – {tc(b)}  ({b - a + 1} quadros, desvio mín {dp[a:b+1].min():.1f})')
print('PARADOS (mudança < 0.15 por', 8, 'quadros ou mais):')
for a, b in trechos(dif < 0.15, 8): print(f'  {tc(a)} – {tc(b)}  ({b - a + 1} quadros)')

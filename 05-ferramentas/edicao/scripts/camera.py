"""camera.py: etapa câmera (zoom e acompanhamento do rosto) sobre os ORIGINAIS 4K.

  python camera.py rostos <pasta>             rosto por YuNet (local) em cada quadro de cada corte -> _CLAUDE/camera/rostos.json
  python camera.py plano <pasta> <versao>     plano_<versao>.json (cam01...) + rostos -> curva_<versao>.json, avisos e eventos de som
  python camera.py render <pasta> <versao> [--de Q --ate Q]
                                              4K -> zoom (cv2, lanczos) -> 1080x1920 lanczos -> correção leve -> intermediário
                                              sem perda _CLAUDE/camera/camera_<versao>.mkv (ou trecho de teste)

Nascido no vídeo "Tendencia Esportiva" (02/12/2026). Usa o venv %USERPROFILE%\\.motion-edit-yt\\venv (cv2, numpy).
Regras: guias/etapa-camera.md. Os originais nunca são alterados; cortes vêm de _CLAUDE/cortes.json (mesmo corte do cortes.py).
Cor: a faixa (pc/tv) de cada original é lida e normalizada; matriz bt709 explícita nas duas pontas do cano rgb24; correção leve
(a que a pessoa aprovou) depois da redução para 1080x1920, só na gravação.
"""
import json
import math
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np

FPS, W, H = 30, 1080, 1920
SW, SH = 2160, 3840            # original de pé (iPhone 4K girado)
PW, PH = 540, 960              # proxy para o detector
YUNET = Path.home() / '.motion-edit-yt' / 'modelos' / 'face_detection_yunet_2023mar.onnx'
# a mesma correção do comparativo aprovado, com as conversões de faixa/matriz escritas (só por clareza: os valores abaixo de 16
# vêm do próprio iPhone e das sombras da correção; o corte para a faixa legal fica no entrega.py)
CORRECAO = ("format=yuv444p,hqdn3d=1.2:1:2:2,scale=in_range=tv:in_color_matrix=bt709:out_range=pc,format=gbrp,"
            "curves=all='0/0 0.25/0.235 0.5/0.505 0.75/0.77 1/1',"
            "scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv444p,"
            "eq=saturation=1.03,unsharp=5:5:0.45:5:5:0")


def sondar_faixa(arq):
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=color_range,pix_fmt',
                        '-of', 'json', str(arq)], capture_output=True, text=True, check=True)
    s = json.loads(r.stdout)['streams'][0]
    return 'pc' if s.get('color_range') == 'pc' or s['pix_fmt'].startswith('yuvj') else 'tv'


def segmentos(pasta):
    pasta = Path(pasta)
    cj = json.loads((pasta / '_CLAUDE' / 'cortes.json').read_text(encoding='utf-8'))
    estado = json.loads((pasta / '_CLAUDE' / 'projeto.json').read_text(encoding='utf-8'))
    brutos = pasta / estado['brutos']
    segs, t = [], 0
    for s in cj['segmentos']:
        e, f = round(s['inicio'] * FPS), round(s['fim'] * FPS)   # igual ao cortes.py
        n = f - e
        segs.append({'seg': s['id'], 'arquivo': brutos / s['arquivo'], 'inicio': e / FPS, 'n': n, 'q0': t})
        t += n
    return segs


def decodificar(seg, largura, altura, extra=''):
    """quadros rgb24 de pé, 30 qps, corte exato; faixa normalizada e matriz bt709 explícitas"""
    faixa = sondar_faixa(seg['arquivo'])
    dur = seg['n'] / FPS
    vf = (f'fps={FPS},trim=end_frame={seg["n"]},setpts=PTS-STARTPTS,'
          f'scale={largura}:{altura}:flags=lanczos:in_range={faixa}:in_color_matrix=bt709:out_range=pc:'
          f'out_color_matrix=bt709,format=rgb24{extra}')
    cmd = ['ffmpeg', '-v', 'error', '-ss', f'{seg["inicio"]:.4f}', '-t', f'{dur + 0.2:.4f}', '-i', str(seg['arquivo']),
           '-vf', vf, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-']
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    tam = largura * altura * 3
    k = 0
    while True:
        b = p.stdout.read(tam)
        if len(b) < tam:
            break
        yield np.frombuffer(b, np.uint8).reshape(altura, largura, 3)
        k += 1
    p.wait()
    if k != seg['n']:
        sys.exit(f'{seg["arquivo"].name}: {k} quadros decodificados, esperado {seg["n"]}')


# ---------------------------------------------------------------- rostos
def rostos(pasta):
    pasta = Path(pasta)
    det = cv2.FaceDetectorYN.create(str(YUNET), '', (PW, PH), 0.6, 0.3, 50)
    saida = {}
    for seg in segmentos(pasta):
        pts, ant = [], None
        for img in decodificar(seg, PW, PH):
            _, faces = det.detect(cv2.cvtColor(img, cv2.COLOR_RGB2BGR))
            esc = None
            if faces is not None:
                cand = [f for f in faces if f[2] > PW * 0.08]          # descarta rostos pequenos (bonecos na estante)
                if ant is not None:                                    # continuidade com o quadro anterior
                    cand = [f for f in cand if math.hypot(f[4] - ant[0], f[5] - ant[1]) < PW * 0.15] or cand
                if cand:
                    f = max(cand, key=lambda f: f[2] * f[3])
                    # ponto entre os olhos, em coordenadas do original 2160x3840; largura do rosto
                    ex, ey = (f[4] + f[6]) / 2, (f[5] + f[7]) / 2
                    esc = [round(float(ex) * SW / PW, 1), round(float(ey) * SH / PH, 1), round(float(f[2]) * SW / PW, 1),
                           round(float(f[14]), 3)]
                    ant = (ex, ey)
            pts.append(esc)
        achados = sum(p is not None for p in pts)
        print(f'seg {seg["seg"]:02d} {seg["arquivo"].name}: {achados}/{len(pts)} quadros com rosto')
        saida[str(seg['seg'])] = pts
    d = pasta / '_CLAUDE' / 'camera'
    d.mkdir(exist_ok=True)
    (d / 'rostos.json').write_text(json.dumps(saida), encoding='utf-8')
    print(d / 'rostos.json')


def suavizar(pts, sigma_q):
    """preenche falhas (segura/interpola) e suaviza com gaussiana; devolve arrays x, y, largura"""
    n = len(pts)
    idx = [i for i, p in enumerate(pts) if p]
    if not idx:
        return np.full(n, SW / 2), np.full(n, SH * 0.36), np.full(n, 600.0)
    out = []
    for c in range(3):
        v = np.interp(np.arange(n), idx, [pts[i][c] for i in idx])
        r = int(sigma_q * 3)
        k = np.exp(-0.5 * (np.arange(-r, r + 1) / sigma_q) ** 2)
        k /= k.sum()
        out.append(np.convolve(np.pad(v, r, mode='edge'), k, mode='valid'))
    return out


# ---------------------------------------------------------------- plano
def curva(nome, u):
    u = min(max(u, 0.0), 1.0)
    return {
        'linear': u,
        'sine.inOut': 0.5 - 0.5 * math.cos(math.pi * u),
        'power2.out': 1 - (1 - u) ** 2,
        'power2.inOut': 2 * u * u if u < 0.5 else 1 - (-2 * u + 2) ** 2 / 2,
        'power3.out': 1 - (1 - u) ** 3,
        'power4.in': u ** 4,
        'expo.out': 1.0 if u >= 1 else 1 - 2 ** (-10 * u),
    }[nome]


def plano(pasta, versao):
    pasta = Path(pasta)
    d = pasta / '_CLAUDE' / 'camera'
    pl = json.loads((d / f'plano_{versao}.json').read_text(encoding='utf-8'))
    rs = json.loads((d / 'rostos.json').read_text(encoding='utf-8'))
    segs = segmentos(pasta)
    total = sum(s['n'] for s in segs)
    canais = ('s', 'olhos', 'x', 'dx', 'dy')
    quadros, avisos = [], []
    for seg in segs:
        ini = next(b for b in pl['segmentos'] if b['seg'] == seg['seg'])
        val = {c: ini.get(c, {'s': 1.0, 'olhos': 0.36, 'x': 0.5, 'dx': 0.0, 'dy': 0.0}[c]) for c in canais}
        movs = sorted([m for m in pl['movimentos'] if seg['q0'] <= m['q0'] < seg['q0'] + seg['n']], key=lambda m: m['q0'])
        fx, fy, fw = suavizar(rs[str(seg['seg'])], pl.get('suavizar_s', 0.6) * FPS)
        partida = {}
        for k in range(seg['n']):
            q = seg['q0'] + k
            for m in movs:
                if m['q0'] <= q <= m['q1']:
                    chave = (m['id'], m['canal'])
                    if chave not in partida:
                        partida[chave] = m.get('de', val[m['canal']])   # todo movimento parte de onde a câmera está
                    u = (q - m['q0']) / max(m['q1'] - m['q0'], 1)
                    val[m['canal']] = partida[chave] + (m['ate'] - partida[chave]) * curva(m.get('curva', 'linear'), u)
            s = max(val['s'], 1.0)
            cw, ch = SW / s, SH / s
            # o ponto dos olhos vai para (x, olhos) da tela, mais o deslocamento (px da tela)
            cx = fx[k] - (val['x'] + val['dx'] / W) * cw
            cy = fy[k] - (val['olhos'] + val['dy'] / H) * ch
            cxl, cyl = min(max(cx, 0), SW - cw), min(max(cy, 0), SH - ch)   # nunca mostrar a borda
            olhos_tela = (fy[k] - cyl) / ch
            quadros.append({'q': q, 'seg': seg['seg'], 's': round(s, 5), 'x': round(cxl, 2), 'y': round(cyl, 2),
                            'olhos_y': round(olhos_tela, 3), 'rosto_w': round(fw[k] * s * W / SW, 1)})
        # aviso: corte com pouca troca de plano
    for a, b in zip(quadros, quadros[1:]):
        if a['seg'] != b['seg']:
            dif = abs(b['s'] / a['s'] - 1)
            if dif < 0.05:
                avisos.append(f'corte no quadro {b["q"]} (seg {a["seg"]}->{b["seg"]}): troca de plano de {dif:.1%}')
        elif abs(b['s'] / a['s'] - 1) > 0.04 and not any(m['q0'] <= b['q'] <= m['q1'] and m.get('salto_ok') for m in pl['movimentos']):
            avisos.append(f'quadro {b["q"]}: salto de escala {a["s"]:.3f}->{b["s"]:.3f} no meio do take')
    for qd in quadros:
        if qd['s'] > 1.05 and not 0.28 <= qd['olhos_y'] <= 0.46:
            avisos.append(f'quadro {qd["q"]}: olhos a {qd["olhos_y"]:.0%} da altura')
    saida = {'versao': versao, 'fps': FPS, 'total': total, 'quadros': quadros, 'avisos': avisos}
    (d / f'curva_{versao}.json').write_text(json.dumps(saida), encoding='utf-8')
    eventos = [{'id': m['id'], 'q': m.get('pico', m['q0']), 'tipo': m.get('som'), 'forca': m.get('forca', 0.5), 'desc': m.get('desc', '')}
               for m in pl['movimentos'] if m.get('som')]
    (d / f'eventos_som_{versao}.json').write_text(json.dumps(eventos, ensure_ascii=False, indent=1), encoding='utf-8')
    print(f'{len(quadros)} quadros (esperado {total}); escala {min(q["s"] for q in quadros):.3f}-{max(q["s"] for q in quadros):.3f}')
    for a in sorted(set(avisos))[:40]:
        print('AVISO', a)
    print(d / f'curva_{versao}.json')


# ---------------------------------------------------------------- render
def render(pasta, versao, de=None, ate=None):
    pasta = Path(pasta)
    d = pasta / '_CLAUDE' / 'camera'
    cv = json.loads((d / f'curva_{versao}.json').read_text(encoding='utf-8'))['quadros']
    de = 0 if de is None else de
    ate = len(cv) if ate is None else ate
    teste = (de, ate) != (0, len(cv))
    saida = d / (f'teste_{versao}_{de}_{ate}.mkv' if teste else f'camera_{versao}.mkv')
    if saida.exists():
        sys.exit(f'já existe: {saida}')
    enc = subprocess.Popen(
        ['ffmpeg', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{SW}x{SH}', '-r', str(FPS), '-i', '-',
         '-vf', f'scale={W}:{H}:flags=lanczos:in_range=pc:in_color_matrix=bt709:out_range=tv:out_color_matrix=bt709,'
                f'{CORRECAO},format=yuv444p',
         '-c:v', 'libx264', '-qp', '0', '-preset', 'faster', '-pix_fmt', 'yuv444p', '-color_range', 'tv',
         '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', str(saida)],
        stdin=subprocess.PIPE)
    for seg in segmentos(pasta):
        if seg['q0'] + seg['n'] <= de or seg['q0'] >= ate:
            continue
        for k, img in enumerate(decodificar(seg, SW, SH)):
            q = seg['q0'] + k
            if not de <= q < ate:
                continue
            c = cv[q]
            s = c['s']
            if s <= 1.00001 and abs(c['x']) < 1e-3 and abs(c['y']) < 1e-3:
                out = img
            else:
                M = np.float32([[s, 0, -c['x'] * s], [0, s, -c['y'] * s]])
                out = cv2.warpAffine(img, M, (SW, SH), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
            enc.stdin.write(np.ascontiguousarray(out).tobytes())
        print(f'seg {seg["seg"]:02d} ok', flush=True)
    enc.stdin.close()
    enc.wait()
    print(saida)


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['rostos'] and len(a) == 2:
        rostos(a[1])
    elif a[:1] == ['plano'] and len(a) == 3:
        plano(a[1], a[2])
    elif a[:1] == ['render'] and len(a) in (3, 7):
        render(a[1], a[2], *( (int(a[4]), int(a[6])) if len(a) == 7 else ()))
    else:
        sys.exit(__doc__)

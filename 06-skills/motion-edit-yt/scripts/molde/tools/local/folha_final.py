"""folha_final.py <video> <saida.jpg> : folha de conferência com quadros-chave de cada frase (nosso | original no mesmo tempo)."""
import sys, subprocess, os
from PIL import Image, ImageDraw

R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
video, saida = sys.argv[1], sys.argv[2]
CHAVE = [(7, 'entrada'), (30, 'você'), (62, 'descartou'), (97, 'alguém'), (125, 'ver.'), (168, 'tire do papel'),
         (215, 'primeira versão'), (275, 'mesmo que saia torta'), (318, 'cérebro'), (340, 'pensar'), (378, 'personalidade séria'),
         (414, 'sorri · palavra final')]
LW = 200
_tp = f'{R}/work/tempo.json'
if os.path.exists(_tp):                                   # quadros-chave pelo tempo da fala nova
    import json
    T = json.load(open(_tp)); A = T['ancoras']; F = T['frases']
    def qq(t): return int(round(t * 30))
    CHAVE = [(qq(0.23), 'entrada'), (qq(A.get('c1.linha2', F[0][0] + 0.7) + 0.2), 'cena 1'), (qq(F[0][1]), 'palavra digitada'),
             (qq(A.get('c2.caixa', F[1][0] + 0.4) + 0.3), 'cena 2'), (qq(F[1][1]), 'caixa verde'), (qq(F[2][1]), 'cena 3'),
             (qq(F[3][1]), 'cena 4'), (qq(F[4][1]), 'cena 5'), (qq(F[5][0] + 0.4), 'cena 6'), (qq(F[5][1]), 'palavra piscando'),
             (qq(F[6][0] + 0.15), 'cena 7'), (qq(min(T['dur'] - 0.1, F[6][1] + 0.3)), 'palavra final')]


def quadro(p, q):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-vf', f"select='eq(n,{q})',scale={LW}:-2:in_color_matrix=bt709:out_color_matrix=bt601",
                          '-frames:v', '1', '-f', 'image2pipe', '-vcodec', 'png', '-'], capture_output=True).stdout
    from io import BytesIO
    return Image.open(BytesIO(raw)).convert('RGB')


pares = []
for q, nome in CHAVE:
    a, b = quadro(video, q), quadro(f'{R}/refs/referencia.mp4', q)
    par = Image.new('RGB', (2 * LW + 4, a.height + 18), (90, 90, 90)); par.paste(a, (0, 18)); par.paste(b, (LW + 4, 18))
    ImageDraw.Draw(par).text((4, 3), f'q{q} {nome}', fill=(255, 70, 70)); pares.append(par)
cols = 4; W0, H0 = pares[0].size
F = Image.new('RGB', (cols * (W0 + 6), ((len(pares) + cols - 1) // cols) * (H0 + 6)), (50, 50, 50))
for i, p in enumerate(pares): F.paste(p, ((i % cols) * (W0 + 6), (i // cols) * (H0 + 6)))
F.save(saida, quality=88); print(saida, F.size)

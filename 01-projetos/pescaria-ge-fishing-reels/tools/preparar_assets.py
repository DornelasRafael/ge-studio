"""preparar_assets.py: copia e prepara as imagens das cenas em assets/img/ (rodar de novo se trocar alguma imagem).

- fotos de fundo em JPG (mais leves no render);
- closes de estampa, gola e costas ampliados dos mockups originais (Lanczos + nitidez leve; desenho igual ao mockup);
- pescador com a luz do amanhecer: tom quente leve e luz de contorno do lado do sol (direita), sem mudar a estampa.
Python: %USERPROFILE%\\.motion-edit-yt\\venv\\Scripts\\python.exe tools/preparar_assets.py
"""
import os, shutil
import numpy as np
from PIL import Image, ImageFilter

P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
G, REF, OUT = os.path.join(P, 'pecas', 'gpt'), os.path.join(P, 'pecas', 'referencias'), os.path.join(P, 'assets', 'img')
os.makedirs(OUT, exist_ok=True)
CAM_A = os.path.join(REF, 'Duas camisas de pesca com tucunaré.png')          # preto -> verde, tucunaré
CAM_B = os.path.join(REF, 'Mockup de camisas de pesca sobrepostas.png')       # amarelo/preto


def jpg(src, nome, q=92):
    Image.open(src).convert('RGB').save(os.path.join(OUT, nome), quality=q, subsampling=0)


def close(src, caixa, escala, nome):
    im = Image.open(src).convert('RGBA').crop(caixa)
    im = im.resize((round(im.width * escala), round(im.height * escala)), Image.LANCZOS)
    rgb, a = im.convert('RGB'), im.getchannel('A')
    rgb = rgb.filter(ImageFilter.UnsharpMask(radius=2.2, percent=70, threshold=2))
    rgb.putalpha(a)
    rgb.save(os.path.join(OUT, nome))
    return im.size


jpg(os.path.join(G, 'c1-agua.png'), 'agua.jpg')
jpg(os.path.join(G, 'c5-rio-fundo.png'), 'rio.jpg')
jpg(os.path.join(G, 'c6-grupo-logo-oficial.png'), 'grupo.jpg')
shutil.copy2(os.path.join(G, 'c1-tucunare-limpo.png'), os.path.join(OUT, 'tucunare.png'))
shutil.copy2(CAM_A, os.path.join(OUT, 'camisa-a.png'))
shutil.copy2(CAM_B, os.path.join(OUT, 'camisa-b.png'))
shutil.copy2(r'C:\GE_Studio\02-biblioteca\marca\ge-fishing\logo\logo ge fishing.svg', os.path.join(OUT, 'logo-ge.svg'))

print('close-estampa', close(CAM_A, (630, 400, 1090, 1218), 2.6, 'close-estampa.png'))   # tucunaré das costas
print('close-gola', close(CAM_B, (360, 0, 720, 640), 3.0, 'close-gola.png'))              # gola alta e zíper (amarela)
print('costas-b', close(CAM_B, (560, 0, 1170, 1196), 1.8, 'costas-b.png'))                 # costas amarelas, "SUA LOGO" (desde o topo: sem corte reto na manga da frente)

# pescador: luz da cena (amanhecer, sol à direita)
im = Image.open(os.path.join(G, 'c5-pescador-logo-oficial.png')).convert('RGBA')
arr = np.asarray(im).astype(np.float32) / 255.0
rgb, a = arr[..., :3], arr[..., 3]
rgb = rgb * np.array([1.04, 1.0, 0.93]) * 0.97 + np.array([0.012, 0.008, 0.0])      # tom quente leve
A = Image.fromarray((a * 255).astype(np.uint8))
dentro = np.asarray(A.filter(ImageFilter.GaussianBlur(10))).astype(np.float32) / 255.0
deslocado = np.asarray(A.transform(A.size, Image.AFFINE, (1, 0, 14, 0, 1, 4)).filter(ImageFilter.GaussianBlur(6))).astype(np.float32) / 255.0
borda = np.clip(a - deslocado, 0, 1) * np.clip(a, 0, 1)                                 # contorno do lado do sol
borda = np.asarray(Image.fromarray((borda * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2.5))).astype(np.float32) / 255.0
rgb = rgb + borda[..., None] * np.array([1.0, 0.72, 0.38]) * 0.55
out = np.dstack([np.clip(rgb, 0, 1), a])
Image.fromarray((out * 255).round().astype(np.uint8), 'RGBA').save(os.path.join(OUT, 'pescador.png'))
print('ok:', sorted(os.listdir(OUT)))

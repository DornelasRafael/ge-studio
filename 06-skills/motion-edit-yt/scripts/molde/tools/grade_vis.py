"""grade_vis.py <q> <x0,y0,x1,y1> <saida.png> [zoom=2] [passo=20]: recorte ampliado com régua (coordenadas 720) para escolher caixas à mão."""
import sys, os
from PIL import Image, ImageDraw, ImageFont
q = int(sys.argv[1]); bx = tuple(int(v) for v in sys.argv[2].split(',')); out = sys.argv[3]
Z = float(sys.argv[4]) if len(sys.argv) > 4 else 2; passo = int(sys.argv[5]) if len(sys.argv) > 5 else 20
d = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'work', 'f30')
im = Image.open(f'{d}/{q:04d}.jpg').convert('RGB').crop(bx); im = im.resize((round(im.width * Z), round(im.height * Z)), Image.LANCZOS)
dr = ImageDraw.Draw(im, 'RGBA'); ft = ImageFont.truetype(next((p for p in ('/System/Library/Fonts/Helvetica.ttc', 'C:/Windows/Fonts/arial.ttf', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'fonts', 'Inter-Regular.ttf')) if os.path.exists(p)), 'Inter-Regular.ttf'), 12)
for x in range((bx[0] // passo + 1) * passo, bx[2], passo):
    X = (x - bx[0]) * Z; forte = x % (passo * 5) == 0
    dr.line([(X, 0), (X, im.height)], fill=(255, 0, 0, 110 if forte else 40))
    if forte: dr.text((X + 2, 2), str(x), fill=(200, 0, 0, 255), font=ft)
for y in range((bx[1] // passo + 1) * passo, bx[3], passo):
    Y = (y - bx[1]) * Z; forte = y % (passo * 5) == 0
    dr.line([(0, Y), (im.width, Y)], fill=(255, 0, 0, 110 if forte else 40))
    if forte: dr.text((2, Y + 2), str(y), fill=(200, 0, 0, 255), font=ft)
im.save(out); print(out, im.size)

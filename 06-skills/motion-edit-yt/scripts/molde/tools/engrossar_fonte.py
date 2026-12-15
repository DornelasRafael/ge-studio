"""engrossar_fonte.py <entrada.ttf> <saida.ttf> <traco_em_unidades> [nome]: recorta para latim e engrossa cada glifo com contorno arredondado (como um traço da mesma cor)."""
import sys
from fontTools.ttLib import TTFont
from fontTools import subset
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.cu2quPen import Cu2QuPen
import pathops
ent, sai, W = sys.argv[1], sys.argv[2], float(sys.argv[3]); nome = sys.argv[4] if len(sys.argv) > 4 else 'Mochiy Fat'
f = TTFont(ent)
opt = subset.Options(); opt.layout_features = ['kern', 'liga', 'ccmp', 'mark', 'mkmk']; opt.name_IDs = ['*']; opt.notdef_outline = True; opt.glyph_names = True
sub = subset.Subsetter(opt); sub.populate(unicodes=list(range(0x20, 0x7F)) + list(range(0xA0, 0x180)) + [0x2010, 0x2011, 0x2012, 0x2013, 0x2014, 0x2018, 0x2019, 0x201C, 0x201D, 0x2022, 0x2026, 0x20AC]); sub.subset(f)
gs = f.getGlyphSet(); glyf = f['glyf']; hmtx = f['hmtx']; n = 0
for g in f.getGlyphOrder():
    p = pathops.Path(); gs[g].draw(pathops.PathPen(p, glyphSet=gs))
    if not len(list(p.segments)): continue
    s = pathops.Path(p); s.stroke(W, pathops.LineCap.ROUND_CAP, pathops.LineJoin.ROUND_JOIN, 4); s.convertConicsToQuads()
    r = pathops.op(p, s, pathops.PathOp.UNION, fix_winding=True, clockwise=True)
    r.convertConicsToQuads()
    pen = TTGlyphPen(None); r.draw(Cu2QuPen(pen, 1.0, reverse_direction=False))
    novo = pen.glyph(); glyf[g] = novo; novo.recalcBounds(glyf)
    adv, _ = hmtx[g]; hmtx[g] = (adv, novo.xMin if hasattr(novo, 'xMin') else 0); n += 1
for rec in f['name'].names:
    if rec.nameID in (1, 16): rec.string = nome
    elif rec.nameID in (4,): rec.string = nome + ' Regular'
    elif rec.nameID == 6: rec.string = nome.replace(' ', '') + '-Regular'
f.save(sai); print('glifos engrossados:', n, '->', sai)

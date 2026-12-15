#!/usr/bin/env python3
"""Diz se movimentos de um personagem/arquivo servem em outro (antes de reaproveitar ou fazer retargeting).

Uso: python compat_esqueletos.py <origem.glb|fbx> <destino.glb|fbx>
Saída: veredito (direto | renomear | retarget | incompativel), sobreposição de nomes e um mapa sugerido.
"""
import json, os, re, subprocess, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from inspecionar_glb import principal  # noqa: E402


def ossos(caminho):
    if caminho.lower().endswith(".fbx"):
        r = subprocess.run([sys.executable, os.path.join(AQUI, "inspecionar_fbx.py"), caminho, "--ossos"], capture_output=True, text=True, encoding="utf-8")
        d = json.loads(r.stdout)
    else:
        d = principal(caminho, True)
    e = d["esqueleto"]
    return [l.strip() for l in e.get("hierarquia", [])], e


def norm(n):
    n = re.sub(r"^(mixamorig\d*[:_]?|armature[|_:]?|bip0?1[ _]?|def[-_])", "", n, flags=re.I)
    n = n.lower().replace(".", "_").replace(" ", "_")
    n = re.sub(r"^(left|l)_?(.+)$", r"\2_l", n) if re.match(r"^(left|l_)", n) else n
    n = re.sub(r"^(right|r)_?(.+)$", r"\2_r", n) if re.match(r"^(right|r_)", n) else n
    return n


def main():
    if len(sys.argv) < 3:
        print(__doc__); return 2
    a, ea = ossos(sys.argv[1]); b, eb = ossos(sys.argv[2])
    sa, sb = set(a), set(b)
    iguais = sa & sb
    na = {norm(x): x for x in a}; nb = {norm(x): x for x in b}
    mapa = {na[k]: nb[k] for k in na.keys() & nb.keys() if na[k] != nb[k]}
    cobre = (len(iguais) + len(mapa)) / max(len(sb), 1)
    hum_a = ea.get("humanoide_mapeado", {}); hum_b = eb.get("humanoide_mapeado", {})
    chaves = set(hum_a) & set(hum_b)
    if len(iguais) == len(sb) and len(sa) == len(sb):
        v = "direto"  # mesmo esqueleto (ex.: dois personagens com rig do Meshy)
    elif cobre >= 0.9:
        v = "renomear"  # mesmos ossos com nomes diferentes: renomearClipe(clipe, mapa)
    elif ea.get("tipo") == "humanoide" and eb.get("tipo") == "humanoide" and len(chaves) >= 8:
        v = "retarget"  # humanoides com estruturas diferentes: SkeletonUtils.retargetClip (conferir em prévia)
    else:
        v = "incompativel"
    print(json.dumps({"veredito": v, "ossos_origem": len(sa), "ossos_destino": len(sb), "nomes_iguais": len(iguais),
                      "cobertura": round(cobre, 2), "mapa_sugerido": dict(list(mapa.items())[:60]),
                      "humanoide_comum": sorted(chaves),
                      "obs": "renomear/direto supõem a mesma pose de repouso (T/A); confira 1 quadro antes de usar"}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())

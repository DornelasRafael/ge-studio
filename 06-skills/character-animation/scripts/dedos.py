"""dedos.py: cria ossos de dedos (2 por dedo) num personagem do Meshy (o rig dele só tem a mão inteira). Grátis.
Os dedos da malha já são separados; o que falta são ossos e pesos. A mão precisa estar aberta e de palma para baixo (pose T).

 fase 1  blender -b --factory-startup -noaudio --python dedos.py -- silhueta <entrada.glb> <pasta>
         -> <pasta>/mao_<Lado>.json: triângulos da mão vistos de cima (x, y do mundo) e altura média
 fase 2  <python com cv2> dedos.py achar <pasta>
         -> pontas dos dedos e vãos pelo contorno (casco convexo + defeitos de convexidade) e prévia mao_<Lado>.png
 fase 3  blender ... --python dedos.py -- aplicar <entrada.glb> <pasta> <saida.glb>
         -> ossos <Lado>Hand<Dedo>1/2 (Polegar, Indicador, Medio, Anelar, Minimo) filhos de <Lado>Hand, pesos por
            distância ao eixo de cada dedo (rampa na junta), eixo X local = dobrar o dedo. Mantém formas (piscar).
Nunca sobrescreve. Poses de mão: manifesto "poses_mao" (references/gestos-narracao.md).
"""
import sys, os, json, math

LADOS = ("Right", "Left")
DEDOS = ("Polegar", "Indicador", "Medio", "Anelar", "Minimo")
RES = 800
JANELA = 0.26


def _abrir(ent):
    import bpy
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=ent)
    arm = next(o for o in bpy.data.objects if o.type == 'ARMATURE')
    ob = next(o for o in bpy.data.objects if o.type == 'MESH')
    return bpy, arm, ob


def fase_silhueta(ent, pasta):
    bpy, arm, ob = _abrir(ent)
    os.makedirs(pasta, exist_ok=True)
    me = ob.data; M = ob.matrix_world
    me.calc_loop_triangles()
    for lado in LADOS:
        g = ob.vertex_groups[lado + "Hand"].index
        pulso = arm.matrix_world @ arm.data.bones[lado + "Hand"].head_local
        mao = {v.index for v in me.vertices if any(x.group == g and x.weight > 0.3 for x in v.groups)}
        W = {i: M @ me.vertices[i].co for i in mao}
        cx = sum(w.x for w in W.values()) / len(W); cy = sum(w.y for w in W.values()) / len(W)
        tris = [[[W[i].x, W[i].y] for i in t.vertices] for t in me.loop_triangles if all(i in mao for i in t.vertices)]
        json.dump({"pulso": list(pulso), "centro": [cx, cy], "janela": JANELA, "res": RES, "tris": tris,
                   "z_medio": sum(w.z for w in W.values()) / len(W)}, open(os.path.join(pasta, f"mao_{lado}.json"), "w"))
        print("SILHUETA", lado, len(mao), len(tris))


def fase_achar(pasta):
    import cv2
    import numpy as np
    for lado in LADOS:
        D = json.load(open(os.path.join(pasta, f"mao_{lado}.json")))
        (cx, cy), J, R = D["centro"], D["janela"], D["res"]
        px = lambda x, y: (int((x - cx) / J * R + R / 2), int(R / 2 - (y - cy) / J * R))
        mx = lambda p: [cx + (p[0] - R / 2) / R * J, cy + (R / 2 - p[1]) / R * J]
        img = np.zeros((R, R), np.uint8)
        for t in D["tris"]:
            cv2.fillPoly(img, [np.array([px(*v) for v in t], np.int32)], 255)
        img = cv2.morphologyEx(img, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
        cs, _ = cv2.findContours(img, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        c = max(cs, key=cv2.contourArea)
        P = c[:, 0, :].astype(float); n = len(P)
        pw = np.array(px(*D["pulso"][:2]), float)
        dist = np.hypot(P[:, 0] - pw[0], P[:, 1] - pw[1])
        ds = np.convolve(np.r_[dist[-7:], dist, dist[:7]], np.ones(15) / 15, "valid")   # suaviza (contorno fechado)
        # pontas = picos de distância ao pulso (dedo encostado no vizinho quase não deixa vão, mas ainda faz pico)
        jan = max(5, n // 40); picos = []
        for i in range(n):
            viz = ds[[(i + k) % n for k in range(-jan, jan + 1)]]
            if ds[i] >= viz.max() and ds[i] > 0.45 * ds.max():
                if not picos or (i - picos[-1]) % n > jan:
                    picos.append(i)
        if len(picos) < 5:
            raise SystemExit(f"{lado}: só {len(picos)} pontas de dedo achadas; confira a silhueta")
        # os 5 picos mais "salientes": maior distância menos o fundo dos dois lados
        def saliencia(k):
            i = picos[k]; a = picos[k - 1]; b = picos[(k + 1) % len(picos)]
            seg = lambda x, y: [ds[j % n] for j in range(x, y + (n if y < x else 0))]
            return ds[i] - max(min(seg(a, i)), min(seg(i, b)))
        top = sorted(sorted(range(len(picos)), key=saliencia, reverse=True)[:5])
        pontas = [picos[k] for k in top]
        # vãos = ponto mais perto do pulso entre pontas vizinhas (no lado de dentro da mão)
        def vao(a, b):
            rng = list(range(a, b)) if a < b else list(range(a, n)) + list(range(0, b))
            return min(rng, key=lambda j: ds[j])
        # o lado de fora (entre a última e a primeira ponta) passa pelo pulso: é o maior arco
        arcos = [((pontas[(k + 1) % 5] - pontas[k]) % n, k) for k in range(5)]
        fora = max(arcos)[1]
        ordem5 = [pontas[(fora + 1 + k) % 5] for k in range(5)]
        V = [P[vao(ordem5[k], ordem5[k + 1])] for k in range(4)]
        bases = []
        for k in range(5):
            if 0 < k < 4:
                b = (V[k - 1] + V[k]) / 2
            else:
                v = V[0] if k == 0 else V[3]; outro = V[1] if k == 0 else V[2]
                b = v + (v - outro) * 0.5
            bases.append(b)
        pontas = ordem5
        # polegar = o dedo cuja base fica mais perto do pulso
        ordem = list(range(5))
        pol = min(ordem, key=lambda k: math.hypot(bases[k][0] - pw[0], bases[k][1] - pw[1]))
        if pol not in (0, 4):
            raise SystemExit(f"{lado}: polegar no meio do contorno (índice {pol}); confira mao_{lado}.png")
        seq = ordem if pol == 0 else ordem[::-1]
        # mindinho (a ponta do lado oposto ao polegar): base = base do anelar deslocada como a ponta
        mi, an = (4, 3) if pol == 0 else (0, 1)
        bases[mi] = bases[an] + (P[pontas[mi]] - P[pontas[an]])
        # a junta fica para dentro da palma: recua a base 35% do comprimento visível (polegar 20%)
        for k in range(5):
            pt = P[pontas[k]].astype(float); fr = 0.2 if k == pol else 0.35
            bases[k] = bases[k] - (pt - bases[k]) * fr
        dedos = {}
        for nome, k in zip(DEDOS, seq):
            dedos[nome] = {"base": mx(bases[k]), "ponta": mx(P[pontas[k]])}
        json.dump(dedos, open(os.path.join(pasta, f"dedos_{lado}.json"), "w"), indent=1)
        prev = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
        for nome, k in zip(DEDOS, seq):
            b = tuple(int(x) for x in bases[k]); p = tuple(int(x) for x in P[pontas[k]])
            cv2.line(prev, b, p, (0, 0, 255), 3); cv2.putText(prev, nome[:3], p, cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 200, 0), 2)
        cv2.circle(prev, tuple(int(x) for x in pw), 8, (255, 0, 0), -1)
        cv2.imwrite(os.path.join(pasta, f"mao_{lado}.png"), prev)
        print("ACHADOS", lado, "polegar no índice", pol)


def fase_aplicar(ent, pasta, sai):
    if os.path.exists(sai):
        raise SystemExit(f"já existe: {sai} (nunca sobrescrevo)")
    bpy, arm, ob = _abrir(ent)
    from mathutils import Vector
    me = ob.data; M = ob.matrix_world; Ai = arm.matrix_world.inverted()
    novos = {}
    for lado in LADOS:
        D = json.load(open(os.path.join(pasta, f"mao_{lado}.json")))
        F = json.load(open(os.path.join(pasta, f"dedos_{lado}.json")))
        g = ob.vertex_groups[lado + "Hand"].index
        mao = [v.index for v in me.vertices if any(x.group == g and x.weight > 0.05 for x in v.groups)]
        W = {i: M @ me.vertices[i].co for i in mao}
        for nome, f in F.items():
            b2, p2 = Vector((*f["base"], 0)), Vector((*f["ponta"], 0))
            perto = [W[i] for i in mao if (Vector((W[i].x, W[i].y, 0)) - b2).length < 0.012]
            zb = sum(w.z for w in perto) / len(perto) if perto else D["z_medio"]
            perto = [W[i] for i in mao if (Vector((W[i].x, W[i].y, 0)) - p2).length < 0.012]
            zp = sum(w.z for w in perto) / len(perto) if perto else zb
            base, ponta = Vector((*f["base"], zb)), Vector((*f["ponta"], zp))
            ponta = ponta - (ponta - base).normalized() * 0.004     # a ponta do contorno é a pele: recua 4 mm
            meio = base + (ponta - base) * (0.55 if nome != "Polegar" else 0.5)
            novos[(lado, nome)] = (base, meio, ponta)
    # ossos
    bpy.context.view_layer.objects.active = arm; bpy.ops.object.mode_set(mode='EDIT')
    eb = arm.data.edit_bones
    for (lado, nome), (base, meio, ponta) in novos.items():
        pai = eb[lado + "Hand"]
        for k, (h, t) in enumerate(((base, meio), (meio, ponta)), 1):
            b = eb.new(f"{lado}Hand{nome}{k}"); b.head = Ai @ h; b.tail = Ai @ t; b.parent = pai
            b.use_connect = k == 2
            b.align_roll(Ai.to_3x3() @ Vector((0, 0, 1)))       # Z local = costas da mão: X local = dobrar
            pai = b
    bpy.ops.object.mode_set(mode='OBJECT')
    # pesos SÓ pela posição (a malha do Meshy tem vértices repetidos nas costuras: qualquer suavização pela malha
    # dava pesos diferentes a cópias do mesmo ponto e a pele rasgava). Cada dedo puxa o vértice com
    # (rampa ao longo do eixo, a partir da junta) x (queda com a distância ao eixo); a mão fica com o resto.
    def rampa(x, a, b):
        k = max(0.0, min(1.0, (x - a) / (b - a))); return k * k * (3 - 2 * k)
    for lado in LADOS:
        g = ob.vertex_groups[lado + "Hand"]
        grupos = {n: (ob.vertex_groups.new(name=f"{lado}Hand{n}1"), ob.vertex_groups.new(name=f"{lado}Hand{n}2")) for n in DEDOS}
        for v in me.vertices:
            wh = next((x.weight for x in v.groups if x.group == g.index), 0.0)
            if wh <= 0.02:
                continue
            w = M @ v.co; cand = []
            for n in DEDOS:
                base, meio, ponta = novos[(lado, n)]
                ax = ponta - base; L = ax.length; ax = ax / L
                t = (w - base).dot(ax); dperp = (w - (base + ax * max(0, min(L, t)))).length
                cand.append((dperp, n, t, (meio - base).length))
            cand.sort()
            # dedo mais perto do vértice (sem limite de raio: o dedo é grosso); 2º dedo só na membrana (até 2 mm de diferença)
            inf = {}
            for k, (dp, n, t, j) in enumerate(cand[:2]):
                if dp > 0.03 or (k == 1 and dp - cand[0][0] > 0.002):
                    continue
                f = rampa(t, -0.010, 0.012) * (1.0 if k == 0 else 1 - (dp - cand[0][0]) / 0.002)
                if f > 0:
                    inf[n] = (f, rampa(t, j - 0.008, j + 0.008))
            soma = sum(f for f, _ in inf.values())
            if soma <= 0:
                continue
            esc = min(1.0, soma) / soma                     # dois dedos vizinhos dividem, nunca passam de 1
            resto = wh
            for n, (f, k2) in inf.items():
                q = wh * f * esc; resto -= q
                g1, g2 = grupos[n]
                if q * (1 - k2) > 1e-4: g1.add([v.index], q * (1 - k2), 'REPLACE')
                if q * k2 > 1e-4: g2.add([v.index], q * k2, 'REPLACE')
            g.add([v.index], max(0.0, resto), 'REPLACE')
    # three.js usa no máximo 4 ossos por vértice: fica com os 4 maiores e normaliza
    for v in me.vertices:
        gs = sorted(((g.weight, g.group) for g in v.groups if g.weight > 1e-5), reverse=True)
        if len(gs) > 4:
            for _, gi in gs[4:]:
                ob.vertex_groups[gi].remove([v.index])
            tot = sum(w for w, _ in gs[:4])
            for w, gi in gs[:4]:
                ob.vertex_groups[gi].add([v.index], w / tot, 'REPLACE')
    bpy.ops.export_scene.gltf(filepath=sai, export_format='GLB', export_skins=True, export_morph=True,
                              export_morph_normal=False, export_animations=False)
    print("SALVO", sai, "ossos novos", 2 * len(novos))


if __name__ == "__main__":
    a = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    if not a:
        print(__doc__); sys.exit(1)
    {"silhueta": lambda: fase_silhueta(a[1], a[2]), "achar": lambda: fase_achar(a[1]),
     "aplicar": lambda: fase_aplicar(a[1], a[2], a[3])}[a[0]]()

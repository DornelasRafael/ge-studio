"""rosto_limpo.py: prepara um personagem do Meshy (boca pintada e escavada) para receber boca desenhada na própria pele.
Grátis. A textura original NÃO é regravada (regravar criava riscos nas emendas e o atlas do Meshy divide texels).

 fase 1  blender -b --factory-startup -noaudio --python rosto_limpo.py -- frente <entrada.glb> <pasta_trabalho> <medidas.json>
         -> fecha o buraco da boca (achata tudo na superfície do rosto),
            grava trabalho.blend, frente_cor.png (cor pura da textura vista de frente) e mascara.png (área da boca)
 fase 2  <python com cv2> rosto_limpo.py inpaint <pasta_trabalho> <rosto_pele.png>
         -> pele limpa vista de frente (inpaint da área da boca) com alfa = máscara suave: a imagem que cobre a boca antiga
 fase 3  blender ... --python rosto_limpo.py -- exportar <pasta_trabalho> <saida.glb> <medidas.json> <rosto_pele.json>
         -> GLB com 2º UV (TEXCOORD_1) = projeção de frente da janela da pele (fora da frente da cabeça = -1)
            e rosto_pele.json com o que o templates/nucleo/rosto2d.js precisa (janela e retângulo da boca nela)

medidas.json: as do rosto_formas.py + "elipse_boca": {"centro": [x, z], "raios": [rx, rz]} (área fechada e limpa)
e "boca_uv": {"centro": [x, z], "tamanho": [largura, altura]} (retângulo do desenho). Coordenadas do Blender
(frente = -Y). Nunca sobrescreve. Depois: rosto_formas.py <saida.glb> ... - piscar.
"""
import sys, os, json, math

RES = 1024          # pixels da imagem de frente
JANELA = 0.30       # metros cobertos pela imagem de frente (quadrado centrado na boca)


def normal_lisa(pts, nrm, x, z, sigma=0.03):
    """Normal (mundo) da pele num ponto (x, z) da frente: média com peso gaussiano das normais do anel de pele em volta
    da boca. Segue a curva real de bochecha e queixo (o ajuste quadrático não seguia) e muda suave (k vizinhos dava lascas)."""
    import numpy as np
    d2 = (pts[:, 0] - x) ** 2 + (pts[:, 1] - z) ** 2
    p = np.exp(-(d2 - d2.min()) / (2 * sigma * sigma))
    n = (nrm * p[:, None]).sum(0)
    return n / np.linalg.norm(n)


def fase_frente(ent, pasta, med):
    import bpy, bmesh
    import numpy as np
    from mathutils import Vector
    os.makedirs(pasta, exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=ent)
    sc = bpy.context.scene
    ob = next(o for o in sc.objects if o.type == 'MESH')
    me = ob.data; M = ob.matrix_world; Mi = M.inverted()
    gh = {ob.vertex_groups[n].index for n in ('Head', 'headfront', 'head_end') if n in ob.vertex_groups}  # ossos da cabeça
    (cx, cz), (ex, ez) = med["elipse_boca"]["centro"], med["elipse_boca"]["raios"]; fy = med.get("frente_y", -0.12)

    def peso(v):
        return sum(g.weight for g in v.groups if g.group in gh)

    W = [M @ v.co for v in me.vertices]
    r = lambda w: math.hypot((w.x - cx) / ex, (w.z - cz) / ez)
    # 1) superfície do rosto em volta da boca: y = a + b x + c z + d x² + e z² + f xz (anel 1.05–1.6, só a frente)
    # normais de antes, as lisas que vieram no GLB (média dos cantos); v.normal é a geométrica, enrugada no Meshy
    N0 = [Vector((0.0, 0.0, 0.0)) for _ in me.vertices]
    for lp, cn in zip(me.loops, me.corner_normals):
        N0[lp.vertex_index] += cn.vector
    N0 = [n.normalized() if n.length > 1e-9 else v.normal.copy() for n, v in zip(N0, me.vertices)]
    anel_i = [v.index for v, w in zip(me.vertices, W) if 1.05 < r(w) < 1.6 and peso(v) > 0.3 and w.y < fy]
    anel = [W[i] for i in anel_i]
    A = np.array([[1, w.x, w.z, w.x * w.x, w.z * w.z, w.x * w.z] for w in anel]); y = np.array([w.y for w in anel])
    # superfície: ajuste com todo o anel (o ajuste robusto jogava a superfície para trás e o queixo cobria a boca)
    coef = np.linalg.lstsq(A, y, rcond=None)[0]
    # para as NORMAIS a base do nariz atrapalha: separa os 75% de pontos mais próximos de um ajuste robusto
    usar = np.ones(len(y), bool)
    for _ in range(4):
        c_rob = np.linalg.lstsq(A[usar], y[usar], rcond=None)[0]
        res = np.abs(A @ c_rob - y); usar = res <= np.quantile(res, 0.75)
    print("AJUSTE residuo mediano mm", round(float(np.median(res[usar])) * 1000, 2), "pontos", int(usar.sum()))
    # pontos de pele que dão a normal lisa: anel sem a base do nariz (fora do ajuste) e sem a beira do lábio
    Nw = M.to_3x3().inverted().transposed()
    lisos = [(W[i].x, W[i].z, *(Nw @ N0[i]).normalized()) for i, u in zip(anel_i, usar) if u and r(W[i]) > 1.2]
    PTS = np.array([[a[0], a[1]] for a in lisos]); NRM = np.array([a[2:] for a in lisos])
    sup = lambda x, z: float(coef @ np.array([1, x, z, x * x, z * z, x * z]))
    # 2) achata tudo que está dentro da elipse (lábios, dentes, língua, paredes) na superfície; borda suave
    dentro = set(); escolhidos = []
    for v, w in zip(me.vertices, W):
        rr = r(w)
        fundo = rr < 1.35 and w.y > sup(w.x, w.z) + 0.008           # parte escavada logo fora da elipse (gengiva, céu da boca)
        if (rr < 1.05 or fundo) and w.y < 0.0:   # metade da frente; sem olhar o osso (o fundo da boca é do pescoço)
            escolhidos.append((v, w, 1.0 if (rr < 0.9 or fundo) else (1.05 - rr) / 0.15))
    # profundidade comprimida (não zerada): achatar tudo no mesmo plano deixava camadas coplanares brigando no
    # z-buffer (lascas claras/escuras de frente). Mantém a ordem de frente para trás numa lâmina fina (CAMADA),
    # com o ponto mais saliente na superfície: a pele da frente sempre ganha e as paredes ficam atrás, escondidas.
    CAMADA = 0.08
    dmin = min((w.y - sup(w.x, w.z) for _, w, _ in escolhidos), default=0.0)
    for v, w, k in escolhidos:
        s = sup(w.x, w.z); alvo_y = s + CAMADA * (w.y - s - dmin)
        alvo = w.copy(); alvo.y = w.y + (alvo_y - w.y) * k
        v.co = Mi @ alvo; dentro.add(v.index)
    # 3) NÃO apagar faces: depois de achatadas, várias faces se sobrepõem, mas a cor delas vem da posição (UV "pele"),
    #    então todas recebem a mesma pele limpa. Apagar pelas normais abriu um buraco no teste.
    me.update()
    # 3b) pesos: cada ponto achatado passa a seguir os ossos do ponto da pele (anel) mais próximo; assim as camadas
    #     sobrepostas deformam juntas (com pesos diferentes, qualquer pose as separava em manchas)
    from mathutils import kdtree
    anel_idx = [v.index for v, w in zip(me.vertices, W) if 1.05 < r(w) < 1.8 and w.y < fy and v.index not in dentro]
    kd = kdtree.KDTree(len(anel_idx))
    for k, i in enumerate(anel_idx):
        w = W[i]; kd.insert((w.x, 0.0, w.z), k)
    kd.balance()
    grupos = {g.index: g for g in ob.vertex_groups}
    for i in dentro:
        w = W[i]; _, k, _ = kd.find((w.x, 0.0, w.z)); fonte = me.vertices[anel_idx[k]]
        pesos_f = [(g.group, g.weight) for g in fonte.groups]
        for g in list(me.vertices[i].groups):
            grupos[g.group].remove([i])
        for gi, wt in pesos_f:
            grupos[gi].add([i], wt, 'REPLACE')
    me.update()
    # 4) normais: os pontos achatados recebem a normal da superfície lisa (senão a luz fica em manchas facetadas)
    ki = {}
    for v, w in zip(me.vertices, W):
        if v.index in dentro:
            ki[v.index] = 1.0   # todos: a normal antiga do lábio aponta para dentro da boca e escurece a borda
    Nl = M.to_3x3().transposed()   # mundo -> local para normais
    normais = []
    for v in me.vertices:
        n = N0[v.index].copy()
        if v.index in ki:
            w = M @ v.co
            ns = (Nl @ Vector(normal_lisa(PTS, NRM, w.x, w.z))).normalized()
            n = (n * (1 - ki[v.index]) + ns * ki[v.index]).normalized()
        normais.append(n)
    me.normals_split_custom_set_from_vertices(normais)
    tris = []
    for poly in me.polygons:
        if any(i in dentro for i in poly.vertices):
            tris.append([[(M @ me.vertices[i].co).x, (M @ me.vertices[i].co).z] for i in poly.vertices])
    json.dump(tris, open(os.path.join(pasta, "faces_achatadas.json"), "w"))
    print("FECHADA", json.dumps({"achatados": len(dentro), "anel": len(anel), "faces": len(tris)}))
    # 4) imagem de frente da cor pura (emissão = cor da textura, sem luz) e máscara da boca
    mat = me.materials[0]; nt = mat.node_tree
    bsdf = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    tex = bsdf.inputs['Base Color'].links[0].from_node
    em = nt.nodes.new('ShaderNodeEmission'); out = next(n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL')
    nt.links.new(tex.outputs['Color'], em.inputs['Color'])
    guardado = out.inputs['Surface'].links[0].from_socket
    nt.links.new(em.outputs['Emission'], out.inputs['Surface'])
    cam_d = bpy.data.cameras.new('c'); cam_d.type = 'ORTHO'; cam_d.ortho_scale = JANELA
    cam = bpy.data.objects.new('c', cam_d); sc.collection.objects.link(cam)
    cam.location = (cx, -2, cz); cam.rotation_euler = (math.radians(90), 0, 0); sc.camera = cam
    sc.render.engine = 'CYCLES'; sc.cycles.samples = 16; sc.cycles.device = 'CPU'
    sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'None'
    sc.render.resolution_x = sc.render.resolution_y = RES; sc.render.film_transparent = True
    sc.render.filepath = os.path.join(pasta, "frente_cor.png"); bpy.ops.render.render(write_still=True)
    nt.links.new(guardado, out.inputs['Surface']); nt.nodes.remove(em)
    bpy.data.objects.remove(cam)
    yy, xx = np.mgrid[0:RES, 0:RES]
    X = cx - JANELA / 2 + (xx + 0.5) / RES * JANELA; Z = cz + JANELA / 2 - (yy + 0.5) / RES * JANELA
    m = (np.hypot((X - cx) / ex, (Z - cz) / ez) < 1.08).astype(np.uint8) * 255
    import struct, zlib
    def png_cinza(caminho, a):
        h, w = a.shape; raw = b"".join(b"\x00" + a[i].tobytes() for i in range(h))
        ch = lambda t, d: struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xffffffff)
        open(caminho, "wb").write(b"\x89PNG\r\n\x1a\n" + ch(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 0, 0, 0, 0)) + ch(b"IDAT", zlib.compress(raw)) + ch(b"IEND", b""))
    png_cinza(os.path.join(pasta, "mascara.png"), m)
    json.dump({"cx": cx, "cz": cz, "janela": JANELA, "res": RES, "elipse": [ex, ez], "sup": list(map(float, coef)),
               "lisos": [list(map(float, a)) for a in lisos]},
              open(os.path.join(pasta, "frente.json"), "w"))
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(pasta, "trabalho.blend"))
    print("FRENTE ok")


def fase_inpaint(pasta, saida):
    import cv2, numpy as np
    if os.path.exists(saida):
        raise SystemExit(f"já existe: {saida} (nunca sobrescrevo)")
    im = cv2.imread(os.path.join(pasta, "frente_cor.png"), cv2.IMREAD_UNCHANGED)
    m = cv2.imread(os.path.join(pasta, "mascara.png"), cv2.IMREAD_GRAYSCALE)
    F = json.load(open(os.path.join(pasta, "frente.json"))); tris = json.load(open(os.path.join(pasta, "faces_achatadas.json")))
    J, R = F["janela"], F["res"]; x0, z1 = F["cx"] - J / 2, F["cz"] + J / 2
    for t in tris:   # toda face que foi achatada entra na área coberta pela pele limpa
        cv2.fillPoly(m, [np.array([[(x - x0) / J * R, (z1 - z) / J * R] for x, z in t], np.int32)], 255)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
    rgb = im[:, :, :3]
    m2 = cv2.dilate(m, np.ones((9, 9), np.uint8))
    limpo = cv2.inpaint(rgb, m2, 25, cv2.INPAINT_TELEA)
    borrado = cv2.GaussianBlur(limpo, (0, 0), 6)            # o inpaint deixa estrias: suaviza o miolo
    k = cv2.GaussianBlur((m2 > 0).astype(np.float32), (0, 0), 8)[:, :, None]
    final = (limpo * (1 - k * 0.7) + borrado * (k * 0.7)).astype(np.uint8)
    alfa = cv2.GaussianBlur(cv2.dilate(m, np.ones((15, 15), np.uint8)), (0, 0), 7)   # borda suave
    cv2.imwrite(saida, np.dstack([final, alfa]))
    print("INPAINT ok", saida)


def fase_exportar(pasta, sai, med, sai_json):
    import bpy
    for x in (sai, sai_json):
        if os.path.exists(x):
            raise SystemExit(f"já existe: {x} (nunca sobrescrevo)")
    bpy.ops.wm.open_mainfile(filepath=os.path.join(pasta, "trabalho.blend"))
    sc = bpy.context.scene
    F = json.load(open(os.path.join(pasta, "frente.json")))
    ob = next(o for o in sc.objects if o.type == 'MESH'); me = ob.data; M = ob.matrix_world
    gh = {ob.vertex_groups[n].index for n in ('Head', 'headfront', 'head_end') if n in ob.vertex_groups}  # ossos da cabeça
    fy = med.get("frente_y", -0.12)
    cx, cz, J = F["cx"], F["cz"], F["janela"]
    uv = me.uv_layers.new(name="pele")
    pesos = {v.index: sum(g.weight for g in v.groups if g.group in gh) for v in me.vertices}
    for poly in me.polygons:
        for li in poly.loop_indices:
            vi = me.loops[li].vertex_index; w = M @ me.vertices[vi].co
            frente = w.y < 0.0 and abs(w.x - cx) < J and abs(w.z - cz) < J   # frente, perto da janela (fora do alfa não muda nada)
            uv.data[li].uv = ((w.x - (cx - J / 2)) / J, (w.z - (cz - J / 2)) / J) if frente else (-1, -1)
    me.uv_layers.active = me.uv_layers[0]
    # normais em volta: onde a pele limpa cobre (alfa), o shader tira o relevo do normal map e usa a normal do vértice;
    # então ali a normal do vértice vai para a da superfície lisa na MESMA medida do alfa (fora do alfa nada muda:
    # o normal map do Meshy foi feito para as normais originais e, trocando-as, aparecem rugas)
    import numpy as np
    from mathutils import Vector
    png = os.path.splitext(sai_json)[0] + ".png"
    if not os.path.exists(png):
        raise SystemExit(f"falta {png} (saída da fase inpaint, com o mesmo nome do json)")
    im = bpy.data.images.load(png); iw, ih = im.size
    alfa = np.array(im.pixels[:], dtype=np.float32).reshape(ih, iw, 4)[:, :, 3]   # linha 0 = embaixo (z menor)
    lisos = np.array(F["lisos"]); PTS, NRM = lisos[:, :2], lisos[:, 2:]
    N = [Vector((0.0, 0.0, 0.0)) for _ in me.vertices]
    for lp, cn in zip(me.loops, me.corner_normals):
        N[lp.vertex_index] += cn.vector
    Nl = M.to_3x3().transposed(); mexidos = 0
    for v in me.vertices:
        n = N[v.index].normalized() if N[v.index].length > 1e-9 else v.normal.copy()
        w = M @ v.co
        u_, v_ = (w.x - (cx - J / 2)) / J, (w.z - (cz - J / 2)) / J
        if w.y < 0.0 and 0.0 <= u_ < 1.0 and 0.0 <= v_ < 1.0:
            a = float(alfa[int(v_ * ih), int(u_ * iw)])
            if a > 0.0:
                ns = (Nl @ Vector(normal_lisa(PTS, NRM, w.x, w.z))).normalized()
                n = (n * (1 - a) + ns * a).normalized(); mexidos += 1
        N[v.index] = n
    me.normals_split_custom_set_from_vertices(N)
    print("NORMAIS", mexidos)
    bpy.ops.export_scene.gltf(filepath=sai, export_format='GLB', export_skins=True, export_morph=True,
                              export_morph_normal=False, export_animations=False, export_apply=False, export_texcoords=True)
    (bx, bz), (bw, bh) = med["boca_uv"]["centro"], med["boca_uv"]["tamanho"]
    info = {"janela_m": J, "janela_centro": [cx, cz],
            "boca_na_janela": [(bx - bw / 2 - (cx - J / 2)) / J, (bz - bh / 2 - (cz - J / 2)) / J, bw / J, bh / J],
            "boca_tamanho_m": [bw, bh], "obs": "UV 2 do GLB = janela de frente; a imagem rosto_pele.png cobre a boca antiga"}
    json.dump(info, open(sai_json, "w", encoding="utf-8"), indent=1)
    print("SALVO", sai, json.dumps(info))


if __name__ == "__main__":
    a = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    if a[0] == "frente":
        fase_frente(a[1], a[2], json.load(open(a[3], encoding="utf-8")))
    elif a[0] == "inpaint":
        fase_inpaint(a[1], a[2])
    elif a[0] == "exportar":
        fase_exportar(a[1], a[2], json.load(open(a[3], encoding="utf-8")), a[4])

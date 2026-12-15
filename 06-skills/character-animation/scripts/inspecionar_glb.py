#!/usr/bin/env python3
"""Inspeciona um .glb/.gltf e imprime um resumo JSON compacto (sem carregar binário no contexto).

Uso:
  python inspecionar_glb.py <arquivo.glb> [--ossos] [--json-completo]
    --ossos          inclui a hierarquia de ossos (indentada, compacta)
    --json-completo  inclui todos os nomes de materiais/texturas (por padrão corta em 12)

Só biblioteca padrão. Converte nada, altera nada.
"""
import json, math, os, struct, sys

HUMANOIDE = {
    "quadril": ["hips", "pelvis", "hip", "root_hip"],
    "coluna": ["spine", "abdomen", "torso", "chest"],
    "pescoco": ["neck"],
    "cabeca": ["head"],
    "mandibula": ["jaw"],
    "ombro_e": ["leftshoulder", "shoulder_l", "l_shoulder", "shoulderl", "clavicle_l", "upperarm_l", "leftarm", "upperarml"],
    "ombro_d": ["rightshoulder", "shoulder_r", "r_shoulder", "shoulderr", "clavicle_r", "upperarm_r", "rightarm", "upperarmr"],
    "mao_e": ["lefthand", "hand_l", "l_hand", "handl", "wrist_l", "palm2_l", "palm_l"],
    "mao_d": ["righthand", "hand_r", "r_hand", "handr", "wrist_r", "palm2_r", "palm_r"],
    "perna_e": ["leftupleg", "thigh_l", "upperleg_l", "l_thigh", "upperlegl", "leftleg"],
    "perna_d": ["rightupleg", "thigh_r", "upperleg_r", "r_thigh", "upperlegr", "rightleg"],
    "pe_e": ["leftfoot", "foot_l", "l_foot", "footl"],
    "pe_d": ["rightfoot", "foot_r", "r_foot", "footr"],
    "olho_e": ["lefteye", "eye_l", "l_eye"],
    "olho_d": ["righteye", "eye_r", "r_eye"],
}
VISEMAS = ["aa", "ee", "ih", "oh", "ou", "pp", "ff", "th", "dd", "kk", "ch", "ss", "nn", "rr", "sil",
           "viseme", "mouthopen", "jawopen", "mouth_open", "jaw_open", "boca_aberta"]
EXPRESSOES = ["smile", "blink", "brow", "frown", "angry", "sad", "surprise", "happy", "fear", "joy", "eye", "piscar"]

CT = {5120: ("b", 1), 5121: ("B", 1), 5122: ("h", 2), 5123: ("H", 2), 5125: ("I", 4), 5126: ("f", 4)}
NC = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4, "MAT4": 16}


def carregar(caminho):
    with open(caminho, "rb") as f:
        dados = f.read()
    if dados[:4] == b"glTF":
        _, _, total = struct.unpack_from("<III", dados, 0)
        pos, js, binario = 12, None, None
        while pos < total:
            tam, tipo = struct.unpack_from("<II", dados, pos)
            pedaco = dados[pos + 8: pos + 8 + tam]
            if tipo == 0x4E4F534A:
                js = json.loads(pedaco.decode("utf-8"))
            elif tipo == 0x004E4942:
                binario = pedaco
            pos += 8 + tam
        return js, [binario]
    js = json.loads(dados.decode("utf-8"))
    base = os.path.dirname(caminho)
    bufs = []
    for b in js.get("buffers", []):
        uri = b.get("uri", "")
        if uri.startswith("data:"):
            import base64
            bufs.append(base64.b64decode(uri.split(",", 1)[1]))
        elif uri and os.path.exists(os.path.join(base, uri)):
            bufs.append(open(os.path.join(base, uri), "rb").read())
        else:
            bufs.append(None)
    return js, bufs


def ler_acessor(js, bufs, i):
    a = js["accessors"][i]
    if "bufferView" not in a:
        return None
    bv = js["bufferViews"][a["bufferView"]]
    buf = bufs[bv.get("buffer", 0)]
    if buf is None:
        return None
    fmt, tam = CT[a["componentType"]]
    n = NC[a["type"]]
    passo = bv.get("byteStride") or tam * n
    ini = bv.get("byteOffset", 0) + a.get("byteOffset", 0)
    out = []
    for k in range(a["count"]):
        out.append(struct.unpack_from("<" + fmt * n, buf, ini + k * passo))
    return out


def mat_trs(no):
    if "matrix" in no:
        m = no["matrix"]
        return [[m[c * 4 + r] for c in range(4)] for r in range(4)]
    t = no.get("translation", [0, 0, 0]); r = no.get("rotation", [0, 0, 0, 1]); s = no.get("scale", [1, 1, 1])
    x, y, z, w = r
    R = [[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
         [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
         [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]]
    return [[R[i][0] * s[0], R[i][1] * s[1], R[i][2] * s[2], t[i]] for i in range(3)] + [[0, 0, 0, 1]]


def mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(4)) for j in range(4)] for i in range(4)]


def aplica(M, p):
    return [M[i][0] * p[0] + M[i][1] * p[1] + M[i][2] * p[2] + M[i][3] for i in range(3)]


def r3(v):
    return [round(x, 3) for x in v]


def principal(caminho, com_ossos=False, completo=False):
    js, bufs = carregar(caminho)
    nos = js.get("nodes", [])
    malhas = js.get("meshes", [])
    corte = None if completo else 12

    # ---- geometria
    tri = vert = 0
    prims_skin = 0
    morph_nomes = []
    for m in malhas:
        nomes = (m.get("extras") or {}).get("targetNames") or []
        for p in m.get("primitives", []):
            at = p.get("attributes", {})
            nv = js["accessors"][at["POSITION"]]["count"] if "POSITION" in at else 0
            vert += nv
            modo = p.get("mode", 4)
            if modo == 4:
                tri += (js["accessors"][p["indices"]]["count"] if "indices" in p else nv) // 3
            if "JOINTS_0" in at and "WEIGHTS_0" in at:
                prims_skin += 1
            if p.get("targets") and not nomes:
                nomes = [f"morph_{i}" for i in range(len(p["targets"]))]
        for n in nomes:
            if n not in morph_nomes:
                morph_nomes.append(n)

    # ---- caixa (pose de repouso, aproximada) percorrendo a cena
    mn = [math.inf] * 3; mx = [-math.inf] * 3
    cena = js.get("scenes", [{}])[js.get("scene", 0)] if js.get("scenes") else {"nodes": list(range(len(nos)))}

    def visita(i, M):
        no = nos[i]
        W = mul(M, mat_trs(no))
        if "mesh" in no:
            # malha com skin: o glTF ignora a transformação do nó; usa a do esqueleto (aprox. = identidade)
            Mm = W if "skin" not in no else M
            for p in malhas[no["mesh"]].get("primitives", []):
                a = js["accessors"][p["attributes"]["POSITION"]] if "POSITION" in p.get("attributes", {}) else None
                if not a or "min" not in a:
                    continue
                for cx in (a["min"][0], a["max"][0]):
                    for cy in (a["min"][1], a["max"][1]):
                        for cz in (a["min"][2], a["max"][2]):
                            q = aplica(Mm, [cx, cy, cz])
                            for k in range(3):
                                mn[k] = min(mn[k], q[k]); mx[k] = max(mx[k], q[k])
        for c in no.get("children", []):
            visita(c, W)

    I = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
    for r in cena.get("nodes", []):
        visita(r, I)
    caixa = None
    if mn[0] != math.inf:
        tam = [mx[k] - mn[k] for k in range(3)]
        caixa = {"min": r3(mn), "max": r3(mx), "tamanho": r3(tam),
                 "altura_y": round(tam[1], 3),
                 "origem": "nos pes" if abs(mn[1]) < 0.02 * max(tam[1], 1e-6) else ("no centro" if abs(mn[1] + mx[1]) < 0.05 * max(tam[1], 1e-6) else f"y_min={round(mn[1], 3)}"),
                 "centrado_xz": abs(mn[0] + mx[0]) < 0.1 * max(tam[0], 1e-6) and abs(mn[2] + mx[2]) < 0.1 * max(tam[2], 1e-6)}
        alt = tam[1]
        caixa["escala_provavel"] = ("metros" if 0.3 < alt < 3.5 else "centimetros (x0.01)" if 30 < alt < 350 else "fora do comum")

    # ---- esqueleto
    skins = js.get("skins", [])
    juntas = sorted({j for s in skins for j in s.get("joints", [])})
    nome_no = lambda i: nos[i].get("name", f"no_{i}")
    pai = {}
    for i, no in enumerate(nos):
        for c in no.get("children", []):
            pai[c] = i
    raizes = [j for j in juntas if pai.get(j) not in juntas]
    baixo = {j: nome_no(j).lower().replace(" ", "").replace(".", "_").replace(":", "_") for j in juntas}
    achados = {}
    for chave, pistas in HUMANOIDE.items():
        for j in juntas:
            n = baixo[j]
            if any(n.endswith(p) or n == p or ("_" + p) in n or (p in n and len(p) > 4) for p in pistas):
                achados[chave] = nome_no(j); break
    tipo_rig = "nenhum"
    if juntas:
        essenciais = ["quadril", "cabeca", "mao_e", "mao_d", "pe_e", "pe_d"]
        tipo_rig = "humanoide" if sum(k in achados for k in essenciais) >= 5 else "outro"
    prefixo = None
    if juntas:
        nomes_j = [nome_no(j) for j in juntas]
        if all(n.startswith("mixamorig") for n in nomes_j):
            prefixo = "mixamorig"
    esq = {"skins": len(skins), "ossos": len(juntas), "raiz": [nome_no(r) for r in raizes][:4],
           "tipo": tipo_rig, "prefixo": prefixo, "humanoide_mapeado": achados,
           "faltando": [k for k in ["quadril", "coluna", "pescoco", "cabeca", "mao_e", "mao_d", "pe_e", "pe_d", "mandibula"] if k not in achados],
           "primitivas_com_skin": prims_skin}
    if com_ossos and juntas:
        linhas = []
        def arv(j, d):
            linhas.append("  " * d + nome_no(j))
            for c in nos[j].get("children", []):
                if c in juntas:
                    arv(c, d + 1)
        for r in raizes:
            arv(r, 0)
        esq["hierarquia"] = linhas

    # ---- animações (com detecção de deslocamento da raiz)
    quadril = None
    for j in juntas:
        if achados.get("quadril") == nome_no(j):
            quadril = j
    anims = []
    for a in js.get("animations", []):
        dur = 0.0
        canais = a.get("channels", [])
        desloc = None
        for c in canais:
            s = a["samplers"][c["sampler"]]
            acc = js["accessors"][s["input"]]
            if "max" in acc:
                dur = max(dur, acc["max"][0])
            alvo = c.get("target", {})
            if alvo.get("path") == "translation" and alvo.get("node") in (quadril, *raizes):
                v = ler_acessor(js, bufs, s["output"])
                if v and len(v) > 1:
                    dx = v[-1][0] - v[0][0]; dz = v[-1][2] - v[0][2]
                    d = math.hypot(dx, dz)
                    if desloc is None or d > desloc:
                        desloc = d
        nomes_alvo = {js["nodes"][c["target"]["node"]].get("name", "") for c in canais if "node" in c.get("target", {})}
        so_morph = all(c.get("target", {}).get("path") == "weights" for c in canais)
        anims.append({"nome": a.get("name", f"anim_{len(anims)}"), "duracao_s": round(dur, 3), "canais": len(canais),
                      **({"sai_do_lugar_m": round(desloc, 3)} if desloc and desloc > 0.05 * max((caixa or {}).get("altura_y", 1), 1e-6) else {}),
                      **({"so_expressao": True} if so_morph else {}),
                      "ossos_animados": len(nomes_alvo)})

    # ---- materiais e texturas
    mats = js.get("materials", [])
    imgs = js.get("images", [])
    tex_usos = set()
    for m in mats:
        pbr = m.get("pbrMetallicRoughness", {})
        for k, v in list(pbr.items()) + list(m.items()):
            if isinstance(v, dict) and "index" in v and k.endswith("Texture"):
                tex_usos.add(k.replace("Texture", ""))

    face = {"morphs": len(morph_nomes), "nomes": morph_nomes[:corte] if corte else morph_nomes,
            "visemas": [n for n in morph_nomes if any(v == n.lower() or n.lower().startswith("viseme") or v in n.lower() for v in VISEMAS)][:20],
            "expressoes": [n for n in morph_nomes if any(e in n.lower() for e in EXPRESSOES)][:20],
            "mandibula_osso": achados.get("mandibula")}
    face["lip_sync"] = ("visemas" if face["visemas"] else "osso_mandibula" if face["mandibula_osso"] else "sem_controle")

    out = {
        "arquivo": os.path.basename(caminho), "kb": round(os.path.getsize(caminho) / 1024),
        "gerador": js.get("asset", {}).get("generator"),
        "geometria": {"malhas": len(malhas), "triangulos": tri, "vertices": vert, "nos": len(nos)},
        "materiais": {"n": len(mats), "nomes": [m.get("name", "") for m in mats][:corte] if corte else [m.get("name", "") for m in mats]},
        "texturas": {"imagens": len(imgs), "usos": sorted(tex_usos), "tipos": sorted({i.get("mimeType", os.path.splitext(i.get("uri", ""))[1]) for i in imgs})},
        "caixa_repouso_aprox": caixa,
        "orientacao": "glTF: +Y para cima, frente do personagem normalmente +Z (conferir em prévia)",
        "esqueleto": esq,
        "animacoes": anims,
        "face": face,
        "pronto_para_animar": tipo_rig != "nenhum" and prims_skin > 0,
    }
    return out


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(2)
    r = principal(sys.argv[1], "--ossos" in sys.argv, "--json-completo" in sys.argv)
    print(json.dumps(r, ensure_ascii=False, separators=(",", ":")))

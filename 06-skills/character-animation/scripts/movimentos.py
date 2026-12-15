#!/usr/bin/env python3
"""Biblioteca universal de movimentos (catálogo JSON + consultas curtas). Nunca imprime o catálogo inteiro.

Biblioteca: %GE_STUDIO%/02-biblioteca/movimentos  (padrão C:/GE_Studio/02-biblioteca/movimentos)
  catalogo.json        um registro por movimento padronizado (id -> fonte, status, arquivo, esqueleto)
  meshy_presets.json   cache da lista de presets do Meshy (gratuita; só atualizar se faltar um id)
  clips/<esqueleto>/   arquivos de movimento já obtidos (GLB/FBX), um por id ou por lote

Comandos:
  buscar <termo...>            ids do catálogo que casam (id, categoria, descrição, palavras)
  mostrar <id>                 um registro
  status                       contagem por status/categoria (sem listar tudo)
  faltando <id,id,...>         dos ids pedidos: quais já são locais, quais custam créditos e quanto
  meshy <termo> [--n 10]       procura no cache de presets do Meshy (não chama o Meshy)
  registrar <id> --arquivo A --clipe NOME --esqueleto E [--fonte meshy_preset|text_to_motion|local|procedural] [--action_id N]
  duplicados                   mesmos action_id, mesmo arquivo+clipe ou ids repetidos
  validar                      confere se todo action_id do catálogo existe no cache do Meshy
"""
import json, os, sys

BASE = os.path.join(os.environ.get("GE_STUDIO", "C:/GE_Studio"), "02-biblioteca", "movimentos")
CAT = os.path.join(BASE, "catalogo.json")
PRE = os.path.join(BASE, "meshy_presets.json")
CUSTO_ANIMATE = 3  # créditos por ação (meshy_animate); preço oficial em https://docs.meshy.ai/en/api/pricing


def ler(p, padrao=None):
    if not os.path.exists(p):
        return padrao
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def gravar(p, d):
    tmp = p + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
    os.replace(tmp, p)


def presets():
    d = ler(PRE, {"animacoes": []})
    return {a["action_id"]: a for a in d["animacoes"]}


def curto(m):
    f = m.get("fonte", {})
    return {"id": m["id"], "cat": m.get("categoria"), "status": m.get("status"),
            "fonte": f.get("tipo"), **({"action_id": f["action_id"]} if "action_id" in f else {}),
            **({"arquivo": m["arquivo"], "clipe": m.get("clipe")} if m.get("arquivo") else {}),
            **({"obs": m["obs"]} if m.get("obs") else {})}


def main(a):
    if not a:
        print(__doc__); return 2
    cat = ler(CAT, {"movimentos": {}})
    movs = cat["movimentos"]
    cmd = a[0]
    if cmd == "buscar":
        termos = [t.lower() for t in a[1:]]
        achados = [curto(m) for m in movs.values()
                   if all(t in " ".join([m["id"], m.get("categoria", ""), m.get("descricao", ""), " ".join(m.get("palavras", []))]).lower() for t in termos)]
        print(json.dumps(achados[:25], ensure_ascii=False))
    elif cmd == "mostrar":
        print(json.dumps(movs.get(a[1]) or {"erro": "id não existe"}, ensure_ascii=False))
    elif cmd == "status":
        from collections import Counter
        print(json.dumps({"total": len(movs), "por_status": Counter(m.get("status") for m in movs.values()),
                          "por_categoria": Counter(m.get("categoria") for m in movs.values())}, ensure_ascii=False))
    elif cmd == "faltando":
        ids = [x.strip() for x in a[1].split(",") if x.strip()]
        locais, meshy, sem, rig = [], [], [], []
        for i in ids:
            m = movs.get(i)
            if not m:
                sem.append(i)
            elif m.get("status") == "local":
                locais.append(i)
            elif m.get("fonte", {}).get("tipo") == "meshy_rig_gratis":
                rig.append(i)
            elif m.get("fonte", {}).get("tipo") == "meshy_preset":
                meshy.append({"id": i, "action_id": m["fonte"]["action_id"]})
            else:
                sem.append(i)
        print(json.dumps({"ja_locais": locais, "meshy_a_obter": meshy,
                          "custo_creditos": len(meshy) * CUSTO_ANIMATE, "chamadas_meshy_animate": -(-len(meshy) // 10),
                          "gratis_no_rig": rig, "sem_preset": sem, "obs": "sem_preset: text_to_motion (10 prime / 3 swift + 3 do animate) ou procedural"}, ensure_ascii=False))
    elif cmd == "meshy":
        n = int(a[a.index("--n") + 1]) if "--n" in a else 10
        termo = a[1].lower()
        r = [{"action_id": x["action_id"], "name": x["name"], "cat": x["category"], "sub": x.get("sub_category")}
             for x in presets().values() if termo in (x["name"] + " " + x["key"]).lower()]
        print(json.dumps({"total": len(r), "itens": r[:n]}, ensure_ascii=False))
    elif cmd == "registrar":
        i = a[1]
        op = {a[k][2:]: a[k + 1] for k in range(2, len(a) - 1, 2) if a[k].startswith("--")}
        m = movs.setdefault(i, {"id": i, "categoria": op.get("categoria", "outros")})
        m.update({"status": "local", "arquivo": op["arquivo"], "clipe": op.get("clipe"), "esqueleto": op["esqueleto"]})
        if "fonte" in op:
            m.setdefault("fonte", {})["tipo"] = op["fonte"]
        if "action_id" in op:
            m.setdefault("fonte", {})["action_id"] = int(op["action_id"])
        gravar(CAT, cat)
        print(json.dumps(curto(m), ensure_ascii=False))
    elif cmd == "duplicados":
        from collections import defaultdict
        por_acao, por_arq = defaultdict(list), defaultdict(list)
        for m in movs.values():
            f = m.get("fonte", {})
            if "action_id" in f:
                por_acao[f["action_id"]].append(m["id"])
            if m.get("arquivo"):
                por_arq[(m["arquivo"], m.get("clipe"))].append(m["id"])
        print(json.dumps({"mesmo_action_id": {k: v for k, v in por_acao.items() if len(v) > 1},
                          "mesmo_arquivo_clipe": {f"{k[0]}#{k[1]}": v for k, v in por_arq.items() if len(v) > 1}}, ensure_ascii=False))
    elif cmd == "validar":
        P = presets()
        ruins = [m["id"] for m in movs.values() if m.get("fonte", {}).get("tipo") == "meshy_preset" and m["fonte"].get("action_id") not in P]
        print(json.dumps({"cache_presets": len(P), "movimentos": len(movs), "action_id_inexistente": ruins}, ensure_ascii=False))
        return 1 if ruins else 0
    else:
        print(__doc__); return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

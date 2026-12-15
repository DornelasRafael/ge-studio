#!/usr/bin/env python3
"""Registro de personagens reutilizáveis (um manifesto personagem.json por pasta). Respostas curtas.

Biblioteca: %GE_STUDIO%/02-biblioteca/personagens/<id>/  (modelo .glb, .fbx opcional, refs/, personagem.json)

Comandos:
  listar                         id, nome, status, versão, nº de movimentos e expressões
  procurar <termo>               procura em id, nome, tags e canal
  mostrar <id> [campo]           manifesto (ou só um campo)
  novo <id> --nome "..." [--canal nome] [--tags a,b]   cria pasta + manifesto vazio (não gera nada no Meshy)
  verificar <id>                 confere arquivos, inspeciona o GLB e aponta o que falta mapear
  aprovar <id>                   marca status=aprovado (a partir daí: nunca regenerar sem autorização)
"""
import json, os, re, subprocess, sys

BASE = os.path.join(os.environ.get("GE_STUDIO", "C:/GE_Studio"), "02-biblioteca", "personagens")
AQUI = os.path.dirname(os.path.abspath(__file__))
MODELO = {
    "id": "", "nome": "", "versao": "v01", "status": "rascunho", "canal": None, "tags": [],
    "modelo": None, "formato": "glb", "fbx": None, "origem": None, "licenca": None,
    "meshy": {"tarefa_modelo": None, "tarefa_rig": None, "expira_em": None},
    "escala": {"altura_unidades": None, "fator_para_metros": 1}, "orientacao": {"cima": "+Y", "frente": "+Z"},
    "origem_pivo": None, "rig": {"tipo": None, "fonte": None, "osso_raiz": "Hips", "ossos": 0, "mandibula": None},
    "osso_raiz": "Hips", "esqueleto": None, "movimentos": {}, "expressoes": {}, "fala": None,
    "texturas": None, "restricoes": [], "referencias_visuais": [],
}


def man(i):
    p = os.path.join(BASE, i, "personagem.json")
    return (json.load(open(p, encoding="utf-8")), p) if os.path.exists(p) else (None, p)


def gravar(p, d):
    with open(p + ".tmp", "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
    os.replace(p + ".tmp", p)


def todos():
    if not os.path.isdir(BASE):
        return []
    return [m for m in (man(d)[0] for d in sorted(os.listdir(BASE))) if m]


def resumo(m):
    return {"id": m["id"], "nome": m.get("nome"), "status": m.get("status"), "versao": m.get("versao"), "canal": m.get("canal"),
            "movimentos": len(m.get("movimentos", {})), "expressoes": len(m.get("expressoes", {})), "modelo": m.get("modelo")}


def main(a):
    if not a:
        print(__doc__); return 2
    c = a[0]
    if c == "listar":
        print(json.dumps([resumo(m) for m in todos()], ensure_ascii=False))
    elif c == "procurar":
        t = a[1].lower()
        print(json.dumps([resumo(m) for m in todos() if t in json.dumps({k: m.get(k) for k in ("id", "nome", "tags", "canal")}, ensure_ascii=False).lower()], ensure_ascii=False))
    elif c == "mostrar":
        m, _ = man(a[1])
        print(json.dumps((m or {}).get(a[2]) if len(a) > 2 else (m or {"erro": "não existe"}), ensure_ascii=False))
    elif c == "novo":
        i = a[1]; op = {a[k][2:]: a[k + 1] for k in range(2, len(a) - 1, 2) if a[k].startswith("--")}
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", i):
            print(json.dumps({"erro": "id inválido: use minúsculas, números e hífen"}, ensure_ascii=False)); return 1
        m, p = man(i)
        if m:
            print(json.dumps({"erro": "já existe", **resumo(m)}, ensure_ascii=False)); return 1
        os.makedirs(os.path.join(BASE, i, "refs"), exist_ok=True)
        m = dict(MODELO, id=i, nome=op.get("nome", i), canal=op.get("canal"), tags=[x for x in op.get("tags", "").split(",") if x])
        gravar(p, m); print(json.dumps({"criado": p}, ensure_ascii=False))
    elif c == "verificar":
        m, p = man(a[1])
        if not m:
            print('{"erro":"não existe"}'); return 1
        d = os.path.dirname(p); out = {"id": m["id"], "status": m.get("status")}
        mod = m.get("modelo") and os.path.join(d, m["modelo"])
        out["modelo_existe"] = bool(mod and os.path.exists(mod))
        if out["modelo_existe"]:
            r = subprocess.run([sys.executable, os.path.join(AQUI, "inspecionar_glb.py"), mod], capture_output=True, text=True, encoding="utf-8")
            ins = json.loads(r.stdout)
            clipes = {x["nome"] for x in ins["animacoes"]}
            mapeados = {(v if isinstance(v, str) else v.get("clipe")) for v in m.get("movimentos", {}).values()}
            out.update({"pronto_para_animar": ins["pronto_para_animar"], "ossos": ins["esqueleto"]["ossos"],
                        "clipes_no_arquivo": len(clipes), "clipes_sem_id": sorted(clipes - mapeados)[:20],
                        "ids_sem_clipe_no_arquivo": sorted(k for k, v in m.get("movimentos", {}).items() if (v if isinstance(v, str) else v.get("clipe")) not in clipes)[:20],
                        "morphs": ins["face"]["nomes"], "lip_sync": ins["face"]["lip_sync"], "altura_unidades": ins["caixa_repouso_aprox"] and ins["caixa_repouso_aprox"]["altura_y"]})
        print(json.dumps(out, ensure_ascii=False))
    elif c == "aprovar":
        m, p = man(a[1]); m["status"] = "aprovado"; gravar(p, m); print(json.dumps(resumo(m), ensure_ascii=False))
    else:
        print(__doc__); return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

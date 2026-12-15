"""gestos_narracao.py: modo Narration-Driven Gestures. Lê a narração (palavras com tempo), acha emoção e momento forte de
cada frase, escolhe gestos da biblioteca (02-biblioteca/movimentos/gestos.json) e grava o CONTRATO pronto para o núcleo
(templates/nucleo/personagem.js), mais um plano curto para revisar. Só stdlib, determinístico (mesma entrada = mesma saída).

  python gestos_narracao.py <palavras.json> <personagem_id> <saida_contrato.json> [--ini 0] [--fim N]
         [--intensidade 1.0] [--densidade normal|calma|agitada] [--plano plano.json] [--semente 1]

palavras.json: [{"palavra"|"p"|"word", "ini"|"i"|"start", "fim"|"f"|"end", "frase"?: n}, ...] (tempos do áudio).
Ajuste fino: edite o plano (gesto/intensidade/olhar de uma frase) e rode de novo com --plano-fixo plano.json.
Não faz lip sync (o contrato tem "fala": null); para boca depois, some "fala" ao contrato (references/facial-animation.md).
"""
import json, os, re, sys, unicodedata

BIB = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", "..", "..", "02-biblioteca"))
MOV = os.path.join(BIB, "movimentos")

# léxico pt-BR (sem acento, minúsculo). Peso por palavra; a frase soma.
LEXICO = {
    "saudacao": "oi ola bem-vindo bem-vindos fala galera pessoal salve",
    "despedida": "tchau ate inscreva segue siga curte compartilha proximo fui",
    "afirmacao": "sim isso exato exatamente certo verdade claro funciona pode consegue",
    "negacao": "nao nunca nem nada nenhum ninguem jamais errado mito mentira cuidado evite pare",
    "pergunta": "por porque quem quando onde qual quais quanto quantos como sera sabia",
    "duvida": "talvez sera parece estranho confuso duvida dificil",
    "pensamento": "imagina pense pensa ideia lembra repara percebe entao",
    "surpresa": "uau caramba nossa incrivel surpreendente acredita acredite inacreditavel segredo ninguem descobriu",
    "alegria": "feliz legal divertido gostoso bom otimo maravilhoso lindo amo adoro",
    "celebracao": "conseguiu consegui vitoria ganhou pronto finalmente parabens sucesso",
    "tristeza": "triste pena infelizmente perdeu quebrou chato ruim pior",
    "raiva": "raiva odeio absurdo irritante",
    "carinho": "amor carinho cuida cuidado abraco familia amigo",
    "explicacao": "porque assim funciona processo passo primeiro depois dentro feito vem usa usado",
    "enfase": "muito mais super mega todo todos sempre importante principal maior menor rapido milhoes mil",
    "segredo": "segredo truque dica escondido",
}
PALAVRAS = {}
for emo, txt in LEXICO.items():
    for w in txt.split():
        PALAVRAS.setdefault(w, []).append(emo)
LUGAR = {"esquerda": 1, "direita": -1, "la": 1, "ali": -1, "aqui": 0, "cima": 0, "alto": 0, "ceu": 0}
DENSIDADE = {"calma": (2.2, 0.55), "normal": (1.4, 0.35), "agitada": (0.9, 0.2)}   # intervalo mínimo, importância mínima


def norm(p):
    s = unicodedata.normalize("NFD", p.lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


def ler_palavras(arq, ini, fim):
    d = json.load(open(arq, encoding="utf-8"))
    d = d.get("palavras", d.get("words", d)) if isinstance(d, dict) else d
    out = []
    for w in d:
        p = w.get("palavra", w.get("p", w.get("word", "")))
        a, b = w.get("ini", w.get("i", w.get("start"))), w.get("fim", w.get("f", w.get("end")))
        if a is None or b is None or b < ini or (fim is not None and a > fim):
            continue
        out.append({"p": p, "ini": a - ini, "fim": b - ini, "frase": w.get("frase")})
    return out


def frases(ws):
    """Por campo 'frase' quando existe; senão por pontuação final ou pausa > 0,45 s."""
    grupos, atual = [], []
    for i, w in enumerate(ws):
        if atual and ((w["frase"] is not None and w["frase"] != atual[-1]["frase"]) or
                      (w["frase"] is None and (re.search(r"[.!?…]$", atual[-1]["p"]) or w["ini"] - atual[-1]["fim"] > 0.45))):
            grupos.append(atual); atual = []
        atual.append(w)
    if atual:
        grupos.append(atual)
    # frase longa (> 4,5 s) vira duas na maior pausa/vírgula do meio: cabe mais de um gesto e nada fica parado demais
    out = []
    pilha = grupos[::-1]
    while pilha:
        g = pilha.pop()
        if g[-1]["fim"] - g[0]["ini"] <= 4.5 or len(g) < 6:
            out.append(g); continue
        meio = range(len(g) // 4, len(g) - len(g) // 4)
        k = max(meio, key=lambda j: (g[j]["ini"] - g[j - 1]["fim"]) + (0.3 if g[j - 1]["p"].endswith((",", ":", ";")) else 0))
        pilha += [g[k:], g[:k]]
    return out


def analisar(g, idx, total):
    texto = " ".join(w["p"] for w in g)
    sc = {}
    ancora, melhor = g[0], -1
    for w in g:
        n = re.sub(r"[^a-z0-9-]", "", norm(w["p"]))
        emos = PALAVRAS.get(n, [])
        for e in emos:
            sc[e] = sc.get(e, 0) + 1
        forca = len(emos) * 2 + (1 if re.search(r"\d", n) else 0) + (1 if "!" in w["p"] else 0) + len(n) / 12
        if forca > melhor:
            melhor, ancora = forca, w
    if "?" in texto: sc["pergunta"] = sc.get("pergunta", 0) + 2
    if "!" in texto: sc["enfase"] = sc.get("enfase", 0) + 1.5
    if idx == 0 and "saudacao" in sc: sc["saudacao"] *= 2
    if idx == total - 1 and "despedida" in sc: sc["despedida"] *= 2
    emo = max(sc, key=lambda k: (sc[k], k)) if sc else "neutro"
    imp = min(1.0, 0.25 + 0.18 * sum(sc.values()) + (0.2 if "!" in texto or "?" in texto else 0))
    lugar = next((LUGAR[re.sub(r"[^a-z]", "", norm(w["p"]))] for w in g if re.sub(r"[^a-z]", "", norm(w["p"])) in LUGAR), None)
    return {"texto": texto, "emocao": emo, "importancia": round(imp, 2), "ancora": ancora, "lugar": lugar}


def disponiveis(man, cat, gestos):
    """Clipes que este personagem consegue tocar agora (manifesto + catálogo local); procedurais sempre."""
    ok = set()
    for gid, g in gestos.items():
        if g["tipo"] == "procedural":
            ok.add(gid)
        elif gid in man.get("movimentos", {}) and cat.get(gid, {}).get("status") == "local":
            ok.add(gid)
    return ok


def main(a):
    if len(a) < 3:
        print(__doc__); sys.exit(1)
    arq, pid, saida = a[0], a[1], a[2]
    op = {a[i][2:]: a[i + 1] for i in range(3, len(a) - 1, 2) if a[i].startswith("--")}
    ini, fim = float(op.get("ini", 0)), (float(op["fim"]) if "fim" in op else None)
    inten = float(op.get("intensidade", 1.0)); gap, imp_min = DENSIDADE[op.get("densidade", "normal")]
    sem = int(op.get("semente", 1))
    if os.path.exists(saida):
        sys.exit(f"já existe: {saida} (nunca sobrescrevo)")
    man = json.load(open(os.path.join(BIB, "personagens", pid, "personagem.json"), encoding="utf-8"))
    cat = json.load(open(os.path.join(MOV, "catalogo.json"), encoding="utf-8"))["movimentos"]
    G = json.load(open(os.path.join(MOV, "gestos.json"), encoding="utf-8"))
    pode = disponiveis(man, cat, G["gestos"])
    fixo = {}
    if "plano-fixo" in op:   # revisão manual: frase -> gesto/intensidade/olhar
        fixo = {p["frase"]: p for p in json.load(open(op["plano-fixo"], encoding="utf-8"))["frases"]}

    ws = ler_palavras(arq, ini, fim)
    if not ws:
        sys.exit("nenhuma palavra no intervalo")
    dur_total = round((fim - ini) if fim is not None else ws[-1]["fim"] + 0.8, 3)
    gs = frases(ws)
    usos, ultimos, fim_ultimo = {}, [], -9.0
    plano, camadas, articulacoes, olhar, expressoes, cheios = [], [], [], [], [], []
    for i, g in enumerate(gs):
        A = analisar(g, i, len(gs))
        f = fixo.get(i, {})
        t0, t1 = g[0]["ini"], g[-1]["fim"]
        item = {"frase": i, "t": round(t0, 2), "texto": A["texto"][:70], "emocao": A["emocao"], "importancia": A["importancia"]}
        # escolha: fixada > candidatos da emoção disponíveis, sem repetir os 2 últimos, menos usado primeiro
        cand = [c for c in G["emocoes"].get(A["emocao"], G["emocoes"]["neutro"]) if c in pode]
        cand = [c for c in cand if c not in ultimos[-2:]] or cand
        gesto = f.get("gesto")
        s = max(0.0, A["ancora"]["ini"] - 0.25)                         # antecipa: o gesto nasce antes da palavra forte
        if gesto is None and cand and A["importancia"] >= imp_min and (s - fim_ultimo >= gap * 0.5 or
                                                                   (A["importancia"] >= 0.55 and t1 - fim_ultimo > 1.0)):
            ordem = {c: k for k, c in enumerate(cand)}
            gesto = min(cand, key=lambda c: (usos.get(c, 0), ordem[c]))
        if gesto in ("", "nenhum"):
            gesto = None
        k = round(min(1.0, (0.55 + 0.45 * A["importancia"]) * inten * f.get("intensidade", 1.0)), 2)
        if gesto:
            d = G["gestos"][gesto]; dmin, dmax = d["dur"]
            s = max(s, fim_ultimo + 0.1)
            dur = round(max(dmin, min(dmax, t1 + 0.35 - s)), 2)
            if d["tipo"] == "clipe" and d["corpo"] == "inteiro":
                cheios.append({"animation": gesto, "start": round(s, 2), "duration": dur, "transition": 0.35})
            elif d["tipo"] == "clipe":
                camadas.append({"animation": gesto, "start": round(s, 2), "duration": dur, "transition": 0.35,
                                "a_partir_de": "Spine02", "peso": k, "loop": True})
            else:
                for gr in d["giros"]:
                    x = {"osso": gr["osso"], "rot": [round(v * k, 1) for v in gr["rot"]], "start": round(s, 2), "duration": dur,
                         "transition": min(0.3, dur / 3)}
                    if gr.get("osc"):
                        x["osc"] = gr["osc"]
                    articulacoes.append(x)
                if d.get("olhar"):
                    olhar.append({"start": round(s, 2), "duration": dur, "transition": 0.4, **{kk: round(v * k, 1) for kk, v in d["olhar"].items()}})
            usos[gesto] = usos.get(gesto, 0) + 1; ultimos.append(gesto); fim_ultimo = s + dur
            item.update({"gesto": gesto, "inicio": round(s, 2), "duracao": dur, "intensidade": k, "palavra_forte": A["ancora"]["p"]})
        else:
            item["gesto"] = None
        # olhar: fixado > lugar falado > olhadinha de lado em frases longas sem gesto (alternando lados)
        ol = f.get("olhar")
        if ol is None and A["lugar"] is not None and A["lugar"] != 0:
            ol = {"yaw": 16 * A["lugar"], "pitch": 0}
        elif ol is None and A["lugar"] == 0 and A["emocao"] in ("pensamento", "duvida"):
            ol = {"yaw": 8, "pitch": 14}
        elif ol is None and not gesto and t1 - t0 > 2.2:
            lado = 1 if (i + sem) % 2 else -1
            ol = {"yaw": 9 * lado, "pitch": -2, "start": round(t0 + 0.4, 2), "duration": 0.9}
        if ol:
            olhar.append({"start": ol.get("start", round(t0, 2)), "duration": ol.get("duration", round(t1 - t0, 2)), "transition": 0.35,
                          "yaw": ol.get("yaw", 0), "pitch": ol.get("pitch", 0)})
            item["olhar"] = {"yaw": ol.get("yaw", 0), "pitch": ol.get("pitch", 0)}
        # piscada natural nas trocas de frase (além das automáticas do núcleo)
        if i > 0 and (i + sem) % 2 == 0:
            expressoes.append({"nome": "blink", "start": round(max(0, t0 - 0.12), 2), "duration": 0.14, "transition": 0.06})
        plano.append(item)

    # base: repouso (ou idle do personagem, se existir), com os gestos de corpo inteiro intercalados
    base = "idle" if "idle" in pode or ("idle" in man.get("movimentos", {}) and cat.get("idle", {}).get("status") == "local") else "repouso"
    seq, cur = [], 0.0
    for c in sorted(cheios, key=lambda x: x["start"]):
        if c["start"] > cur:
            seq.append({"animation": base, "start": round(cur, 2), "duration": round(c["start"] - cur, 2), "loop": True, "transition": 0.35})
        seq.append(c); cur = c["start"] + c["duration"]
    seq.append({"animation": base, "start": round(cur, 2), "duration": round(max(0.1, dur_total - cur), 2), "loop": True, "transition": 0.35})
    arquivos = sorted({man["movimentos"][g]["arquivo"] for g in set(usos) | {base} if g in man.get("movimentos", {}) and man["movimentos"][g].get("arquivo")})
    contrato = {
        "character": pid, "modo": "narration-driven-gestures", "duracao": dur_total,
        "sequencia": seq, "camadas": camadas, "articulacoes": articulacoes, "expressoes": expressoes,
        "piscar": True, "fala": None,
        "vida": {"respirar": {"amplitude": 1.2, "periodo": 3.8}, "cabeca": {"amplitude": round(2.5 * inten, 2), "periodo": 6},
                 "olhar": olhar, "semente": sem},
        "arquivos_clipes": arquivos,
    }
    json.dump(contrato, open(saida, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    pl = op.get("plano", os.path.splitext(saida)[0] + "_plano.json")
    if not os.path.exists(pl):
        json.dump({"personagem": pid, "disponiveis": sorted(pode), "frases": plano}, open(pl, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    falt = sorted({c for e in G["emocoes"].values() for c in e if G["gestos"][c]["tipo"] == "clipe"} - pode)
    print(json.dumps({"frases": len(plano), "com_gesto": sum(1 for p in plano if p["gesto"]), "usos": usos,
                      "base": base, "duracao": dur_total, "clipes_que_melhorariam": falt[:12], "plano": pl}, ensure_ascii=False))


if __name__ == "__main__":
    main(sys.argv[1:])

#!/usr/bin/env python
# QA automático do MP4 do molde A (cartoon 3D com nanquim): régua de publicação (Shorts/Reels) + metas do estilo A, com PASSA/FALHA por item.
# Derivado do short_qa.py do claude-animated-shorts (MIT, (c) 2026 Mr omi; ver ../LICENSE-claude-animated-shorts-MIT.txt)
# com o bug de precedência consertado (a linha SPECS não some mais num vídeo sem áudio), os quadros lidos em blocos
# (a memória não cresce com a duração) e as medidas de cortes (nota de cena), silêncio e loudness (ebur128) do estúdio.
#
# Uso: python qa_video.py <video.mp4> [--ritmo legivel|denso] [--regua regua.json] [--folha folha.png] [--json saida.json] [--historia historia.json]
#                         [--banda-legenda 0.66 0.82]
# Saída: tabela PASSA/FALHA no terminal, JSON (padrão <mp4>.qa.json) e a folha de contato (24 quadros).
# Código de saída: 0 se todos os itens de REGRA passam; 1 se algum falha. Itens de ESTILO (metas do molde A) entram na
# tabela e no JSON, mas só avisam (não derrubam o código de saída).
import argparse
import json
import os
import re
import subprocess
import sys

import numpy as np

RUN = lambda cmd: subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
AQUI = os.path.dirname(os.path.abspath(__file__))
# Régua padrão de publicação vertical (Shorts/Reels). Para outra régua, passe --regua arquivo.json com as mesmas chaves
# (no topo ou dentro de "regua"); as chaves que faltarem ficam com o valor padrão.
REGUA_PADRAO = {"cortes_por_10s_min": 3, "limiar_corte": 0.06, "buraco_som_max_s": 0.6, "duracao_max_s": 180,
                "loudness_alvo_lufs": -14, "loudness_tolerancia": 1.5, "pico_max_dbtp": -1.0}

# metas do estilo A (relatório 01): preto < 0,2 % dos pixels, saturação média ~0,44, mediana de luma de dia ~0,57
META_PRETO_PCT, META_SAT, META_LUMA_DIA = 0.2, 0.44, 0.57
TOL_SAT, TOL_LUMA = 0.08, 0.07
PRETO_LUMA = 16 / 255.0


def regua(caminho=None):
    r = dict(REGUA_PADRAO)
    if caminho:
        if not os.path.exists(caminho):
            sys.exit(f"não achei a régua {caminho}")
        d = json.load(open(caminho, encoding="utf-8"))
        r.update(d.get("regua", d))
    return r


class Itens:
    def __init__(self):
        self.l = []

    def add(self, grupo, nome, ok, valor, meta, tipo="regra", nota=""):
        self.l.append({"grupo": grupo, "item": nome, "resultado": "PASSA" if ok else "FALHA", "valor": valor, "meta": meta,
                       "tipo": tipo, "nota": nota})


def sondar(video):
    pr = json.loads(RUN(["ffprobe", "-v", "error", "-show_entries",
                         "stream=codec_type,codec_name,width,height,r_frame_rate,avg_frame_rate,nb_frames,sample_rate,channels:format=duration",
                         "-of", "json", video]).stdout or "{}")
    v = next((s for s in pr.get("streams", []) if s["codec_type"] == "video"), None)
    au = [s for s in pr.get("streams", []) if s["codec_type"] == "audio"]
    return v, au, float(pr.get("format", {}).get("duration", 0) or 0)


def fps_de(v):
    n, d = v["r_frame_rate"].split("/")
    return float(n) / float(d) if float(d) else 0.0


def cortes_cena(video, dur, lim):
    """nota de cena >= limiar a 270 px, depois de 0,3 s, juntando eventos a menos de 0,3 s"""
    e = RUN(["ffmpeg", "-hide_banner", "-i", video, "-vf", "scale=270:-2,select='gte(scene,0)',metadata=print:key=lavfi.scene_score",
             "-an", "-f", "null", "-"]).stderr
    pts = [float(x) for x in re.findall(r"pts_time:([0-9.]+)", e)]
    notas = [float(x) for x in re.findall(r"scene_score=([0-9.]+)", e)]
    t = []
    for p, s in zip(pts, notas):
        if s >= lim and p > 0.3 and (not t or p - t[-1] > 0.3):
            t.append(round(p, 2))
    return t


def audio_medidas(video, dur, buraco_max):
    e = RUN(["ffmpeg", "-hide_banner", "-i", video, "-vn", "-af", "silencedetect=noise=-35dB:d=0.3", "-f", "null", "-"]).stderr
    ini = [float(x) for x in re.findall(r"silence_start: (-?[0-9.]+)", e)]
    fim = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", e)]
    buracos = []
    for i, s in enumerate(ini):
        f = fim[i] if i < len(fim) else dur
        if s > 0.3 and f < dur - 0.3 and f - s > buraco_max:
            buracos.append([round(s, 2), round(f - s, 2)])
    e = RUN(["ffmpeg", "-hide_banner", "-i", video, "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"]).stderr
    tail = e[e.rfind("Summary:"):]
    li = re.findall(r"I:\s+(-?[0-9.]+) LUFS", tail)
    pk = re.findall(r"Peak:\s+(-?[0-9.]+|-inf) dBFS", tail)
    lufs = float(li[-1]) if li else None
    pico = float(pk[-1]) if pk and pk[-1] != "-inf" else None
    return buracos, lufs, pico


def primeiro_quadro(video):
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        q = os.path.join(tmp, "q0.png")
        RUN(["ffmpeg", "-hide_banner", "-y", "-i", video, "-frames:v", "1", q])
        e = RUN(["ffmpeg", "-hide_banner", "-i", q, "-vf", "signalstats,metadata=print:key=lavfi.signalstats.YAVG", "-f", "null", "-"]).stderr
    y = re.findall(r"YAVG=([0-9.]+)", e)
    return float(y[0]) if y else None


def analisar_quadros(video, W, H, banda, n_folha=24, total_est=0):
    """lê o vídeo em blocos de 120 quadros 180x320 e acumula as estatísticas por quadro (sem guardar tudo)"""
    cmd = ["ffmpeg", "-v", "error", "-i", video, "-vf", f"scale={W}:{H}:flags=area", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    fs = W * H * 3
    r0, r1 = int(banda[0] * H), int(banda[1] * H)
    manter = np.ones(H, bool)
    manter[r0:r1] = False
    mean, med, pret, sat, diff = [], [], [], [], []
    prev = None
    passo = max(1, int(np.ceil(total_est / n_folha))) if total_est else 30
    amostras, idx = [], 0
    pes = np.array([0.2126, 0.7152, 0.0722], np.float32)
    while True:
        buf = p.stdout.read(fs * 120)
        if not buf:
            break
        n = len(buf) // fs
        F = np.frombuffer(buf[: n * fs], np.uint8).reshape(n, H, W, 3)
        for j in range(n):
            if (idx + j) % passo == 0 and len(amostras) < n_folha:
                amostras.append((idx + j, F[j].copy()))
        f32 = F.astype(np.float32) / 255
        luma = f32 @ pes
        mx, mn = f32.max(-1), f32.min(-1)
        sa = np.where(mx > 0.06, (mx - mn) / np.maximum(mx, 1e-6), 0)
        mean.extend(luma.reshape(n, -1).mean(1))
        lm = luma[:, manter, :].reshape(n, -1)
        med.extend(np.median(lm, 1))
        pret.extend((lm < PRETO_LUMA).mean(1) * 100)
        sat.extend(sa[:, manter, :].reshape(n, -1).mean(1))
        d = np.abs(np.diff(F.astype(np.int16), axis=0)).mean(axis=(1, 2, 3))
        if prev is not None:
            diff.append(np.abs(F[0].astype(np.int16) - prev.astype(np.int16)).mean())
        diff.extend(d)
        prev = F[-1].copy()
        idx += n
    p.wait()
    return (np.array(mean), np.array(med), np.array(pret), np.array(sat), np.array(diff), amostras, idx)


def trechos(mask, min_len):
    out, ini = [], None
    for i, m in enumerate(list(mask) + [False]):
        if m and ini is None:
            ini = i
        elif not m and ini is not None:
            if i - ini >= min_len:
                out.append((ini, i))
            ini = None
    return out


def folha(amostras, fps, caminho, W, H):
    from PIL import Image, ImageDraw
    cols = 6
    rows = int(np.ceil(len(amostras) / cols))
    S = Image.new("RGB", (cols * W, rows * H), "black")
    d = ImageDraw.Draw(S)
    for k, (i, im) in enumerate(amostras):
        x, y = (k % cols) * W, (k // cols) * H
        S.paste(Image.fromarray(im), (x, y))
        d.rectangle([x, y, x + 44, y + 12], fill="black")
        d.text((x + 2, y + 1), f"{i / fps:.1f}s", fill="yellow")
    S.save(caminho)


def main():
    ap = argparse.ArgumentParser(description="QA do MP4 (molde A + régua de publicação)")
    ap.add_argument("mp4")
    ap.add_argument("--regua", default=None, help="JSON com outra régua (mesmas chaves de REGUA_PADRAO). Padrão: Shorts/Reels")
    ap.add_argument("--ritmo", choices=["denso", "legivel"], default="legivel",
                    help="denso = infantil/colorido, pouco texto (>= 3 cortes/10 s); legivel = curiosidade/explicação com texto na "
                         "tela (1,5 a 3 cortes/10 s, cada plano com 3 a 6 s para dar tempo de ler). Padrão: legivel")
    ap.add_argument("--folha", default=None)
    ap.add_argument("--json", default=None)
    ap.add_argument("--historia", default=None, help="historia.json: mede a luma só nos planos de luz 'dia'")
    ap.add_argument("--banda-legenda", nargs=2, type=float, default=[0.66, 0.82],
                    help="faixa vertical (fração da altura) tirada das medidas de preto/saturação/luma, por causa do contorno preto da legenda")
    a = ap.parse_args()
    if not os.path.exists(a.mp4):
        sys.exit(f"não achei {a.mp4}")
    rg = regua(a.regua)
    it = Itens()
    v, au, dur = sondar(a.mp4)
    if v is None:
        sys.exit("sem faixa de vídeo")
    fps = fps_de(v)
    spec = (f"SPECS {v['width']}x{v['height']} {v['r_frame_rate']} qps, {dur:.2f} s; áudio: "
            + (", ".join(f"{s['codec_name']} {s['sample_rate']} Hz {s['channels']}ch" for s in au) if au else "NENHUM"))

    it.add("básico", "resolução 1080x1920", (v["width"], v["height"]) == (1080, 1920), f"{v['width']}x{v['height']}", "1080x1920")
    it.add("básico", "30 qps", abs(fps - 30) < 0.01, round(fps, 3), 30)
    it.add("básico", f"duração <= {rg['duracao_max_s']} s", 0 < dur <= rg["duracao_max_s"], round(dur, 2), rg["duracao_max_s"])
    it.add("básico", "áudio presente", bool(au), len(au), ">= 1 faixa")

    cortes = cortes_cena(a.mp4, dur, rg.get("limiar_corte", 0.06))
    cpd = round(len(cortes) / dur * 10, 1) if dur else 0
    if a.ritmo == "legivel":  # o mínimo de 3 da régua é para vídeo denso (infantil/colorido); com texto na tela fica difícil de acompanhar
        it.add("ritmo", "cortes por 10 s entre 1,5 e 3,5 (modo legível: dá tempo de ler)", 1.5 <= cpd <= 3.5, cpd, "1,5-3,5",
               nota=f"{len(cortes)} cortes; acima de 3,5 cansa a leitura, abaixo de 1,5 fica parado. Use --ritmo denso para infantil")
    else:
        it.add("ritmo", f"cortes por 10 s >= {rg['cortes_por_10s_min']}", cpd >= rg["cortes_por_10s_min"], cpd, rg["cortes_por_10s_min"],
           nota=f"{len(cortes)} cortes (nota de cena >= {rg.get('limiar_corte', 0.06)}); mudanças de câmera dentro do plano não contam")

    lufs = pico = None
    buracos = []
    if au:
        buracos, lufs, pico = audio_medidas(a.mp4, dur, rg["buraco_som_max_s"])
        it.add("áudio", f"{rg['loudness_alvo_lufs']} LUFS ± {rg['loudness_tolerancia']}", lufs is not None and
               abs(lufs - rg["loudness_alvo_lufs"]) <= rg["loudness_tolerancia"], lufs, rg["loudness_alvo_lufs"])
        it.add("áudio", f"pico real <= {rg['pico_max_dbtp']} dBTP", pico is not None and pico <= rg["pico_max_dbtp"], pico,
               rg["pico_max_dbtp"], nota="meta do molde: -1,5" + ("" if pico is None or pico <= -1.5 else " (acima da meta, dentro do limite)"))
        it.add("áudio", f"sem silêncio no meio > {rg['buraco_som_max_s']} s (-35 dB)", not buracos, buracos, "nenhum")
    else:
        for n in ("loudness", "pico", "silêncio"):
            it.add("áudio", n, False, None, "sem áudio")

    y0 = primeiro_quadro(a.mp4)
    it.add("imagem", "1º quadro não escuro (luma média >= 20/255)", y0 is not None and y0 >= 20, y0, ">= 20")

    W, H = 180, 320
    mean, med, pret, sat, diff, amostras, nq = analisar_quadros(a.mp4, W, H, a.banda_legenda, 24, int(dur * fps))
    pretos = [(s, e) for s, e in trechos(mean < 0.04, 1) if s > 2 and e < nq - 2]   # fade de entrada/saída não conta
    brancos = trechos(mean > 0.93, 1)
    congel = trechos(diff < 0.02, 12)                                               # inclui o trecho que vai até o último quadro
    it.add("imagem", "sem quadros pretos", not pretos, [(s, e) for s, e in pretos[:10]], "nenhum", nota="trechos [quadro inicial, final)")
    it.add("imagem", "sem quadros brancos", not brancos, brancos[:10], "nenhum")
    it.add("imagem", "sem quadros congelados (>= 12 q)", not congel, [(s, e + 1) for s, e in congel[:10]], "nenhum",
           nota="câmera sempre em movimento: plano parado precisa do avanço lento de 0,15-0,35 %/q")

    # metas do estilo A (média sobre os quadros, fora da faixa da legenda)
    pm, sm = float(pret.mean()), float(sat.mean())
    it.add("estilo A", f"pixels com luma < 16: < {META_PRETO_PCT} %", pm < META_PRETO_PCT, round(pm, 3), f"< {META_PRETO_PCT}", "estilo",
           f"média dos quadros, sem a faixa da legenda {a.banda_legenda[0]}-{a.banda_legenda[1]}")
    it.add("estilo A", f"saturação média ~{META_SAT}", abs(sm - META_SAT) <= TOL_SAT, round(sm, 3), f"{META_SAT} ± {TOL_SAT}", "estilo",
           "saturação HSV (máx-mín)/máx, pixels com máx > 0,06")
    dia = np.ones(len(med), bool)
    nota_dia = "todos os quadros (sem --historia não dá para separar dia de noite: noite/dourado puxam para baixo)"
    if a.historia and os.path.exists(a.historia):
        h = json.load(open(a.historia, encoding="utf-8"))
        planos = h["planos"] if isinstance(h, dict) else h
        div = 30.0 if max(float(p["fim"]) for p in planos) > 400 else 1.0
        dia = np.zeros(len(med), bool)
        for p in planos:
            if p.get("luz", "dia") == "dia":
                dia[int(float(p["ini"]) / div * fps): int(float(p["fim"]) / div * fps)] = True
        nota_dia = "só os quadros dos planos de luz 'dia'"
    ld = float(np.median(med[dia])) if dia.any() else float("nan")
    it.add("estilo A", f"mediana de luma de dia ~{META_LUMA_DIA}", abs(ld - META_LUMA_DIA) <= TOL_LUMA, round(ld, 3),
           f"{META_LUMA_DIA} ± {TOL_LUMA}", "estilo", nota_dia)

    caminho_folha = a.folha or os.path.splitext(a.mp4)[0] + ".folha.png"
    folha(amostras, fps, caminho_folha, W, H)

    falhas = [i for i in it.l if i["resultado"] == "FALHA" and i["tipo"] == "regra"]
    avisos = [i for i in it.l if i["resultado"] == "FALHA" and i["tipo"] == "estilo"]
    rel = {"video": a.mp4, "regua": rg, "specs": spec, "itens": it.l, "cortes": cortes, "folha": caminho_folha,
           "veredito": "FALHA" if falhas else "PASSA", "falhas_regra": len(falhas), "avisos_estilo": len(avisos)}
    jp = a.json or a.mp4 + ".qa.json"
    json.dump(rel, open(jp, "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)

    print(spec)
    for i in it.l:
        extra = "" if i["tipo"] == "regra" else "  [estilo: só avisa]"
        print(f"  {i['resultado']:<6} {i['grupo']:<8} {i['item']:<48} valor={i['valor']}  meta={i['meta']}{extra}")
    print(f"VEREDITO: {rel['veredito']} ({len(falhas)} falha(s) de regra, {len(avisos)} aviso(s) de estilo)")
    print(f"folha: {caminho_folha}\njson: {jp}")
    sys.exit(1 if falhas else 0)


if __name__ == "__main__":
    main()

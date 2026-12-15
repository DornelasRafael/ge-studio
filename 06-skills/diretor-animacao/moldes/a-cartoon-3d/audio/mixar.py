# Mixagem final do molde A: voz (só ganho) + trilha (abaixa 3 dB onde há fala, 9,5-12 LU sob a voz) + efeitos (-6 dB),
# master em -14 LUFS integrado e pico real <= teto (padrão -2,0 dBTP, para sobrar folga depois do AAC), 48 kHz estéreo 24 bits.
# Derivado do mix.py do claude-animated-shorts (MIT, (c) 2026 Mr omi; ver ../LICENSE-claude-animated-shorts-MIT.txt):
# o limitador (pico a 4x, look-ahead) e o abaixamento pela fala vêm de lá, o resto foi refeito para ser genérico.
#
# Uso:
#   python mixar.py --voz narracao.wav --palavras palavras.json --trilha trilha.wav --sfx sfx.wav --saida mix.wav
#                   [--duracao S] [--folga 10.5] [--alvo -14] [--teto -2.0] [--stems pasta]
# palavras.json: [{"palavra": "...", "ini": s, "fim": s}]  (também aceita s/e, start/end, inicio/fim)
# Não há compressor: a única dinâmica é o limitador do master (só toca em picos) e o abaixamento da trilha.
import argparse
import json
import math
import os
import subprocess
import sys

import numpy as np
from scipy import ndimage, signal

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dsp import SR, ns, st, dbg, write_wav, integrated, short_term, lra, true_peak

DUCK_DB = -3.0
LU_FOLGA_PADRAO = 10.5
MIN_FALA_BLOCO = 3.0       # s de fala dentro do bloco para medir a folga do bloco (senão usa o ganho global)


def log(*a):
    print(*a, flush=True)


# ================================================================ entrada
def ler_audio(path):
    """lê qualquer WAV/FLAC (float, 16/24/32 bits, qualquer taxa) -> (canais, n) em 48 kHz"""
    import soundfile as sf
    x, sr = sf.read(path, dtype="float64", always_2d=True)
    x = x.T
    if sr != SR:
        g = math.gcd(int(sr), SR)
        x = signal.resample_poly(x, SR // g, int(sr) // g, axis=-1)
    return x


def ler_palavras(path):
    dados = json.load(open(path, encoding="utf-8"))
    if isinstance(dados, dict):
        dados = dados.get("palavras") or dados.get("words") or dados.get("segments") or []
    out = []
    for w in dados:
        ini = next((w[k] for k in ("ini", "s", "start", "inicio") if k in w), None)
        fim = next((w[k] for k in ("fim", "e", "end") if k in w), None)
        if ini is None or fim is None:
            raise SystemExit(f"palavra sem tempo em {path}: {w}")
        out.append((float(ini), float(fim)))
    return out


def vozes_ativas(palavras, juntar=0.3):
    sp = []
    for s, e in sorted(palavras):
        if sp and s - sp[-1][1] < juntar:
            sp[-1][1] = max(sp[-1][1], e)
        else:
            sp.append([s, e])
    return sp


def curva_duck(spans, N, depth=DUCK_DB, pre=0.08, post=0.12, att=0.07, rel=0.45):
    """curva de ganho em dB por amostra: -3 dB enquanto há fala (chaveada pelo palavras.json, não pelo áudio)"""
    ctrl = 1000
    dur = N / SR
    nc = int(dur * ctrl) + 2
    va = np.zeros(nc)
    for s, e in spans:
        va[max(0, int((s - pre) * ctrl)): max(0, int((e + post) * ctrl))] = 1.0
    ka, kr = 1 - np.exp(-1 / (att * ctrl)), 1 - np.exp(-1 / (rel * ctrl))
    env = np.zeros(nc)
    e = 0.0
    for i in range(nc):
        tgt = va[i]
        e += (tgt - e) * (ka if tgt > e else kr)
        env[i] = e
    return np.interp(np.arange(N) / SR, np.arange(nc) / ctrl, depth * env)


def so_fala(x, spans, ini=0.0, fim=1e9):
    """concatena os trechos de fala (recortados a [ini, fim]) para medir loudness só onde há voz"""
    partes = []
    for s, e in spans:
        s, e = max(s, ini), min(e, fim)
        if e - s > 0.05:
            partes.append(x[:, ns(s):ns(e)])
    return (np.concatenate(partes, axis=1), sum(p.shape[1] for p in partes) / SR) if partes else (None, 0.0)


# ================================================================ limitador do master (do mix.py original, MIT)
def limitador(x, teto_db, look=0.003, rel=0.08):
    """pico a 4x, look-ahead por filtro de mínimo, liberação de um polo -> curva de ganho"""
    c = dbg(teto_db)
    n = x.shape[1]
    up = np.abs(signal.resample_poly(x, 4, 1, axis=-1)).max(0)
    pk = np.pad(up, (0, max(0, 4 * n - len(up))))[: 4 * n].reshape(n, 4).max(1)
    gr = np.minimum(1.0, c / np.maximum(pk, 1e-12))
    La = max(1, ns(look))
    g1 = ndimage.minimum_filter1d(gr, 2 * La + 1, mode="nearest")
    g2 = g1.copy()
    idx = np.flatnonzero(g1 < 1.0)
    if len(idx):
        kr = 1 - np.exp(-1 / (rel * SR))
        gap = ns(rel * 8)
        brk = np.flatnonzero(np.diff(idx) > gap)
        starts = np.concatenate([[idx[0]], idx[brk + 1]])
        ends = np.concatenate([idx[brk], [idx[-1]]])
        for a, b_ in zip(starts, ends):
            e = min(n, b_ + gap)
            seg = g1[a:e]
            out = np.empty(len(seg))
            g = 1.0
            for k in range(len(seg)):
                g = min(seg[k], g + (1 - g) * kr)
                out[k] = g
            g2[a:e] = out
    g3 = np.minimum(ndimage.uniform_filter1d(g2, 2 * La + 1, mode="nearest"), 1.0)
    return x * g3[None, :], g3


def ebur_ffmpeg(path):
    """conferência independente com o ffmpeg: (LUFS integrado, pico real dBTP)"""
    try:
        e = subprocess.run(["ffmpeg", "-hide_banner", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"],
                           capture_output=True, text=True).stderr
        tail = e[e.rfind("Summary:"):]
        import re
        i = re.findall(r"I:\s+(-?[0-9.]+) LUFS", tail)
        p = re.findall(r"Peak:\s+(-?[0-9.]+) dBFS", tail)
        return (float(i[-1]) if i else None), (float(p[-1]) if p else None)
    except Exception:
        return None, None


# ================================================================ principal
def main():
    ap = argparse.ArgumentParser(description="Mixa voz + trilha + efeitos (master -14 LUFS, pico real <= teto)")
    ap.add_argument("--voz", required=True)
    ap.add_argument("--palavras", required=True)
    ap.add_argument("--trilha", required=True)
    ap.add_argument("--sfx", required=True)
    ap.add_argument("--saida", required=True)
    ap.add_argument("--duracao", type=float, default=None, help="comprimento final (padrão: o da trilha)")
    ap.add_argument("--folga", type=float, default=LU_FOLGA_PADRAO, help="LU da trilha abaixo da voz (blocos sem folga própria)")
    ap.add_argument("--alvo", type=float, default=-14.0, help="LUFS integrado do master")
    ap.add_argument("--teto", type=float, default=-2.0, help="teto do limitador em dBTP (-2,0 deixa folga para o AAC)")
    ap.add_argument("--sfx-extra-db", type=float, default=0.0)
    ap.add_argument("--stems", default=None, help="pasta para gravar voz/trilha/efeitos no ganho da mixagem")
    a = ap.parse_args()

    voz = ler_audio(a.voz)
    voz = voz.mean(0, keepdims=True) if voz.shape[0] > 1 else voz
    tri = st(ler_audio(a.trilha))
    sfx = st(ler_audio(a.sfx))
    dur = a.duracao or tri.shape[1] / SR
    N = ns(dur)
    avisos = []
    if voz.shape[1] > N + ns(0.05):
        avisos.append(f"a voz ({voz.shape[1] / SR:.2f} s) é mais longa que o vídeo ({dur:.2f} s): cortada no fim")
    v = np.zeros((2, N))
    k = min(N, voz.shape[1])
    v[:, :k] = voz[0, :k][None, :]
    t_ = np.zeros((2, N)); k = min(N, tri.shape[1]); t_[:, :k] = tri[:, :k]
    s_ = np.zeros((2, N)); k = min(N, sfx.shape[1]); s_[:, :k] = sfx[:, :k]

    palavras = ler_palavras(a.palavras)
    spans = vozes_ativas(palavras)
    meta_t = {}
    if os.path.exists(a.trilha + ".meta.json"):
        meta_t = json.load(open(a.trilha + ".meta.json", encoding="utf-8"))
    meta_s = {}
    if os.path.exists(a.sfx + ".meta.json"):
        meta_s = json.load(open(a.sfx + ".meta.json", encoding="utf-8"))
    ref_sfx = float(meta_s.get("ref_sfx_lufs", -14.0))

    # ---------------- trilha: abaixa 3 dB na fala e acerta a folga de cada bloco contra a voz
    t_duck = t_ * dbg(curva_duck(spans, N))[None, :]
    v_fala, seg_fala = so_fala(v, spans)
    if v_fala is None or seg_fala < 1.0:
        raise SystemExit("palavras.json sem fala suficiente para medir a voz")
    voz_I = integrated(v)
    blocos = [b for b in meta_t.get("blocos", []) if b.get("estilo") != "silencio"]
    if not blocos:
        blocos = [{"ini": 0.0, "fim": dur, "estilo": "unico", "folga_lu": a.folga}]
    ganhos = []
    for b in blocos:
        folga = float(b.get("folga_lu") or a.folga)
        vb, sb = so_fala(v, spans, b["ini"], b["fim"])
        if vb is not None and sb >= MIN_FALA_BLOCO:
            mb, _ = so_fala(t_duck, spans, b["ini"], b["fim"])
            Lm = integrated(mb)
            ganhos.append(integrated(vb) - folga - Lm if np.isfinite(Lm) else None)
        else:
            ganhos.append(None)
    medidos = [g for g in ganhos if g is not None]
    if not medidos:
        Lm = integrated(so_fala(t_duck, spans)[0])
        medidos = [voz_I - a.folga - Lm]
    padrao = float(np.median(medidos))
    ganhos = [padrao if g is None else g for g in ganhos]
    tt_ = np.arange(N) / SR

    def construir(gs):
        curva = np.full(N, gs[0])
        for b, g in zip(blocos, gs):
            curva[tt_ >= b["ini"]] = g
        curva = ndimage.uniform_filter1d(curva, ns(0.4), mode="nearest")
        return t_duck * dbg(curva)[None, :]

    # a folga é conferida nas janelas de 3 s com fala (a mesma conta do relatório); 2 passadas corrigem cada bloco
    hop = 0.5
    fala = np.zeros(N)
    for s, e in spans:
        fala[ns(s):ns(e)] = 1
    Lv0 = short_term(v, hop)
    ativ = np.array([fala[ns(i * hop):ns(i * hop + 3.0)].mean() for i in range(len(Lv0))])
    janelas_ok = (ativ >= 0.6) & (Lv0 > -60)
    inicios = np.arange(len(Lv0)) * hop
    for _ in range(2):
        Lm0 = short_term(construir(ganhos), hop)
        for bi, b in enumerate(blocos):
            sel = janelas_ok & (inicios >= b["ini"]) & (inicios + 3.0 <= b["fim"] + 0.5) & (Lm0 > -90)
            if sel.sum() >= 4:
                alvo_b = float(b.get("folga_lu") or a.folga) + 0.3
                ganhos[bi] += float(np.median((Lv0 - Lm0)[sel])) - alvo_b
    musica = construir(ganhos)

    # ---------------- efeitos: ref_sfx -> voz, menos 6 dB (convenção do molde)
    sfx_db = (voz_I - ref_sfx) - 6.0 + a.sfx_extra_db
    efeitos = s_ * dbg(sfx_db)

    # ---------------- soma e master
    mix0 = v + musica + efeitos
    G = a.alvo - integrated(mix0)
    gr_max, y, g3 = 0.0, None, None
    for _ in range(6):
        y, g3 = limitador(mix0 * dbg(G), a.teto)
        I = integrated(y)
        if abs(I - a.alvo) < 0.1:
            break
        G += a.alvo - I
    gr_max = float(-20 * np.log10(g3.min()))
    gr_pct = float((g3 < dbg(-0.1)).mean() * 100)
    I, tp, LRA = float(integrated(y)), float(true_peak(y)), float(lra(y))
    if gr_max > 3.0:
        avisos.append(f"o limitador reduziu até {gr_max:.1f} dB: a voz tem picos altos, confira se não está agindo como compressor")
    if abs(I - a.alvo) > 0.5:
        avisos.append(f"não consegui chegar em {a.alvo} LUFS sem passar do teto: ficou em {I:.2f}")
    if tp > -1.5:
        avisos.append(f"pico real {tp:.2f} dBTP acima de -1,5")

    os.makedirs(os.path.dirname(os.path.abspath(a.saida)), exist_ok=True)
    write_wav(a.saida, y, 24)
    if a.stems:
        os.makedirs(a.stems, exist_ok=True)
        for nome, x in (("voz", v), ("trilha", musica), ("efeitos", efeitos)):
            write_wav(os.path.join(a.stems, nome + ".wav"), x * dbg(G), 24)

    # ---------------- relatório: folga voz - trilha medida nas janelas de fala (janelas de 3 s a cada 0,5 s)
    Lv = short_term(v * dbg(G), hop)
    Lm = short_term(musica * dbg(G), hop)
    ok = janelas_ok & (Lm > -90)
    dif = (Lv - Lm)[ok]
    if len(dif):
        folga_med, folga_p10, folga_p90 = (float(np.median(dif)), float(np.percentile(dif, 10)), float(np.percentile(dif, 90)))
    else:
        folga_med = folga_p10 = folga_p90 = None
    ff_I, ff_tp = ebur_ffmpeg(a.saida)
    rel = {"saida": a.saida, "duracao_s": round(dur, 3), "lufs_integrado": round(I, 2), "pico_real_dbtp": round(tp, 2),
           "lra": round(LRA, 2), "ffmpeg_lufs": ff_I, "ffmpeg_pico_dbfs": ff_tp,
           "ganho_master_db": round(float(G), 2), "limitador_reducao_max_db": round(gr_max, 2),
           "limitador_amostras_acima_0_1db_pct": round(gr_pct, 2), "teto_dbtp": a.teto,
           "voz_lufs_antes_do_master": round(float(voz_I), 2), "sfx_deslocamento_db": round(float(sfx_db), 2),
           "folga_voz_menos_trilha_lu": {"mediana": folga_med, "p10": folga_p10, "p90": folga_p90, "janelas": int(ok.sum())},
           "ganho_trilha_por_bloco_db": [{"ini": b["ini"], "fim": b["fim"], "estilo": b.get("estilo"), "db": round(float(g), 2)}
                                          for b, g in zip(blocos, ganhos)],
           "avisos": avisos}
    json.dump(rel, open(a.saida + ".relatorio.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    log(f"mix: {a.saida}")
    log(f"  LUFS {I:.2f} (ffmpeg {ff_I})  pico real {tp:.2f} dBTP (ffmpeg {ff_tp})  LRA {LRA:.1f}")
    log(f"  limitador: redução máx {gr_max:.2f} dB, {gr_pct:.2f}% das amostras > 0,1 dB")
    if folga_med is not None:
        log(f"  folga voz-trilha (LU): mediana {folga_med:.1f}  p10 {folga_p10:.1f}  p90 {folga_p90:.1f}  ({int(ok.sum())} janelas)")
    for av in avisos:
        log("  AVISO:", av)


if __name__ == "__main__":
    main()

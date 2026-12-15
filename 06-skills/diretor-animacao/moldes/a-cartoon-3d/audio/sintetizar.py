# Sintetizador genérico do molde A (cartoon 3D com nanquim): lê um cues.json e escreve a trilha e os efeitos em WAV.
# Derivado dos scripts de áudio do claude-animated-shorts (MIT, (c) 2026 Mr omi; ver ../LICENSE-claude-animated-shorts-MIT.txt):
# usa o dsp.py, o instruments.py e o sfx_gen.py do original, mas SEM o timeline.py/music.py/sfx.py/mix.py da ponte
# (esses são presos ao vídeo da ponte). Tudo sintetizado por código com numpy/scipy, nenhuma amostra de terceiros.
#
# Uso:
#   python sintetizar.py --cues cues.json --duracao 60 --saida-trilha trilha.wav --saida-sfx sfx.wav [--semente 7]
#
# Convenção de nível (o sintetizador não conhece a voz; quem ajusta é o mixar.py):
#   * efeito de evento: o pico de loudness momentâneo (janela de 0,4 s) vale REF_SFX + nivel_lu  (nivel_lu em LU
#     "ingênuos" em relação à voz; o mixar.py tira mais 6 dB e leva REF_SFX para a voz real);
#   * efeito de leito (fogo, folhas, grilos): a loudness integrada vale REF_SFX + nivel_lu + 6 (leito não leva o -6);
#   * trilha: loudness integrada = REF_TRILHA; o mixar.py acerta cada bloco contra a voz (folga_lu).
# Os dois WAV ganham um <saida>.meta.json com essas referências e a lista de blocos/eventos.
import argparse
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dsp import (SR, TAU, ns, tt, dbg, rng, lp, hp, bp, colored, smooth_noise, fades, ramp, phase, modal, st, pan,
                 place, make_ir, convolve_st, integrated, momentary_max, write_wav)
from instruments import pluck, pad, musicbox, m2f
import sfx_gen as G

REF_SFX = -14.0
REF_TRILHA = -20.0

# nível "ingênuo" de cada efeito em LU em relação à voz (o mixar.py aplica -6 dB por cima) e se é leito
NIVEIS = {
    "bicada": (-4.0, False), "plop": (-3.0, False), "folhas": (-17.0, True), "rodo": (-9.0, False),
    "fogo": (-17.0, True), "pipoca": (-6.0, False), "colher": (-7.0, False), "carimbo": (-1.5, False),
    "whoosh": (-6.0, False), "queda": (-3.0, False), "corte": (-6.0, False), "cresce": (-5.0, False),
    "grao": (-8.0, False), "moeda": (-8.0, False), "impacto": (-6.0, False), "saca": (-5.0, False),
    "grilos": (-21.0, True),
}


# ================================================================ efeitos (cada um devolve mono ou estéreo)
def fx_bicada(r, ev):
    """bicada do jacu: 'tóc' seco de bico (madeira + estalo), n bicadas seguidas"""
    n = int(ev.get("n", 1))
    out = np.zeros(ns(0.15 + 0.11 * n))
    for i in range(n):
        t = tt(0.12)
        f = r.uniform(1700, 2100)
        y = modal(0.12, [(f, 1.0, 0.012), (f * 1.9, 0.5, 0.008), (780, 0.7, 0.022), (f * 3.1, 0.25, 0.005)], r)
        y += hp(r.standard_normal(len(t)), 3500) * np.exp(-t / 0.0009) * 0.5
        y += lp(r.standard_normal(len(t)), 500, 2) * np.exp(-t / 0.02) * 0.4
        k = ns(i * 0.11)
        out[k:k + len(y)] += y * (1.0 - 0.15 * i)
    return fades(out, 0.0004, 0.01)


def fx_plop(r, ev):
    """'plop' cartunesco: bolha que sobe + baque mole + uma bolhinha de resposta"""
    d = 0.36
    t = tt(d)
    f0 = r.uniform(300, 360)
    y = np.exp(-t / 0.055) * np.sin(phase(f0 * (1 + 7.0 * t)))
    y += 0.6 * np.exp(-t / 0.035) * np.sin(TAU * 130 * t * (1 - 0.25 * t / 0.1).clip(0.5, 1))
    k = ns(0.13)
    t2 = tt(0.12)
    y[k:k + len(t2)] += 0.35 * np.exp(-t2 / 0.03) * np.sin(phase(f0 * 1.9 * (1 + 9.0 * t2)))
    y += lp(r.standard_normal(len(t)), 1200, 2) * np.exp(-t / 0.01) * 0.2
    return fades(y, 0.001, 0.03)


def fx_folhas(r, ev):
    """farfalhar de folhas (leito): ruído de faixa média/aguda em rajadas com estalinhos"""
    d = float(ev.get("dur", 1.5))
    n = ns(d)
    nz = bp(colored(n, r, 0.3), 1600, 7500, 1)
    rajada = (0.5 + 0.5 * smooth_noise(n, r, 7.0)) ** 2.2
    est = hp(G.stick_slip(d, 55, r, jitter=0.5), 2500)
    est = lp(est, 8000, 1)
    y = nz * rajada + 0.8 * est * rajada
    return fades(y, min(0.25, d / 3), min(0.4, d / 3))


def fx_rodo(r, ev):
    """rodo raspando o chão do terreiro: pinceladas de ruído áspero (vai e vem) com grão"""
    d = float(ev.get("dur", 1.4))
    n = ns(d)
    t = np.arange(n) / SR
    cursos = max(1, int(round(d / 0.5)))
    amp = np.abs(np.sin(np.pi * t / d * cursos)) ** 0.8
    grao = lp(G.stick_slip(d, 240, r, jitter=0.35), 2400, 1)
    nz = bp(colored(n, r, 0.4), 450, 3200, 1)
    y = (0.55 * nz + 1.4 * grao) * amp
    y += 0.4 * lp(colored(n, r, 1.0), 220, 2) * amp ** 2
    return fades(y, 0.03, 0.08)


def fx_fogo(r, ev):
    """fogo do torrador (leito): ronco grave irregular + chiado + estalos"""
    d = float(ev.get("dur", 3.0))
    n = ns(d)
    g = 0.65 + 0.35 * smooth_noise(n, r, 2.5)
    ronco = lp(colored(n, r, 1.6), 380, 2) * g
    chiado = bp(colored(n, r, 0.5), 1500, 6000, 1) * (0.25 + 0.25 * smooth_noise(n, r, 11.0)) * g
    est = hp(G.stick_slip(d, 13, r, jitter=0.9), 1800)
    est = bp(est, 1800, 5500, 1) * 3.0
    y = ronco + 0.5 * chiado + 0.35 * est
    return fades(y, min(0.5, d / 3), min(0.7, d / 3))


def _pop(r, vel):
    """um estouro de pipoca: baque de milho + estalo de casca"""
    d = 0.09
    t = tt(d)
    f = r.uniform(180, 320)
    y = np.exp(-t / 0.018) * np.sin(TAU * f * t * (1 + 0.5 * np.exp(-t / 0.01)))
    y += bp(r.standard_normal(len(t)), 1200, 6000, 1) * np.exp(-t / 0.008) * 1.1
    y += hp(r.standard_normal(len(t)), 4500) * np.exp(-t / 0.0015) * 0.8
    return y * vel


def fx_pipoca(r, ev):
    """grãos estalando igual pipoca: poucos estalos, acelera até um pico e vai espaçando de novo"""
    d = float(ev.get("dur", 2.4))
    n = ns(d)
    out = np.zeros((2, n))
    t = 0.0
    while t < d:
        u = t / d
        taxa = 1.2 + 15.0 * np.sin(np.pi * min(1.0, u * 1.15)) ** 1.6
        t += r.exponential(1.0 / taxa)
        if t >= d:
            break
        vel = r.uniform(0.35, 1.0) * (0.6 + 0.4 * np.sin(np.pi * u))
        place(out, pan(_pop(r, vel), r.uniform(-0.6, 0.6)), t, 1.0)
    return out


def fx_colher(r, ev):
    """colher batendo e girando na xícara de louça"""
    n = int(ev.get("n", 3))
    out = np.zeros(ns(0.2 + 0.15 * n + 0.5))
    tm = 0.0
    for i in range(n):
        f = r.uniform(2700, 3100)
        y = modal(0.5, [(f, 1.0, 0.09), (f * 1.52, 0.5, 0.05), (f * 2.4, 0.3, 0.03), (1250, 0.35, 0.1)], r)
        t = tt(0.5)
        y += hp(r.standard_normal(len(t)), 3500) * np.exp(-t / 0.0012) * 0.4
        k = ns(tm)
        out[k:k + len(y)] += y * (1.0 - 0.18 * i)
        tm += r.uniform(0.11, 0.16)
    return fades(out, 0.0005, 0.05)


def fx_carimbo(r, ev):
    """carimbo batendo no papel (o '40 %'): baque grave, tapa de papel e um estalinho de tinta"""
    d = 0.55
    t = tt(d)
    y = np.exp(-t / 0.07) * np.sin(phase(110 * np.exp(-t / 0.05) + 50)) * 1.2
    y += lp(r.standard_normal(len(t)), 1800, 2) * np.exp(-t / 0.03) * 0.8
    y += hp(r.standard_normal(len(t)), 3000) * np.exp(-t / 0.002) * 0.7
    k = ns(0.06)
    s = bp(r.standard_normal(len(t) - k), 600, 1600, 1) * np.exp(-t[: len(t) - k] / 0.05) * 0.25
    y[k:] += s
    return fades(y, 0.0005, 0.05)


def fx_whoosh(r, ev):
    """whoosh curto de troca de cena, varrendo da esquerda para a direita (ou ao contrário, dir=-1)"""
    y = G.whoosh(0.4, r, peak=0.14, f_lo=500, f_hi=3200, width=0.8, tail=0.12, air=0.12)
    d = float(ev.get("dir", 1))
    p = np.linspace(-0.6 * d, 0.6 * d, len(y))
    th = (p + 1) * np.pi / 4
    return np.stack([y * np.cos(th), y * np.sin(th)]) * np.sqrt(2)


def fx_queda(r, ev):
    """queda para a noite ('Sabe por quê?'): sopro que desce, varredura grave e uma batida abafada"""
    d = float(ev.get("dur", 1.6))
    t = tt(d)
    f = 55 + 275 * np.exp(-t / 0.35)
    y = np.sin(phase(f)) * (1 - np.exp(-t / 0.02)) * np.exp(-t / 0.9) * 1.0
    nz = colored(len(t), r, 0.6)
    # filtro passa-baixa que fecha: mistura de três cortes fixos conforme o tempo
    a, b, c = lp(nz, 3000, 1), lp(nz, 900, 1), lp(nz, 250, 1)
    w1 = np.clip(1 - t / 0.5, 0, 1)
    w2 = np.clip(1 - np.abs(t - 0.5) / 0.5, 0, 1)
    w3 = np.clip((t - 0.5) / 0.7, 0, 1)
    sop = (a * w1 + b * w2 + c * w3) * np.exp(-t / 0.7) * 0.5
    return fades(y + sop, 0.002, 0.25)


def fx_corte(r, ev):
    """faca cortando a cereja: chiado curto e um 'pop' de polpa"""
    y = G.whoosh(0.25, r, peak=0.07, f_lo=1200, f_hi=5200, width=0.7, tail=0.07, air=0.3)
    k = ns(0.09)
    t = tt(0.1)
    pop = np.exp(-t / 0.02) * np.sin(phase(900 * np.exp(-t / 0.03) + 250)) * 0.8
    out = np.zeros(max(len(y), k + len(t)))
    out[: len(y)] += y
    out[k:k + len(t)] += pop
    return fades(out, 0.001, 0.03)


def fx_cresce(r, ev):
    """muda crescendo: arpejo de marimba subindo (pentatônica de dó) com brilho no fim"""
    notas = [60, 62, 64, 67, 69, 72, 74, 76]
    d = float(ev.get("dur", 1.1))
    out = np.zeros((2, ns(d + 0.9)))
    for i, m in enumerate(notas):
        tm = d * (i / len(notas)) ** 0.85
        place(out, pan(marimba(m2f(m), 0.35 + 0.6 * i / len(notas), r), -0.3 + 0.6 * i / len(notas)), tm, 1.0)
    return out


def fx_grao(r, ev):
    """grão caindo no balde: toquinho seco + tilintar de lata"""
    t = tt(0.25)
    f = r.uniform(900, 1300)
    y = modal(0.25, [(f, 1.0, 0.015), (f * 2.1, 0.4, 0.01)], r)
    y += hp(r.standard_normal(len(t)), 3000) * np.exp(-t / 0.001) * 0.3
    k = ns(0.035)
    c = G.clink(r, r.uniform(1500, 2300), 0.12, 0.6) * 0.4
    y[k:k + len(c)] += c[: len(y) - k]
    return fades(y, 0.0005, 0.03)


def fx_moeda(r, ev):
    """tilintar de moeda (etiqueta de preço)"""
    out = np.zeros(ns(1.0))
    for i, f in enumerate((1760.0, 2349.0)):
        y = modal(0.9, [(f, 1.0, 0.35), (f * 2.76, 0.3, 0.12), (f * 5.4, 0.1, 0.05)], r)
        out[ns(0.07 * i):ns(0.07 * i) + len(y)] += y * (0.8 + 0.4 * i)
    return fades(out, 0.0005, 0.1)


def fx_impacto(r, ev):
    """tranco de câmera: baque curto e surdo"""
    return G.push_thump(r) * 1.4


def fx_saca(r, ev):
    """saca de café pousando na pilha: baque macio com farelo"""
    t = tt(0.4)
    y = lp(r.standard_normal(len(t)), 260, 2) * np.exp(-t / 0.06) * 2.0
    y += np.exp(-t / 0.08) * np.sin(TAU * 70 * t) * 0.9
    y += bp(r.standard_normal(len(t)), 800, 3000, 1) * np.exp(-t / 0.04) * 0.25
    return fades(y, 0.001, 0.05)


def fx_grilos(r, ev):
    """grilos da mata à noite (leito)"""
    d = float(ev.get("dur", 6.0))
    y = G.crickets(d, r, 3)
    return fades(lp(y, 6500, 1), 0.6, 0.8)


FX = {"bicada": fx_bicada, "plop": fx_plop, "folhas": fx_folhas, "rodo": fx_rodo, "fogo": fx_fogo, "pipoca": fx_pipoca,
      "colher": fx_colher, "carimbo": fx_carimbo, "whoosh": fx_whoosh, "queda": fx_queda, "corte": fx_corte,
      "cresce": fx_cresce, "grao": fx_grao, "moeda": fx_moeda, "impacto": fx_impacto, "saca": fx_saca,
      "grilos": fx_grilos}


def nivelar(x, nivel_lu, leito):
    """leva o efeito ao nível da convenção (ver o cabeçalho) e limita o pico para o limitador não pegar clique"""
    x = st(x)
    cur = integrated(x) if leito else momentary_max(x)
    if not np.isfinite(cur):
        return x
    alvo = REF_SFX + nivel_lu + (6.0 if leito else 0.0)
    g = dbg(alvo - cur)
    pico = np.abs(x).max() * g
    teto = dbg(-3.0 + nivel_lu + (6.0 if leito else 0.0))
    if pico > teto:
        g *= teto / pico
    return x * g


def sintetizar_sfx(cues, N, semente):
    buf = np.zeros((2, N))
    eventos = []
    for i, ev in enumerate(sorted(cues.get("sfx", []), key=lambda e: e["t"])):
        tipo = ev["tipo"]
        if tipo not in FX:
            print(f"AVISO: efeito desconhecido '{tipo}' ignorado", file=sys.stderr)
            continue
        r = rng(semente * 1000 + i)
        y = FX[tipo](r, ev)
        nivel, leito = NIVEIS[tipo]
        nivel = float(ev.get("nivel_lu", nivel))
        y = nivelar(y, nivel, leito)
        if y.ndim == 2 and "pan" in ev and tipo not in ("whoosh", "pipoca", "cresce"):
            y = pan(y.mean(0), float(ev["pan"]))
        place(buf, y, float(ev["t"]), 1.0)
        eventos.append({"t": round(float(ev["t"]), 3), "tipo": tipo, "nivel_lu": nivel, "leito": leito})
    # sala bem curta e discreta para colar os efeitos na cena
    ir = make_ir(0.45, semente + 11, hf=1.4)
    buf = buf + 0.09 * convolve_st(buf, ir)
    return buf, eventos


# ================================================================ música
def marimba(f, vel, r, dur=0.9):
    """marimba: barras 1 : 3,95 : 9,8, decaimento curto, baqueta macia (sem o tremolo do vibrafone)"""
    t = tt(dur)
    k = (440.0 / f) ** 0.4
    y = modal(dur, [(f, 1.0, 0.30 * k + 0.08), (f * 3.95, 0.30 * vel, 0.07), (f * 9.8, 0.08 * vel, 0.025)], r)
    y += hp(r.standard_normal(len(t)), 2500) * np.exp(-t / 0.002) * 0.12 * vel
    return fades(y * vel, 0.001, 0.06)


def chocalho(vel, r):
    """ganzá/chocalho: sopro agudo curtinho"""
    d = 0.09
    t = tt(d)
    return bp(r.standard_normal(len(t)), 5200, 11500, 1) * np.exp(-t / 0.017) * (1 - np.exp(-t / 0.002)) * vel * 0.6


ACORDES = {"Cmaj7": (0, (0, 4, 7, 11)), "Am7": (9, (0, 3, 7, 10)), "Dm7": (2, (0, 3, 7, 10)), "G7": (7, (0, 4, 7, 10)),
           "A7": (9, (0, 4, 7, 10)), "Em7": (4, (0, 3, 7, 10)), "E7": (4, (0, 4, 7, 10))}
PROG = {"bossa": ["Cmaj7", "Am7", "Dm7", "G7", "Cmaj7", "A7", "Dm7", "G7"],
        "choro": ["Cmaj7", "A7", "Dm7", "G7", "Em7", "E7", "Am7", "G7"]}
ESCALA = [0, 2, 4, 5, 7, 9, 11]
# casas de 16avo (16 por compasso)
BAIXO = {"bossa": [(0, 0), (6, 1), (8, 0), (14, 1)],          # (casa, 0 = fundamental / 1 = quinta)
         "choro": [(0, 0), (4, 2), (8, 1), (12, 2)]}          # baixaria: fundamental, terça/sétima, quinta, passagem
CHAVE_VIOLAO = {"bossa": [0, 3, 6, 10, 12], "choro": [0, 6, 10]}
CAVACO = {"bossa": [], "choro": [2, 6, 10, 14]}
RITMOS_MEL = {"bossa": [[0, 3, 6, 8, 10], [0, 2, 4, 8, 12], [3, 6, 10, 12], [0, 6, 8, 11, 14]],
              "choro": [[0, 2, 4, 6, 8, 10, 12, 14], [0, 2, 3, 4, 8, 10, 11, 12], [0, 3, 4, 6, 8, 12, 14],
                        [0, 1, 2, 3, 8, 10, 12], [0, 2, 4, 5, 6, 8, 12]]}
RESPIRO = [[0], [0, 8], [0, 10]]


def pitch_acorde(acorde, base):
    """notas do acorde (MIDI) começando na fundamental mais próxima de base"""
    raiz, iv = ACORDES[acorde]
    m = base - ((base - raiz) % 12)
    return [m + i for i in iv]


def melodia(estilo, loop, r):
    """8 compassos de melodia: lista de compassos, cada um [(casa, midi, vel)]; fortes (casa 0/8) caem em nota do acorde"""
    prog = PROG[estilo]
    escala = [m for m in range(64, 90) if (m % 12) in ESCALA]
    comp, ant = [], 79
    for bi, ac in enumerate(prog):
        if bi in (3, 7):
            casas = RESPIRO[r.integers(len(RESPIRO))]
        elif r.random() < 0.12:
            comp.append([])
            continue
        else:
            casas = RITMOS_MEL[estilo][r.integers(len(RITMOS_MEL[estilo]))]
        raiz, iv = ACORDES[ac]
        tons = [m for m in range(66, 90) if ((m - raiz) % 12) in iv]
        notas = []
        for c in casas:
            if c in (0, 8) or r.random() < 0.15:
                m = min(tons, key=lambda x: abs(x - ant) + r.random() * 2)
            else:
                i = int(np.argmin([abs(x - ant) for x in escala]))
                i = int(np.clip(i + r.choice([-2, -1, -1, 1, 1, 2]), 0, len(escala) - 1))
                m = escala[i]
            ant = m
            notas.append((c, m, 0.55 + 0.35 * (c in (0, 8, 6))))
        comp.append(notas)
    return comp


def render_pulso(b, semente):
    """bossa ou choro lento: baixo de violão, violão (e cavaquinho no choro), marimba e chocalho"""
    est, bpm = b["estilo"], float(b.get("bpm", 96))
    d = (b["fim"] - b["ini"]) + float(b.get("cauda", 0.4))
    sd = 60.0 / bpm / 4.0
    barra = 16 * sd
    out = np.zeros((2, ns(d) + ns(1.2)))
    r = rng(semente)
    prog = PROG[est]
    loops = [melodia(est, 0, rng(semente + 1)), melodia(est, 1, rng(semente + 2))]
    loops[1][:4] = loops[0][:4]       # segundo giro: começa igual e muda no final
    nbar = int(np.ceil(d / barra))
    for k in range(nbar):
        t0 = k * barra
        ac = prog[k % 8]
        raiz, iv = ACORDES[ac]
        # baixo
        for casa, tipo in BAIXO[est]:
            t = t0 + casa * sd
            if t >= d:
                continue
            m = 36 + ((raiz - 36) % 12)
            m += (7 if tipo == 1 else (iv[1] if tipo == 2 else 0))
            if m > 47:
                m -= 12
            f = m2f(m)
            y = pluck(f, 0.85 if casa == 0 else 0.65, r, 0.7, 0.3, 0.2)
            place(out, pan(y, 0.0), t, 0.95)
        # violão (acordes na clave)
        voz = pitch_acorde(ac, 55)
        voz = voz + [voz[1] + 12]
        for casa in CHAVE_VIOLAO[est]:
            t = t0 + casa * sd
            if t >= d:
                continue
            baixo = casa in (0, 6)
            for j, m in enumerate(voz[1:] if not baixo else voz):
                y = pluck(m2f(m), (0.5 if baixo else 0.38) - 0.04 * j, r, 0.5, 0.45, 0.17)
                place(out, pan(y, -0.3), t + j * 0.011, 0.42)
        # cavaquinho (só no choro): palhetada aguda nas contratempos
        for casa in CAVACO[est]:
            t = t0 + casa * sd
            if t >= d:
                continue
            v = pitch_acorde(ac, 69)
            for j, m in enumerate(v[1:]):
                y = pluck(m2f(m), 0.34 - 0.03 * j, r, 0.3, 0.75, 0.12)
                place(out, pan(y, 0.35), t + j * 0.006, 0.4)
        # melodia na marimba (a partir do 2º compasso, para a harmonia entrar primeiro)
        if k >= 1:
            for casa, m, vel in loops[(k // 8) % 2][k % 8]:
                t = t0 + casa * sd
                if t < d:
                    place(out, pan(marimba(m2f(m), vel, r), 0.12), t, 0.55)
        # chocalho em 16avos, com acento nos tempos
        for casa in range(16):
            t = t0 + casa * sd
            if t < d:
                v = 0.9 if casa % 4 == 0 else (0.55 if casa % 2 == 0 else 0.3)
                place(out, pan(chocalho(v * r.uniform(0.8, 1.0), r), 0.25 if casa % 2 else -0.1), t, 0.28)
    return out


def render_noturno(b, semente):
    """pad noturno ('Sabe por quê?'): acordes longos e mornos, graves suaves e notinhas de caixinha de música"""
    d = (b["fim"] - b["ini"]) + float(b.get("cauda", 0.8))
    r = rng(semente)
    out = np.zeros((2, ns(d) + ns(2.0)))
    seq = [[45, 52, 55, 59, 64], [41, 48, 55, 57, 64], [43, 50, 57, 60, 62], [40, 47, 52, 56, 59]]   # Am9, Fmaj9, G6/9, E7
    clen = 4.2
    nacordes = int(np.ceil(d / clen))
    for i in range(nacordes):
        t = i * clen
        if t >= d:
            break
        f = [m2f(m) for m in seq[i % len(seq)]]
        y = pad(f, clen + 0.4, 0.5, r, att=1.1, rel=1.6, warm=700.0, detune=6.0,
                trem=lambda tt_: 1 - 0.12 * (0.5 + 0.5 * np.sin(TAU * 0.35 * tt_)))
        place(out, y, t, 0.9)
    pent = [57, 60, 62, 64, 67, 69, 72, 76]
    t = 0.9
    while t < d - 0.5:
        m = pent[r.integers(len(pent))]
        place(out, pan(musicbox(m2f(m), 0.45, r, 1.8), r.uniform(-0.5, 0.5)), t, 0.35)
        t += r.uniform(1.1, 2.4)
    return out


def sintetizar_trilha(cues, N, semente):
    buf = np.zeros((2, N))
    blocos = []
    ir = make_ir(1.1, semente + 5, hf=1.3)
    for i, b in enumerate(cues.get("musica", [])):
        est = b["estilo"]
        if est == "silencio":
            blocos.append({"ini": b["ini"], "fim": b["fim"], "estilo": est, "folga_lu": None})
            continue
        cauda = float(b.get("cauda", 0.8 if est == "noturno" else 0.4))
        b = dict(b, cauda=cauda)
        seed = semente * 100 + i
        y = render_noturno(b, seed) if est == "noturno" else render_pulso(b, seed)
        y = y + 0.16 * convolve_st(y, ir)
        L = ns(b["fim"] - b["ini"]) + ns(cauda)
        y = y[:, :L]
        fin = ns(0.03)
        y[:, :fin] *= ramp(fin)[None, :]
        fo = ns(cauda)
        y[:, L - fo:] *= ramp(fo)[::-1][None, :]
        place(buf, y, b["ini"], 1.0)
        blocos.append({"ini": b["ini"], "fim": b["fim"], "estilo": est, "bpm": b.get("bpm"),
                       "folga_lu": float(b.get("folga_lu", 11.5 if est == "noturno" else 10.5))})
    # silêncio total: zera tudo o que sobrar dentro de um bloco "silencio" (rabo de reverb, notas que passaram)
    for b in cues.get("musica", []):
        if b["estilo"] == "silencio":
            buf[:, ns(b["ini"]):ns(b["fim"])] = 0.0
    cur = integrated(buf)
    if np.isfinite(cur):
        buf *= dbg(REF_TRILHA - cur)
    return buf, blocos


def main():
    ap = argparse.ArgumentParser(description="Sintetiza a trilha e os efeitos a partir de um cues.json")
    ap.add_argument("--cues", required=True)
    ap.add_argument("--duracao", type=float, required=True, help="duração total em segundos")
    ap.add_argument("--saida-trilha", required=True)
    ap.add_argument("--saida-sfx", required=True)
    ap.add_argument("--semente", type=int, default=7)
    a = ap.parse_args()
    cues = json.load(open(a.cues, encoding="utf-8"))
    N = ns(a.duracao)
    sfx, eventos = sintetizar_sfx(cues, N, a.semente)
    trilha, blocos = sintetizar_trilha(cues, N, a.semente)
    for caminho, x in ((a.saida_trilha, trilha), (a.saida_sfx, sfx)):
        os.makedirs(os.path.dirname(os.path.abspath(caminho)), exist_ok=True)
        write_wav(caminho, x, 24)
    json.dump({"ref_trilha_lufs": REF_TRILHA, "blocos": blocos}, open(a.saida_trilha + ".meta.json", "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    json.dump({"ref_sfx_lufs": REF_SFX, "eventos": eventos}, open(a.saida_sfx + ".meta.json", "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print(f"trilha: {a.saida_trilha}  ({integrated(trilha):.1f} LUFS, {len(blocos)} blocos)")
    print(f"efeitos: {a.saida_sfx}  ({len(eventos)} eventos)")


if __name__ == "__main__":
    main()

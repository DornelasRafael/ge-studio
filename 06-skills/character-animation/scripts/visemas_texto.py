"""visemas_texto.py: formatos de boca (A, E, O, U, M, F, X) a partir das palavras com tempo + volume do áudio. Só stdlib + ffmpeg.

  python visemas_texto.py <palavras.json> <audio.wav> <saida.json> [--ini 0] [--fim 6] [--fps 30]

palavras.json: [{"p": "panela", "i": 0.22, "f": 0.56}, ...] (ou "palavra"/"ini"/"fim"), tempos do áudio dado.
Saída (tempos relativos a --ini): [{"t": 0.22, "f": "A", "a": 0.8}, ...] para templates/nucleo/rosto2d.js.
Regra: em cada palavra, as letras viram formas (vogal = A/E/O/U; m, b, p = M; f, v = F), repetidas seguidas se juntam,
espalhadas igualmente pela duração da palavra; pausas acima de 0,12 s voltam ao repouso (X).
A abertura "a" sai do volume da voz naquele instante (0,45 a 1).
"""
import array, json, math, subprocess, sys, unicodedata

MAPA = {"a": "A", "e": "E", "i": "E", "o": "O", "u": "U", "m": "M", "b": "M", "p": "M", "f": "F", "v": "F"}


def letras(p):
    s = unicodedata.normalize("NFD", p.lower())
    return "".join(ch for ch in s if unicodedata.category(ch) != "Mn" and ch.isalpha())


def formas(p):
    out = []
    for ch in letras(p):
        f = MAPA.get(ch)
        if f and (not out or out[-1] != f):
            out.append(f)
    return out or ["E"]


def volume(audio, fps):
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", audio, "-af", "highpass=f=200,lowpass=f=3500",
                        "-f", "s16le", "-ac", "1", "-ar", "16000", "-"], capture_output=True, check=True).stdout
    x = array.array("h"); x.frombytes(b); hop = 16000 // fps
    db = []
    for i in range(len(x) // hop):
        seg = x[i * hop:(i + 1) * hop]
        db.append(10 * math.log10(sum(v * v for v in seg) / len(seg) + 1e-9))
    topo = sorted(db)[int(len(db) * 0.95)]
    return [min(1.0, max(0.0, (d - (topo - 28)) / 24)) for d in db]


def main():
    a = sys.argv[1:]
    op = {a[k][2:]: float(a[k + 1]) for k in range(len(a) - 1) if a[k].startswith("--")}
    pos = [x for k, x in enumerate(a) if not x.startswith("--") and (k == 0 or not a[k - 1].startswith("--"))]
    pal, audio, saida = pos
    ini, fim, fps = op.get("ini", 0.0), op.get("fim", 1e9), int(op.get("fps", 30))
    P = json.load(open(pal, encoding="utf-8"))
    P = [{"p": w.get("p", w.get("palavra")), "i": w.get("i", w.get("ini")), "f": w.get("f", w.get("fim"))} for w in P]
    P = [w for w in P if w["f"] > ini and w["i"] < fim]
    vol = volume(audio, fps)
    nivel = lambda t: vol[min(len(vol) - 1, max(0, int(t * fps)))]
    out, ant_fim = [{"t": 0.0, "f": "X", "a": 1}], None
    for w in P:
        if ant_fim is not None and w["i"] - ant_fim > 0.12:
            out.append({"t": round(ant_fim + 0.04 - ini, 3), "f": "X", "a": 1})
        fs = formas(w["p"]); d = (w["f"] - w["i"]) / len(fs)
        for k, f in enumerate(fs):
            t = w["i"] + k * d
            out.append({"t": round(max(0, t - ini), 3), "f": f, "a": round(0.45 + 0.55 * nivel(t + d / 2), 2)})
        ant_fim = w["f"]
    if ant_fim is not None:
        out.append({"t": round(ant_fim + 0.04 - ini, 3), "f": "X", "a": 1})
    out.sort(key=lambda v: v["t"])
    json.dump(out, open(saida, "w", encoding="utf-8"))
    print(json.dumps({"formas": len(out), "palavras": len(P), "saida": saida}, ensure_ascii=False))


if __name__ == "__main__":
    main()

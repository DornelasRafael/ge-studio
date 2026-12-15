#!/usr/bin/env python3
"""Tempo exato de cada palavra por ALINHAMENTO FORÇADO (WhisperX + wav2vec2), em qualquer idioma: IDIOMA=pt|en|es... (padrão en).

O whisper-cli dá o texto (e os trechos); o WhisperX alinha cada palavra ao fonema no áudio. Resolve o erro do
alinhamento pela energia da voz, que espalha as palavras de forma linear dentro de fala contínua e erra até 0,5 s.

    IDIOMA=en ~/.motion-edit-yt/venv/bin/python tools/alinhar_palavras_idioma.py <video|audio> <saida.json>
        [--texto texto_votado.txt]   usa o texto já corrigido/votado em vez do whisper-cli (um trecho só)
        [--modelo medium|small]      modelo do whisper-cli para o texto (padrão medium)

Saída: [{"w": palavra, "t": início, "e": fim, "score": confiança 0–1}] (s). Palavra sem tempo (número escrito em
algarismo, símbolo) herda o tempo dos vizinhos e sai com score null — conferir essas.
"""
import argparse, json, os, subprocess, sys, tempfile

MODELS = os.path.expanduser("~/.cache/hyperframes/whisper/models")

ap = argparse.ArgumentParser()
ap.add_argument("fonte")
ap.add_argument("saida")
ap.add_argument("--texto")
ap.add_argument("--modelo", default="medium")
a = ap.parse_args()

import whisperx  # noqa: E402  (só no venv ~/.motion-edit-yt/venv)

tmp = tempfile.mkdtemp()
wav = os.path.join(tmp, "a.wav")
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", a.fonte, "-ar", "16000", "-ac", "1", wav], check=True)
audio = whisperx.load_audio(wav)
dur = len(audio) / 16000

if a.texto:
    segs = [{"start": 0.0, "end": dur, "text": open(a.texto, encoding="utf-8").read().strip()}]
elif a.modelo in ("large-v3", "large-v3-turbo"):
    # faster-whisper (CTranslate2) já está no cache do Hugging Face: Systran/faster-whisper-large-v3
    asr = whisperx.load_model(a.modelo, device="cpu", compute_type="int8", language=os.environ.get("IDIOMA","en"))
    segs = [{"start": s["start"], "end": s["end"], "text": s["text"].strip()}
            for s in asr.transcribe(audio, batch_size=8, language=os.environ.get("IDIOMA","en"))["segments"] if s["text"].strip()]
else:
    base = os.path.join(tmp, "seg")
    subprocess.run(["whisper-cli", "-m", os.path.join(MODELS, f"ggml-{a.modelo}.bin"), "-f", wav, "-l", os.environ.get("IDIOMA","en"),
                    "-bs", "8", "-bo", "8", "-oj", "-of", base], check=True, capture_output=True)
    segs = [{"start": s["offsets"]["from"] / 1000, "end": s["offsets"]["to"] / 1000, "text": s["text"].strip()}
            for s in json.load(open(base + ".json"))["transcription"] if s["text"].strip()]

# teto (2026-11-13): trecho que termina depois do fim do áudio estica o tempo de todas as palavras dele
segs = [dict(s, end=min(s["end"], dur)) for s in segs if s["start"] < dur]
modelo, meta = whisperx.load_align_model(language_code=os.environ.get("IDIOMA","en"), device="cpu")
r = whisperx.align(segs, modelo, meta, audio, device="cpu", return_char_alignments=False)
pal = []
for s in r["segments"]:
    for w in s.get("words", []):
        pal.append({"w": w["word"], "t": w.get("start"), "e": w.get("end"), "score": w.get("score")})
for i, p in enumerate(pal):                         # sem tempo: entre os vizinhos
    if p["t"] is None:
        ant = next((x["e"] for x in reversed(pal[:i]) if x["e"] is not None), 0.0)
        pro = next((x["t"] for x in pal[i + 1:] if x["t"] is not None), ant)
        p["t"], p["e"] = ant, max(ant, pro)
for p in pal:
    p["t"], p["e"] = round(p["t"], 3), round(p["e"], 3)
    if p["score"] is not None:
        p["score"] = round(p["score"], 3)
json.dump(pal, open(a.saida, "w"), ensure_ascii=False, indent=0)
fracas = [p for p in pal if p["score"] is not None and p["score"] < 0.4]
print(f"{len(pal)} palavras, {dur:.1f} s -> {a.saida}" + (f" | {len(fracas)} com confiança < 0,4" if fracas else ""))

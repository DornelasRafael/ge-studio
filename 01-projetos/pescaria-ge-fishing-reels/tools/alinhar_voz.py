"""alinhar_voz.py: encaixa outra narração no tempo das cenas já montadas (que seguem a narração aprovada do Antonio).

Corta a narração nova em trechos (nas pausas), acha o começo da fala de cada trecho e o coloca no instante em que o trecho
equivalente começa na narração do Antonio, sem acelerar nem esticar a voz. Assim o vídeo não muda.
Uso: python tools/alinhar_voz.py   (lê pecas/narracao-kokoro.wav, grava pecas/narracao-kokoro-alinhada.wav)
"""
import os, json, wave
import numpy as np

P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENT = os.path.join(P, 'pecas', 'narracao-kokoro.wav')
SAI = os.path.join(P, 'pecas', 'narracao-kokoro-alinhada.wav')
DUR = 18.0                                             # segundos (a voz do Antonio tem 17,95)

# trechos da narração do Kokoro: [corte inicial, corte final] nas pausas (silencedetect + transcrição, 27/11/2026)
# e o instante (na narração do Antonio) em que a fala do trecho deve começar
TRECHOS = [
    ('Pra quem vive a pescaria de verdade,',      0.00,  2.54,  0.05),
    ('a Gê É Fishing criou a camisa certa.',       2.54,  5.27,  2.43),
    ('Estampa total, gola alta com zíper,',        5.27,  8.03,  5.03),
    ('feita pra acompanhar você ... último lance', 8.03, 11.76,  7.77),
    ('e vestir a sua turma inteira.',             11.76, 14.10, 11.15),
    ('Com a marca do seu grupo.',                 14.10, 16.27, 13.21),
    ('Vem pra maior,',                            16.27, 17.47, 15.03),
    ('vem pra melhor,',                           17.47, 18.42, 16.05),
    ('vem pra Gê É!',                             18.42, 19.52, 17.15),   # "GE" cai em ~17,45 (17,70 no vídeo)
]

with wave.open(ENT, 'rb') as w:
    sr, ch, sw = w.getframerate(), w.getnchannels(), w.getsampwidth()
    x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
assert ch == 1 and sw == 2, 'esperava WAV mono 16 bits'

def inicio_fala(seg, limiar_db=-35.0, janela=0.01):
    n = int(sr * janela)
    for i in range(0, len(seg) - n, n):
        if 20 * np.log10(np.sqrt(np.mean(seg[i:i + n] ** 2)) + 1e-9) > limiar_db:
            return i / sr
    return 0.0

out = np.zeros(int(DUR * sr), dtype=np.float32)
log, fim_anterior = [], -1.0
for txt, a, b, alvo in TRECHOS:
    seg = x[int(a * sr):int(b * sr)].copy()
    f = int(0.008 * sr); seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f)
    on = inicio_fala(seg)
    pos = alvo - on                                    # onde o trecho começa na saída
    i0 = int(round(pos * sr)); i1 = min(len(out), i0 + len(seg))
    out[max(0, i0):i1] += seg[max(0, -i0):i1 - i0]
    # fim da fala do trecho (para conferir que não encosta no próximo)
    rev = inicio_fala(seg[::-1])
    fim = pos + len(seg) / sr - rev
    log.append({'trecho': txt, 'fala_comeca': round(alvo, 3), 'fala_termina': round(fim, 3),
                'pausa_antes': round(alvo - fim_anterior, 3) if fim_anterior > 0 else None})
    fim_anterior = fim

# mesmo volume da narração do Antonio (-20,6 LUFS; o Kokoro saiu com -25,8), para a trilha e os efeitos ficarem na mesma proporção
GANHO_DB = 5.2
out *= 10 ** (GANHO_DB / 20)
pico = float(np.max(np.abs(out)))
assert pico < 0.97, f'o ganho estoura a voz (pico {pico:.2f})'
with wave.open(SAI, 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes())
json.dump({'entrada': ENT, 'saida': SAI, 'duracao_s': DUR, 'pico': round(pico, 3), 'trechos': log},
          open(SAI[:-4] + '.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for l in log:
    print(f"{l['fala_comeca']:6.2f}-{l['fala_termina']:6.2f}  pausa antes {l['pausa_antes']}  {l['trecho']}")
print('ok:', SAI, 'pico', round(pico, 3))

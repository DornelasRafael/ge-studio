"""alinhar_palavras.py: tempo de cada palavra da narração, com a grafia EXATA do roteiro (diretor-animacao).

Roda o faster-whisper local (word_timestamps) na narração e casa as palavras ouvidas com as do roteiro (difflib), para a
legenda sair com a grafia e a pontuação do texto aprovado e o tempo da fala real. Palavras do roteiro que o Whisper não
casou recebem tempo interpolado entre as vizinhas (e são contadas no relatório).

Python: o do ambiente da motion-edit-yt (tem faster-whisper):
  & "$env:USERPROFILE\.motion-edit-yt\venv\Scripts\python.exe" alinhar_palavras.py --audio pecas/narracao.wav \
      --roteiro roteiro/roteiro.txt --saida pecas/palavras.json [--modelo small]
Saída: [{"palavra": "Café", "ini": 0.12, "fim": 0.48, "frase": 0, "casada": true}, ...]
"""
import argparse, difflib, json, re, sys, unicodedata


def norm(p):
    p = unicodedata.normalize('NFD', p.lower())
    p = ''.join(c for c in p if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z0-9]', '', p)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--audio', required=True); ap.add_argument('--roteiro', required=True)
    ap.add_argument('--saida', required=True); ap.add_argument('--modelo', default='small')
    a = ap.parse_args()
    from faster_whisper import WhisperModel
    frases = [l.strip() for l in open(a.roteiro, encoding='utf-8-sig') if l.strip()]
    alvo = []  # (palavra com pontuação, índice da frase)
    for i, f in enumerate(frases):
        for w in f.split():
            alvo.append((w, i))
    modelo = WhisperModel(a.modelo, device='cpu', compute_type='int8')
    # lê o áudio pelo ffmpeg (a leitura interna do faster-whisper falha com algumas versões da biblioteca av)
    import subprocess, numpy as np
    bruto = subprocess.run(['ffmpeg', '-v', 'error', '-i', a.audio, '-f', 'f32le', '-ac', '1', '-ar', '16000', '-'],
                           capture_output=True, check=True).stdout
    audio = np.frombuffer(bruto, dtype=np.float32)
    segs, _ = modelo.transcribe(audio, language='pt', word_timestamps=True, vad_filter=False,
                                initial_prompt=' '.join(frases[:3]))
    ouvidas = [(w.word.strip(), w.start, w.end) for s in segs for w in (s.words or []) if w.word.strip()]
    A = [norm(w) for w, _ in alvo]
    B = [norm(w) for w, _, _ in ouvidas]
    sm = difflib.SequenceMatcher(a=A, b=B, autojunk=False)
    tempos = [None] * len(alvo)
    for bloco in sm.get_matching_blocks():
        for k in range(bloco.size):
            _, ini, fim = ouvidas[bloco.b + k]
            tempos[bloco.a + k] = (ini, fim)
    casadas = sum(t is not None for t in tempos)
    # interpola as que faltaram entre as vizinhas casadas
    for i, t in enumerate(tempos):
        if t is None:
            ant = next((tempos[j][1] for j in range(i - 1, -1, -1) if tempos[j]), 0.0)
            prox_j = next((j for j in range(i + 1, len(tempos)) if tempos[j]), None)
            prox = tempos[prox_j][0] if prox_j is not None else ant + 0.3
            n = (prox_j if prox_j is not None else len(tempos)) - i
            passo = max(prox - ant, 0.05) / (n + 1)
            tempos[i] = (ant + passo * 0.2, ant + passo)
    out = [{'palavra': w, 'ini': round(t[0], 3), 'fim': round(t[1], 3), 'frase': fi,
            'casada': norm(w) in B} for (w, fi), t in zip(alvo, tempos)]
    with open(a.saida, 'w', encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False, indent=0)
    print(f'{a.saida}: {len(out)} palavras, {casadas} casadas com o Whisper ({100 * casadas / len(out):.0f}%), '
          f'fala de {out[0]["ini"]:.2f} a {out[-1]["fim"]:.2f} s')
    print('ouvido:', ' '.join(w for w, _, _ in ouvidas))


if __name__ == '__main__':
    main()

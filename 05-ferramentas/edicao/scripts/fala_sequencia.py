"""Etapa motion-mapa: a fala no tempo da sequência (pelos segmentos de _CLAUDE/cortes.json).

  python fala_sequencia.py <pasta do projeto>                  -> _CLAUDE/motion/fala_sequencia.txt (uma frase por linha)
  python fala_sequencia.py <pasta do projeto> --palavras 0 8.5 -> tempo de cada palavra só desse trecho (s da sequência)
Tempo da sequência = na_sequencia do segmento + (tempo no bruto - início do corte), em quadros da entrega (cortes.json fps).
Palavras fora do trecho cortado ficam de fora. No fim de cada segmento sai o tempo exato do corte.
"""
import argparse
import json
from pathlib import Path


def tc(s, fps):
    q = round(s * fps)
    return f'{q // fps // 60:02d}:{q // fps % 60:02d}.{q % fps:02d}'


def carregar(projeto):
    claude = projeto / '_CLAUDE'
    cortes = json.loads((claude / 'cortes.json').read_text(encoding='utf-8'))
    palavras = json.loads((claude / 'preparar' / 'palavras.json').read_text(encoding='utf-8'))
    fps, saida = cortes['fps'], []
    for seg in cortes['segmentos']:
        ws = []
        for w in palavras.get(seg['arquivo'], []):
            if w['f'] <= seg['inicio'] or w['i'] >= seg['fim']:
                continue
            desloc = seg['na_sequencia'] - seg['inicio']
            ws.append({'p': w['p'], 'i': round((max(w['i'], seg['inicio']) + desloc) * fps) / fps,
                       'f': round((min(w['f'], seg['fim']) + desloc) * fps) / fps, 'conf': w.get('conf', 1)})
        fim = seg['na_sequencia'] + seg['fim'] - seg['inicio']
        saida.append((seg, ws, round(fim * fps) / fps))
    return cortes, saida


def frases(ws, pausa=0.35):
    atual = []
    for k, w in enumerate(ws):
        atual.append(w)
        prox = ws[k + 1] if k + 1 < len(ws) else None
        if prox is None or w['p'][-1] in '.?!' or prox['i'] - w['f'] >= pausa:
            yield atual
            atual = []


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('projeto')
    ap.add_argument('--palavras', nargs=2, type=float, metavar=('INI', 'FIM'))
    a = ap.parse_args()
    projeto = Path(a.projeto).resolve()
    cortes, segs = carregar(projeto)
    fps = cortes['fps']
    if a.palavras:
        for seg, ws, _ in segs:
            for w in ws:
                if a.palavras[0] <= w['i'] <= a.palavras[1]:
                    duvida = '  (conferir)' if w['conf'] < 0.6 else ''
                    print(f"{w['i']:7.3f} {w['f']:7.3f}  s{seg['id']:02d}  {w['p']}{duvida}")
        return
    linhas = [f"# Fala no tempo da sequência (cortes v{cortes['versao']}, {fps} qps, total {tc(cortes['duracao'], fps)}"
              f" = {cortes['duracao']:.3f} s)", '# tempo mm:ss.qq | segmento | frase   ;  [CORTE] = tempo exato do fim do segmento']
    for seg, ws, fim in segs:
        linhas.append(f"== s{seg['id']:02d} {seg['arquivo']}  começa {tc(seg['na_sequencia'], fps)} ({seg['na_sequencia']:.3f} s)")
        for fr in frases(ws):
            linhas.append(f"{tc(fr[0]['i'], fps)}-{tc(fr[-1]['f'], fps)}  s{seg['id']:02d}  "
                          f"({fr[0]['i']:.2f}-{fr[-1]['f']:.2f})  {' '.join(w['p'] for w in fr)}")
        for nota in seg.get('notas', []):
            linhas.append(f'   nota: {nota}')
        linhas.append(f'   [CORTE] {tc(fim, fps)} = {fim:.3f} s')
    destino = projeto / '_CLAUDE' / 'motion' / 'fala_sequencia.txt'
    destino.parent.mkdir(exist_ok=True)
    destino.write_text('\n'.join(linhas) + '\n', encoding='utf-8')
    print('\n'.join(linhas))
    print(destino)


if __name__ == '__main__':
    main()

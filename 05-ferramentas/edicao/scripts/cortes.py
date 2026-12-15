"""Etapa cortes: apara as pontas de cada take, na ordem aprovada, e gera lista, XML do Premiere e MP4 de rascunho.

  python cortes.py <pasta do projeto> --ordem IMG_1.MOV,IMG_2.MOV [--versao 01] [--marca "IMG_1.MOV:texto"]...
Precisa de _CLAUDE/preparar/ (preparar.py). Não altera os originais.
Gera também um XML curto (3 clipes: primeiro, um de 60 qps se houver, último) para testar no Premiere.
"""
import argparse
import json
import subprocess
from pathlib import Path

import xml_premiere as xp

FPS = xp.FPS
ANTES, DEPOIS = 0.10, 0.15   # folga (s) em volta do som, para não comer sílaba


def bordas(silencios, duracao):
    """Início e fim pela energia: tira o silêncio das pontas."""
    ini = max([b for a, b in silencios if a <= 1.0 and b <= 1.6], default=0.0)
    fim = min([a for a, b in silencios if b >= duracao - 0.5], default=duracao)
    return max(ini - ANTES, 0.0), min(fim + DEPOIS, duracao)


def sequencia(segmentos, inv, brutos):
    clipes, t = [], 0
    for n, seg in enumerate(segmentos, 1):
        i = inv[seg['arquivo']]
        e, s = round(seg['inicio'] * FPS), round(seg['fim'] * FPS)
        giro = -i['rotacao'] % 360   # iPhone grava deitado; o Premiere não aplica a marca sozinho pelo XML
        deitado = giro in (90, 270)
        midia = {'id': f'm{n}', 'caminho': brutos / seg['arquivo'], 'audio': True, 'fps': round(i['fps']),
                 'quadros': round(i['duracao'] * i['fps']), 'largura': i['altura' if deitado else 'largura'], 'altura': i['largura' if deitado else 'altura']}
        escala = round(100 * xp.W / i['largura'], 3)   # 4K numa sequência 1080x1920
        clipes.append({'giro': giro, 'nome': f"{n:02d} {seg['arquivo']}", 'midia': midia, 'ini': t, 'entrada': e, 'saida': s,
                       'zoom': [(0, escala), (s - e - 1, escala)]})
        t += s - e
    return clipes, t


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('projeto')
    ap.add_argument('--ordem', required=True)
    ap.add_argument('--versao', default='01')
    ap.add_argument('--marca', action='append', default=[])
    a = ap.parse_args()
    projeto = Path(a.projeto).resolve()
    claude = projeto / '_CLAUDE'
    estado = json.loads((claude / 'projeto.json').read_text(encoding='utf-8'))
    brutos = projeto / estado['brutos']

    def ler(n):
        return json.loads((claude / 'preparar' / n).read_text(encoding='utf-8'))

    inv = {i['arquivo']: i for i in ler('inventario.json')}
    sil, palavras = ler('silencios.json'), ler('palavras.json')
    nome = f"{projeto.name.replace(' ', '_')}_cortes_v{a.versao}"
    destino_xml, destino_mp4 = projeto / 'out' / f'{nome}.xml', projeto / 'out' / f'{nome}.mp4'
    if destino_xml.exists() or destino_mp4.exists():
        raise SystemExit(f'{nome} já existe: use outra --versao')

    segmentos = []
    for n, arq in enumerate(a.ordem.split(','), 1):
        ini, fim = bordas(sil[arq]['silencios'], inv[arq]['duracao'])
        e, s = round(ini * FPS), min(round(fim * FPS), int(inv[arq]['duracao'] * FPS))
        segmentos.append({'id': n, 'arquivo': arq, 'inicio': e / FPS, 'fim': s / FPS,
                          'texto': ' '.join(w['p'] for w in palavras[arq][:6])})
    clipes, total = sequencia(segmentos, inv, brutos)
    for seg, c in zip(segmentos, clipes):
        seg['na_sequencia'] = c['ini'] / FPS

    marcas = []
    for m in a.marca:
        arq, texto = m.split(':', 1)
        q = next(c['ini'] for c in clipes if c['nome'].endswith(arq))
        marcas.append((q, 'conferir', texto))
    destino_xml.write_text(xp.montar(nome, clipes, [], marcas), encoding='utf-8')

    de60 = [s for s in segmentos[1:-1] if inv[s['arquivo']]['fps'] > 31]
    curto, _ = sequencia([segmentos[0], de60[0] if de60 else segmentos[1], segmentos[-1]], inv, brutos)
    teste = projeto / 'out' / f'teste_curto_premiere_v{a.versao}.xml'
    teste.write_text(xp.montar(teste.stem, curto, [], [(0, 'teste', 'conferir enquadramento, tempo e audio')]),
                     encoding='utf-8')

    cmd, filtro, rotulos = ['ffmpeg', '-v', 'error', '-n'], [], ''
    for k, seg in enumerate(segmentos):
        dur = seg['fim'] - seg['inicio']
        cmd += ['-ss', f"{seg['inicio']:.4f}", '-t', f'{dur:.4f}', '-i', str(brutos / seg['arquivo'])]
        filtro.append(f'[{k}:v]fps={FPS},scale=540:960,setsar=1,trim=end_frame={round(dur * FPS)},setpts=PTS-STARTPTS[v{k}];'
                      f'[{k}:a]atrim=0:{dur:.4f},asetpts=PTS-STARTPTS,afade=t=in:d=0.033,'
                      f'afade=t=out:st={dur - 0.033:.4f}:d=0.033[a{k}]')
        rotulos += f'[v{k}][a{k}]'
    filtro.append(f'{rotulos}concat=n={len(segmentos)}:v=1:a=1[v][a]')
    cmd += ['-filter_complex', ';'.join(filtro), '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'veryfast',
            '-crf', '23', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', str(destino_mp4)]
    subprocess.run(cmd, check=True)

    (claude / 'cortes.json').write_text(json.dumps({'versao': a.versao, 'fps': FPS, 'duracao': total / FPS,
                                                    'segmentos': segmentos}, ensure_ascii=False, indent=1), encoding='utf-8')
    estado['etapas']['cortes'] = 'aguardando_aprovacao'
    (claude / 'projeto.json').write_text(json.dumps(estado, ensure_ascii=False, indent=2), encoding='utf-8')
    for s in segmentos:
        print(f"{s['na_sequencia']:6.2f}  {s['arquivo']}  {s['inicio']:.2f}-{s['fim']:.2f}  {s['texto']}")
    print(f'total {total / FPS:.2f} s\n{destino_xml}\n{destino_mp4}\n{teste}')


if __name__ == '__main__':
    main()

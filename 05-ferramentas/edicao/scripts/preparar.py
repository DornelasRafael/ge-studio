"""Etapa preparar: inventário, transcrição por palavra e por frase, silêncios e sons sem palavra.

Uso (venv da motion-edit-yt):  python preparar.py <pasta do projeto> [--termos "nomes, próprios"]
Lê os vídeos da pasta indicada em _CLAUDE/projeto.json ("brutos"). Não altera os originais.
Saída em _CLAUDE/preparar/: inventario.json, palavras.json, frases.txt, silencios.json.
"""
import argparse
import json
import re
import subprocess
from pathlib import Path

import numpy as np
from faster_whisper import WhisperModel

TAXA = 16000
PAUSA = 0.3          # s: silêncio mapeado
RUIDO = '-35dB'      # limiar do silencedetect


def rodar(*args):
    return subprocess.run(args, capture_output=True, check=True)


def inventariar(arq):
    d = json.loads(rodar('ffprobe', '-v', 'error', '-of', 'json', '-show_format', '-show_streams', str(arq)).stdout)
    v = next(s for s in d['streams'] if s['codec_type'] == 'video')
    n, den = map(int, v['r_frame_rate'].split('/'))
    mn, mden = map(int, v['avg_frame_rate'].split('/'))
    fps, medio = n / den, mn / mden
    rotacao = next((x['rotation'] for x in v.get('side_data_list', []) if 'rotation' in x), 0)
    largura, altura = (v['height'], v['width']) if abs(rotacao) == 90 else (v['width'], v['height'])
    return {'arquivo': arq.name, 'duracao': round(float(d['format']['duration']), 3), 'fps': round(fps, 3),
            'fps_medio': round(medio, 3), 'vfr_suspeito': abs(fps - medio) > 0.5, 'largura': largura, 'altura': altura,
            'rotacao': rotacao, 'codec': v['codec_name'], 'tem_audio': any(s['codec_type'] == 'audio' for s in d['streams']),
            'gravado_em': d['format'].get('tags', {}).get('creation_time')}


def silencios(arq, duracao):
    log = rodar('ffmpeg', '-hide_banner', '-nostats', '-i', str(arq), '-vn', '-af',
                f'silencedetect=noise={RUIDO}:d={PAUSA}', '-f', 'null', '-').stderr.decode('utf-8', 'replace')
    ini = [float(x) for x in re.findall(r'silence_start: (-?[\d.]+)', log)]
    fim = [float(x) for x in re.findall(r'silence_end: (-?[\d.]+)', log)]
    fim += [duracao] * (len(ini) - len(fim))
    return [[round(max(a, 0), 2), round(b, 2)] for a, b in zip(ini, fim)]


def ouvir(modelo, audio, deslocamento=0.0, contexto=None):
    segs, _ = modelo.transcribe(audio, language='pt', word_timestamps=True, vad_filter=False,
                                condition_on_previous_text=False, initial_prompt=contexto)
    return [{'p': w.word.strip(), 'i': round(w.start + deslocamento, 2), 'f': round(w.end + deslocamento, 2),
             'conf': round(w.probability, 2)} for s in segs for w in (s.words or []) if w.word.strip()]


def sons_sem_palavra(sil, palavras, duracao, minimo=0.4):
    """Trechos com som (fora dos silêncios) que nenhuma palavra cobre."""
    cobertos = sorted(sil + [[w['i'] - 0.15, w['f'] + 0.15] for w in palavras])
    buracos, fim = [], 0.0
    for a, b in cobertos + [[duracao, duracao]]:
        if a - fim >= minimo:
            buracos.append([round(fim, 2), round(a, 2)])
        fim = max(fim, b)
    return buracos


def frases(palavras):
    grupo = []
    for i, w in enumerate(palavras):
        grupo.append(w)
        prox = palavras[i + 1] if i + 1 < len(palavras) else None
        if prox is None or w['p'][-1] in '.?!' or prox['i'] - w['f'] >= 0.6:
            yield grupo
            grupo = []


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('projeto')
    ap.add_argument('--termos', default=None)
    ap.add_argument('--modelo', default='small')
    a = ap.parse_args()
    projeto = Path(a.projeto)
    estado = json.loads((projeto / '_CLAUDE' / 'projeto.json').read_text(encoding='utf-8'))
    saida = projeto / '_CLAUDE' / 'preparar'
    saida.mkdir(exist_ok=True)
    arquivos = [p for p in (projeto / estado['brutos']).iterdir() if p.suffix.lower() in ('.mov', '.mp4', '.mts', '.mkv')]
    inventario = sorted((inventariar(p) for p in arquivos), key=lambda x: (x['gravado_em'] or '', x['arquivo']))
    modelo = WhisperModel(a.modelo, device='cpu', compute_type='int8')

    tudo, mapa, linhas = {}, {}, []
    for item in inventario:
        nome = item['arquivo']
        arq = projeto / estado['brutos'] / nome
        if not item['tem_audio']:
            linhas.append(f'== {nome}: SEM ÁUDIO')
            continue
        pcm = rodar('ffmpeg', '-v', 'error', '-i', str(arq), '-vn', '-f', 'f32le', '-ac', '1', '-ar', str(TAXA), '-').stdout
        audio = np.frombuffer(pcm, np.float32)
        palavras = ouvir(modelo, audio, contexto=a.termos)
        sil = silencios(arq, item['duracao'])
        suspeitos = []
        for ini, fim in sons_sem_palavra(sil, palavras, item['duracao']):
            achado = ouvir(modelo, audio[int(ini * TAXA):int(fim * TAXA)], ini)
            suspeitos.append({'trecho': [ini, fim], 'ouvido': ' '.join(w['p'] for w in achado)})
        tudo[nome] = palavras
        mapa[nome] = {'silencios': sil, 'sons_sem_palavra': suspeitos}
        linhas.append(f"== {nome} ({item['duracao']:.2f} s, {item['fps']:g} fps)")
        anterior = 0.0
        for g in frases(palavras):
            if g[0]['i'] - anterior >= PAUSA:
                linhas.append(f"   [pausa {g[0]['i'] - anterior:.2f} s]")
            fracas = [w['p'] for w in g if w['conf'] < 0.5]
            aviso = f"   (conferir: {', '.join(fracas)})" if fracas else ''
            linhas.append(f"{g[0]['i']:6.2f}-{g[-1]['f']:6.2f}  {' '.join(w['p'] for w in g)}{aviso}")
            anterior = g[-1]['f']
        if item['duracao'] - anterior >= PAUSA:
            linhas.append(f"   [pausa {item['duracao'] - anterior:.2f} s]")
        for s in suspeitos:
            linhas.append(f"   (som sem palavra {s['trecho'][0]:.2f}-{s['trecho'][1]:.2f}; segunda escuta: '{s['ouvido']}')")

    def gravar(nome, dado):
        (saida / nome).write_text(json.dumps(dado, ensure_ascii=False, indent=1), encoding='utf-8')

    gravar('inventario.json', inventario)
    gravar('palavras.json', tudo)
    gravar('silencios.json', mapa)
    (saida / 'frases.txt').write_text('\n'.join(linhas) + '\n', encoding='utf-8')
    estado['etapas']['preparar'] = 'aguardando_aprovacao'
    (projeto / '_CLAUDE' / 'projeto.json').write_text(json.dumps(estado, ensure_ascii=False, indent=2), encoding='utf-8')
    for i in inventario:
        print(i['arquivo'], i['duracao'], i['fps'], f"{i['largura']}x{i['altura']}", i['gravado_em'],
              'VFR?' if i['vfr_suspeito'] else '')
    print('\n'.join(linhas))


if __name__ == '__main__':
    main()

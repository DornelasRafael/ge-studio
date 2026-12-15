"""sfx.py: etapa sfx (efeitos e trilha da biblioteca local) e mixagem.

  python sfx.py montar <pasta> <versao>     lê _CLAUDE/som/plano_sfx_<versao>.json e grava:
        pecas/sfx_<versao>/sfxNN_<som>.wav (cada efeito já cortado, alinhado ao próprio início e nivelado: entra no XML a 0 dB)
        _CLAUDE/som/<versao>/voz.wav, efeitos.wav, trilha.wav, mix.wav (mix a -14 LUFS, pico -1 dBTP) e relatorio.txt
  python sfx.py analisar <arquivo>...       duração, silêncio inicial e tempo até o pico

Nascido no vídeo "Tendencia Esportiva" (02/12/2026). Regras: guias/etapa-sfx.md. Voz refeita dos ORIGINAIS com os mesmos cortes
do cortes.py (fades de 1 quadro). Nível de cada efeito pela loudness da voz (alvo = voz - "abaixo" dB, medido no RMS da parte ativa).
Conferência: em cada janela de efeito, a loudness de curto prazo de efeitos+trilha fica abaixo da voz.
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

SR, FPS = 48000, 30
# Efeitos: 1º a biblioteca do usuário (CC0, onde entra todo efeito novo baixado); depois a do media-use.
SFX = [Path('C:/GE_Studio/02-biblioteca/sfx'),
       Path.home() / '.claude' / 'skills' / 'media-use' / 'audio' / 'assets' / 'sfx']
TRILHAS = Path('C:/GE_Studio/02-biblioteca/trilhas')


def achar_sfx(nome):
    for d in SFX:
        if (d / nome).exists():
            return d / nome
    sys.exit(f'efeito não achado: {nome} (procurei em {", ".join(map(str, SFX))})')


def ler(arq, filtro=None, ss=None, t=None):
    cmd = ['ffmpeg', '-v', 'error']
    if ss is not None:
        cmd += ['-ss', f'{ss:.4f}']
    if t is not None:
        cmd += ['-t', f'{t:.4f}']
    cmd += ['-i', str(arq)]
    if filtro:
        cmd += ['-af', filtro]
    cmd += ['-ac', '2', '-ar', str(SR), '-f', 'f32le', '-']
    b = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(b, np.float32).reshape(-1, 2).copy()


def gravar(arq, x):
    arq.parent.mkdir(parents=True, exist_ok=True)
    p = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_s24le',
                        str(arq)], input=x.astype(np.float32).tobytes())
    if p.returncode:
        sys.exit(f'falhou ao gravar {arq}')


def env_db(x, jan=0.01):
    n = int(SR * jan)
    m = (x ** 2).mean(axis=1)
    m = m[:len(m) // n * n].reshape(-1, n).mean(axis=1)
    return 10 * np.log10(m + 1e-12)


def analisar(x):
    e = env_db(x)
    pico = int(np.argmax(e))
    ini = int(np.argmax(e > e[pico] - 30))
    return {'dur': len(x) / SR, 'ini_s': ini * 0.01, 'pico_s': pico * 0.01}


def lufs(arq):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', str(arq), '-af', 'ebur128=peak=true', '-f', 'null', '-'],
                       capture_output=True, text=True)
    linhas = r.stderr.splitlines()
    i = next(l for l in reversed(linhas) if l.strip().startswith('I:'))
    p = next(l for l in reversed(linhas) if l.strip().startswith('Peak:'))
    return float(i.split()[1]), float(p.split()[1])


def curto_prazo(x, jan=0.4):
    """loudness aproximada (dB RMS) em janelas de 400 ms com passo de 100 ms"""
    n, passo = int(SR * jan), int(SR * 0.1)
    m = (x ** 2).mean(axis=1)
    c = np.concatenate([[0], np.cumsum(m)])
    k = np.arange(0, max(len(m) - n, 1), passo)
    return k / SR, 10 * np.log10((c[k + n] - c[k]) / n + 1e-12)


def voz(pasta):
    pasta = Path(pasta)
    cj = json.loads((pasta / '_CLAUDE' / 'cortes.json').read_text(encoding='utf-8'))
    estado = json.loads((pasta / '_CLAUDE' / 'projeto.json').read_text(encoding='utf-8'))
    partes = []
    for s in cj['segmentos']:
        e, f = round(s['inicio'] * FPS), round(s['fim'] * FPS)
        n = round((f - e) * SR / FPS)
        x = ler(pasta / estado['brutos'] / s['arquivo'], ss=e / FPS, t=(f - e) / FPS + 0.1)[:n]
        x = np.pad(x, ((0, n - len(x)), (0, 0)))
        r = int(SR / FPS)   # fade de 1 quadro em cada ponta (sem estalo na junção)
        x[:r] *= np.linspace(0, 1, r)[:, None]
        x[-r:] *= np.linspace(1, 0, r)[:, None]
        partes.append(x)
    return np.concatenate(partes)


def montar(pasta, versao):
    pasta = Path(pasta)
    plano = json.loads((pasta / '_CLAUDE' / 'som' / f'plano_sfx_{versao}.json').read_text(encoding='utf-8'))
    total = plano['total_quadros']
    N = round(total * SR / FPS)
    dsom = pasta / '_CLAUDE' / 'som' / versao
    dpec = pasta / 'pecas' / f'sfx_{versao}'
    if dsom.exists() or dpec.exists():
        sys.exit(f'já existe {dsom} ou {dpec}: use outra versão')
    v = voz(pasta)
    v = np.pad(v, ((0, N - len(v)), (0, 0)))[:N]
    fala = env_db(v, 0.4)
    ref = 10 * np.log10(np.mean(10 ** (fala[fala > fala.max() - 25] / 10)))   # RMS da voz nos trechos com fala
    efeitos = np.zeros((N, 2), np.float32)
    rel, usados = [], {}
    for item in plano['sfx']:
        filtro = item.get('filtro')
        x = ler(achar_sfx(item['arquivo']), filtro)
        a = analisar(x)
        x = x[int(a['ini_s'] * SR):]
        if item.get('max_s'):
            x = x[:int(item['max_s'] * SR)]
            f = min(len(x), int(0.03 * SR))
            x[-f:] *= np.linspace(1, 0, f)[:, None]
        r = int(SR / FPS)
        x[:min(r, len(x))] *= np.linspace(0, 1, min(r, len(x)))[:, None] if item.get('fade_in', False) else 1
        x[-r:] *= np.linspace(1, 0, r)[:, None]
        pico = a['pico_s'] - a['ini_s']
        alinhar = item.get('alinhar', 'inicio')
        t0 = item['q'] / FPS - (pico if alinhar == 'pico' else 0) + item.get('atraso_q', 0) / FPS
        ativo = x[max(int(pico * SR) - int(0.15 * SR), 0): int(pico * SR) + int(0.15 * SR)]
        nivel = 10 * np.log10((ativo ** 2).mean() + 1e-12)
        ganho = ref - item['abaixo'] - nivel
        x *= 10 ** (ganho / 20)
        i0 = round(t0 * SR)
        if i0 < 0:
            x, i0 = x[-i0:], 0
        x = x[:N - i0]
        efeitos[i0:i0 + len(x)] += x
        nome = f'{item["id"]}_{Path(item["arquivo"]).stem}{"_var" if filtro else ""}.wav'
        gravar(dpec / nome, x)
        usados[item['id']] = {'arquivo': f'pecas/sfx_{versao}/{nome}', 'ini_q': round(i0 * FPS / SR, 2), 'dur_q': round(len(x) * FPS / SR, 2),
                              'origem': item['arquivo'], 'variacao': filtro or ''}
        rel.append(f'{item["id"]} q{item["q"]:5d} {item["arquivo"]:<20} {alinhar:<6} {-item["abaixo"]:+.0f} dB da voz '
                   f'(ganho {ganho:+.1f}) {item.get("desc", "")}')
    # trilha
    tr = plano['trilha']
    m = ler(TRILHAS / tr['arquivo'], ss=tr.get('desde_s', 0), t=total / FPS + 1)[:N]
    m = np.pad(m, ((0, N - len(m)), (0, 0)))
    nivel_m = 10 * np.log10(np.mean(10 ** (env_db(m, 0.4) / 10)))
    t = np.arange(N) / SR
    sob = ref - tr['abaixo_na_fala'] - nivel_m
    cauda = ref - tr['abaixo_na_cauda'] - nivel_m
    tc = tr['cauda_q'] / FPS
    ganho = np.where(t < tc - 0.5, sob, np.where(t > tc, cauda, sob + (cauda - sob) * (t - (tc - 0.5)) / 0.5))
    env = 10 ** (ganho / 20)
    env *= np.clip(t / tr.get('fade_in_s', 0.5), 0, 1) * np.clip((total / FPS - t) / tr.get('fade_out_s', 1.5), 0, 1)
    m *= env[:, None]
    mix = v + efeitos + m
    dsom.mkdir(parents=True)
    for nome, x in (('voz', v), ('efeitos', efeitos), ('trilha', m), ('mix_bruto', mix)):
        gravar(dsom / f'{nome}.wav', x)
    # loudness: ganho fixo medido + limitador de pico (sem loudnorm dinâmico)
    i, _ = lufs(dsom / 'mix_bruto.wav')
    g = -14.0 - i
    for _ in range(3):   # o limitador come um pouco: corrige o ganho até ficar a ±0,15 LU de -14
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(dsom / 'mix_bruto.wav'), '-af',
                        f'volume={g:.2f}dB,alimiter=limit=0.84:attack=1:release=60:level=disabled,aresample=48000',
                        '-c:a', 'pcm_s24le', str(dsom / 'mix.wav')], check=True)
        i2, p2 = lufs(dsom / 'mix.wav')
        if abs(i2 + 14) <= 0.15:
            break
        g += -14.0 - i2
    # conferência: efeitos+trilha abaixo da voz em cada janela de efeito
    tv, lv = curto_prazo(v)
    _, le = curto_prazo(efeitos + m)
    _, lsfx = curto_prazo(efeitos)
    lv_media = 10 * np.log10(np.mean(10 ** (lv[lv > lv.max() - 25] / 10)))
    problemas = []
    for item in plano['sfx']:
        tq = item['q'] / FPS
        k = (tv >= tq - 0.4) & (tv <= tq + 0.3)
        if not k.any():
            continue
        voz_ativa = lv[k].max() > lv_media - 12
        limite = lv[k].max() if voz_ativa else lv_media
        if lsfx[k].max() > limite - 3:
            problemas.append(f'{item["id"]}: efeito {lsfx[k].max():.1f} dB x voz {limite:.1f} dB ({"fala" if voz_ativa else "sem fala"})')
    cauda_k = tv > tc
    rel_txt = '\n'.join([
        f'voz (RMS nos trechos de fala): {ref:.1f} dB; mix bruto {i:.2f} LUFS -> ganho {g:+.2f} dB',
        f'mix final: {i2:.2f} LUFS integrado, pico {p2:.2f} dBFS (limitador -1,5 dBFS)',
        f'trilha: {tr["arquivo"]} a {tr["abaixo_na_fala"]} dB abaixo da voz na fala e {tr["abaixo_na_cauda"]} dB na cauda (mo07)',
        f'cauda sem fala: efeitos+trilha no máximo {le[cauda_k].max():.1f} dB x média da fala {lv_media:.1f} dB',
        'efeitos acima da voz (-3 dB de folga): ' + ('; '.join(problemas) if problemas else 'nenhum'),
        '', *rel])
    (dsom / 'relatorio.txt').write_text(rel_txt, encoding='utf-8')
    (dsom / 'sfx_usados.json').write_text(json.dumps(usados, ensure_ascii=False, indent=1), encoding='utf-8')
    print(rel_txt)


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['montar'] and len(a) == 3:
        montar(a[1], a[2])
    elif a[:1] == ['analisar'] and len(a) > 1:
        for arq in a[1:]:
            print(Path(arq).name, analisar(ler(arq)))
    else:
        sys.exit(__doc__)

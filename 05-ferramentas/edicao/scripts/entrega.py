"""entrega.py: etapa entrega. MP4 final (câmera do 4K + animações + legenda + som) e XML do Premiere.

  python entrega.py render <pasta> <N> <versao_motion> <versao_camera> <versao_som>
        -> out/<Video>-v<N>.mp4  (H.264 High, VBR 2 passadas ~16 Mbps, 30 qps, Rec.709 limitado com marcas; AAC 320k)
  python entrega.py xml <pasta> <N> <versao_motion> <versao_camera> <versao_som>
        -> out/<Video>_final_v0<N>.xml (V1 originais com giro 90, escala 50 x zoom e centro por keyframe; V3 telas cheias,
           V4 sobreposições, V5 legenda; A1 voz, efeitos e trilha em trilhas estéreo abaixo)

Nascido no vídeo "Tendencia Esportiva" (02/12/2026). Nunca sobrescreve. Entradas:
  _CLAUDE/camera/camera_<v>.mkv e curva_<v>.json (camera.py), _CLAUDE/som/<v>/mix.wav e sfx_usados.json (sfx.py),
  out/motion_<v>/ e _CLAUDE/motion/render_base_<v>.json (motion_render.py).
Cor: as animações do Remotion saem em BT.601 (conferido pelas cores do tema); a gravação em BT.709. A composição é feita em RGB com
a matriz certa de cada uma e a saída volta para BT.709 limitado (16-235), com corte do que passar da faixa legal.
"""
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import motion_render as mr  # noqa: E402
import xml_premiere as xp   # noqa: E402

FPS = 30


def entradas(pasta, vm, vc, vs):
    pasta = Path(pasta)
    base, itens, arqs, nome = mr.carregar(pasta, vm)
    cam = pasta / '_CLAUDE' / 'camera' / f'camera_{vc}.mkv'
    mix = pasta / '_CLAUDE' / 'som' / vs / 'mix.wav'
    for a in (cam, mix):
        if not a.exists():
            sys.exit(f'falta {a}')
    return pasta, base, itens, arqs, nome, cam, mix


def render(pasta, n, vm, vc, vs):
    pasta, base, itens, arqs, nome, cam, mix = entradas(pasta, vm, vc, vs)
    total = base.get('total_com_mo07', base['total_fala'])
    saida = pasta / 'out' / f'{nome}-v{n}.mp4'
    if saida.exists():
        sys.exit(f'já existe: {saida} (nunca sobrescrever)')
    ordem = [k for k in itens if itens[k]['formato'] == 'tela_cheia' and k != 'lg01'] + \
            [k for k in itens if itens[k]['formato'] != 'tela_cheia' and k != 'lg01'] + ['lg01']
    ins = ['-i', str(cam)]
    f = [f'[0:v]scale=in_range=tv:in_color_matrix=bt709:flags=lanczos+accurate_rnd+full_chroma_int,format=gbrp,'
         f'tpad=stop_mode=add:stop_duration={total / FPS}:color=black[b0]']
    ant = 'b0'
    for j, k in enumerate(ordem, 1):
        a = arqs[k]
        ins += ['-i', str(a)]
        faixa = 'tv' if a.suffix == '.mov' else 'pc'
        fmt = 'gbrap' if a.suffix == '.mov' else 'gbrp'
        f.append(f'[{j}:v]scale=in_range={faixa}:in_color_matrix=bt601:flags=accurate_rnd+full_chroma_int,format={fmt},'
                 f'setpts=PTS-STARTPTS+{itens[k]["ini"] / FPS}/TB[s{j}]')
        f.append(f'[{ant}][s{j}]overlay=eof_action=pass:format=gbrp[b{j}]')
        ant = f'b{j}'
    f.append(f'[{ant}]scale=out_range=tv:out_color_matrix=bt709:flags=lanczos+accurate_rnd+full_chroma_int,format=yuv420p,'
             f"lutyuv=y='clip(val,16,235)':u='clip(val,16,240)':v='clip(val,16,240)',"
             # sem o setparams o FFmpeg 9 grava só a matriz: primárias e transferência saíam "unknown" (v1 deste vídeo)
             f'setparams=range=tv:colorspace=bt709:color_primaries=bt709:color_trc=bt709[v]')
    j = len(ordem) + 1
    ins += ['-i', str(mix)]
    comum = ['ffmpeg', '-v', 'error', '-stats', '-y', *ins, '-filter_complex', ';'.join(f), '-map', '[v]',
             '-frames:v', str(total), '-r', str(FPS), '-c:v', 'libx264', '-preset', 'slow', '-profile:v', 'high',
             '-b:v', '16M', '-maxrate', '20M', '-bufsize', '32M', '-pix_fmt', 'yuv420p',
             '-color_range', 'tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709']
    log = pasta / '_CLAUDE' / 'entrega' / f'x264_v{n}'
    log.parent.mkdir(exist_ok=True)
    subprocess.run(comum + ['-pass', '1', '-passlogfile', str(log), '-an', '-f', 'null', 'NUL'], check=True)
    subprocess.run([c for c in comum if c != '-y'] + ['-n', '-pass', '2', '-passlogfile', str(log), '-map', f'{j}:a',
                    '-c:a', 'aac', '-b:a', '320k', '-ar', '48000', '-t', f'{total / FPS:.4f}', '-movflags', '+faststart',
                    str(saida)], check=True)
    for arq in log.parent.glob(f'{log.name}*'):
        arq.unlink()
    print(saida)


def xml(pasta, n, vm, vc, vs):
    from xml.sax.saxutils import escape
    pasta, base, itens, arqs, nome, cam, mix = entradas(pasta, vm, vc, vs)
    total = base.get('total_com_mo07', base['total_fala'])
    saida = pasta / 'out' / f'{nome}_final_v{int(n):02d}.xml'
    if saida.exists():
        sys.exit(f'já existe: {saida}')
    cj = json.loads((pasta / '_CLAUDE' / 'cortes.json').read_text(encoding='utf-8'))
    inv = {i['arquivo']: i for i in json.loads((pasta / '_CLAUDE' / 'preparar' / 'inventario.json').read_text(encoding='utf-8'))}
    estado = json.loads((pasta / '_CLAUDE' / 'projeto.json').read_text(encoding='utf-8'))
    curva = json.loads((pasta / '_CLAUDE' / 'camera' / f'curva_{vc}.json').read_text(encoding='utf-8'))['quadros']
    v1, t = [], 0
    for k, s in enumerate(cj['segmentos'], 1):
        i = inv[s['arquivo']]
        e, fim = round(s['inicio'] * FPS), round(s['fim'] * FPS)
        midia = {'id': f'm{k}', 'caminho': pasta / estado['brutos'] / s['arquivo'], 'audio': True, 'fps': round(i['fps']),
                 'quadros': round(i['duracao'] * i['fps']), 'largura': i['altura'], 'altura': i['largura']}
        esc, cen = [], []
        for r in range(0, fim - e, 2):
            c = curva[t + r]
            sz = c['s']
            cw, ch = 2160 / sz, 3840 / sz
            # deslocamento do centro da imagem na tela (px da sequência), normalizado pelo tamanho da sequência
            dx = -((c['x'] + cw / 2) - 1080) * sz * 0.5
            dy = -((c['y'] + ch / 2) - 1920) * sz * 0.5
            esc.append((r, round(50 * sz, 3)))
            cen.append((r, round(dx / xp.W, 5), round(dy / xp.H, 5)))
        v1.append({'giro': 90, 'nome': f'{k:02d} {s["arquivo"]}', 'midia': midia, 'ini': t, 'entrada': e, 'saida': fim,
                   'zoom': esc, 'centro': cen})
        t += fim - e
    marcas = [(0, 'Claude', 'A correção de cor leve e o corte da faixa legal estão SÓ no MP4; aqui a gravação vem crua.'),
              (0, 'Claude', 'Câmera: escala e centro por keyframe a cada 2 quadros (centro ainda não testado no Premiere).'),
              (base['total_fala'], 'Claude', 'daqui em diante só a assinatura (mo07), com trilha')]
    s = xp.montar(f'{nome}_final_v{int(n):02d}', v1, [], marcas)
    x = xp.Xml()

    def trilha_v(ks, pref):
        out = ''
        for i, k in enumerate(ks, 1):
            a, it = arqs[k], itens[k]
            m = {'id': f'arq-{k}', 'caminho': a, 'quadros': it['dur'], 'audio': False}
            c = {'nome': k, 'midia': m, 'ini': it['ini'], 'entrada': 0, 'saida': it['dur']}
            out += x.clipe(f'{pref}-{i}', c, '<alphatype>straight</alphatype>' if a.suffix == '.mov' else '')
        return f'<track>{out}</track>'

    tela = [k for k in itens if itens[k]['formato'] == 'tela_cheia']
    sobre = [k for k in itens if itens[k]['formato'] != 'tela_cheia' and k != 'lg01']
    novas_v = trilha_v(tela, 'v3') + trilha_v(sobre, 'v4') + trilha_v(['lg01'], 'v5')
    i = s.find('</video>')
    s = s[:i] + novas_v + s[i:]

    # áudio: cada efeito numa trilha estéreo (sem sobrepor na mesma), trilha musical na última
    usados = json.loads((pasta / '_CLAUDE' / 'som' / vs / 'sfx_usados.json').read_text(encoding='utf-8'))
    pistas = []   # cada pista: lista de (id, info)
    for sid, u in sorted(usados.items(), key=lambda kv: kv[1]['ini_q']):
        ini, fim = round(u['ini_q']), round(u['ini_q'] + u['dur_q'])
        for p in pistas:
            if p[-1][1] <= ini:
                p.append((sid, fim, ini))
                break
        else:
            pistas.append([(sid, fim, ini)])
    tr = pasta / '_CLAUDE' / 'som' / vs / 'trilha.wav'
    extra = ''
    grupos = [[(sid, fim, ini, pasta / usados[sid]['arquivo']) for sid, fim, ini in p] for p in pistas]
    grupos.append([('trilha', total, 0, tr)])
    for g, grupo in enumerate(grupos):
        for canal in (1, 2):
            clips = ''
            for sid, fim, ini, arq in grupo:
                m = {'id': f'arq-{sid}', 'caminho': arq, 'quadros': fim - ini, 'audio': True}
                c = {'nome': sid, 'midia': m, 'ini': ini, 'entrada': 0, 'saida': fim - ini}
                clips += x.clipe(f'ax{g}-{canal}-{sid}', c,
                                 f'<sourcetrack><mediatype>audio</mediatype><trackindex>{canal}</trackindex></sourcetrack>')
                clips = clips.replace(f'<clipitem id="ax{g}-{canal}-{sid}">',
                                      f'<clipitem id="ax{g}-{canal}-{sid}" premiereChannelType="stereo">')
            extra += (f'<track totalExplodedTrackCount="2" currentExplodedTrackIndex="{canal - 1}" premiereTrackType="Stereo">'
                      f'{clips}<outputchannelindex>{canal}</outputchannelindex></track>')
    i = s.find('</audio></media>')
    s = s[:i] + extra + s[i:]
    s = s.replace(f'<duration>{base["total_fala"]}</duration>', f'<duration>{total}</duration>', 1)
    saida.write_text(s, encoding='utf-8')
    print(saida, f'({len(pistas)} trilhas de efeitos + trilha musical)')
    _ = escape


if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) == 6 and a[0] in ('render', 'xml'):
        {'render': render, 'xml': xml}[a[0]](*a[1:])
    else:
        sys.exit(__doc__)

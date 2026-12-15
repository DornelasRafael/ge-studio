"""motion_render.py: confere os renders das animações e monta o rascunho (corte + animações + legenda) com o FFmpeg.

  python motion_render.py conferir <pasta_do_video> <versao>    confere cada render contra o render_base (recusa o que não bate)
  python motion_render.py rascunho <pasta_do_video> <versao>    monta out/<video>_rascunho_<versao>.mp4 (nunca sobrescreve)
  python motion_render.py xml <pasta_do_video> <versao>         XML dos cortes + V3 telas cheias, V4 sobreposições, V5 legenda

Convenções (nascidas no vídeo "Tendencia Esportiva", 02/12/2026):
- renders em out/motion_<versao>/<Video>_<item>_<versao>.mov (ProRes 4444 com alfa) ou .mp4 (tela cheia opaca);
- tempos e durações em _CLAUDE/motion/render_base_<versao>.json (itens com ini, dur e formato; total_fala; total_com_mo07);
- a legenda é o item lg01 e cobre total_fala quadros.
"""
import json
import subprocess
import sys
from pathlib import Path


def sondar(arq):
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-count_packets', '-show_entries',
                        'stream=width,height,r_frame_rate,pix_fmt,nb_read_packets,codec_name', '-of', 'json', str(arq)],
                       capture_output=True, text=True, check=True)
    return json.loads(r.stdout)['streams'][0]


def alfa_medio(arq, quadro):
    """média do canal alfa (0..1) num quadro: confirma que a transparência é real"""
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(arq), '-vf',
                        f'select=eq(n\\,{quadro}),alphaextract,scale=108:192,format=gray', '-frames:v', '1',
                        '-f', 'rawvideo', '-'], capture_output=True, check=True)
    px = r.stdout
    return sum(px) / (255 * len(px)) if px else -1


def carregar(pasta, versao):
    pasta = Path(pasta)
    base = json.loads((pasta / '_CLAUDE' / 'motion' / f'render_base_{versao}.json').read_text(encoding='utf-8'))
    itens = dict(base['itens'])
    itens['lg01'] = {'ini': 0, 'dur': base['total_fala'], 'formato': 'sobreposicao'}
    nome = pasta.name.replace(' ', '_')
    dirr = pasta / 'out' / f'motion_{versao}'
    arqs = {}
    for k in itens:
        for ext in ('.mov', '.mp4'):
            a = dirr / f'{nome}_{k}_{versao}{ext}'
            if a.exists():
                arqs[k] = a
    return base, itens, arqs, nome


def conferir(pasta, versao):
    base, itens, arqs, _ = carregar(pasta, versao)
    erros = []
    for k, it in itens.items():
        a = arqs.get(k)
        if not a:
            erros.append(f'{k}: render não encontrado')
            continue
        s = sondar(a)
        n = int(s['nb_read_packets'])
        linha = f'{k}: {a.name} {s["codec_name"]} {s["width"]}x{s["height"]} {s["r_frame_rate"]} {s["pix_fmt"]} {n} quadros'
        if (s['width'], s['height']) != (base['largura'], base['altura']):
            erros.append(f'{k}: resolução {s["width"]}x{s["height"]}')
        if s['r_frame_rate'] != f'{base["fps"]}/1':
            erros.append(f'{k}: taxa {s["r_frame_rate"]}')
        if n != it['dur']:
            erros.append(f'{k}: {n} quadros, esperado {it["dur"]}')
        if a.suffix == '.mov':
            if 'a' not in s['pix_fmt'].replace('yuv', ''):
                erros.append(f'{k}: sem canal alfa ({s["pix_fmt"]})')
            else:
                meio = alfa_medio(a, it['dur'] // 2)
                ult = alfa_medio(a, it['dur'] - 1)
                linha += f' | alfa meio {meio:.3f} fim {ult:.3f}'
                if it['formato'] == 'tela_cheia':
                    # tela cheia com alfa (começa/termina no meio de um take): opaca no meio, transparente no fim
                    if meio < 0.98 or ult > 0.05:
                        erros.append(f'{k}: tela cheia com alfa deveria ser opaca no meio e sumir no fim')
                elif not (0.0 < meio < 0.98):
                    erros.append(f'{k}: alfa do meio {meio:.3f} (transparência suspeita)')
        print(linha)
    print('\nERROS:\n- ' + '\n- '.join(erros) if erros else '\nOK: todos os renders batem com o render_base.')
    return not erros


def rascunho(pasta, versao):
    pasta = Path(pasta)
    base, itens, arqs, nome = carregar(pasta, versao)
    if not conferir(pasta, versao):
        sys.exit('rascunho recusado: corrija os renders acima')
    fps = base['fps']
    total = base.get('total_com_mo07', base['total_fala'])
    cortes = sorted((pasta / 'out').glob(f'{nome}_cortes_v*.mp4'))[-1]
    saida = pasta / 'out' / f'{nome}_rascunho_{versao}.mp4'
    if saida.exists():
        sys.exit(f'já existe: {saida} (nunca sobrescrever; use outra versão)')
    # ordem das camadas = trilhas do Premiere: telas cheias (V3), sobreposições (V4), legenda (V5)
    ordem = [k for k in itens if itens[k]['formato'] == 'tela_cheia' and k != 'lg01'] + \
            [k for k in itens if itens[k]['formato'] != 'tela_cheia' and k != 'lg01'] + ['lg01']
    entradas = ['-i', str(cortes)]
    filtro = [f'[0:v]scale={base["largura"]}:{base["altura"]}:flags=lanczos,setsar=1,fps={fps},'
              f'tpad=stop_mode=add:stop_duration={total / fps},format=yuv420p[b0]']
    ant = 'b0'
    for j, k in enumerate(ordem, 1):
        entradas += ['-i', str(arqs[k])]
        ini = itens[k]['ini'] / fps
        filtro.append(f'[{j}:v]format=yuva420p,setpts=PTS-STARTPTS+{ini}/TB[s{j}]')
        filtro.append(f'[{ant}][s{j}]overlay=eof_action=pass:format=auto[b{j}]')
        ant = f'b{j}'
    filtro.append(f'[0:a]apad=whole_dur={total / fps}[a]')
    cmd = ['ffmpeg', '-v', 'error', '-stats', *entradas, '-filter_complex', ';'.join(filtro), '-map', f'[{ant}]',
           '-map', '[a]', '-frames:v', str(total), '-c:v', 'libx264', '-crf', '19', '-preset', 'medium',
           '-pix_fmt', 'yuv420p', '-r', str(fps), '-c:a', 'aac', '-b:a', '192k', '-t', f'{total / fps:.4f}',
           '-movflags', '+faststart', str(saida)]
    subprocess.run(cmd, check=True)
    s = sondar(saida)
    print(f'\n{saida}\n{s["width"]}x{s["height"]} {s["r_frame_rate"]} {s["nb_read_packets"]} quadros (esperado {total})')


def xml(pasta, versao):
    """XML do Premiere: o XML dos cortes aprovado + V3 telas cheias, V4 sobreposições, V5 legenda (V2 fica para gravação de tela)."""
    sys.path.insert(0, str(Path(__file__).parent))
    from xml_premiere import Xml
    from xml.sax.saxutils import escape
    pasta = Path(pasta)
    base, itens, arqs, nome = carregar(pasta, versao)
    if not conferir(pasta, versao):
        sys.exit('XML recusado: corrija os renders acima')
    cortes = sorted((pasta / 'out').glob(f'{nome}_cortes_v*.xml'))[-1]
    s = cortes.read_text(encoding='utf-8')
    total = base.get('total_com_mo07', base['total_fala'])
    x = Xml()

    def trilha(ks, pref):
        out = ''
        for i, k in enumerate(ks, 1):
            a, it = arqs[k], itens[k]
            m = {'id': f'arq-{k}', 'caminho': a, 'quadros': it['dur'], 'audio': False}
            c = {'nome': k, 'midia': m, 'ini': it['ini'], 'entrada': 0, 'saida': it['dur']}
            out += x.clipe(f'{pref}-{i}', c, '<alphatype>straight</alphatype>' if a.suffix == '.mov' else '')
        return f'<track>{out}</track>'

    tela = [k for k in itens if itens[k]['formato'] == 'tela_cheia']
    sobre = [k for k in itens if itens[k]['formato'] != 'tela_cheia' and k != 'lg01']
    novas = trilha(tela, 'v3') + trilha(sobre, 'v4') + trilha(['lg01'], 'v5')
    i = s.find('</video>')
    if i < 0 or s.count('<track></track>') < 1:
        sys.exit('XML dos cortes fora do formato esperado (V2 vazia)')
    s = s[:i] + novas + s[i:]
    s = s.replace(f'<duration>{base["total_fala"]}</duration><rate>', f'<duration>{total}</duration><rate>', 1)
    s = s.replace(f'<name>{cortes.stem}</name>', f'<name>{nome}_motion_{versao}</name>', 1)
    if total > base['total_fala']:
        m = (f'<marker><name>Claude</name><comment>{escape("daqui em diante só a assinatura (mo07): sem fala, trilha entra na etapa de som")}'
             f'</comment><in>{base["total_fala"]}</in><out>-1</out></marker>')
        s = s.replace('</sequence></xmeml>', m + '</sequence></xmeml>')
    saida = pasta / 'out' / f'{nome}_motion_{versao}.xml'
    if saida.exists():
        sys.exit(f'já existe: {saida}')
    saida.write_text(s, encoding='utf-8')
    print(saida)


if __name__ == '__main__':
    ops = {'conferir': conferir, 'rascunho': rascunho, 'xml': xml}
    if len(sys.argv) != 4 or sys.argv[1] not in ops:
        sys.exit(__doc__)
    ops[sys.argv[1]](sys.argv[2], sys.argv[3])

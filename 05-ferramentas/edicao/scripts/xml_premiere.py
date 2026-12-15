"""xml_premiere.py: monta um FCP7 XML (xmeml) para o Premiere a partir de listas simples de clipes.

  python xml_premiere.py --teste <pasta>   cria mídia artificial e o XML de teste (cortes, sobreposição, zoom, marcadores, estéreo)

Guia: 06-skills/editar/guias/entrega-no-editor.md. Tempos sempre em quadros inteiros. Ainda sem NTSC (29,97): acrescentar quando o
primeiro material real pedir.
"""
import argparse
import os
import subprocess
from pathlib import Path
from xml.sax.saxutils import escape

FPS, W, H = 30, 1080, 1920


def rate(fps=FPS):
    return f'<rate><timebase>{fps}</timebase><ntsc>FALSE</ntsc></rate>'


class Xml:
    def __init__(self):
        self.vistos = set()

    def arquivo(self, m):
        """Definição completa na 1ª vez; depois só a referência pelo id."""
        if m['id'] in self.vistos:
            return f'<file id="{m["id"]}"/>'
        self.vistos.add(m['id'])
        url = 'file://localhost/' + Path(m['caminho']).resolve().as_posix().replace(' ', '%20')
        video = (f'<video><samplecharacteristics><width>{m.get("largura", W)}</width><height>{m.get("altura", H)}</height>'
                 '</samplecharacteristics></video>')
        audio = '<audio><channelcount>2</channelcount></audio>' if m['audio'] else ''
        return (f'<file id="{m["id"]}"><name>{escape(os.path.basename(m["caminho"]))}</name><pathurl>{escape(url)}</pathurl>'
                f'{rate(m.get("fps", FPS))}<duration>{m["quadros"]}</duration><media>{video}{audio}</media></file>')

    def clipe(self, cid, c, extra=''):
        dur = c['saida'] - c['entrada']   # entrada/saída em quadros da sequência, mesmo em mídia de 60 qps
        quadros = round(c['midia']['quadros'] * FPS / c['midia'].get('fps', FPS))
        return (f'<clipitem id="{cid}"><name>{escape(c["nome"])}</name><enabled>TRUE</enabled>'
                f'<duration>{quadros}</duration>{rate()}'
                f'<start>{c["ini"]}</start><end>{c["ini"] + dur}</end><in>{c["entrada"]}</in><out>{c["saida"]}</out>'
                f'{self.arquivo(c["midia"])}{extra}</clipitem>')


def zoom(chaves, entrada, giro=0, centro=None):
    """Basic Motion com keyframes de escala. chaves = [(quadro relativo ao clipe, escala %)].
    centro = [(quadro relativo, horiz, vert)] deslocamento do centro normalizado pelo tamanho da sequência (AINDA NÃO TESTADO no Premiere)."""
    kf = ''.join(f'<keyframe><when>{entrada + q}</when><value>{v}</value></keyframe>' for q, v in chaves)
    rot = ('<parameter authoringApp="PremierePro"><parameterid>rotation</parameterid><name>Rotation</name>'
           f'<valuemin>-8640</valuemin><valuemax>8640</valuemax><value>{giro}</value></parameter>') if giro else ''
    if centro:
        rot += ('<parameter authoringApp="PremierePro"><parameterid>center</parameterid><name>Center</name>' +
                ''.join(f'<keyframe><when>{entrada + q}</when><value><horiz>{h}</horiz><vert>{v}</vert></value></keyframe>'
                        for q, h, v in centro) + '</parameter>')
    return ('<filter><effect><name>Basic Motion</name><effectid>basic</effectid><effectcategory>motion</effectcategory>'
            '<effecttype>motion</effecttype><mediatype>video</mediatype><parameter authoringApp="PremierePro">'
            f'<parameterid>scale</parameterid><name>Scale</name><valuemin>0</valuemin><valuemax>1000</valuemax>{kf}'
            '</parameter>' + rot + '</effect></filter>')


def montar(nome, v1, v2, marcadores):
    x = Xml()
    total = max(c['ini'] + c['saida'] - c['entrada'] for c in v1)
    video = ''.join(x.clipe(f'v1-{i}', c, zoom(c['zoom'], c['entrada'], c.get('giro', 0), c.get('centro')) if c.get('zoom') else '') for i, c in enumerate(v1, 1))
    sobre = ''.join(x.clipe(f'v2-{i}', c, '<alphatype>straight</alphatype>') for i, c in enumerate(v2, 1))
    canais = ''
    for canal in (1, 2):
        itens = ''
        for i, c in enumerate(v1, 1):
            links = ''.join(
                f'<link><linkclipref>{ref}</linkclipref><mediatype>{tipo}</mediatype><trackindex>{t}</trackindex>'
                f'<clipindex>{i}</clipindex></link>'
                for ref, tipo, t in ((f'v1-{i}', 'video', 1), (f'a1-{i}', 'audio', 1), (f'a2-{i}', 'audio', 2)))
            itens += x.clipe(f'a{canal}-{i}', c,
                             f'<sourcetrack><mediatype>audio</mediatype><trackindex>{canal}</trackindex></sourcetrack>{links}')
            itens = itens.replace(f'<clipitem id="a{canal}-{i}">',
                                  f'<clipitem id="a{canal}-{i}" premiereChannelType="stereo">')
        canais += (f'<track totalExplodedTrackCount="2" currentExplodedTrackIndex="{canal - 1}" '
                   f'premiereTrackType="Stereo">{itens}<outputchannelindex>{canal}</outputchannelindex></track>')
    marcas = ''.join(f'<marker><name>{escape(n)}</name><comment>{escape(t)}</comment><in>{q}</in><out>-1</out></marker>'
                     for q, n, t in marcadores)
    formato = (f'<format><samplecharacteristics>{rate()}<width>{W}</width><height>{H}</height>'
               '<pixelaspectratio>square</pixelaspectratio></samplecharacteristics></format>')
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<!DOCTYPE xmeml>\n<xmeml version="4">'
            f'<sequence id="seq" explodedTracks="true"><name>{escape(nome)}</name><duration>{total}</duration>{rate()}'
            f'<media><video>{formato}<track>{video}</track><track>{sobre}</track></video>'
            f'<audio><numOutputChannels>2</numOutputChannels>{canais}</audio></media>{marcas}</sequence></xmeml>\n')


def teste(pasta):
    pasta = Path(pasta)
    midia = pasta / 'pecas'
    midia.mkdir(parents=True, exist_ok=True)
    (pasta / 'out').mkdir(exist_ok=True)
    cam, sobre = midia / 'camera_teste.mp4', midia / 'sobreposicao_teste.mov'
    ff = ['ffmpeg', '-y', '-hide_banner', '-loglevel', 'error', '-f', 'lavfi']
    # "câmera": padrão com contador; um bipe por segundo, grave no canal esquerdo e agudo no direito
    subprocess.run(ff + ['-i', f'testsrc2=s={W}x{H}:r={FPS}:d=20', '-f', 'lavfi', '-i',
                         'aevalsrc=0.3*sin(2*PI*440*t)*lt(mod(t\\,1)\\,0.15)|0.3*sin(2*PI*880*t)*lt(mod(t\\,1)\\,0.15):s=48000:d=20',
                         '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-shortest', str(cam)], check=True)
    # sobreposição: fundo transparente com um retângulo amarelo embaixo
    subprocess.run(ff + ['-i', f'color=c=black@0.0:s={W}x{H}:r={FPS}:d=3,format=rgba',
                         '-vf', 'drawbox=x=140:y=1250:w=800:h=220:color=yellow@1:t=fill:replace=1',
                         '-c:v', 'prores_ks', '-profile:v', '4444', '-pix_fmt', 'yuva444p10le', str(sobre)], check=True)
    c = {'id': 'cam', 'caminho': cam, 'quadros': 600, 'audio': True}
    s = {'id': 'sobre', 'caminho': sobre, 'quadros': 90, 'audio': False}
    v1 = [
        {'nome': 'corte 1', 'midia': c, 'ini': 0, 'entrada': 0, 'saida': 90},
        {'nome': 'corte 2 (125%)', 'midia': c, 'ini': 90, 'entrada': 150, 'saida': 240, 'zoom': [(0, 125), (89, 125)]},
        {'nome': 'corte 3 (aproxima)', 'midia': c, 'ini': 180, 'entrada': 360, 'saida': 450, 'zoom': [(0, 100), (89, 130)]},
    ]
    v2 = [{'nome': 'sobreposicao', 'midia': s, 'ini': 45, 'entrada': 0, 'saida': 90}]
    marcas = [(0, 'inicio', 'teste do fluxo'), (90, 'zoom', 'daqui ate 6 s a imagem fica a 125%'),
              (180, 'aproximacao', 'zoom de 100% a 130%')]
    destino = pasta / 'out' / 'teste_premiere_v01.xml'
    destino.write_text(montar('teste_premiere_v01', v1, v2, marcas), encoding='utf-8')
    print(destino)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--teste', required=True)
    teste(ap.parse_args().teste)

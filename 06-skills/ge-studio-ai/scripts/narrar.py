"""narrar.py: narração do GE Studio, com conferência. NÃO é outro TTS: chama o script já instalado
(05-ferramentas/voicestudio/narrar_voicestudio.py: voz clonada no VoiceStudio) e confere o resultado.

  narrar.py --projeto <dir>                    motion-edit-yt: roteiro.json -> pecas/roteiro-voz.txt (as 7 frases exatas, uma
                                               por linha, UTF-8) -> pecas/narracao.wav
  narrar.py --arquivo texto.txt -o saida.wav   texto pronto (uma frase por linha)
  narrar.py --texto "..." -o saida.wav
  narrar.py --projeto <dir> --usar <áudio>     narração gravada pela pessoa: não sintetiza, só valida, confere e copia
Opções: --sem-whisper, --substituir (sobrescreve a saída existente), --ref <outra referência .wav, com .txt ao lado>.

Voz aprovada (01/12/2026): VoiceStudio, motor VoxCPM2 + referência ref-antonio-edge.wav, pausa 0,35 s. O VoiceStudio tem
que estar aberto. Roda no processador: ~2-3 min para cada 10 s de fala. Não há motor de reserva: se o VoiceStudio falhar,
o script para e a pessoa deve ser avisada.
Conferência: código de saída, ffprobe (duração), silêncio (volumedetect) e transcrição independente
(npx hyperframes transcribe --model small --language pt, numa cópia temporária). Registro em <saída sem extensão>.json."""
import argparse, datetime, difflib, json, os, re, shutil, subprocess, sys, tempfile, unicodedata

ESTUDIO = r'C:\GE_Studio'
VS = dict(script=rf'{ESTUDIO}\05-ferramentas\voicestudio\narrar_voicestudio.py', motor='voxcpm2',
          ref=rf'{ESTUDIO}\05-ferramentas\voicestudio\referencias\limpas\ref-antonio-edge.wav', pausa='0.35')

ap = argparse.ArgumentParser(description='Narração com conferência (GE Studio).')
ap.add_argument('--projeto'); ap.add_argument('--arquivo'); ap.add_argument('--texto'); ap.add_argument('--usar')
ap.add_argument('-o', '--saida'); ap.add_argument('--sem-whisper', action='store_true')
ap.add_argument('--substituir', action='store_true')
ap.add_argument('--ref', help='outra referência de voz só para este projeto (.wav com a transcrição num .txt ao lado)')
a = ap.parse_args()
# referência escolhida para o projeto (registrada na ficha.md)
if a.ref:
    VS['ref'] = os.path.abspath(a.ref)


def ferramenta(nome):
    p = shutil.which(nome)
    if not p:
        sys.exit(f'não achei o {nome} no PATH (feche e abra o terminal ou o app do Claude depois de instalar)')
    return p


FFPROBE, FFMPEG = ferramenta('ffprobe'), ferramenta('ffmpeg')
projeto = os.path.abspath(a.projeto) if a.projeto else None

# ---------- texto
if projeto and not (a.arquivo or a.texto):
    rot = json.load(open(os.path.join(projeto, 'roteiro.json'), encoding='utf-8-sig'))
    frases = [f.strip() for f in rot.get('frases', []) if f.strip()]
    if not frases:
        sys.exit('o roteiro.json não tem frases')
    txt = os.path.join(projeto, 'pecas', 'roteiro-voz.txt')
    os.makedirs(os.path.dirname(txt), exist_ok=True)
    with open(txt, 'w', encoding='utf-8') as f:
        f.write('\n'.join(frases) + '\n')
    entrada, texto_ref = txt, ' '.join(frases)
elif a.arquivo:
    entrada = os.path.abspath(a.arquivo)
    texto_ref = ' '.join(l.strip() for l in open(entrada, encoding='utf-8-sig').read().splitlines() if l.strip())
elif a.texto:
    entrada, texto_ref = a.texto, a.texto
else:
    sys.exit('informe --projeto, --arquivo ou --texto')

saida = os.path.abspath(a.saida) if a.saida else (os.path.join(projeto, 'pecas', 'narracao.wav') if projeto else None)
if not saida:
    sys.exit('informe -o <saida.wav>')
if os.path.exists(saida) and not a.substituir:
    sys.exit(f'já existe {saida}: use --substituir para refazer (ou outro -o)')
os.makedirs(os.path.dirname(saida), exist_ok=True)
REG = {'data': datetime.datetime.now().isoformat(timespec='seconds'), 'texto': texto_ref, 'entrada': entrada, 'saida': saida}


def sintetiza():
    cfg = VS
    cmd = [sys.executable, '-X', 'utf8', cfg['script'], entrada, '-o', saida, '--motor', cfg['motor'], '--ref', cfg['ref'],
           '-p', cfg['pausa'], '--substituir']
    env = dict(os.environ, PYTHONUTF8='1')
    r = subprocess.run(cmd, text=True, encoding='utf-8', errors='replace', env=env, stdout=subprocess.PIPE,
                       stderr=subprocess.STDOUT)
    print(r.stdout)
    extra = {}
    j = os.path.splitext(saida)[0] + '.json'      # o narrar_voicestudio.py grava o detalhe de cada frase aqui
    if r.returncode == 0 and os.path.exists(j):
        extra = {'por_frase': json.load(open(j, encoding='utf-8')).get('frases')}
    return r.returncode, r.stdout.strip()[-600:], dict({k: cfg[k] for k in ('motor', 'ref', 'pausa')}, **extra)


# ---------- áudio
if a.usar:
    origem = os.path.abspath(a.usar)
    if not os.path.isfile(origem):
        sys.exit(f'não achei o áudio: {origem}')
    r = subprocess.run([FFMPEG, '-v', 'error', '-y', '-i', origem, '-vn', '-c:a', 'pcm_s16le', saida], capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f'o ffmpeg não leu {origem}: {r.stderr[-300:]}')
    REG.update(motor='gravação do usuário', origem=origem)
else:
    cod, msg, cfg = sintetiza()
    REG.update(cfg, motor='voicestudio-' + cfg['motor'])
    if cod != 0:
        sys.exit(f'o VoiceStudio falhou (app fechado ou motor parado?): {msg}\n'
                 'Avise a pessoa e espere: não há motor de reserva.')

# ---------- validação técnica
pr = subprocess.run([FFPROBE, '-v', 'error', '-show_entries', 'format=duration:stream=codec_name,sample_rate,channels',
                     '-of', 'json', saida], capture_output=True, text=True)
info = json.loads(pr.stdout or '{}')
dur = float((info.get('format') or {}).get('duration') or 0)
st = (info.get('streams') or [{}])[0]
vd = subprocess.run([FFMPEG, '-v', 'info', '-i', saida, '-af', 'volumedetect', '-f', 'null', '-'], capture_output=True, text=True).stderr
mx = re.search(r'max_volume:\s*(-?[\d.]+|-inf)', vd); md = re.search(r'mean_volume:\s*(-?[\d.]+|-inf)', vd)
vmax = float(mx.group(1)) if mx and mx.group(1) != '-inf' else -999.0
vmed = float(md.group(1)) if md and md.group(1) != '-inf' else -999.0
REG['tecnico'] = {'duracao_s': round(dur, 3), 'codec': st.get('codec_name'), 'sample_rate': st.get('sample_rate'),
                  'canais': st.get('channels'), 'volume_max_db': vmax, 'volume_medio_db': vmed}
problemas = []
if dur <= 0.3: problemas.append('duração zero ou curta demais')
if vmax < -45: problemas.append(f'áudio em silêncio ou baixo demais (pico {vmax} dB)')
REG['tecnico']['ok'] = not problemas


# ---------- transcrição independente
def palavras(s):
    s = unicodedata.normalize('NFKD', s.lower()); s = ''.join(c for c in s if not unicodedata.combining(c))
    return re.findall(r"[a-z0-9]+", s)


if not a.sem_whisper and not problemas:
    npx = shutil.which('npx')
    if not npx:
        REG['whisper'] = {'erro': 'npx não encontrado'}
    else:
        tmp = tempfile.mkdtemp(prefix='narrar_')
        try:
            copia = os.path.join(tmp, 'narracao.wav'); shutil.copy2(saida, copia)
            r = subprocess.run([npx, '--yes', 'hyperframes', 'transcribe', copia, '--model', 'small', '--language', 'pt'],
                               capture_output=True, text=True, encoding='utf-8', errors='replace', cwd=tmp)
            tj = os.path.join(tmp, 'transcript.json')
            if r.returncode != 0 or not os.path.exists(tj):
                REG['whisper'] = {'erro': (r.stdout + r.stderr)[-400:]}
            else:
                ouvido = ' '.join(w.get('text', '') for w in json.load(open(tj, encoding='utf-8')))
                a_, b_ = palavras(texto_ref), palavras(ouvido)
                sm = difflib.SequenceMatcher(a=a_, b=b_, autojunk=False)
                difs = [{'tipo': op, 'esperado': ' '.join(a_[i1:i2]), 'ouvido': ' '.join(b_[j1:j2])}
                        for op, i1, i2, j1, j2 in sm.get_opcodes() if op != 'equal']
                REG['whisper'] = {'ouvido': ouvido.strip(), 'palavras_esperadas': len(a_), 'palavras_ouvidas': len(b_),
                                  'semelhanca': round(sm.ratio(), 3), 'diferencas': difs}
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
    if 'erro' in REG.get('whisper', {}):
        # sem o whisper.cpp do HyperFrames: usa o Whisper do VoiceStudio (large-v3 turbo, local), se o app estiver aberto
        try:
            import urllib.request, uuid
            b = uuid.uuid4().hex
            corpo = (f'--{b}\r\nContent-Disposition: form-data; name="model"\r\n\r\nwhisper-1\r\n'
                     f'--{b}\r\nContent-Disposition: form-data; name="language"\r\n\r\npt\r\n'
                     f'--{b}\r\nContent-Disposition: form-data; name="file"; filename="n.wav"\r\n'
                     f'Content-Type: audio/wav\r\n\r\n').encode() + open(saida, 'rb').read() + f'\r\n--{b}--\r\n'.encode()
            req = urllib.request.Request('http://127.0.0.1:3900/v1/audio/transcriptions', data=corpo, method='POST',
                                         headers={'Content-Type': f'multipart/form-data; boundary={b}'})
            ouvido = json.loads(urllib.request.urlopen(req, timeout=300).read()).get('text', '')
            a_, b_ = palavras(texto_ref), palavras(ouvido)
            sm = difflib.SequenceMatcher(a=a_, b=b_, autojunk=False)
            difs = [{'tipo': op, 'esperado': ' '.join(a_[i1:i2]), 'ouvido': ' '.join(b_[j1:j2])}
                    for op, i1, i2, j1, j2 in sm.get_opcodes() if op != 'equal']
            REG['whisper'] = {'fonte': 'VoiceStudio (whisper large-v3 turbo)', 'ouvido': ouvido.strip(),
                              'palavras_esperadas': len(a_), 'palavras_ouvidas': len(b_),
                              'semelhanca': round(sm.ratio(), 3), 'diferencas': difs}
        except Exception as e:
            REG['whisper']['erro'] += f' | VoiceStudio também falhou: {e}'

REG['situacao'] = ('reprovada: ' + '; '.join(problemas)) if problemas else (
    'conferir' if (REG.get('whisper', {}).get('diferencas') or 'erro' in REG.get('whisper', {})) else 'ok')
if REG.get('motor', '').startswith('voicestudio'):
    REG['aviso'] = ('a referência da voz é áudio gerado pela Microsoft (edge-tts, voz Antonio): termos de uso comercial dessa '
                    'voz não confirmados. O motor VoxCPM2 é Apache-2.0.')
reg_arq = os.path.splitext(saida)[0] + '.json'
with open(reg_arq, 'w', encoding='utf-8') as f:
    json.dump(REG, f, ensure_ascii=False, indent=1)

print(f'{saida}: {dur:.2f} s, {REG["motor"]}' + (f' ({os.path.basename(REG["ref"])})' if REG.get('ref') else '') + f', pico {vmax} dB')
w = REG.get('whisper') or {}
if 'semelhanca' in w:
    print(f'transcrição: {w["palavras_ouvidas"]}/{w["palavras_esperadas"]} palavras, semelhança {w["semelhanca"]:.0%}')
    for d in w['diferencas']:
        print(f'  {d["tipo"]}: esperado "{d["esperado"]}" / ouvido "{d["ouvido"]}"')
elif 'erro' in w:
    print(f'transcrição: não rodou ({w["erro"][-120:]})')
if REG.get('aviso'): print('AVISO:', REG['aviso'])
print(f'situação: {REG["situacao"]}  (registro: {reg_arq})')
sys.exit(1 if problemas else 0)

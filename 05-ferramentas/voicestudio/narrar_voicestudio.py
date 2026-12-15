"""narrar_voicestudio.py: narração com a voz clonada no VoiceStudio (app local), frase por frase.

Voz aprovada (01/12/2026): motor VoxCPM2 (Apache-2.0) + referência referencias/limpas/ref-antonio-edge.wav.
O VoiceStudio precisa estar aberto (API em http://127.0.0.1:3900). Roda no processador: ~9x a duração do áudio
(uma narração de 15 s leva uns 2-3 min). Cada frase é gerada separada (o app corta gerações acima de 600 s) e o FFmpeg
junta tudo com uma pausa entre elas.

Uso (qualquer Python 3; só biblioteca padrão + ffmpeg/ffprobe no PATH):
  python narrar_voicestudio.py "Texto aqui." -o saida.wav
  python narrar_voicestudio.py roteiro.txt -o "C:\\GE_Studio\\01-projetos\\<projeto>\\pecas\\narracao.wav"
- Texto direto ou arquivo .txt (UTF-8, uma frase por linha). Linhas longas são separadas no ponto, na interrogação e na
  exclamação.
- --pausa 0.35 (padrão), --motor voxcpm2, --ref <wav> (a transcrição fica num .txt de mesmo nome), --substituir.
- Grava ao lado da saída um <saida>.json com motor, referência, tempo, duração e a transcrição de cada frase (Whisper do
  próprio VoiceStudio). Confira essa transcrição antes de usar.
Tudo fica no computador: nada vai para serviço externo."""
import argparse, json, os, re, shutil, subprocess, sys, tempfile, time, urllib.request, uuid

AQUI = os.path.dirname(os.path.abspath(__file__))
API = 'http://127.0.0.1:3900'
REF_PADRAO = os.path.join(AQUI, 'referencias', 'limpas', 'ref-antonio-edge.wav')

ap = argparse.ArgumentParser(description='Narração com a voz clonada no VoiceStudio.')
ap.add_argument('texto', help='o texto, ou o caminho de um arquivo .txt (uma frase por linha)')
ap.add_argument('-o', '--saida', required=True)
ap.add_argument('--motor', default='voxcpm2')
ap.add_argument('--ref', default=REF_PADRAO, help='áudio de referência; a transcrição fica num .txt de mesmo nome')
ap.add_argument('-p', '--pausa', type=float, default=0.35)
ap.add_argument('--substituir', action='store_true')
ap.add_argument('--sem-afinidade', action='store_true',
                help='não prender o motor nos núcleos reais (teste de 01/12/2026: preso foi ~16%% mais rápido)')
ap.add_argument('--sem-transcricao', action='store_true',
                help='não pedir a transcrição de cada frase ao VoiceStudio. Use na placa de 6 GB: o Whisper grande do app '
                     'disputa a memória com o VoxCPM2 e deixa tudo ~10x mais lento (01/12/2026). Confira depois com o '
                     'alinhar_palavras.py da skill diretor-animacao (Whisper no processador).')
a = ap.parse_args()


def prender_nos_nucleos_reais():
    """O VoxCPM2 roda num subprocesso do VoiceStudio com 8 threads. Preso só nos processadores lógicos pares (um por núcleo
    real; o par vizinho é o hyperthreading), gerou ~16% mais rápido (testes/04-velocidade). O app volta ao padrão quando
    reinicia o motor, por isso isto roda antes de cada frase. Só no Windows."""
    if os.name != 'nt' or a.sem_afinidade:
        return
    mascara = sum(1 << i for i in range(0, os.cpu_count() or 16, 2))
    ps = ("Get-CimInstance Win32_Process -Filter \"Name='python.exe'\" | "
          "Where-Object { $_.CommandLine -match 'voxcpm2_subprocess' } | "
          f"ForEach-Object {{ try {{ (Get-Process -Id $_.ProcessId).ProcessorAffinity = [IntPtr]{mascara} }} catch {{}} }}")
    subprocess.run(['powershell', '-NoProfile', '-Command', ps], capture_output=True, timeout=60)

for f in ('ffmpeg', 'ffprobe'):
    if not shutil.which(f):
        sys.exit(f'não achei o {f} no PATH')
saida = os.path.abspath(a.saida)
if os.path.exists(saida) and not a.substituir:
    sys.exit(f'já existe {saida}: use --substituir para refazer')
ref_txt = os.path.splitext(a.ref)[0] + '.txt'
if not (os.path.isfile(a.ref) and os.path.isfile(ref_txt)):
    sys.exit(f'falta a referência ou a transcrição dela: {a.ref} / {ref_txt}')
ref_texto = open(ref_txt, encoding='utf-8-sig').read().strip()

bruto = open(a.texto, encoding='utf-8-sig').read() if os.path.isfile(a.texto) else a.texto
frases = []
for linha in bruto.splitlines():
    frases += [f.strip() for f in re.split(r'(?<=[.!?])\s+', linha.strip()) if f.strip()]
if not frases:
    sys.exit('texto vazio')
# Frase começando em minúscula faz o VoxCPM2 ler um "ponto" no começo (ele emenda no texto da referência): maiúscula sempre.
frases = [f[0].upper() + f[1:] for f in frases]

try:
    urllib.request.urlopen(API + '/health', timeout=10).read()
except Exception:
    sys.exit('o VoiceStudio não respondeu em 127.0.0.1:3900: abra o app e tente de novo')


def multipart(campos, arquivos):
    b = uuid.uuid4().hex
    partes = []
    for k, v in campos.items():
        partes.append(f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode('utf-8'))
    for k, (nome, dados) in arquivos.items():
        partes.append(f'--{b}\r\nContent-Disposition: form-data; name="{k}"; filename="{nome}"\r\n'
                      f'Content-Type: application/octet-stream\r\n\r\n'.encode('utf-8') + dados + b'\r\n')
    partes.append(f'--{b}--\r\n'.encode())
    return b''.join(partes), f'multipart/form-data; boundary={b}'


def post(rota, campos, arquivos, tempo):
    corpo, tipo = multipart(campos, arquivos)
    req = urllib.request.Request(API + rota, data=corpo, headers={'Content-Type': tipo}, method='POST')
    with urllib.request.urlopen(req, timeout=tempo) as r:
        return r.read(), dict(r.headers)


ref_dados = open(a.ref, 'rb').read()
tmp = tempfile.mkdtemp(prefix='narrar_vs_')
REG = {'motor': a.motor, 'referencia': a.ref, 'pausa': a.pausa, 'frases': []}
try:
    pedacos = []
    for i, frase in enumerate(frases, 1):
        print(f'[{i}/{len(frases)}] {frase}', flush=True)
        prender_nos_nucleos_reais()
        t0 = time.time()
        for tentativa in (1, 2):
            try:
                wav, hdr = post('/generate', {'engine': a.motor, 'language': 'Portuguese', 'ref_text': ref_texto,
                                              'text': frase}, {'ref_audio': (os.path.basename(a.ref), ref_dados)}, 1800)
                break
            except Exception as e:
                if tentativa == 2:
                    sys.exit(f'a frase {i} falhou duas vezes: {e}')
                print(f'  falhou ({e}); tentando de novo', flush=True)
        p = os.path.join(tmp, f'{i:03d}.wav'); open(p, 'wb').write(wav)
        if a.sem_transcricao:
            tr = '(sem transcrição: conferir com alinhar_palavras.py)'
        else:
            try:
                tr = json.loads(post('/v1/audio/transcriptions', {'model': 'whisper-1', 'language': 'pt'},
                                     {'file': (f'{i}.wav', wav)}, 300)[0]).get('text', '').strip()
            except Exception as e:
                tr = f'(transcrição falhou: {e})'
        REG['frases'].append({'texto': frase, 'ouvido': tr, 'segundos_para_gerar': round(time.time() - t0, 1)})
        print(f'  ouvido: {tr}  ({time.time() - t0:.0f} s)', flush=True)
        pedacos.append(p)
    # junta: 48 kHz mono, pausa entre as frases
    sil = os.path.join(tmp, 'pausa.wav')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=mono', '-t', str(a.pausa), sil], check=True)
    lista = os.path.join(tmp, 'lista.txt')
    with open(lista, 'w', encoding='utf-8') as f:
        for j, p in enumerate(pedacos):
            if j: f.write(f"file '{sil}'\n")
            f.write(f"file '{p}'\n")
    os.makedirs(os.path.dirname(saida), exist_ok=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lista, '-ar', '48000', '-ac', '1',
                    '-c:a', 'pcm_s16le', saida], check=True)
finally:
    shutil.rmtree(tmp, ignore_errors=True)
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', saida],
                           capture_output=True, text=True).stdout.strip() or 0)
REG['duracao_s'] = round(dur, 2)
with open(os.path.splitext(saida)[0] + '.json', 'w', encoding='utf-8') as f:
    json.dump(REG, f, ensure_ascii=False, indent=1)
print(f'{saida}: {dur:.2f} s, {len(frases)} frases ({a.motor} + {os.path.basename(a.ref)})')

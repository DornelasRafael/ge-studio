"""producao_voz.py: narração + tempo das palavras de um projeto, numa tacada só (diretor-animacao).

Faz, nesta ordem, o que levou horas de tentativa em 01/12/2026:
  1. confere se o VoiceStudio responde e descarrega o Whisper grande da placa (ele disputa os 6 GB com o VoxCPM2 e deixava
     a geração ~10x mais lenta);
  2. narra o roteiro frase por frase (narrar_voicestudio.py, --sem-transcricao, pausa curta) e, se ficar parado por mais de
     --limite-frase segundos, mata o motor travado e tenta de novo uma vez;
  3. alinha as palavras com o Whisper local no processador (alinhar_palavras.py) -> pecas/palavras.json;
  4. confere as frases: início de cada uma contra os silêncios reais do áudio.

Uso (na pasta do projeto; roteiro em roteiro/roteiro.txt e voz de referência em pecas/ref.wav + ref.txt):
  python producao_voz.py --projeto <pasta> [--ref <wav>] [--pausa 0.12]
Python: qualquer 3 com ffmpeg no PATH; o alinhador roda com o venv da motion-edit-yt (achado sozinho).
"""
import argparse, json, os, subprocess, sys, time, urllib.request

AQUI = os.path.dirname(os.path.abspath(__file__))
NARRAR = r'C:\GE_Studio\05-ferramentas\voicestudio\narrar_voicestudio.py'
PY_ALINHAR = os.path.join(os.environ.get('USERPROFILE', ''), '.motion-edit-yt', 'venv', 'Scripts', 'python.exe')
API = 'http://127.0.0.1:3900'


def api(rota, metodo='GET', tempo=20):
    req = urllib.request.Request(API + rota, method=metodo)
    with urllib.request.urlopen(req, timeout=tempo) as r:
        return json.loads(r.read() or b'{}')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--projeto', required=True)
    ap.add_argument('--ref', help='wav de referência da voz (a transcrição fica num .txt do mesmo nome)')
    ap.add_argument('--pausa', type=float, default=0.12)
    ap.add_argument('--limite-frase', type=int, default=420, help='segundos sem uma frase nova antes de reiniciar o motor')
    a = ap.parse_args()
    proj = os.path.abspath(a.projeto)
    roteiro = os.path.join(proj, 'roteiro', 'roteiro.txt')
    saida = os.path.join(proj, 'pecas', 'narracao.wav')
    palavras = os.path.join(proj, 'pecas', 'palavras.json')
    log = os.path.join(proj, 'pecas', 'narracao.log')
    ref = a.ref or os.path.join(proj, 'pecas', 'ref.wav')
    for f in (roteiro, ref, os.path.splitext(ref)[0] + '.txt'):
        if not os.path.isfile(f):
            sys.exit(f'falta {f}')
    try:
        api('/health')
    except Exception:
        sys.exit('o VoiceStudio não respondeu em 127.0.0.1:3900: abra pelo atalho "VoiceStudio (GE Studio)" e rode de novo')
    try:  # libera a placa para o VoxCPM2
        api('/model/unload/transcription-asr', 'POST', 60)
    except Exception:
        pass
    n_frases = sum(1 for l in open(roteiro, encoding='utf-8-sig') if l.strip())
    for tentativa in (1, 2):
        os.makedirs(os.path.dirname(saida), exist_ok=True)
        with open(log, 'w', encoding='utf-8') as lf:
            p = subprocess.Popen([sys.executable, NARRAR, roteiro, '-o', saida, '--ref', ref, '--pausa', str(a.pausa),
                                  '--sem-afinidade', '--sem-transcricao', '--substituir'], stdout=lf, stderr=subprocess.STDOUT)
        visto, quando = 0, time.time()
        while p.poll() is None:
            time.sleep(10)
            feitas = sum(1 for l in open(log, encoding='utf-8', errors='ignore') if l.startswith('['))
            if feitas != visto:
                visto, quando = feitas, time.time()
                print(f'frase {feitas}/{n_frases}', flush=True)
            elif time.time() - quando > a.limite_frase:
                print('motor parado: reiniciando', flush=True)
                p.kill()
                subprocess.run(['powershell', '-NoProfile', '-Command',
                                "Get-CimInstance Win32_Process -Filter \"Name='python.exe'\" | Where-Object { $_.CommandLine -match 'voxcpm2_subprocess' } | "
                                "ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }"],
                               capture_output=True, timeout=60)
                break
        if p.returncode == 0 and os.path.isfile(saida):
            break
        if tentativa == 2:
            sys.exit('a narração falhou duas vezes: veja ' + log)
    print('alinhando palavras...', flush=True)
    r = subprocess.run([PY_ALINHAR, '-W', 'ignore', os.path.join(AQUI, 'alinhar_palavras.py'), '--audio', saida,
                        '--roteiro', roteiro, '--saida', palavras], capture_output=True, text=True)
    print((r.stdout or '').splitlines()[0] if r.stdout else r.stderr[-400:])
    # confere os inícios das frases contra os silêncios do áudio
    sil = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', saida, '-af', 'silencedetect=noise=-38dB:d=0.1', '-f', 'null', '-'],
                         capture_output=True, text=True).stderr
    fins = [float(l.split('silence_end:')[1].split('|')[0]) for l in sil.splitlines() if 'silence_end' in l]
    p = json.load(open(palavras, encoding='utf-8'))
    ini = {}
    for w in p:
        ini.setdefault(w['frase'], w['ini'])
    ruins = [(f, round(t, 2)) for f, t in ini.items() if f and not any(abs(t - s) < 0.4 for s in fins)]
    print('frases sem silêncio por perto do início (conferir):', ruins or 'nenhuma')
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', saida],
                               capture_output=True, text=True).stdout.strip())
    print(f'narração: {dur:.2f} s, {len(p)} palavras, {len(p) / dur:.2f} palavras/s')


if __name__ == '__main__':
    main()

"""buscar_trilhas.py: trilhas livres para os vídeos do GE Studio, pela API pública oficial do Openverse (api.openverse.org).
Grátis, sem login e sem chave. Só aceita licenças que permitem uso comercial EM VÍDEO:
  - CC0 e domínio público (PDM): sem crédito obrigatório;
  - CC BY: uso comercial liberado, COM crédito (nome do artista + licença) na legenda/descrição do post.
Recusa NC (não comercial), ND (proíbe sincronizar com vídeo) e SA (obrigaria o vídeo a sair com a mesma licença).

Uso (qualquer Python 3; só biblioteca padrão + ffprobe no PATH):
  python buscar_trilhas.py --busca inspiring --busca "corporate upbeat"          lista candidatas
  python buscar_trilhas.py --busca inspiring --baixar 2                          baixa as 2 primeiras aprovadas
  python buscar_trilhas.py --id <openverse-id> [--id ...]                        baixa faixas escolhidas pelo id
Opções: --so-cc0 (só CC0 e domínio público, sem crédito), --min-dur 30 --max-dur 240 (segundos), --destino "C:\\GE_Studio\\02-biblioteca\\trilhas", --instrumental (só faixas
com tag/gênero instrumental).
Cada faixa baixada ganha uma ficha <arquivo>.licenca.json (título, artista, licença, links, crédito pronto, sha256) e uma linha
em CREDITOS.md na pasta de destino. A página da licença (foreign_landing_url) fica registrada: guarde-a como prova."""
import argparse, datetime, hashlib, json, os, re, shutil, subprocess, sys, time, unicodedata, urllib.parse, urllib.request

API = 'https://api.openverse.org/v1/audio/'
UA = {'User-Agent': 'ge-studio-trilhas/1.0'}
OK = {'cc0', 'pdm', 'by'}
PADRAO = r'C:\GE_Studio\02-biblioteca\trilhas'


def pega(url, binario=False, tentativas=4):
    for t in range(1, tentativas + 1):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                dados = r.read()
            return dados if binario else json.loads(dados.decode('utf-8'))
        except Exception as e:                      # a internet daqui às vezes cai; a API às vezes devolve 500
            if t == tentativas:
                raise RuntimeError(f'falhou depois de {tentativas} tentativas: {url} ({e})')
            time.sleep(3 * t)


def slug(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')[:40] or 'faixa'


def aprovada(x, a):
    lic = (x.get('license') or '').lower()
    if a.so_cc0 and lic not in ('cc0', 'pdm'): return f'licença {lic.upper()} exige crédito'
    if lic not in OK: return f'licença {lic.upper()} não serve para vídeo comercial'
    dur = (x.get('duration') or 0) / 1000
    if dur and not (a.min_dur <= dur <= a.max_dur): return f'duração {dur:.0f} s fora de {a.min_dur}-{a.max_dur} s'
    if not x.get('url'): return 'sem link do arquivo'
    if a.instrumental:
        tags = ' '.join([t.get('name', '') for t in x.get('tags') or []] + (x.get('genres') or [])).lower()
        if 'instrumental' not in tags: return 'sem tag instrumental'
    return None


def credito(x):
    lic = x['license'].lower()
    nome = 'CC0 (domínio público)' if lic == 'cc0' else 'Domínio público' if lic == 'pdm' else f'CC BY {x.get("license_version", "")}'.strip()
    base = f'Música: "{x.get("title", "")}" de {x.get("creator") or "autor desconhecido"} ({x.get("source", "")}), licença {nome}'
    return base + (f' — {x.get("license_url")}' if x.get('license_url') else '')


def baixa(x, destino):
    os.makedirs(destino, exist_ok=True)
    fichas = [f for f in os.listdir(destino) if f.endswith('.licenca.json')]
    for f in fichas:                                 # já baixada?
        if json.load(open(os.path.join(destino, f), encoding='utf-8')).get('openverse_id') == x['id']:
            print(f'  já existe: {f[:-13]}'); return
    ext = (x.get('filetype') or os.path.splitext(urllib.parse.urlparse(x['url']).path)[1].lstrip('.') or 'mp3').lower()
    ext = {'mp32': 'mp3', 'mp31': 'mp3', 'mpeg': 'mp3', 'oga': 'ogg'}.get(ext, ext)   # o Jamendo informa MP3 como "mp32"
    nome = f'{slug(x.get("title", ""))}-{slug(x.get("creator") or "")}-{x["id"][:8]}.{ext}'
    arq = os.path.join(destino, nome)
    dados = pega(x['url'], binario=True)
    with open(arq, 'wb') as f: f.write(dados)
    ffprobe = shutil.which('ffprobe')
    dur = None
    if ffprobe:
        r = subprocess.run([ffprobe, '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', arq], capture_output=True, text=True)
        try: dur = float(r.stdout.strip())
        except ValueError: dur = None
        if r.returncode != 0 or not dur:
            os.remove(arq); print(f'  descartada (não abre como áudio): {nome}'); return
    ficha = {'arquivo': nome, 'titulo': x.get('title'), 'artista': x.get('creator'), 'artista_url': x.get('creator_url'),
             'licenca': x['license'].upper(), 'licenca_versao': x.get('license_version'), 'licenca_url': x.get('license_url'),
             'credito_obrigatorio': x['license'].lower() == 'by', 'credito': credito(x),
             'atribuicao_openverse': x.get('attribution'), 'fonte': x.get('source'), 'provedor': x.get('provider'),
             'pagina_da_faixa': x.get('foreign_landing_url'), 'arquivo_url': x.get('url'), 'openverse_id': x['id'],
             'generos': x.get('genres'), 'tags': [t.get('name') for t in x.get('tags') or []][:15],
             'duracao_s': round(dur, 2) if dur else None, 'sha256': hashlib.sha256(dados).hexdigest(),
             'baixado_em': datetime.datetime.now().isoformat(timespec='seconds'),
             'aviso': 'Mesmo com licença livre, plataformas podem reivindicar por Content ID; guarde a página da faixa como prova.'}
    with open(arq + '.licenca.json', 'w', encoding='utf-8') as f: json.dump(ficha, f, ensure_ascii=False, indent=1)
    cred = os.path.join(destino, 'CREDITOS.md')
    if not os.path.exists(cred):
        open(cred, 'w', encoding='utf-8').write('# Créditos das trilhas\n\nCC BY: o crédito vai na legenda/descrição de todo post que usar a faixa.\n\n'
                                                '| Arquivo | Licença | Crédito obrigatório | Crédito pronto | Página |\n| --- | --- | --- | --- | --- |\n')
    with open(cred, 'a', encoding='utf-8') as f:
        f.write(f'| {nome} | {ficha["licenca"]} {ficha["licenca_versao"] or ""} | {"sim" if ficha["credito_obrigatorio"] else "não"} | '
                f'{ficha["credito"]} | {ficha["pagina_da_faixa"]} |\n')
    print(f'  baixada: {nome} ({dur:.0f} s, {ficha["licenca"]})' if dur else f'  baixada: {nome}')


ap = argparse.ArgumentParser(description='Trilhas livres (CC0/CC BY) do Openverse para o GE Studio.')
ap.add_argument('--busca', action='append', default=[]); ap.add_argument('--id', action='append', default=[])
ap.add_argument('--baixar', type=int, default=0, help='baixa as N primeiras aprovadas de cada busca')
ap.add_argument('--min-dur', type=float, default=30); ap.add_argument('--max-dur', type=float, default=240)
ap.add_argument('--so-cc0', action='store_true'); ap.add_argument('--instrumental', action='store_true'); ap.add_argument('--destino', default=PADRAO)
ap.add_argument('--quantos', type=int, default=12, help='quantas candidatas olhar por busca')
a = ap.parse_args()
if not a.busca and not a.id: ap.error('use --busca ou --id')

for oid in a.id:
    x = pega(f'{API}{urllib.parse.quote(oid)}/')
    motivo = aprovada(x, a)
    print(f'{x.get("title")} — {x.get("creator")}')
    if motivo: print(f'  recusada: {motivo}')
    else: baixa(x, a.destino)

for q in a.busca:
    url = API + '?' + urllib.parse.urlencode({'q': q, 'license': 'cc0,pdm' if a.so_cc0 else 'cc0,pdm,by', **({} if a.so_cc0 else {'category': 'music'}), 'page_size': a.quantos})
    r = pega(url)
    print(f'\n== "{q}": {r.get("result_count")} resultados (olhando {len(r.get("results", []))})')
    feitas = 0
    for x in r.get('results', []):
        motivo = aprovada(x, a)
        dur = (x.get('duration') or 0) / 1000
        print(f'  [{x["id"]}] {x.get("title", "")[:45]:45} | {(x.get("creator") or "")[:22]:22} | {x.get("license", "").upper():4} | '
              f'{dur:4.0f} s | {", ".join((x.get("genres") or [])[:2])}' + (f'  -> recusada: {motivo}' if motivo else ''))
        if not motivo and feitas < a.baixar:
            baixa(x, a.destino); feitas += 1

#!/usr/bin/env python3
"""Cria um projeto Motion Edit YT a partir do molde (o vídeo aprovado "ideias", com tudo medido).

    python novo_projeto.py <nome-em-kebab-case> [--roteiro roteiro.json] [--destino "C:\\GE_Studio\\01-projetos"]

- Pasta: <destino>/<nome>. Padrão: C:\\GE_Studio\\01-projetos (a central do estúdio) quando existe; senão ~/MotionEditYT.
- Copia o molde: src/, tools/ (com tools/local: voz, tempo, geradores, som, conferência, trava LOCAL_GPT), assets/ (fontes e as
  imagens aprovadas), refs/ (o vídeo do estilo, o tempo da narração aprovada, as fotos aprovadas), work/ (medidas), hf/ (poses do
  estilo; o nome "hf" é só compatibilidade). Cria também ficha.md e pecas/ (padrão do GE Studio).
- roteiro.json: o do --roteiro, ou o do vídeo aprovado como exemplo (trocar pelas frases e textos novos: references/roteiro.md).
Depois (LOCAL_GPT, skill ge-studio-ai): narrar.py -> voz.py --audio pecas/narracao.wav --repausar -> (imagens pela ponte GPT)
-> montar.py -> ./tools/render_final.sh v1 -> som da biblioteca + mixar_audio.py -> conferência."""
import argparse, datetime, json, os, shutil, sys

AQUI = os.path.dirname(os.path.abspath(__file__)); MOLDE = os.path.join(AQUI, 'molde')
ESTUDIO = r'C:\GE_Studio\01-projetos'
ap = argparse.ArgumentParser()
ap.add_argument('nome'); ap.add_argument('--roteiro')
ap.add_argument('--destino', default=ESTUDIO if os.path.isdir(ESTUDIO) else os.path.expanduser('~/MotionEditYT'))
a = ap.parse_args()
raiz = os.path.abspath(os.path.join(os.path.expanduser(a.destino), a.nome))
if os.path.exists(raiz) and os.listdir(raiz): sys.exit(f'a pasta já existe e não está vazia: {raiz}')
if '/private/tmp/' in raiz or raiz.startswith('/tmp/'): print('ATENÇÃO: /private/tmp é apagado quando o Mac reinicia; prefira ~/MotionEditYT')
shutil.copytree(MOLDE, raiz, ignore=shutil.ignore_patterns('__pycache__', '.DS_Store', 'exemplo'), symlinks=False)
for p in ('out', 'work/render', 'work/snap', 'work/sim', 'work/audio', 'compositions', 'hf/out', 'hf/audio', 'hf/voz', 'pecas'):
    os.makedirs(os.path.join(raiz, p), exist_ok=True)
pk = json.load(open(os.path.join(raiz, 'package.json'))); pk['name'] = a.nome
json.dump(pk, open(os.path.join(raiz, 'package.json'), 'w'), indent=2)
json.dump({'id': a.nome, 'name': a.nome, 'createdAt': datetime.datetime.now().isoformat(timespec='seconds')},
          open(os.path.join(raiz, 'meta.json'), 'w'), indent=2)
rot = json.load(open(os.path.expanduser(a.roteiro))) if a.roteiro else json.load(open(os.path.join(raiz, 'roteiro.json')))
rot['nome'] = a.nome
if not a.roteiro: rot['_a_fazer'] = 'Exemplo do vídeo aprovado: troque as frases, os textos e as âncoras (references/roteiro.md).'
open(os.path.join(raiz, 'roteiro.json'), 'w').write(json.dumps(rot, ensure_ascii=False, indent=1))
hoje = datetime.date.today().isoformat()
open(os.path.join(raiz, 'PROGRESSO.md'), 'w', encoding='utf-8').write(
    f'# {a.nome} (Motion Edit YT, {hoje}, LOCAL_GPT)\n\n- [ ] roteiro.json\n'
    '- [ ] narração local (ge-studio-ai/narrar.py -> pecas/narracao.wav; conferida com o Whisper)\n'
    '- [ ] voz.py --audio pecas/narracao.wav --repausar\n'
    '- [ ] imagens (se o assunto pedir): ponte GPT (cine-studio-ai), validar e importar\n'
    '- [ ] cenas 6 e 7: decidir (ver pendências na ficha.md)\n'
    '- [ ] montar.py + snap\n- [ ] render v1\n'
    '- [ ] trilha e efeitos da biblioteca (hf/audio/sfx_fontes.json) + mixar_audio.py\n- [ ] conferência e entrega\n')
ficha = os.path.join(raiz, 'ficha.md')
if not os.path.exists(ficha):
    open(ficha, 'w', encoding='utf-8').write(
        f'# {a.nome}\n\nCriado em {hoje} com a skill motion-edit-yt (política LOCAL_GPT: sem Higgsfield, ElevenLabs ou Kling).\n\n'
        '## Pedido\n\n(o que a pessoa pediu)\n\n## Pendências\n\n'
        '- **Fotos das cenas 1, 2, 4 e 5:** o projeto começa com as fotos do molde (pessoas fictícias do vídeo aprovado). '
        'Trocar pela ponte GPT ou aprovar o uso.\n'
        '- **Cenas 6 e 7:** o cérebro girando e a personalidade que sorri são do molde (sequências do Kling). '
        'Não reutilizar sem decisão registrada aqui: aprovar o reuso, aprovar uma aproximação ou bloquear.\n\n'
        '## Versões\n\n')
print(f'projeto criado: {raiz}')
print('próximo: escreva o roteiro.json e gere a narração local (skill ge-studio-ai: narrar.py), depois '
      'voz.py --audio pecas/narracao.wav --repausar')

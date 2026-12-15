#!/usr/bin/env python3
"""Entrega um projeto Motion Edit YT numa pasta de entregas: os vídeos e prévias de out/, o roteiro, as fontes do projeto
(src, tools, assets, refs, hf com os ids das gerações, work/*.json) e o LEIA-ME/PROGRESSO. Confere a cópia dos vídeos.

    python3 entregar.py <pasta_do_projeto> [--para <pasta de entregas>]   (padrão ~/MotionEditYT/entregas) """
import filecmp, os, shutil, subprocess, sys

if len(sys.argv) < 2: sys.exit(__doc__)
src = os.path.abspath(os.path.expanduser(sys.argv[1])).rstrip('/')
para = sys.argv[sys.argv.index('--para') + 1] if '--para' in sys.argv else os.path.expanduser('~/MotionEditYT/entregas')
dst = os.path.join(os.path.abspath(os.path.expanduser(para)), os.path.basename(src))
os.makedirs(dst, exist_ok=True)
ign = shutil.ignore_patterns('__pycache__', '.DS_Store', 'render', 'snap', 'sim', 'estilo_f30', 'node_modules', '*.log')
for d in ('src', 'tools', 'assets', 'refs', 'hf', 'out', 'compositions'):
    if os.path.isdir(os.path.join(src, d)): shutil.copytree(os.path.join(src, d), os.path.join(dst, d), ignore=ign, dirs_exist_ok=True)
os.makedirs(os.path.join(dst, 'work'), exist_ok=True)
for f in os.listdir(os.path.join(src, 'work')):
    if f.endswith(('.json', '.txt', '.npy')): shutil.copy2(os.path.join(src, 'work', f), os.path.join(dst, 'work', f))
if os.path.isdir(os.path.join(src, 'work', 'audio')):
    shutil.copytree(os.path.join(src, 'work', 'audio'), os.path.join(dst, 'work', 'audio'), dirs_exist_ok=True)
for f in ('roteiro.json', 'LEIA-ME.md', 'PROGRESSO.md', 'package.json', 'hyperframes.json', 'meta.json', 'index.html'):
    if os.path.exists(os.path.join(src, f)): shutil.copy2(os.path.join(src, f), os.path.join(dst, f))
ruins = [f for f in os.listdir(os.path.join(src, 'out')) if f.endswith(('.mp4', '.jpg'))
         and not filecmp.cmp(os.path.join(src, 'out', f), os.path.join(dst, 'out', f), shallow=False)]
if ruins: sys.exit(f'cópia diferente: {ruins}')
print(f'entregue em {dst}')
for f in sorted(os.listdir(os.path.join(dst, 'out'))): print('  out/' + f)

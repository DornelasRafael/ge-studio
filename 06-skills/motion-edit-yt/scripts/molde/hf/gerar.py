"""gerar.py: LEGADO PAGO. Dispara as imagens na Higgsfield (CLI) e grava os ids em jobs.json. Uso: gerar.py [chave ...] --legado-pago
No GE Studio (LOCAL_GPT) as imagens novas vêm do ChatGPT pela ponte da skill cine-studio-ai; este script fica bloqueado pela
trava tools/local/politica.py sem autorização registrada no projeto."""
import json, os, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(AQUI), 'tools', 'local'))
import politica
politica.exigir('hf/gerar.py', os.path.dirname(AQUI))       # trava LOCAL_GPT: antes de qualquer chamada externa
import shutil
HF = shutil.which('higgsfield') or next((p for p in map(os.path.expanduser, ('~/.npm-global/bin/higgsfield', '~/.local/bin/higgsfield', '~/.local/bin/higgsfield.exe', '/opt/homebrew/bin/higgsfield', '/usr/local/bin/higgsfield')) if os.path.exists(p)), 'higgsfield')
NOVO = ' This must be a completely different person from the one in the reference image: only the pose, framing, clothing style and lighting follow the reference.'
J = {
 'poltrona': dict(modelo='gpt_image_2_6', ref='poltrona_ref.jpg', ar='1:1', prompt=(
   'Black-and-white studio photograph of a smiling young Black man with short curly hair and a short beard, wearing a light grey '
   'zip jacket over a grey t-shirt, light grey trousers and dark sneakers, sitting relaxed in a modern light-grey upholstered armchair '
   'with legs crossed, holding an open silver laptop on his lap and looking at the camera with a warm smile. Full body and the whole '
   'armchair visible, three-quarter view, same pose and framing as the reference. Soft even studio light, photorealistic, high detail, '
   'isolated on a transparent background, no floor, no shadow.' + NOVO)),
 'terno': dict(modelo='gpt_image_2_6', ref='terno_ref.jpg', ar='3:4', prompt=(
   'Natural color studio photograph of an excited businessman in his early thirties with short dark brown wavy hair and light stubble, '
   'wearing a black slim-fit suit, white shirt and thin black tie, cheering with his right fist raised beside his head, mouth wide open '
   'in a happy shout, looking at the camera. Waist-up, framed like the reference: his left arm partly outside the left edge, cut at the '
   'waist at the bottom. Soft studio light, photorealistic, sharp, isolated on a transparent background.' + NOVO)),
 'silhueta': dict(modelo='gpt_image_2_6', ref='silhueta_ref.jpg', ar='9:16', prompt=(
   'Dramatic low-key black-and-white portrait of a man in strict profile facing left, head tilted back looking up, short swept-back '
   'hair, wearing a black leather jacket with a raised collar; the face and body are almost a black silhouette with only faint rim '
   'detail, shoulders and torso continuing to the bottom of the frame, same pose and framing as the reference. Photorealistic, '
   'isolated on a transparent background.' + NOVO)),
 'costas': dict(modelo='gpt_image_2_6', ref='costas_ref.jpg', ar='3:4', prompt=(
   'Black-and-white studio photograph of a man seen from behind, standing with both hands on his hips and elbows out, short dark '
   'blond hair, wearing a light grey long-sleeve casual shirt tucked into dark trousers. Waist-up, head in the upper third, cut at the '
   'hips, same pose and framing as the reference. Soft even light, photorealistic, high detail, isolated on a transparent background.' + NOVO)),
 'cerebro': dict(modelo='gpt_image_2_6', ref='cerebro_ref.jpg', ar='1:1', prompt=(
   'Photorealistic 3D render of a human brain with cerebellum and brainstem, light grey matte clay material with soft glossy '
   'highlights on the folds, grayscale, seen from the back three-quarter view like the reference, studio lighting, centered, high '
   'detail, isolated on a transparent background, no shadow.')),
 'personalidade': dict(modelo='gpt_image_2_6', ref='rosto_ref.jpg', ar='3:4', prompt=(
   'Black-and-white close-up studio portrait of the person of the video (describe who: an original fictional person, or a public figure '
   'only when the video is about them), looking straight at the camera with a calm, serious, neutral expression, mouth closed. Head and '
   'shoulders, the face large in the frame and a dark top filling the bottom with both shoulders visible, framed like the reference '
   'portrait. Soft high-contrast studio light, photorealistic, sharp, isolated on a pure white background.')),
}
jobs = json.load(open(f'{AQUI}/jobs.json')) if os.path.exists(f'{AQUI}/jobs.json') else {}
for k in (sys.argv[1:] or J):
    j = J[k]
    cmd = [HF, 'generate', 'create', j['modelo'], '--prompt', j['prompt'], '--image-references', f"{AQUI}/refs/{j['ref']}",
           '--aspect_ratio', j['ar'], '--quality', 'max', '--resolution', '2k', '--json']
    if j['modelo'].startswith('gpt') and k != 'personalidade':
        cmd += ['--background', 'transparent']
    r = subprocess.run(cmd, capture_output=True, text=True)
    out = r.stdout.strip()
    try:
        d = json.loads(out); jid = d[0] if isinstance(d, list) else (d.get('id') or d.get('job_id'))
    except Exception:
        jid = out[-300:] + ' ERR ' + r.stderr[-300:]
    jobs[k] = jid
    print(k, jid)
json.dump(jobs, open(f'{AQUI}/jobs.json', 'w'), indent=1)

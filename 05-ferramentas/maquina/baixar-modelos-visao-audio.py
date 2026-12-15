"""Baixa os modelos de visão e áudio usados na edição (chamado pelo preparar-maquina.ps1).

Uso (venv da motion-edit-yt):  python baixar-modelos-visao-audio.py [--conferir]
  --conferir   só mostra o que falta; não baixa nada.

Versões travadas: revisão do Hugging Face e SHA256 dos arquivos do MediaPipe. O que já existe é pulado.
Os modelos ficam no cache do Hugging Face e em ~/.motion-edit-yt/modelos/mediapipe, fora do Git.
"""
import hashlib
import os
import sys
import urllib.request
from pathlib import Path

os.environ.setdefault("HF_HUB_DISABLE_TELEMETRY", "1")
os.environ.setdefault("HF_HUB_DISABLE_SYMLINKS_WARNING", "1")
from huggingface_hub import snapshot_download
from huggingface_hub.constants import HF_HUB_CACHE

# (repositório, revisão travada, arquivos, licença)
# Depth Anything: SÓ a versão Small. Base e Large são CC-BY-NC (proibido em vídeo comercial).
HF = [
    ("depth-anything/Depth-Anything-V2-Small-hf", "5426e4f0f36572d16453bbda7a8389317b1bef99",
     ["*.json", "model.safetensors"], "Apache-2.0"),
    ("facebook/sam2.1-hiera-small", "ee5bba1d82bb8749febdf90f45e84b687142ba03",
     ["*.json", "model.safetensors"], "Apache-2.0"),
    ("laion/larger_clap_general", "ada0c23a36c4e8582805bb38fec3905903f18b41",
     ["*.json", "*.txt", "pytorch_model.bin"], "Apache-2.0"),
    ("PramaLLC/BEN2", "e48a20765fb421d19dcdb0bf3cc61e802ca5ec8f",
     ["BEN2.py", "config.json", "model.safetensors"], "MIT"),
]

MP_URL = "https://storage.googleapis.com/mediapipe-models/"
MP = [
    ("face_landmarker/face_landmarker/float16/1/face_landmarker.task",
     "64184e229b263107bc2b804c6625db1341ff2bb731874b0bcc2fe6544e0bc9ff"),
    ("hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task",
     "fbc2a30080c3c557093b5ddfc334698132eb341044ccee322ccf8bcf3607cde1"),
    ("pose_landmarker/pose_landmarker_full/float16/1/pose_landmarker_full.task",
     "5134a3aad27a58b93da0088d431f366da362b44e3ccfbe3462b3827a839011b1"),
    ("image_segmenter/selfie_segmenter/float16/1/selfie_segmenter.tflite",
     "191ac9529ae506ee0beefa6b2c945a172dab9d07d1e802a290a4e4038226658b"),
]
PASTA_MP = Path.home() / ".motion-edit-yt" / "modelos" / "mediapipe"


def sha256(arquivo):
    return hashlib.sha256(arquivo.read_bytes()).hexdigest()


def modelo_hf(repo, revisao, arquivos, licenca, conferir):
    try:
        snapshot_download(repo, revision=revisao, allow_patterns=arquivos, local_files_only=True)
        pasta = Path(HF_HUB_CACHE) / ("models--" + repo.replace("/", "--"))
        pesos = [a for a in arquivos if "*" not in a]
        if all((pasta / "snapshots" / revisao / a).is_file() for a in pesos):
            print(f"ok    {repo} ({licenca})")
            ref = pasta / "refs" / "main"
        else:
            raise FileNotFoundError(repo)
    except Exception:
        if conferir:
            print(f"FALTA {repo} ({licenca})")
            return
        print(f"baixando {repo} ({licenca})", flush=True)
        # um arquivo por vez: em paralelo o Windows sem "Modo de desenvolvedor" falha ao criar o cache (WinError 1314)
        snapshot_download(repo, revision=revisao, allow_patterns=arquivos, max_workers=1)
        ref = Path(HF_HUB_CACHE) / ("models--" + repo.replace("/", "--")) / "refs" / "main"
    # sem esta referência, carregar o modelo só pelo nome não acha a revisão travada sem internet
    if not conferir and not ref.exists():
        ref.parent.mkdir(parents=True, exist_ok=True)
        ref.write_text(revisao, encoding="ascii")


def modelo_mediapipe(caminho, esperado, conferir):
    destino = PASTA_MP / caminho.rsplit("/", 1)[1]
    if destino.is_file() and sha256(destino) == esperado:
        print(f"ok    {destino.name}")
        return
    if conferir:
        print(f"FALTA {destino.name}")
        return
    PASTA_MP.mkdir(parents=True, exist_ok=True)
    temporario = destino.with_name(destino.name + ".baixando")
    print(f"baixando {destino.name}", flush=True)
    urllib.request.urlretrieve(MP_URL + caminho, temporario)
    veio = sha256(temporario)
    if veio != esperado:
        temporario.unlink()
        sys.exit(f"SHA256 diferente em {destino.name} (esperado {esperado}, veio {veio}). Arquivo descartado.")
    temporario.replace(destino)


def main():
    conferir = "--conferir" in sys.argv[1:]
    for modelo in HF:
        modelo_hf(*modelo, conferir)
    for caminho, esperado in MP:
        modelo_mediapipe(caminho, esperado, conferir)


if __name__ == "__main__":
    main()

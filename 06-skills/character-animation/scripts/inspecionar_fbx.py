#!/usr/bin/env python3
"""Inspeciona (e opcionalmente converte) um .fbx usando o Blender já instalado, em modo sem tela.

Uso:
  python inspecionar_fbx.py <arquivo.fbx> [--salvar-glb saida.glb] [--ossos]
O Blender importa o FBX e exporta um GLB temporário (ou o pedido em --salvar-glb, com animações);
o resumo sai do mesmo inspecionar_glb.py, para os dois formatos terem o mesmo relatório.
Variável BLENDER (opcional): caminho do blender.exe.
"""
import glob, json, os, subprocess, sys, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from inspecionar_glb import principal  # noqa: E402

SCRIPT_BLENDER = r'''
import bpy, sys, json
args = sys.argv[sys.argv.index("--") + 1:]
src, dst = args[0], args[1]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=src, automatic_bone_orientation=False)
arm = [o.name for o in bpy.data.objects if o.type == "ARMATURE"]
acts = [{"nome": a.name, "quadros": [int(a.frame_range[0]), int(a.frame_range[1])]} for a in bpy.data.actions]
fps = bpy.context.scene.render.fps
bpy.ops.export_scene.gltf(filepath=dst, export_format="GLB", export_animations=True, export_animation_mode="ACTIONS", export_morph=True, export_skins=True)
print("@@FBX@@" + json.dumps({"armaduras": arm, "acoes_fbx": acts, "fps_cena": fps, "unidade_escala": bpy.context.scene.unit_settings.scale_length}))
'''


def achar_blender():
    if os.environ.get("BLENDER"):
        return os.environ["BLENDER"]
    c = sorted(glob.glob(r"C:\Program Files\Blender Foundation\Blender *\blender.exe"))
    if not c:
        raise SystemExit("Blender não encontrado (defina BLENDER=...\\blender.exe)")
    return c[-1]


def main():
    if len(sys.argv) < 2:
        print(__doc__); return 2
    src = os.path.abspath(sys.argv[1])
    dst = sys.argv[sys.argv.index("--salvar-glb") + 1] if "--salvar-glb" in sys.argv else None
    if dst and os.path.exists(dst):
        raise SystemExit(f"já existe: {dst} (nunca sobrescrevo; escolha outro nome)")
    with tempfile.TemporaryDirectory() as tmp:
        sc = os.path.join(tmp, "imp.py"); open(sc, "w", encoding="utf-8").write(SCRIPT_BLENDER)
        alvo = os.path.abspath(dst) if dst else os.path.join(tmp, "conv.glb")
        r = subprocess.run([achar_blender(), "-b", "--factory-startup", "-P", sc, "--", src, alvo],
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        linha = next((l for l in r.stdout.splitlines() if l.startswith("@@FBX@@")), None)
        if not linha or not os.path.exists(alvo):
            print(json.dumps({"erro": "falha no Blender", "fim_do_log": (r.stdout + r.stderr)[-800:]}, ensure_ascii=False)); return 1
        extra = json.loads(linha[7:])
        res = principal(alvo, "--ossos" in sys.argv)
        res["arquivo"] = os.path.basename(src); res["kb"] = round(os.path.getsize(src) / 1024)
        res["fbx"] = extra
        if dst:
            res["glb_salvo"] = alvo
        print(json.dumps(res, ensure_ascii=False, separators=(",", ":")))
    return 0


if __name__ == "__main__":
    sys.exit(main())

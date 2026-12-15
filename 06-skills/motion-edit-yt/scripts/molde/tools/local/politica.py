"""politica.py: trava LOCAL_GPT do GE Studio.

Nenhum script deste projeto chama serviço pago (Higgsfield e, por ela, ElevenLabs, Kling, Seed Audio, GPT Image) sem
autorização registrada NESTE projeto para ESTA ação. Sem ela, o script para ANTES de qualquer chamada externa, mesmo que a CLI
esteja instalada e logada.

Modo legado (só com o ok do usuário para este projeto/tarefa, com o custo informado a ele):
  1. crie <projeto>/autorizacao-paga.json, por exemplo:
     {"acoes": {"hf/gerar.py": {"autorizado_por": "usuário", "data": "2026-11-26", "custo_informado": "4 imagens, ~N créditos",
                                "motivo": "...", "usos": 1}}}
     Ações: "voz.py (gerar narração)", "voz.py --job", "hf/gerar.py", "hf/baixar.py", "hf/gerar_audio.py".
  2. rode o script com --legado-pago.
Cada execução liberada gasta um "uso" e fica registrada no arquivo. Não existe liberação global (variável de ambiente ou
configuração do computador). Tentativas bloqueadas e liberadas vão para <projeto>/work/politica.log."""
import datetime, json, os, sys

ARQ = 'autorizacao-paga.json'
FLAG = '--legado-pago'


def _log(raiz, msg):
    try:
        os.makedirs(os.path.join(raiz, 'work'), exist_ok=True)
        with open(os.path.join(raiz, 'work', 'politica.log'), 'a', encoding='utf-8') as f:
            f.write(f'{datetime.datetime.now().isoformat(timespec="seconds")}  {msg}\n')
    except OSError:
        pass


def _bloqueia(raiz, acao, motivo):
    _log(raiz, f'BLOQUEADO {acao}: {motivo}')
    sys.exit(f'BLOQUEADO (LOCAL_GPT): "{acao}" chama serviço pago e {motivo}\n'
             f'Use o fluxo local (skill ge-studio-ai: narração no VoiceStudio, imagens pela ponte GPT, som da biblioteca).\n'
             f'Modo legado só com autorização do usuário registrada em {os.path.join(raiz, ARQ)} e a opção {FLAG}.')


def exigir(acao, raiz, liberado=None):
    """Para o programa se a ação paga não estiver autorizada. liberado=None: procura (e tira) --legado-pago do sys.argv."""
    if liberado is None:
        liberado = FLAG in sys.argv
        while FLAG in sys.argv:
            sys.argv.remove(FLAG)
    if not liberado:
        _bloqueia(raiz, acao, f'não recebeu {FLAG}.')
    caminho = os.path.join(raiz, ARQ)
    if not os.path.isfile(caminho):
        _bloqueia(raiz, acao, f'não há {ARQ} no projeto.')
    try:
        dados = json.load(open(caminho, encoding='utf-8-sig'))
    except (OSError, ValueError) as e:
        _bloqueia(raiz, acao, f'{ARQ} ilegível ({e}).')
    item = (dados.get('acoes') or {}).get(acao)
    if not isinstance(item, dict):
        _bloqueia(raiz, acao, f'{ARQ} não autoriza esta ação.')
    faltam = [k for k in ('autorizado_por', 'data', 'custo_informado') if not str(item.get(k, '')).strip()]
    if faltam:
        _bloqueia(raiz, acao, f'a autorização está incompleta (falta {", ".join(faltam)}).')
    try:
        usos = int(item.get('usos', 0))
    except (TypeError, ValueError):
        usos = 0
    if usos < 1:
        _bloqueia(raiz, acao, 'a autorização não tem mais usos.')
    item['usos'] = usos - 1
    item.setdefault('historico', []).append(datetime.datetime.now().isoformat(timespec='seconds'))
    with open(caminho, 'w', encoding='utf-8') as f:
        json.dump(dados, f, ensure_ascii=False, indent=1)
    _log(raiz, f'LIBERADO {acao} (custo informado: {item["custo_informado"]}; usos restantes {item["usos"]})')
    print(f'AVISO: modo legado PAGO liberado para "{acao}" ({item["custo_informado"]}). Usos restantes: {item["usos"]}.')

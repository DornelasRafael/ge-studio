"""selecionar.py: ranking de estilos de animação para um pedido (diretor-animacao).

O Claude lê o pedido e preenche o "perfil" (forma da mensagem, personalidade, tipo de vídeo, restrições). Este script só faz a conta,
sempre igual, para a decisão ficar reproduzível e registrável. A palavra final é do diretor (Claude), que pode escolher
outro estilo do top 3 se justificar no decision log.

Uso:
  python selecionar.py --perfil perfil.json [--saida ranking.json]
  python selecionar.py --formas transformacao=1,historia=0.6 --personalidade brincalhao_energico=1,humano_caloroso=0.7 \
                       --tipo marca --duracao 60 --prazo-h 6 [--sem-paradas] [--autorizado-pago]

perfil.json: {"formas": {...}, "personalidade": {...}, "tipo": "marca", "duracao_s": 60, "prazo_h": 6,
              "sem_paradas": true, "autorizado_pago": false}

Tipos de vídeo (chaves de "tipos" em references/estilos.json): curiosidades (curiosidade/explicação), infantil e
marca (vídeo de marca/empresa: uniformes esportivos, camisas de pesca, Reels de Instagram). Tipo fora da lista vale nota 2.
"""
import argparse, json, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
CATALOGO = os.path.join(AQUI, '..', 'references', 'estilos.json')

# Pesos (somam 1). Aderência e atenção pesam mais: o pedido do usuário é "qual estilo serve ao tema e chama mais atenção".
PESOS = {'aderencia': 0.30, 'atencao': 0.25, 'tipo': 0.15, 'viabilidade': 0.10, 'prontidao': 0.10, 'custo_tempo': 0.10}


def pares(txt):
    out = {}
    for item in (txt or '').split(','):
        if item.strip():
            k, _, v = item.partition('=')
            out[k.strip()] = float(v or 1)
    return out


def media_ponderada(pesos, notas):
    tot = sum(pesos.values())
    return sum(w * notas.get(k, 0) for k, w in pesos.items()) / tot if tot else 0.0


def pontuar(e, p):
    motivos, alertas = [], []
    forma = media_ponderada(p['formas'], e['formas'])
    pers = media_ponderada(p['personalidade'], e['personalidade'])
    aderencia = 0.6 * forma + 0.4 * pers
    tipo = e['tipos'].get(p.get('tipo') or 'marca', 2)
    # viabilidade: política LOCAL_GPT + autonomia
    if e['pago'] and not p.get('autorizado_pago'):
        return None, ['pago sem autorização: fora']
    viab = 5.0
    if e['passo_manual'] and p.get('sem_paradas'):
        viab = 1.0
        alertas.append('precisa de passo manual (imagem do ChatGPT, gravação ou roteiro de 7 frases) e o pedido é sem paradas')
    # duração
    lo, hi = e['duracao_s']
    d = p.get('duracao_s') or (lo + hi) / 2
    if not lo <= d <= hi:
        viab = min(viab, 2.0)
        alertas.append(f'duração pedida {d:.0f} s fora da faixa do estilo ({lo}-{hi} s)')
    # custo e tempo contra o prazo
    prazo = p.get('prazo_h') or 99
    h = e['horas_primeiro'] if e['pronto'] < 4 else e['horas_seguintes']
    tempo = 5.0 if h <= prazo * 0.5 else 3.0 if h <= prazo else 1.0
    if h > prazo:
        alertas.append(f'~{h} h de produção contra prazo de {prazo} h')
    custo_tempo = 0.5 * tempo + 0.5 * e['custo']
    notas = {'aderencia': aderencia, 'atencao': e['atencao'], 'tipo': tipo, 'viabilidade': viab,
             'prontidao': e['pronto'], 'custo_tempo': custo_tempo}
    total = sum(PESOS[k] * v for k, v in notas.items())
    if forma >= 4: motivos.append(f'serve bem à forma da mensagem ({forma:.1f}/5)')
    if pers >= 4: motivos.append(f'combina com a personalidade ({pers:.1f}/5)')
    if e['atencao'] >= 4: motivos.append('alto potencial de atenção: ' + '; '.join(e['gatilhos'][:3]))
    if e['pronto'] <= 2: alertas.append('molde ainda não existe ou está incompleto: o 1º vídeo inclui construir o molde')
    return {'id': e['id'], 'nome': e['nome'], 'familia': e['familia'], 'nota': round(total, 2),
            'notas': {k: round(v, 2) for k, v in notas.items()}, 'motivos': motivos, 'alertas': alertas,
            'executor': e['executor'], 'motor': e['motor']}, None


def main():
    tipos = sorted({t for e in json.load(open(CATALOGO, encoding='utf-8'))['estilos'] for t in e['tipos']})
    ap = argparse.ArgumentParser(description='Ranking de estilos de animação (diretor-animacao).')
    ap.add_argument('--perfil')
    ap.add_argument('--formas'); ap.add_argument('--personalidade')
    ap.add_argument('--tipo', default='marca', choices=tipos,
                    help='tipo de vídeo: ' + ', '.join(tipos) + ' (padrão: marca)')
    ap.add_argument('--duracao', type=float)
    ap.add_argument('--prazo-h', type=float); ap.add_argument('--sem-paradas', action='store_true')
    ap.add_argument('--autorizado-pago', action='store_true'); ap.add_argument('--saida')
    a = ap.parse_args()
    if a.perfil:
        p = json.load(open(a.perfil, encoding='utf-8'))
    else:
        p = {'formas': pares(a.formas), 'personalidade': pares(a.personalidade), 'tipo': a.tipo,
             'duracao_s': a.duracao, 'prazo_h': a.prazo_h, 'sem_paradas': a.sem_paradas,
             'autorizado_pago': a.autorizado_pago}
    if not p.get('formas') or not p.get('personalidade'):
        sys.exit('informe --formas e --personalidade (ou --perfil)')
    cat = json.load(open(CATALOGO, encoding='utf-8'))
    ranking, fora = [], []
    for e in cat['estilos']:
        r, motivo = pontuar(e, p)
        (fora.append({'id': e['id'], 'motivo': motivo}) if r is None else ranking.append(r))
    ranking.sort(key=lambda r: -r['nota'])
    saida = {'catalogo': cat['versao'], 'pesos': PESOS, 'perfil': p, 'ranking': ranking, 'fora': fora}
    for i, r in enumerate(ranking[:6], 1):
        print(f"{i}. {r['nota']:.2f}  {r['id']:<20} {r['familia']:<6} " +
              ' '.join(f"{k[:4]}={v}" for k, v in r['notas'].items()))
        for m in r['motivos']: print(f'     + {m}')
        for m in r['alertas']: print(f'     ! {m}')
    if a.saida:
        with open(a.saida, 'w', encoding='utf-8') as f:
            json.dump(saida, f, ensure_ascii=False, indent=1)
        print(f'ranking completo em {a.saida}')


if __name__ == '__main__':
    main()

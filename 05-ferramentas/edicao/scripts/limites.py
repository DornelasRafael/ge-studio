"""limites.py: guarda os limites de uso que a statusline do Claude Code entrega e decide se a etapa Opus pode rodar direto.

  statusLine -> python limites.py gravar   (recebe o JSON no stdin, grava ~/.claude/limites-uso.json e mostra uma linha)
  skill      -> python limites.py ler      (1ª palavra: OPUS, PERGUNTAR ou DESCONHECIDO)

Regra do usuário (02/12/2026): perguntar se 5 horas >= 75 % ou semana >= 90 %; abaixo disso, Opus.
"""
import json
import sys
import time
from pathlib import Path

ARQ = Path.home() / '.claude' / 'limites-uso.json'
REGRAS = (('five_hour', '5 horas', 75), ('seven_day', 'semana', 90))
VALIDADE = 30 * 60  # leitura mais velha que isso não garante que ainda está abaixo do limite


def gravar():
    limites = json.loads(sys.stdin.buffer.read().decode('utf-8-sig')).get('rate_limits') or {}
    if limites:
        ARQ.parent.mkdir(exist_ok=True)
        ARQ.write_text(json.dumps({'quando': time.time(), 'rate_limits': limites}), encoding='utf-8')
    print(' | '.join(f'{nome} {limites[k]["used_percentage"]:.0f}%' for k, nome, _ in REGRAS
                     if (limites.get(k) or {}).get('used_percentage') is not None) or 'limites: sem dado')


def decidir(dado, agora):
    partes, estourou, falta = [], False, False
    for chave, nome, teto in REGRAS:
        janela = (dado.get('rate_limits') or {}).get(chave) or {}
        pct, reset = janela.get('used_percentage'), janela.get('resets_at')
        if pct is None or (reset and reset <= agora):  # sem dado, ou a janela já zerou desde a leitura
            falta = True
            partes.append(f'{nome}: sem dado atual')
            continue
        estourou |= pct >= teto
        partes.append(f'{nome}: {pct:.0f}% (teto {teto}%)')
    velho = agora - dado.get('quando', 0) > VALIDADE
    resultado = 'PERGUNTAR' if estourou else 'DESCONHECIDO' if falta or velho else 'OPUS'
    return f'{resultado} ' + '; '.join(partes) + ('; leitura antiga' if velho else '')


if __name__ == '__main__':
    if sys.argv[1:] == ['gravar']:
        gravar()
    else:
        try:
            dado = json.loads(ARQ.read_text(encoding='utf-8'))
        except (OSError, ValueError):
            dado = {}
        print(decidir(dado, time.time()))

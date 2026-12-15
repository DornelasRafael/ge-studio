# Configuração da casca única: um JSON por personagem (config_<id>.json).
# Sem bpy e sem numpy no topo: roda dentro do Blender e no Python comum.
# Linha de comando (usada pelo rodar.sh):  python cfg.py <config.json> <campo>   -> imprime o valor
#   campos especiais: trab, blender, cabecas, doadora, molde, tem_bone, cabelo_separado, rig_entrada, rig_saida, final
import json, os, sys

# ids fixos das regiões (0..9 da primeira versão; 10..12 acrescentados depois: barba, orelha, pescoço)
IDS = {'cabelo': 0, 'bone': 1, 'pele': 2, 'tira': 3, 'metal': 4, 'olho': 5, 'sobrancelha': 6, 'boca': 7,
       'bochecha': 8, 'indef': 9, 'barba': 10, 'orelha': 11, 'pescoco': 12}
NC = 13
PERIGO = ('scratchpad', '/temp/', '/appdata/')


def _norm(p):
    return os.path.normpath(os.path.abspath(p)).replace('\\', '/')


def carregar(caminho):
    c = json.load(open(caminho, encoding='utf-8'))
    c['_arquivo'] = _norm(caminho)
    base = _norm(c['pasta_personagem'])
    pid = c['personagem']
    assert base.lower().endswith('/02-biblioteca/personagens/' + pid.lower()), \
        'pasta_personagem tem que ser 02-biblioteca/personagens/%s (veio %s)' % (pid, base)

    def ab(p):
        return _norm(p if os.path.isabs(p) else os.path.join(base, p))
    trab = ab(c['pasta_trabalho'])
    raiz = base + '/modular_v1/casca/'
    assert trab.lower().startswith(raiz.lower()) and len(trab) > len(raiz), \
        'pasta_trabalho tem que ficar DENTRO de %s (veio %s)' % (raiz, trab)
    assert not any(x in (trab.lower() + '/') for x in PERIGO), 'pasta_trabalho no scratchpad/Temp: proibido (%s)' % trab
    c['_base'] = base
    c['_trab'] = trab
    c['_rig_entrada'] = ab(c['rig_entrada']) if c.get('rig_entrada') else ''
    c['_rig_saida'] = ab(c['rig_saida']) if c.get('rig_saida') else ''
    assert c['doadora'] in c['cabecas'] and c['molde'] in c['cabecas'], 'doadora e molde têm que estar em "cabecas"'
    for nome in c['regioes']:
        assert nome in IDS, 'região desconhecida: %s (use %s)' % (nome, sorted(IDS))
    for nome, _ in c['cores']:
        assert nome in IDS, 'regra de cor para região desconhecida: ' + nome
    return c


def pastas(c):
    t = c['_trab']
    return dict(trab=t, prep=t + '/prep', dat=t + '/dat', pintura=t + '/pintura', casca=t + '/casca_unica',
                final=t + '/final', scr=t + '/trab', conf=t + '/conferencia')


def tem(c, regiao):
    return regiao in c['regioes']


# ---------------------------------------------------------------- geometria
# Os números de posição do config estão nas unidades da cabeça em que foram afinados (geo_ref).
# Prefixo da chave diz o que é: x_/y_/z_ = coordenada, d_ = comprimento, p_ = ponto [x,y,z], f_/n_ = número puro.
# Com geo_normalizar=true, cada valor é levado para a cabeça doadora deste personagem pelo centro e pelo raio
# da caixa da doadora (p' = centro_novo + (p - centro_ref) * raio_novo/raio_ref). Com false, vale como está.
class Geo:
    def __init__(self, c, medidas=None):
        self.v = c['geo']
        self.norm = bool(c.get('geo_normalizar', False))
        self.falta = self.norm and medidas is None
        if self.falta:
            self.c0 = self.c1 = [0.0, 0.0, 0.0]; self.s = 1.0
        elif self.norm:
            ref = c['geo_ref']
            self.c0 = [float(x) for x in ref['centro']]
            self.c1 = [float(x) for x in medidas['centro']]
            self.s = float(medidas['raio']) / float(ref['raio'])
        else:
            self.c0 = self.c1 = [0.0, 0.0, 0.0]
            self.s = 1.0

    def __call__(self, k, padrao=KeyError):
        if self.falta:
            raise RuntimeError('geo_normalizar=true precisa das medidas da doadora: rode a etapa "dados" antes')
        if k in self.v:
            v = self.v[k]
        elif padrao is KeyError:
            raise KeyError('geo sem a chave ' + k)
        else:
            v = padrao
        return self.conv(k, v)

    def conv(self, k, v):
        """leva um valor (chave com prefixo x_/y_/z_/d_/p_, ou só a letra) das unidades do geo_ref para esta cabeça"""
        if v is None or not self.norm:
            return v
        p = k[0]
        if p in 'xyz' and (len(k) == 1 or k[1] == '_'):
            a = 'xyz'.index(p)
            return self.c1[a] + (v - self.c0[a]) * self.s
        if p == 'd':
            return v * self.s
        if p == 'p':
            return [self.c1[a] + (v[a] - self.c0[a]) * self.s for a in range(3)]
        return v

    def volta(self, k, v):
        """o contrário de conv: valor desta cabeça nas unidades do geo_ref (para comparar com o config)"""
        if v is None or not self.norm:
            return v
        p = k[0]
        if p in 'xyz':
            a = 'xyz'.index(p)
            return self.c0[a] + (v - self.c1[a]) / self.s
        if p == 'd':
            return v / self.s
        return v


def medidas_doadora(c):
    """centro e raio (meia diagonal) da caixa da doadora, dos vértices salvos pelo dados.py; guardado em dat/medidas.json"""
    d = pastas(c)['dat']
    arq = d + '/medidas.json'
    if os.path.exists(arq):
        m = json.load(open(arq, encoding='utf-8'))
    npz = d + '/' + c['doadora'].lower() + '.npz'
    if os.path.exists(arq):
        if m.get('doadora') == c['doadora'] and os.path.exists(npz) and m.get('npz_mtime') == os.path.getmtime(npz):
            return m
    if not os.path.exists(npz):
        return None
    import numpy as np
    co = np.load(npz)['co']
    mn, mx = co.min(0), co.max(0)
    m = dict(doadora=c['doadora'], centro=((mn + mx) / 2).tolist(), raio=float(np.linalg.norm(mx - mn) / 2),
             min=mn.tolist(), max=mx.tolist(), npz_mtime=os.path.getmtime(npz))
    json.dump(m, open(arq, 'w', encoding='utf-8'), indent=1)
    return m


if __name__ == '__main__':
    c = carregar(sys.argv[1])
    k = sys.argv[2]
    P = pastas(c)
    if k in P:
        print(P[k])
    elif k == 'blender':
        print(c.get('blender', 'C:/Program Files/Blender Foundation/Blender 5.3/blender.exe'))
    elif k == 'cabecas':
        print(' '.join(c['cabecas']))
    elif k == 'cabecas_virgula':
        print(','.join(c['cabecas']))
    elif k in ('doadora', 'molde'):
        print(c[k])
    elif k == 'ref_conferencia':
        print(c.get('ref_conferencia', c['doadora']))
    elif k == 'tem_bone':
        print('1' if all(tem(c, r) for r in ('bone', 'tira', 'metal')) else '0')
    elif k == 'cabelo_separado':
        print('1' if c.get('cabelo_separado', {}).get('ativo') else '0')
    elif k == 'rig_entrada':
        print(c['_rig_entrada'])
    elif k == 'rig_saida':
        print(c['_rig_saida'])
    elif k.startswith('args.'):
        print(c.get('args', {}).get(k[5:], ''))
    elif k.startswith('conf.'):
        print(c.get('conferencia', {}).get(k[5:], ''))
    else:
        v = c[k]
        print(' '.join(map(str, v)) if isinstance(v, list) else v)

"""gpt_bridge.py: ponte manual Claude <-> ChatGPT (Cine Studio) do GE Studio, contrato V4.

  gpt_bridge.py novo     --projeto P --lote b001 --pedido pedido.json   cria pecas/gpt-bridge/b001/ (SOLICITACAO_GPT.md,
                                                                         manifest.json, referencias/, entrega/, revisoes/)
  gpt_bridge.py zip      --projeto P --lote b001                         pacote para enviar ao GPT (solicitação + referências)
  gpt_bridge.py validar  --projeto P --lote b001                         confere a entrega (técnico) e gera a folha de conferência
  gpt_bridge.py conteudo --projeto P --lote b001 --id X --ok | --reprovar "motivo"   decisão sobre o conteúdo (depois de olhar)
  gpt_bridge.py importar --projeto P --lote b001 [--substituir]          copia os VALIDADOS para o import_to do projeto
  gpt_bridge.py revisao  --projeto P --lote b001                         pede de novo só os ativos que faltam ou reprovaram
  gpt_bridge.py status   --projeto P [--lote b001]

Segurança: nada vindo do GPT é executado; só arquivos com os nomes pedidos entram; nada de pastas, atalhos, travessia de
diretório ou extensão falsa; nada é sobrescrito sem --substituir (o anterior vai para revisoes/). O manifesto só muda depois de
conferir os arquivos: a palavra "entregue" do GPT não vale como aprovação."""
import argparse, datetime, hashlib, json, os, re, shutil, sys, zipfile

ESTADOS_LOTE = ('PENDENTE', 'AGUARDANDO_IMAGENS', 'EM_VALIDACAO', 'VALIDADO', 'BLOQUEADO', 'CONCLUIDO')
EXT_FORMATO = {'.png': 'PNG', '.jpg': 'JPEG', '.jpeg': 'JPEG', '.webp': 'WEBP'}
NOME_OK = re.compile(r'^[a-z0-9][a-z0-9._-]{0,80}$')
LOTE_OK = re.compile(r'^[a-z0-9][a-z0-9-]{0,40}$')


def agora(): return datetime.datetime.now().isoformat(timespec='seconds')
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def pasta_lote(projeto, lote):
    if not LOTE_OK.match(lote): sys.exit(f'id de lote inválido: {lote} (use a-z, 0-9 e -)')
    return os.path.join(projeto, 'pecas', 'gpt-bridge', lote)


def dentro(raiz, rel):
    """caminho relativo que fica dentro de raiz (sem absoluto, sem ..)"""
    if not rel or os.path.isabs(rel) or re.match(r'^[a-zA-Z]:', rel) or '..' in re.split(r'[\\/]', rel):
        return None
    alvo = os.path.abspath(os.path.join(raiz, rel))
    return alvo if os.path.commonpath([alvo, os.path.abspath(raiz)]) == os.path.abspath(raiz) else None


def le_manifesto(L):
    arq = os.path.join(L, 'manifest.json')
    if not os.path.isfile(arq): sys.exit(f'não há manifest.json em {L}')
    return json.load(open(arq, encoding='utf-8-sig'))


def grava_manifesto(L, m):
    m['atualizado_em'] = agora()
    with open(os.path.join(L, 'manifest.json'), 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=1)


def status_lote(m):
    req = [x for x in m['assets'] if x.get('required', True)]
    st = [x['status'] for x in req]
    if req and all(x.get('importado_em') for x in req): return 'CONCLUIDO'
    if req and all(s == 'VALIDADO' for s in st): return 'VALIDADO'
    if any(s in ('BLOQUEADO', 'REPROVADO') for s in st): return 'BLOQUEADO'      # até pedir a revisão
    if any(x.get('tecnico') == 'ok' and x.get('conteudo') is None for x in req): return 'EM_VALIDACAO'
    return 'AGUARDANDO_IMAGENS'


# ---------------------------------------------------------------- novo
def cmd_novo(a):
    projeto = os.path.abspath(a.projeto); L = pasta_lote(projeto, a.lote)
    if os.path.exists(L) and os.listdir(L): sys.exit(f'o lote já existe: {L} (use outro id ou "revisao")')
    ped = json.load(open(a.pedido, encoding='utf-8-sig'))
    ativos = ped.get('ativos') or []
    if not ativos: sys.exit('o pedido não tem ativos')
    ids, nomes = set(), set()
    for x in ativos:
        for k in ('id', 'filename', 'import_to'):
            if not x.get(k): sys.exit(f'ativo sem "{k}": {x}')
        if x['id'] in ids: sys.exit(f'id repetido: {x["id"]}')
        if x['filename'] in nomes or not NOME_OK.match(x['filename']) or os.path.splitext(x['filename'])[1] not in EXT_FORMATO:
            sys.exit(f'nome de arquivo inválido ou repetido: {x["filename"]} (minúsculas, sem pasta; .png/.jpg/.webp)')
        if not dentro(projeto, x['import_to']): sys.exit(f'import_to fora do projeto: {x["import_to"]}')
        if x.get('transparent') and os.path.splitext(x['filename'])[1] != '.png':
            sys.exit(f'{x["id"]}: fundo transparente pede .png')
        ids.add(x['id']); nomes.add(x['filename'])
    refs = {r['nome']: r for r in ped.get('referencias') or []}
    for r in refs.values():
        if not NOME_OK.match(r['nome']): sys.exit(f'nome de referência inválido: {r["nome"]}')
        if not os.path.isfile(r['arquivo']): sys.exit(f'referência não encontrada: {r["arquivo"]}')
    for x in ativos:
        for n in x.get('references') or []:
            if n not in refs: sys.exit(f'{x["id"]}: referência "{n}" não está na lista "referencias" do pedido')
    for d in ('referencias', 'entrega', 'revisoes'): os.makedirs(os.path.join(L, d), exist_ok=True)
    for r in refs.values(): shutil.copy2(r['arquivo'], os.path.join(L, 'referencias', r['nome']))
    m = {'version': 4, 'project_id': os.path.basename(projeto), 'batch_id': a.lote, 'status': 'AGUARDANDO_IMAGENS',
         'criado_em': agora(), 'origem_pedido': os.path.abspath(a.pedido), 'revisoes': 0,
         'assets': [{'id': x['id'], 'type': 'image', 'filename': x['filename'], 'required': x.get('required', True),
                     'transparent': bool(x.get('transparent')), 'min_w': x.get('min_w'), 'min_h': x.get('min_h'),
                     'references': [f'referencias/{n}' for n in x.get('references') or []],
                     'delivery': f'entrega/{x["filename"]}', 'import_to': x['import_to'].replace('\\', '/'),
                     'status': 'PENDENTE', 'tecnico': None, 'conteudo': None, 'historico': [f'{agora()} criado']}
                    for x in ativos]}
    grava_manifesto(L, m)
    with open(os.path.join(L, 'SOLICITACAO_GPT.md'), 'w', encoding='utf-8') as f:
        f.write(solicitacao(ped, m, refs))
    print(f'lote criado: {L}')
    print(f'GPT: envie SOLICITACAO_GPT.md e as referências indicadas ao seu projeto Cine Studio. Salve a entrega em '
          f'{os.path.join(L, "entrega")}. Volte aqui e diga OK GPT {a.lote}.')


def solicitacao(ped, m, refs, so_ids=None, revisao=None):
    t = [f'# SOLICITACAO_GPT{" — REVISÃO " + str(revisao) if revisao else ""}', '',
         f'- **Projeto:** {m["project_id"]}', f'- **Lote:** {m["batch_id"]}',
         f'- **Objetivo:** {ped.get("objetivo", "")}', f'- **Contexto do roteiro:** {ped.get("contexto", "")}',
         f'- **Estilo global:** {ped.get("estilo_global", "")}', f'- **Proporção final do vídeo:** {ped.get("proporcao_final", "")} '
         '(a proporção de cada ativo é a da tabela abaixo; não transforme em 9:16 por conta própria)', '',
         '## Referências autorizadas (anexadas)', '']
    for r in refs.values():
        t.append(f'- `{r["nome"]}`: {r.get("finalidade", "")}')
    t += ['', '## Ativos', '']
    for x, xa in zip(ped['ativos'], m['assets']):
        if so_ids and x['id'] not in so_ids: continue
        t += [f'### {x["id"]} → `{x["filename"]}`', '',
              f'- Cena / destino: {x.get("cena", "")} — {x.get("destino", "")}',
              f'- Formato: {x.get("formato", os.path.splitext(x["filename"])[1][1:].upper())}; proporção {x.get("proporcao", "livre")}'
              + (f'; mínimo {x["min_w"]}x{x["min_h"]} px' if x.get('min_w') else ''),
              f'- Fundo: {"**TRANSPARENTE de verdade (PNG com alfa)**; fundo branco não vale" if x.get("transparent") else x.get("fundo", "conforme a composição")}',
              f'- Pose / composição: {x.get("pose", "")}', f'- Iluminação: {x.get("iluminacao", "")}',
              f'- Personagem / produto: {x.get("personagem", "")}', f'- Proibido: {x.get("proibidos", "texto, logo ou marca d’água não pedidos")}',
              f'- Continuidade: {x.get("continuidade", "")}',
              f'- Referências: {", ".join(x.get("references") or []) or "nenhuma"}',
              '- Critérios de aceitação:'] + [f'  - {c}' for c in (x.get('criterios') or [])]
        if revisao and xa.get('motivo'): t.append(f'- **Motivo da revisão:** {xa["motivo"]}')
        t.append('')
    t += ['## Como entregar', '',
          '1. Gere os arquivos de verdade com a ferramenta nativa de imagens do ChatGPT (não só o prompt). Uma imagem por ativo,',
          '   separadas, sem colagem. Se a ferramenta ou a cota impedir um ativo, marque BLOQUEADO e explique; não use API paga.',
          '2. Use exatamente os nomes de arquivo pedidos. Se não conseguir renomear, diga qual arquivo corresponde a cada nome.',
          '3. Para PNG transparente, confira se há pixels transparentes e opacos de verdade (fundo branco não é transparência).',
          '4. Inclua o RELATORIO_ENTREGA.md (tabela: ID, nome solicitado, arquivo entregue, formato/dimensões reais, alfa verificado,',
          '   status, observação), com desvios e o que não pôde ser verificado.',
          f'5. O usuário salva os arquivos em `pecas/gpt-bridge/{m["batch_id"]}/entrega/` do projeto e diz `OK GPT {m["batch_id"]}` ao Claude.',
          '   O Claude valida e importa; "entregue" não é aprovação.', '']
    return '\n'.join(t)


# ---------------------------------------------------------------- zip
def cmd_zip(a):
    L = pasta_lote(os.path.abspath(a.projeto), a.lote); le_manifesto(L)
    z = os.path.join(L, f'para-gpt-{a.lote}.zip')
    with zipfile.ZipFile(z, 'w', zipfile.ZIP_DEFLATED) as zf:
        for n in sorted(os.listdir(L)):
            if n.startswith('SOLICITACAO_') and n.endswith('.md'): zf.write(os.path.join(L, n), n)
        for n in sorted(os.listdir(os.path.join(L, 'referencias'))):
            zf.write(os.path.join(L, 'referencias', n), f'referencias/{n}')
    print(z)


# ---------------------------------------------------------------- validar
def assinatura(p):
    cab = open(p, 'rb').read(16)
    if cab.startswith(b'\x89PNG\r\n\x1a\n'): return 'PNG'
    if cab.startswith(b'\xff\xd8\xff'): return 'JPEG'
    if cab[:4] == b'RIFF' and cab[8:12] == b'WEBP': return 'WEBP'
    return None


def confere(p, x):
    from PIL import Image
    import numpy as np
    esperado = EXT_FORMATO[os.path.splitext(x['filename'])[1]]
    real = assinatura(p)
    if real != esperado: return f'o arquivo não é {esperado} de verdade (assinatura: {real or "desconhecida"})', None
    try:
        with Image.open(p) as im: im.verify()
        im = Image.open(p); im.load()
    except Exception as e:
        return f'não decodifica ({e})', None
    w, h = im.size; info = {'formato': real, 'largura': w, 'altura': h, 'modo': im.mode, 'sha256': sha(p)}
    if x.get('min_w') and w < x['min_w'] or x.get('min_h') and h < x['min_h']:
        return f'pequena demais: {w}x{h} (mínimo {x.get("min_w")}x{x.get("min_h")})', info
    if x.get('transparent'):
        if 'A' not in im.getbands() and not (im.mode == 'P' and 'transparency' in im.info):
            return f'sem canal alfa (modo {im.mode}): não é recorte', info
        al = np.asarray(im.convert('RGBA'))[..., 3]
        transp, opaco = float((al < 16).mean()), float((al > 239).mean())
        info.update(alfa_transparente=round(transp, 4), alfa_opaco=round(opaco, 4))
        if transp < 0.02: return f'alfa existe mas quase nada é transparente ({transp:.1%}): RGB convertido ou fundo opaco', info
        if opaco < 0.02: return f'quase nada é opaco ({opaco:.1%}): imagem vazia', info
    return None, info


def folha(L, m):
    from PIL import Image, ImageDraw
    itens = [(x, os.path.join(L, x['delivery'])) for x in m['assets'] if os.path.isfile(os.path.join(L, x['delivery']))]
    if not itens: return None
    T = 360; fol = Image.new('RGB', (T * len(itens), T + 30), (40, 40, 40)); d = ImageDraw.Draw(fol)
    for i, (x, p) in enumerate(itens):
        try:
            im = Image.open(p).convert('RGBA'); im.thumbnail((T, T))
            xad = Image.new('RGBA', im.size)
            for yy in range(0, im.size[1], 16):
                for xx in range(0, im.size[0], 16):
                    ImageDraw.Draw(xad).rectangle([xx, yy, xx + 15, yy + 15], fill=(200, 200, 200, 255) if (xx + yy) // 16 % 2 else (255, 255, 255, 255))
            xad.alpha_composite(im); fol.paste(xad.convert('RGB'), (i * T, 30))
        except Exception:
            pass
        d.text((i * T + 6, 8), f'{x["id"]} [{x["status"]}]', fill=(255, 255, 255))
    out = os.path.join(L, f'conferencia-{m["batch_id"]}.jpg'); fol.save(out, quality=88)
    return out


def cmd_validar(a):
    L = pasta_lote(os.path.abspath(a.projeto), a.lote); m = le_manifesto(L)
    E = os.path.join(L, 'entrega'); pedidos = {x['filename'] for x in m['assets']}
    extras = []
    for n in sorted(os.listdir(E)):
        p = os.path.join(E, n)
        if os.path.islink(p) or os.path.isdir(p) or n not in pedidos:
            if n != 'RELATORIO_ENTREGA.md': extras.append(n)
    m['relatorio_gpt'] = os.path.isfile(os.path.join(E, 'RELATORIO_ENTREGA.md'))
    for x in m['assets']:
        if x.get('importado_em') or x['status'] == 'VALIDADO': continue
        p = os.path.join(E, x['filename'])
        if not os.path.isfile(p) or os.path.islink(p):
            x['status'], x['tecnico'] = 'PENDENTE', None; x['motivo'] = 'não entregue'; continue
        erro, info = confere(p, x)
        x['arquivo_info'] = info
        if erro:
            x['status'], x['tecnico'], x['motivo'] = 'REPROVADO', 'reprovado', erro
        else:
            x['tecnico'] = 'ok'; x['motivo'] = None
            x['status'] = 'VALIDADO' if x.get('conteudo') == 'ok' else ('REPROVADO' if x.get('conteudo') == 'reprovado' else 'PENDENTE')
        x['historico'].append(f'{agora()} validação técnica: {erro or "ok"}')
    m['ignorados'] = extras
    m['status'] = status_lote(m); grava_manifesto(L, m)
    fol = folha(L, m)
    for x in m['assets']:
        print(f'{x["id"]:22} {x["status"]:10} técnico={x["tecnico"]} conteúdo={x["conteudo"]}  {x.get("motivo") or ""}')
    if extras: print(f'ignorados (fora da solicitação, não serão importados): {extras}')
    print(f'lote {a.lote}: {m["status"]}' + (f'  | folha: {fol}' if fol else ''))
    if any(x.get('tecnico') == 'ok' and x.get('conteudo') is None for x in m['assets']):
        print('próximo: olhe a folha (pose, pessoa, recorte, continuidade, referências) e decida com "conteudo --ok" ou "--reprovar".')


def cmd_conteudo(a):
    L = pasta_lote(os.path.abspath(a.projeto), a.lote); m = le_manifesto(L)
    x = next((x for x in m['assets'] if x['id'] == a.id), None)
    if not x: sys.exit(f'ativo não existe: {a.id}')
    if x.get('tecnico') != 'ok': sys.exit(f'{a.id}: a validação técnica ainda não passou ({x.get("motivo")})')
    if a.ok:
        x['conteudo'], x['status'], x['motivo'] = 'ok', 'VALIDADO', None
    else:
        x['conteudo'], x['status'], x['motivo'] = 'reprovado', 'REPROVADO', a.reprovar
    x['historico'].append(f'{agora()} conteúdo: {"ok" if a.ok else "reprovado: " + a.reprovar}')
    m['status'] = status_lote(m); grava_manifesto(L, m)
    print(f'{a.id}: {x["status"]}; lote {m["status"]}')


# ---------------------------------------------------------------- importar
def cmd_importar(a):
    projeto = os.path.abspath(a.projeto); L = pasta_lote(projeto, a.lote); m = le_manifesto(L)
    feitos = 0
    for x in m['assets']:
        if x['status'] != 'VALIDADO' or x.get('importado_em'): continue
        orig = os.path.join(L, x['delivery']); dest = dentro(projeto, x['import_to'])
        if not dest: sys.exit(f'{x["id"]}: import_to fora do projeto')
        if (x.get('arquivo_info') or {}).get('sha256') != sha(orig):
            sys.exit(f'{x["id"]}: o arquivo mudou depois da validação; rode "validar" de novo')
        if os.path.exists(dest):
            if sha(dest) == sha(orig):
                pass
            elif not a.substituir:
                print(f'{x["id"]}: {x["import_to"]} já existe e é diferente; não sobrescrevi (use --substituir)'); continue
            else:
                guarda = os.path.join(L, 'revisoes', f'substituido-{datetime.datetime.now():%Y%m%d-%H%M%S}-{os.path.basename(dest)}')
                shutil.move(dest, guarda); x['historico'].append(f'{agora()} anterior guardado em {os.path.relpath(guarda, L)}')
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        if not os.path.exists(dest): shutil.copy2(orig, dest)
        x['importado_em'] = agora(); x['importado_sha256'] = sha(dest)
        x['historico'].append(f'{agora()} importado em {x["import_to"]}'); feitos += 1
        print(f'{x["id"]}: importado em {x["import_to"]}')
    m['status'] = status_lote(m); grava_manifesto(L, m)
    print(f'{feitos} importado(s); lote {a.lote}: {m["status"]}')


# ---------------------------------------------------------------- revisao
def cmd_revisao(a):
    L = pasta_lote(os.path.abspath(a.projeto), a.lote); m = le_manifesto(L)
    alvo = [x for x in m['assets'] if x.get('required', True) and x['status'] in ('REPROVADO', 'PENDENTE', 'BLOQUEADO')]
    if not alvo: sys.exit('nada a revisar')
    m['revisoes'] = int(m.get('revisoes', 0)) + 1; n = m['revisoes']
    R = os.path.join(L, 'revisoes', f'r{n}'); os.makedirs(R, exist_ok=True)
    for x in alvo:
        p = os.path.join(L, x['delivery'])
        if os.path.isfile(p): shutil.move(p, os.path.join(R, x['filename']))
        x['historico'].append(f'{agora()} pedido de revisão r{n}: {x.get("motivo")}')
        x['status'], x['tecnico'], x['conteudo'] = 'PENDENTE', None, None
    ped = json.load(open(m['origem_pedido'], encoding='utf-8-sig')) if os.path.isfile(m.get('origem_pedido', '')) else None
    if ped:
        refs = {r['nome']: r for r in ped.get('referencias') or []}
        for x in alvo:
            xa = next(y for y in m['assets'] if y['id'] == x['id']); xa['motivo'] = x['historico'][-1].split(': ', 1)[-1]
        txt = solicitacao(ped, m, refs, so_ids={x['id'] for x in alvo}, revisao=n)
        with open(os.path.join(L, f'SOLICITACAO_REVISAO_{n}.md'), 'w', encoding='utf-8') as f: f.write(txt)
    m['status'] = status_lote(m); grava_manifesto(L, m)
    print(f'revisão r{n}: {", ".join(x["id"] for x in alvo)} -> SOLICITACAO_REVISAO_{n}.md (anteriores em revisoes/r{n}/)')


def cmd_status(a):
    projeto = os.path.abspath(a.projeto); base = os.path.join(projeto, 'pecas', 'gpt-bridge')
    lotes = [a.lote] if a.lote else sorted(os.listdir(base)) if os.path.isdir(base) else []
    for lt in lotes:
        m = le_manifesto(pasta_lote(projeto, lt))
        print(f'lote {lt}: {m["status"]}')
        for x in m['assets']:
            print(f'  {x["id"]:22} {x["status"]:10} {x["filename"]:20} -> {x["import_to"]}' + (' (importado)' if x.get('importado_em') else ''))


ap = argparse.ArgumentParser(description='Ponte manual Claude <-> ChatGPT (Cine Studio V4).')
sub = ap.add_subparsers(dest='cmd', required=True)
for nome in ('novo', 'zip', 'validar', 'conteudo', 'importar', 'revisao', 'status'):
    s = sub.add_parser(nome); s.add_argument('--projeto', required=True); s.add_argument('--lote', required=(nome != 'status'))
    if nome == 'novo': s.add_argument('--pedido', required=True)
    if nome == 'importar': s.add_argument('--substituir', action='store_true')
    if nome == 'conteudo':
        s.add_argument('--id', required=True); g = s.add_mutually_exclusive_group(required=True)
        g.add_argument('--ok', action='store_true'); g.add_argument('--reprovar')
a = ap.parse_args()
{'novo': cmd_novo, 'zip': cmd_zip, 'validar': cmd_validar, 'conteudo': cmd_conteudo, 'importar': cmd_importar,
 'revisao': cmd_revisao, 'status': cmd_status}[a.cmd](a)

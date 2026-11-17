import sqlite3, json, re, csv, collections, statistics, sys
DB = r'C:\Users\WIN\Desktop\ENEM_APP\core\corpus_analise.db'
CSV = r'C:\Users\WIN\Desktop\ENEM_APP\core\inep_itens\itens_ligados_ao_corpus.csv'

def area(ano, i):
    b = (i - 1) // 45
    if ano == 2009: return ['CN', 'CH', 'LC', 'MT'][b]
    if ano <= 2016: return ['CH', 'CN', 'LC', 'MT'][b]
    return ['LC', 'CH', 'CN', 'MT'][b]

B = {}
for r in csv.DictReader(open(CSV, encoding='utf-8')):
    if r['b']:
        B[(int(r['ano']), int(r['indice']))] = float(r['b'])

STOP = set('a o e de da do das dos que em no na nos nas um uma para por com se ao à às os as como mais é são ou pela pelo pelas pelos sua seu suas seus entre sobre sem foi ser não nem já também esse essa esses essas este esta isso isto ela ele eles elas o(a) há tem lhe qual quais'.split())
def toks(s): return [w for w in re.findall(r'[a-záàâãéêíóôõúç]+', (s or '').lower()) if w not in STOP and len(w) > 2]

ABS = re.compile(r'\b(sempre|nunca|jamais|todos|todas|nenhum|nenhuma|apenas|somente|exclusivamente|unicamente|totalmente|completamente|inteiramente|único|única|qualquer|impossível|absoluta|absoluto)\b', re.I)
NEG = re.compile(r'\b(não|nem|sem)\b', re.I)
HEDGE = re.compile(r'\b(pode|podem|possibilita|contribui|tende|sugere|relativiza|evidencia)\b', re.I)

Q = []
c = sqlite3.connect(DB)
for ano, ind, ctx, en, alts, gab in c.execute("select ano,indice,contexto,enunciado,alternativas_json,gabarito from questoes_corpus where idioma=''"):
    try: al = json.loads(alts or '[]')
    except Exception: continue
    al = [a for a in al if a.get('text')]
    if len(al) != 5 or gab not in 'ABCDE': continue
    Q.append(dict(ano=ano, i=ind, ar=area(ano, ind), ctx=ctx or '', en=en or '', al=al, gab=gab, b=B.get((ano, ind))))

out = []
def p(*a): out.append(' '.join(str(x) for x in a))
p('questões com 5 alternativas em texto:', len(Q), dict(collections.Counter(q['ar'] for q in Q)))

def taxa(nome, f, areas=('LC', 'CH', 'CN', 'MT', 'TODAS')):
    """f(q) -> letra marcada pela regra (ou None se a regra não se aplica)."""
    linha = [nome]
    for A in areas:
        qs = [q for q in Q if A == 'TODAS' or q['ar'] == A]
        hits = [f(q) for q in qs]
        ap = [(h, q) for h, q in zip(hits, qs) if h]
        if not ap: linha.append(f'{A}: n/a'); continue
        ok = sum(h == q['gab'] for h, q in ap)
        linha.append(f'{A}: {100*ok/len(ap):.0f}% de {len(ap)}')
    p(' | '.join(linha))

def unico(vals, mx=True):
    alvo = max(vals) if mx else min(vals)
    idx = [k for k, v in enumerate(vals) if v == alvo]
    return idx[0] if len(idx) == 1 else None

L = 'ABCDE'
def regra_len(mx):
    def f(q):
        k = unico([len(a['text']) for a in q['al']], mx); return L[k] if k is not None else None
    return f
taxa('H1 maior alternativa', regra_len(True))
taxa('H2 menor alternativa', regra_len(False))

def sobrep(q, a):
    base = set(toks(q['ctx'] + ' ' + q['en'])); t = set(toks(a['text']))
    return len(t & base) / (len(t) or 1)
def f3(q):
    k = unico([sobrep(q, a) for a in q['al']]); return L[k] if k is not None else None
def f3b(q):
    k = unico([sobrep(q, a) for a in q['al']], False); return L[k] if k is not None else None
taxa('H3 mais palavras do texto/enunciado', f3)
taxa('H3b menos palavras do texto', f3b)

def sim(a, b):
    A, Bs = set(toks(a)), set(toks(b)); return len(A & Bs) / (len(A | Bs) or 1)
def f4(q):
    v = [sum(sim(a['text'], o['text']) for o in q['al'] if o is not a) for a in q['al']]
    k = unico(v); return L[k] if k is not None else None
def f4b(q):
    v = [sum(sim(a['text'], o['text']) for o in q['al'] if o is not a) for a in q['al']]
    k = unico(v, False); return L[k] if k is not None else None
taxa('H4 alternativa mais "parecida" com as outras (convergência)', f4)
taxa('H4b alternativa mais diferente das outras (outlier)', f4b)

# palavras absolutas: taxa de acerto quando a alternativa tem palavra absoluta vs base 20%
def prop(nome, rx):
    linha = [nome]
    for A in ('LC', 'CH', 'CN', 'MT'):
        n = ok = 0
        for q in Q:
            if q['ar'] != A: continue
            for a in q['al']:
                if rx.search(a['text']): n += 1; ok += a['letter'] == q['gab']
        linha.append(f'{A}: {100*ok/n:.0f}% certa ({n} alternativas)' if n else f'{A}: n/a')
    p(' | '.join(linha) + '   [base = 20%]')
prop('H5 alternativa com palavra absoluta', ABS)
prop('H6 alternativa com negação', NEG)
prop('H7 alternativa com palavra "suave" (pode/contribui/sugere...)', HEDGE)

# H8 distribuição de letras e repetição
for A in ('LC', 'CH', 'CN', 'MT'):
    cnt = collections.Counter(q['gab'] for q in Q if q['ar'] == A)
    tot = sum(cnt.values())
    p(f'H8 letras {A}:', {k: f'{100*cnt[k]/tot:.0f}%' for k in L})
seq = collections.defaultdict(list)
for q in Q: seq[(q['ano'], q['ar'])].append((q['i'], q['gab']))
same = tot = 0; maxrun = 0
for k, v in seq.items():
    v.sort(); g = [x[1] for x in v]
    for a, b2 in zip(g, g[1:]): tot += 1; same += a == b2
    run = 1
    for a, b2 in zip(g, g[1:]):
        run = run + 1 if a == b2 else 1; maxrun = max(maxrun, run)
p(f'H9 mesma letra da questão anterior: {100*same/tot:.0f}% (aleatório = 20%); maior sequência igual = {maxrun}')

# H10 tamanho do texto x dificuldade
for A in ('LC', 'CH', 'CN', 'MT'):
    xs = [(len(q['ctx']) + len(q['en']), q['b']) for q in Q if q['ar'] == A and q['b'] is not None and q['b'] < 6]
    if len(xs) > 10:
        r = statistics.correlation([x for x, _ in xs], [y for _, y in xs])
        p(f'H10 {A}: correlação tamanho do texto x dificuldade b = {r:+.2f} (n={len(xs)})')

# Comandos (enunciado) mais frequentes em LC/CH + dificuldade média
CMD = ['função', 'finalidade', 'objetivo', 'intenção', 'efeito de sentido', 'humor', 'ironia', 'crítica', 'argument', 'variação', 'variedade', 'gênero', 'intertext', 'metalinguagem', 'conotat', 'figura de linguagem', 'metáfora', 'coesão', 'tese', 'infere', 'evidencia', 'contribui', 'recurso', 'linguagem não verbal', 'corpo', 'dança', 'esporte', 'arte', 'literári', 'poema', 'modernis', 'romantis', 'tecnologia', 'internet', 'propaganda', 'publicidade', 'charge', 'tirinha',
       'cidadania', 'escravidão', 'colonial', 'indígena', 'trabalho', 'urbaniza', 'globaliza', 'capitalismo', 'revolução', 'estado', 'democracia', 'ditadura', 'vargas', 'iluminis', 'idade média', 'feudal', 'grécia', 'filósof', 'sociolog', 'clima', 'relevo', 'agricultura', 'agronegócio', 'indústria', 'migra', 'ambiental', 'energia', 'cartografia', 'religião', 'movimento social', 'direitos', 'território', 'fronteira', 'guerra fria', 'mulher', 'racismo', 'cultura']
p('\nTEMAS/COMANDOS em LC e CH: nº de questões, nº de anos em que aparece, dificuldade média b (b<0 fácil, b>1,5 difícil) e % de questões fáceis (b<1)')
for A in ('LC', 'CH'):
    rows = []
    for t in CMD:
        qs = [q for q in Q if q['ar'] == A and t in (q['ctx'] + ' ' + q['en']).lower()]
        if len(qs) < 8: continue
        bs = [q['b'] for q in qs if q['b'] is not None and q['b'] < 6]
        anos = len({q['ano'] for q in qs})
        rows.append((len(qs), t, anos, statistics.mean(bs) if bs else float('nan'), 100*sum(b < 1 for b in bs)/len(bs) if bs else 0))
    rows.sort(reverse=True)
    p(f'\n{A}:')
    for n, t, anos, mb, fac in rows[:25]:
        p(f'  {t:22s} {n:4d} questões  {anos:2d} anos  b médio {mb:+.2f}  fáceis {fac:3.0f}%')

# Palavras que aparecem MAIS na alternativa certa do que nas erradas (LC/CH)
p('\nPALAVRAS-SINAL nas alternativas (LC+CH): % das vezes em que a alternativa com a palavra é a certa (base 20%), mín. 25 ocorrências')
cnt = collections.Counter(); ok = collections.Counter()
for q in Q:
    if q['ar'] not in ('LC', 'CH'): continue
    for a in q['al']:
        for w in set(toks(a['text'])):
            cnt[w] += 1; ok[w] += a['letter'] == q['gab']
rank = [(ok[w]/cnt[w], cnt[w], w) for w in cnt if cnt[w] >= 25]
rank.sort()
p('  mais associadas à CERTA:', ', '.join(f'{w} {100*r:.0f}% ({n})' for r, n, w in rank[::-1][:30]))
p('  mais associadas à ERRADA:', ', '.join(f'{w} {100*r:.0f}% ({n})' for r, n, w in rank[:30]))

open(sys.argv[1], 'w', encoding='utf-8').write('\n'.join(out))
print('\n'.join(out))

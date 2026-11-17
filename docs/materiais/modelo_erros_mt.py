import sqlite3, csv, math, collections
S = r'docs/materiais/caminho/rotulos_mt.txt'
lab = {}
for l in open(S, encoding='utf-8'):
    k, v = l.split(); lab[k] = v.split(':')[1]
bkey = {}
for r in csv.DictReader(open('core/inep_itens/itens_ligados_ao_corpus.csv', encoding='utf-8')):
    if r['area'] == 'MT' and r['b']:
        bkey[(int(r['ano']), round(float(r['b']), 3))] = f"{r['ano']}-{r['indice']}"
c = sqlite3.connect('core/enem.db')
rows = c.execute("""select q.ano, q.tri_b, t.resultado, t.data_tentativa from tentativas_usuario t join questoes q on q.id_questao=t.id_questao
                    where q.grande_area='matematica' and q.tri_b is not null""").fetchall()
D = []
for ano, b, res, dt in rows:
    k = bkey.get((ano, round(b, 3)))
    tema = lab.get(k, 'dificil(b>2,5)' if b > 2.5 else 'sem_rotulo') if k else ('dificil(b>2,5)' if b > 2.5 else 'sem_rotulo')
    D.append((b, tema, res == 'acertou'))
print('tentativas com b:', len(D), '| casadas com tema:', sum(t not in ('sem_rotulo', 'dificil(b>2,5)') for _, t, _ in D))
# modelo pessoal: P(acerto) = sigmoide(a - k*b), ajustado por gradiente
a, k = 0.0, 0.5
for _ in range(4000):
    ga = gk = 0
    for b, _, y in D:
        p = 1 / (1 + math.exp(-(a - k * b))); ga += y - p; gk += -(y - p) * b
    a += 0.002 * ga; k += 0.002 * gk
print(f'modelo: P(acerto) = 1/(1+e^-({a:.2f} - {k:.2f}*b));  b onde vira 50%: {a/k:.2f}  (nota ~{500+100*a/k:.0f})')
g = collections.defaultdict(lambda: [0, 0, 0.0])
for b, t, y in D:
    p = 1 / (1 + math.exp(-(a - k * b)))
    g[t][0] += 1; g[t][1] += y; g[t][2] += p
print(f"{'tema':24s} n  acertou  esperado  diferença(acertos)")
for t, (n, ok, esp) in sorted(g.items(), key=lambda x: (x[1][1] - x[1][2])):
    print(f'{t:24s} {n:3d}  {ok:3d}      {esp:5.1f}    {ok-esp:+5.1f}  ({100*ok/n:.0f}% vs {100*esp/n:.0f}%)')

"""ETL: microdados de itens do INEP (2009-2025) -> SQLite -> rankings de dificuldade com window functions."""
import csv, glob, os, re, sqlite3, html, statistics
R = 'C:/Users/WIN/Desktop/ENEM_APP/'
OUT = R + 'docs/materiais/ranking_tri/'
os.makedirs(OUT, exist_ok=True)
db = sqlite3.connect(':memory:')
db.execute("""create table item(ano int, co_prova int, cor text, area text, posicao int, co_item int,
              gabarito text, habilidade int, a real, b real, c real)""")
# ---- Extract + Load
for f in sorted(glob.glob(R + 'core/inep_itens/*_ITENS_PROVA_*.csv') + glob.glob(R + 'core/inep_itens/*_itens_prova_*.csv')):
    ano = int(re.search(r'(\d{4})_', os.path.basename(f)).group(1))
    with open(f, encoding='latin-1') as fh:
        for r in csv.DictReader(fh, delimiter=';'):
            if r.get('IN_ITEM_ABAN') == '1' or not r.get('NU_PARAM_B') or r.get('IN_ITEM_ADAPTADO') == '1':
                continue
            db.execute('insert into item values (?,?,?,?,?,?,?,?,?,?,?)', (
                ano, int(r['CO_PROVA']), (r.get('TX_COR') or '').strip().upper(), r['SG_AREA'], int(r['CO_POSICAO']),
                int(r['CO_ITEM']), r['TX_GABARITO'], int(r['CO_HABILIDADE'] or 0) if (r.get('CO_HABILIDADE') or '').strip().isdigit() else None,
                float(r['NU_PARAM_A']), float(r['NU_PARAM_B']), float(r['NU_PARAM_C'])))
# ---- Transform: 1 prova azul "regular" por ano x area (menor CO_PROVA azul com >= 40 itens), sem item duplicado
db.executescript("""
create table prova as
  select ano, area, min(co_prova) co_prova from (
     select ano, area, co_prova, count(*) n from item where cor='AZUL' and area in ('MT','CN') group by 1,2,3 having n >= 40)
  group by 1,2;
create table fato as
  select distinct i.ano, i.area, i.co_prova, i.posicao, i.co_item, i.gabarito, i.habilidade, i.a, i.b, i.c
  from item i join prova p using(ano, area, co_prova);
""")
Q_PROVA = """
select ano, area, posicao, b, a, c, habilidade,
       row_number()  over (partition by ano, area order by b)          as rank_na_prova,
       count(*)      over (partition by ano, area)                     as itens_na_prova,
       round(500 + 100*b)                                              as nivel_aprox
from fato order by area, ano, rank_na_prova"""
Q_GLOBAL = """
select ano, area, posicao, b,
       rank()         over (partition by area order by b)              as rank_global,
       round(100.0 * percent_rank() over (partition by area order by b), 1) as percentil,
       ntile(5)       over (partition by area order by b)              as quintil
from fato order by area, rank_global"""
Q_ANO = """
select area, ano, count(*) itens, round(avg(b),2) b_medio, round(min(b),2) b_min, round(max(b),2) b_max,
       sum(b <= case area when 'MT' then 3.5 else 2.0 end) itens_na_zona
from fato group by area, ano order by area, ano"""
def dump(q, nome):
    cur = db.execute(q); cols = [d[0] for d in cur.description]; rows = cur.fetchall()
    with open(OUT + nome, 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh); w.writerow(cols); w.writerows(rows)
    return cols, rows
cp, rp = dump(Q_PROVA, 'ranking_por_prova.csv')
cg, rg = dump(Q_GLOBAL, 'ranking_global.csv')
ca, ra = dump(Q_ANO, 'resumo_por_ano.csv')
E = html.escape
AREA = {'MT': 'Matemática', 'CN': 'Ciências da Natureza'}
# ---- secao 1: por prova (cada prova = uma linha de chips ordenados)
def chip(b, pos, area):
    teto = 3.5 if area == 'MT' else 2.0
    # cor continua: facil verde -> dificil vermelho
    x = max(0, min(1, (b + 1) / 5)); hue = int(130 - 130 * x)
    op = '1' if b <= teto else '.45'
    return f'<span class="chip" style="background:hsl({hue},65%,45%);opacity:{op}" title="questão {pos} · b {b:.2f}">{pos}</span>'
sec1 = ''
for area in ('MT', 'CN'):
    sec1 += f'<h3>{AREA[area]}</h3>'
    anos = sorted({r[0] for r in rp if r[1] == area})
    for ano in anos:
        its = [r for r in rp if r[1] == area and r[0] == ano]
        sec1 += f'<div class="row"><span class="lab">{ano}</span><span class="chips">' + ''.join(chip(r[3], r[2], area) for r in its) + '</span></div>'
# ---- secao 2: top 25 global mais faceis por area + tabela
def top(area, n=25):
    rows = [r for r in rg if r[1] == area][:n]
    h = '<table><tr><th>#</th><th>ENEM</th><th>Questão</th><th>b</th><th>Percentil</th></tr>'
    for r in rows:
        h += f'<tr><td>{r[4]}</td><td>{r[0]}</td><td>{r[2]}</td><td>{r[3]:.2f}</td><td>{r[5]}</td></tr>'
    return h + '</table>'
# ---- secao 3: resumo por ano com barra
def resumo(area):
    rows = [r for r in ra if r[0] == area]
    h = '<table><tr><th>Ano</th><th>Itens</th><th>b médio</th><th>mín</th><th>máx</th><th>Na sua zona</th></tr>'
    for r in rows:
        w = int(100 * r[6] / r[2])
        h += f'<tr><td>{r[1]}</td><td>{r[2]}</td><td>{r[3]}</td><td>{r[4]}</td><td>{r[5]}</td><td><div class="hb"><div style="width:{w}%"></div></div>{r[6]} ({w}%)</td></tr>'
    return h + '</table>'
n_itens = len(rp); anos_all = sorted({r[0] for r in rp})
tpl = open(os.path.dirname(__file__) + '/ranking_tpl.html', encoding='utf-8').read()
out = (tpl.replace('%SEC1%', sec1).replace('%TOPMT%', top('MT')).replace('%TOPCN%', top('CN'))
       .replace('%RESMT%', resumo('MT')).replace('%RESCN%', resumo('CN'))
       .replace('%QPROVA%', E(Q_PROVA.strip())).replace('%QGLOBAL%', E(Q_GLOBAL.strip())).replace('%QANO%', E(Q_ANO.strip()))
       .replace('%N%', str(n_itens)).replace('%ANOS%', f'{anos_all[0]}–{anos_all[-1]}'))
open(OUT + 'ranking_tri.html', 'w', encoding='utf-8').write(out)
print('itens', n_itens, 'anos', anos_all, 'provas', db.execute('select count(*) from prova').fetchone())
print(db.execute("select * from prova order by area, ano").fetchall())

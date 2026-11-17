"""Gera as listas diárias de LC e CH da reta final (26/10 a 06/11) pelas regras de docs/materiais/listas_lc_ch.md.

Regras: provas 2018 e 2019 (D1 caderno azul, PDFs limpos), depois 2017 (sem parâmetro b ligado) e 2020 (já feita
uma vez); pula língua estrangeira (1 a 5); dentro de cada prova, primeiro b <= 2,0 (fácil/média), depois o resto;
b > 3,0 fica de fora (chute consciente).
"""
import csv, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
B = {}
for r in csv.DictReader(open(RAIZ / 'core/inep_itens/itens_ligados_ao_corpus.csv', encoding='utf-8')):
    if r['b']:
        B[(int(r['ano']), int(r['indice']))] = float(r['b'])

ANOS = [2018, 2019, 2017, 2020]
AREA = {'LC': range(6, 46), 'CH': range(46, 91)}  # 2017+ : 1-45 LC, 46-90 CH
DIAS = [('26/10', 8, 6), ('28/10', 10, 4), ('29/10', 10, 6), ('30/10', 10, 6),
        ('02/11', 15, 10), ('03/11', 18, 12), ('04/11', 18, 12), ('05/11', 15, 10), ('06/11', 18, 12)]

def fila(area):
    q = []
    for ano in ANOS:
        itens = [(ano, i, B.get((ano, i))) for i in AREA[area]]
        itens = [x for x in itens if x[2] is None or x[2] <= 3.0]
        q += sorted(itens, key=lambda x: (x[2] is None or x[2] > 2.0, x[1]))
    return q

def fmt(x):
    ano, i, b = x
    return f'{ano}-{i}' + ('' if b is None else f' ({b:+.1f})')

filas = {a: fila(a) for a in AREA}
out = ['# Listas LC/CH por dia (gerado por listas_lc_ch.py)', '',
       'Formato: ano-número do caderno AZUL do 1º dia (PDF `PV_impresso_D1_CD1`), entre parênteses o b do INEP (menor = mais fácil).', '']
for dia, nlc, nch in DIAS:
    lc = [filas['LC'].pop(0) for _ in range(nlc) if filas['LC']]
    ch = [filas['CH'].pop(0) for _ in range(nch) if filas['CH']]
    out += [f'## {dia}', f'- **LC ({len(lc)})**: ' + ' · '.join(map(fmt, lc)), f'- **CH ({len(ch)})**: ' + ' · '.join(map(fmt, ch)), '']
out.append(f'Sobra na reserva: LC {len(filas["LC"])}, CH {len(filas["CH"])}.')
Path(sys.argv[1]).write_text('\n'.join(out), encoding='utf-8')
print('\n'.join(out))

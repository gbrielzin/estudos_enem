"""Gera docs/materiais/reta_final_48h.html: lista agressiva dos 2 últimos dias (13-14/11/2026).

MT: (1) todos os erros dele ainda não refeitos (última tentativa = errou), fácil + intermediária
    e sem b; (2) inéditas fácil + intermediária.
CN: inéditas ou erradas com b <= 1,30, só dos subpedaços de maior ROI (docs/materiais/caminho/10_cn_roi.md),
    cada uma em um subpedaço só (primeira palavra-chave que bate), com um kit de 3-5 linhas.
Reaproveita o template e as funções do gerar_portoes.py. Exclui 2024 e 2025 azul.
Uso: PYTHONUTF8=1 py -3 docs/materiais/gerar_reta_48h.py
"""
import json, os, re, shutil, sqlite3, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gerar_portoes import DB, RAIZ, LISTAS, achar_img, parse_alts, tercis  # noqa: E402

AQUI = os.path.dirname(os.path.abspath(__file__))
SAIDA = os.path.join(AQUI, "reta_final_48h.html")
IMG_DIR = os.path.join(AQUI, "reta48_img")
PEG = {chave: peg for chave, _, _, _, _, peg in LISTAS}
B_CN = 1.30
POR_GRUPO_CN = 6

MT_ERROS = [
    ("err_geo", "Seus erros: geometria", ("geometria_espacial", "geometria_plana", "projecao_ortogonal",
                                          "trigonometria"), PEG["volume"] + PEG["geoplana"]),
    ("err_razao", "Seus erros: razão, escala, porcentagem, contas",
     ("razao_e_proporcao", "escala", "porcentagem", "matematica_basica", "unidade_de_medida"), PEG["razao"]),
    ("err_est", "Seus erros: estatística e gráficos", ("estatistica", "interpretacao_de_grafico"), PEG["estatistica"]),
    ("err_prob", "Seus erros: probabilidade e contagem", ("probabilidade", "analise_combinatoria"),
     PEG["probabilidade"]),
    ("err_outros", "Seus erros: funções, PA e o resto", None, [
        "Função do 1º grau: taxa fixa + valor por unidade (y = a·x + b).",
        "Função do 2º grau: máximo/mínimo no vértice, x = −b/2a.",
        "PA: conte os PULOS, não os termos (5 postes = 4 vãos). Teste com número pequeno.",
        "Leia o comando: circule a palavra que diz O QUE pede antes de fazer conta.",
    ]),
]

CN_GRUPOS = [
    ("som", "Som (altura, timbre, dB)", r"\bsom\b|sonor|decib|\bdb\b|timbre|ultrassom|\beco\b|instrumento musical|ruído", [
        "Altura = frequência: agudo é frequência alta, grave é baixa.",
        "Volume (intensidade) = amplitude, medida em decibéis (dB).",
        "Timbre = forma da onda: é o que diferencia duas vozes ou instrumentos na mesma nota.",
        "Som é onda MECÂNICA: precisa de meio, não passa no vácuo, é mais rápido no sólido que no ar.",
    ]),
    ("vetor", "Doenças por vetor (dengue, Chagas, malária)", r"dengue|aedes|mosquito|chagas|barbeiro|malária|anopheles|leishman|febre amarela|zika|chikungunya", [
        "Doença por vetor se combate no VETOR: água parada (Aedes), casa de pau a pique (barbeiro).",
        "Dengue, zika, chikungunya e febre amarela = vírus, pelo Aedes.",
        "Chagas = protozoário (Trypanosoma), pelo barbeiro. Malária = protozoário, pelo Anopheles.",
        "Antibiótico NÃO funciona em vírus nem em protozoário.",
    ]),
    ("cinematica", "Cinemática (velocidade média, gráfico)", r"velocidade média|km/h|aceleração|movimento uniforme|radar|ultrapass", [
        "v = distância ÷ tempo. km/h ÷ 3,6 = m/s.",
        "Velocidade média = distância TOTAL ÷ tempo TOTAL (não é a média das velocidades).",
        "Gráfico posição × tempo: inclinação = velocidade. Reta horizontal = parado.",
    ]),
    ("lixo", "Lixo e reciclagem", r"\blixo|reciclag|resíduos sólidos|aterro|compostag|lixão|incinera", [
        "Ordem: reduzir > reutilizar > reciclar.",
        "Aterro sanitário (solo impermeabilizado, trata chorume, capta gás) ≠ lixão.",
        "Compostagem: orgânico vira adubo. Incineração diminui volume, mas polui o ar.",
    ]),
    ("hidro", "Hidrostática (densidade, empuxo, pressão)", r"empuxo|densidade|flutua|submers|pressão hidrost|afund", [
        "Densidade = massa ÷ volume. Flutua quem tem densidade MENOR que a do líquido.",
        "Empuxo = peso do líquido deslocado.",
        "Pressão aumenta com a profundidade (cada 10 m de água ≈ +1 atm).",
        "Pressão = força ÷ área: área pequena (faca, salto) = pressão grande.",
    ]),
    ("agua", "Eutrofização, esgoto e verminoses", r"eutrofiz|esgoto|oxigênio dissolvido|saneamento|vermin|esquistoss|lombrig|ancilost|teníase|caramujo", [
        "Eutrofização: esgoto/fertilizante (N e P) → explosão de algas → algas morrem → bactérias que decompõem gastam o O₂ → peixes morrem.",
        "Verminoses: saneamento, lavar alimentos, cozinhar carne, andar calçado (ancilostomose entra pelo pé).",
        "Esquistossomose: caramujo é hospedeiro; não entrar em água contaminada.",
    ]),
    ("vacina", "Vacina × soro", r"vacina|\bsoro\b|anticorpo|antígeno|imunização", [
        "Vacina = antígeno (vírus/bactéria fraco ou pedaço) → corpo FAZ anticorpo e memória → PREVENÇÃO, demora.",
        "Soro = anticorpo PRONTO → TRATAMENTO na hora (picada de cobra, tétano), sem memória.",
    ]),
    ("frag", "Desmatamento, fragmentação, biomas", r"desmatamento|fragment|corredor|caatinga|cerrado|mangue|manguezal|pantanal|mata atlântica|bioma", [
        "Fragmento pequeno → efeito de borda, população isolada, menos variabilidade. Corredor ecológico liga fragmentos.",
        "Caatinga: seca, perde folha (caducifólia). Cerrado: árvore torta, casca grossa, raiz profunda, fogo.",
        "Mangue: lama salgada, raiz que respira, berçário. Amazônia: solo pobre, nutriente está na floresta.",
    ]),
    ("relacoes", "Relações ecológicas", r"mutualismo|parasit|competição|predação|predador|comensal|simbiose|protocooperação|inquilin", [
        "+/+ : mutualismo (obrigatório) e protocooperação (opcional).",
        "+/− : parasitismo e predação. +/0 : comensalismo e inquilinismo.",
        "−/− : competição (mesmo recurso).",
    ]),
    ("organica", "Funções orgânicas (reconhecer o grupo)", r"grupo funcional|função orgânica|funções orgânicas|éster|cetona|aldeído|amina|amida|ácido carboxílico|fenol", [
        "OH em carbono comum = álcool; OH no anel = fenol.",
        "COOH = ácido carboxílico; COO entre carbonos = éster (cheiro de fruta).",
        "C=O no meio = cetona; CHO na ponta = aldeído; N = amina (NH) / amida (N + C=O).",
    ]),
    ("calor", "Calor: calorimetria e propagação", r"calor específico|calor latente|condução|convecção|irradiação|isolante térmico|garrafa térmica|caloria", [
        "Q = m·c·ΔT muda a temperatura; Q = m·L muda o estado (temperatura fica parada).",
        "Água tem calor específico alto: esquenta e esfria devagar. Evaporar rouba calor (suor, moringa).",
        "Condução = contato; convecção = fluido quente sobe (ar-condicionado no alto); irradiação = sem meio (Sol).",
    ]),
    ("mol", "Mol e massa (regra de três da reação)", r"\bmol\b|massa molar|estequiom|mols\b", [
        "Use a proporção da equação BALANCEADA (os números da frente).",
        "Massa molar em g/mol: 1 mol de X pesa M gramas.",
        "Converta antes: kg e toneladas → g. Monte a regra de três com a mesma unidade em cima e embaixo.",
    ]),
]

FILTRO_COMUM = """
  and alternativa_correta in ('A','B','C','D','E')
  and not (ano in (2024, 2025) and caderno like '%azul%')
  and not (enunciado_imagem_path is null and
           (length(coalesce(enunciado_texto, '')) < 50 or (ano >= 2023 and caderno not like '%azul%')))
"""
ULTIMO = """(select resultado from tentativas_usuario t where t.id_questao=q.id_questao
             order by data_tentativa desc limit 1)"""


def montar(rows, t1, t2):
    qs = []
    for (qid, ano, cad, num, mat, txt, imgp, gab, b, ultimo) in rows:
        corpo, alts = parse_alts(txt or "")
        img = achar_img(imgp)
        img_rel = None
        if img:
            nome = os.path.basename(img)
            shutil.copy2(img, os.path.join(IMG_DIR, nome))
            img_rel = "reta48_img/" + nome
        if b is None:
            nivel = "sem b"
        else:
            nivel = "fácil" if b <= t1 else ("intermediária" if b <= t2 else "difícil")
        qs.append({"id": qid, "ref": f"{ano} {cad} nº {num}", "materia": mat, "nivel": nivel,
                   "b": round(b, 2) if b is not None else None, "texto": corpo, "alts": alts,
                   "gab": gab, "img": img_rel, "antes": ultimo})
    return qs


def main():
    c = sqlite3.connect(DB)
    t_mt, t_cn = tercis(c, "matematica"), tercis(c, "ciencias_natureza")
    shutil.rmtree(IMG_DIR, ignore_errors=True)
    os.makedirs(IMG_DIR)
    cols = f"q.id_questao, ano, caderno, numero_questao, materia, enunciado_texto, enunciado_imagem_path, alternativa_correta, tri_b, {ULTIMO}"
    dados = []

    # MT 1: erros pendentes (fácil, intermediária ou sem b)
    erros = c.execute(f"""select {cols} from questoes q where grande_area='matematica'
        and {ULTIMO} = 'errou' and (tri_b is null or tri_b <= ?) {FILTRO_COMUM}""", [t_mt[1]]).fetchall()
    usados = set()
    for chave, titulo, mats, peg in MT_ERROS:
        rows = [r for r in erros if r[0] not in usados and (mats is None or r[4] in mats)]
        rows.sort(key=lambda r: (r[8] is None, r[8] or 0))
        usados.update(r[0] for r in rows)
        qs = montar(rows, *t_mt)
        if qs:
            dados.append({"chave": chave, "area": "MT", "titulo": titulo, "pegadinhas": peg,
                          "qs": qs, "meta": len(qs)})

    # MT 2: inéditas fácil + intermediária
    rows = c.execute(f"""select {cols} from questoes q where grande_area='matematica'
        and {ULTIMO} is null and tri_b is not null and tri_b <= ? {FILTRO_COMUM}""", [t_mt[1]]).fetchall()
    rows.sort(key=lambda r: r[8])
    qs = montar(rows, *t_mt)
    dados.append({"chave": "mt_ineditas", "area": "MT", "titulo": "MT inéditas (fácil + intermediária)",
                  "pegadinhas": PEG["razao"][:3] + PEG["estatistica"][:2], "qs": qs,
                  "meta": -(-len(qs) * 9 // 10)})

    # CN: inéditas ou erradas, b <= B_CN, por subpedaço de ROI
    cand = c.execute(f"""select {cols} from questoes q where grande_area='ciencias_natureza'
        and coalesce({ULTIMO}, 'nunca') != 'acertou' and tri_b is not null and tri_b <= ? {FILTRO_COMUM}""",
                     [B_CN]).fetchall()
    pegos = set()
    for chave, titulo, rx, kit in CN_GRUPOS:
        pat = re.compile(rx, re.I)
        rows = [r for r in cand if r[0] not in pegos and pat.search(r[5] or "")]
        rows.sort(key=lambda r: (r[9] is not None, r[8]))  # nunca feitas primeiro
        rows = sorted(rows[:POR_GRUPO_CN], key=lambda r: r[8])
        pegos.update(r[0] for r in rows)
        if rows:
            qs = montar(rows, *t_cn)
            dados.append({"chave": "cn_" + chave, "area": "CN", "titulo": titulo, "pegadinhas": kit,
                          "qs": qs, "meta": -(-len(qs) * 8 // 10)})

    for d in dados:
        print(d["area"], d["chave"], len(d["qs"]), "img", sum(1 for q in d["qs"] if q["img"]),
              "sem_alts", sum(1 for q in d["qs"] if not q["alts"]))
    with open(os.path.join(AQUI, "portoes_template.html"), encoding="utf-8") as f:
        tpl = f.read()
    js = json.dumps({"listas": dados, "tercis": {"mt": t_mt, "cn": t_cn}}, ensure_ascii=False).replace("</", "<\\/")
    html = tpl.replace("/*__DADOS__*/null", js)
    html = html.replace("Portões MT e CN", "Reta final 48h")
    with open(SAIDA, "w", encoding="utf-8") as f:
        f.write(html)
    print("total", sum(len(d["qs"]) for d in dados), "imagens", len(os.listdir(IMG_DIR)))


if __name__ == "__main__":
    main()

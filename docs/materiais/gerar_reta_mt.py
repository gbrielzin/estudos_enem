"""Gera docs/materiais/reta_mt.html: treino de MT por assunto, no estilo da "Prova ENEM Online".

Os 7 assuntos que somam ~27 das ~29 questões fáceis + intermediárias de cada prova (2019-2025),
em ordem de quantos pontos ele perde. Em cada assunto: primeiro os erros dele, depois as inéditas,
depois as que ele já acertou (revisão). Só fácil + intermediária (b <= 2,23) e erros sem b.
Exclui 2024 e 2025 azul (simulados). Uso: PYTHONUTF8=1 py -3 docs/materiais/gerar_reta_mt.py
"""
import json, os, shutil, sqlite3, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gerar_portoes import DB, LISTAS, achar_img, parse_alts  # noqa: E402

AQUI = os.path.dirname(os.path.abspath(__file__))
SAIDA = os.path.join(AQUI, "reta_mt.html")
IMG_DIR = os.path.join(AQUI, "reta_mt_img")
PEG = {chave: peg for chave, _, _, _, _, peg in LISTAS}
T2 = 2.23

# chave, título, matérias, quantas fazer, questões fáceis+médias por prova, seu acerto, kit
ASSUNTOS = [
    ("razao", "Razão, escala, porcentagem e contas", ("razao_e_proporcao", "escala", "porcentagem", "matematica_basica", "unidade_de_medida"), 30, 9.3, 71, PEG["razao"]),
    ("estat", "Estatística e gráficos", ("estatistica", "interpretacao_de_grafico"), 15, 4.3, 62, PEG["estatistica"]),
    ("geoesp", "Geometria espacial e volume", ("geometria_espacial", "projecao_ortogonal"), 15, 3.1, 50, PEG["volume"]),
    ("prob", "Probabilidade e contagem", ("probabilidade", "analise_combinatoria"), 8, 1.9, 46, PEG["probabilidade"]),
    ("func", "Funções", ("funcao_1_grau", "funcao_2_grau", "funcao_exponencial", "logaritmo"), 8, 2.7, 62, [
        "1º grau: taxa fixa + valor por unidade, y = a·x + b. 'a' é quanto sobe por unidade.",
        "2º grau: máximo ou mínimo no vértice, x = −b/2a. Lucro máximo, altura máxima = vértice.",
        "Exponencial: multiplica pelo mesmo fator a cada período (dobra, cai pela metade).",
        "Log: log_b(x) = 'b elevado a quanto dá x?'. log 100 = 2.",
        "Travou? Teste as alternativas na função.",
    ]),
    ("pa", "PA, PG, lógica e sistemas", ("progressao_aritmetica", "progressao_geometrica", "raciocinio_logico", "sistema_de_equacoes"), 12, 3.3, 75, [
        "PA: conte os PULOS, não os termos (5 postes = 4 vãos). aₙ = a₁ + (n−1)·r.",
        "Teste com número pequeno antes de usar fórmula.",
        "PG: multiplica pela razão. Ache o padrão nos 3 primeiros termos.",
        "Sistema: chame de x e y, monte 2 equações e some/subtraia pra sumir uma letra. Ou teste as alternativas.",
        "Leia o comando: circule o que pede (o total? a diferença? o mês?).",
    ]),
    ("geoplana", "Geometria plana", ("geometria_plana", "trigonometria"), 10, 2.3, 75, PEG["geoplana"]),
]

# Questões com alternativas em gráfico/figura que o texto do banco não traz (ficam quebradas na tela).
EXCLUIR = {"2020_azul_175", "2020_azul_176", "2020_azul_177", "2021_azul_175",
           "2023_azul_141",   # só a pergunta, sem o enunciado do sorteio
           "2019_azul_146"}   # cita um gráfico que não está no banco
# Erro de extração no texto: (trecho errado, trecho certo). 2021_azul_165: "a cada 20 km" dá 17,4 (gabarito D); "10 km" dá 19,0.
TROCAR = {"2021_azul_165": [("0,1 L de combustível a cada 10 km", "0,1 L de combustível a cada 20 km")],
          # tabela achatada numa linha só
          "2020_azul_153": [("Dia da semana Velocidade média Ônibus (km/h) Bicicleta (km/h) Segunda-feira 9 15 Terça-feira 20 22 Quarta-feira 15 24 Quinta-feira 12 15 Sexta-feira 10 18 Sábado 30 16",
                            "Velocidade média (km/h) — ônibus | bicicleta\n• Segunda-feira: 9 | 15\n• Terça-feira: 20 | 22\n• Quarta-feira: 15 | 24\n• Quinta-feira: 12 | 15\n• Sexta-feira: 10 | 18\n• Sábado: 30 | 16")]}
# Mais tabelas/fórmulas achatadas (13/11)
TROCAR_MAIS = {
    "2020_azul_168": [("17 cm 4 cm 3 cm 8 cm O número", "(figura abaixo)\nO número")],
    "2022_azul_144": [("N1 N2 N3 N4 N5 Todos", "(figura abaixo)\nTodos")],
    "2021_azul_146": [("definida por CV =S/X, em que s representa o  \ndesvio padrão X, a média",
                       "definida por CV = s / x̄, em que s representa o\ndesvio padrão e x̄, a média")],
    "2020_azul_180": [("Procedimento Peso Notas da empresa X Y Z W T Rapidez no atendimento 3 5 1 4 3 4 Clareza nas informações passadas aos clientes 5 1 4 3 3 2 Cortesia no atendimento 2 2 2 2 3 4",
                       "Procedimento (peso) — notas das empresas X | Y | Z | W | T\n• Rapidez no atendimento (peso 3): 5 | 1 | 4 | 3 | 4\n• Clareza nas informações passadas aos clientes (peso 5): 1 | 4 | 3 | 3 | 2\n• Cortesia no atendimento (peso 2): 2 | 2 | 2 | 3 | 4")],
    "2020_azul_142": [("Nome Idade (em ano) Orlando 89 Gustavo 86 Luana 86 Teresa 85 Márcia 84 Roberto 82 Heloisa 75 Marisa 75 Pedro 75 João 75 Antônio 72 Fernanda 70 Nessas condições,",
                       "Nome — idade (em ano)\n• Orlando: 89\n• Gustavo: 86\n• Luana: 86\n• Teresa: 85\n• Márcia: 84\n• Roberto: 82\n• Heloisa: 75\n• Marisa: 75\n• Pedro: 75\n• João: 75\n• Antônio: 72\n• Fernanda: 70\nNessas condições,")],
    "2020_azul_150": [("Q t = Q0 ∙2 − t 5730", "Q(t) = Q0 · 2^(−t/5730)"),
                      ("Fóssil Q0 Q(t) 1 128 32 2 256 8 3 512 64 4 1 024 512 5 2 048 128 O fóssil",
                       "Fóssil — Q0 | Q(t)\n• 1: 128 | 32\n• 2: 256 | 8\n• 3: 512 | 64\n• 4: 1 024 | 512\n• 5: 2 048 | 128\nO fóssil")],
    "2020_azul_162": [("1 Rua Casa 3 Casa 5 Casa 4 Lote Lote Casa 1 Casa 2 Lote Lote 10 4 1 1 10 10 10 4 4 4 2 2 1 1 4 1 1 2 2 20 20 20 Rua 4 4 1 1", "(Veja a planta na figura.)")],
}
# Alternativas em fração que vieram sem a barra.
CORRIGIR = {"2020_azul_137": ("A razão entre o número de assentos já vendidos e o total de assentos desse ônibus, no instante considerado na imagem, é",
                              ["16/42", "16/26", "26/42", "42/26", "42/16"]),
            # extração duplicou a B na C e perdeu a E; mostra só as 4 conferidas (A, E, O, S + 3 = D, H, R, V)
            # alternativas embaralhadas com o rodapé da página; S = 4, R = 4, N5 = 7 (gabarito C)
            "2022_azul_144": ("Qual é o dígito verificador N5 dessa agência bancária?", ["0", "6", "7", "8", "9"]),
            "2021_azul_147": ("As quatro letras mais frequentes, em ordem decrescente de frequência, do texto codificado são",
                              ["A, E, O e S.", "D, E, F e G.", "D, H, R e V.", "X, B, L e P."])}

FILTRO = """and alternativa_correta in ('A','B','C','D','E')
  and not (ano in (2024, 2025) and caderno like '%azul%')
  and not (enunciado_imagem_path is null and
           (length(coalesce(enunciado_texto, '')) < 50 or (ano >= 2023 and caderno not like '%azul%')))"""
ULT = """(select resultado from tentativas_usuario t where t.id_questao=q.id_questao
          order by data_tentativa desc limit 1)"""


def variacoes(dados):
    """Junta docs/materiais/variacoes_mt/<assunto>.json (só as das questões que estão no site)."""
    ids = {q["id"] for d in dados for q in d["qs"]}
    vdir = os.path.join(AQUI, "variacoes_mt")
    V = {}
    for nome in sorted(os.listdir(vdir)) if os.path.isdir(vdir) else []:
        if nome.endswith(".json") and not nome.startswith("_"):
            try:  # um agente pode estar gravando o arquivo agora
                with open(os.path.join(vdir, nome), encoding="utf-8") as f:
                    V.update({k: v for k, v in json.load(f).items() if k in ids and len(v) == 5})
            except (json.JSONDecodeError, OSError) as e:
                print("pulei", nome, e)
    print("variações:", len(V), "questões,", sum(len(v) for v in V.values()), "itens")
    return json.dumps(V, ensure_ascii=False).replace("</", "<\\/")


def main():
    c = sqlite3.connect(DB)
    shutil.rmtree(IMG_DIR, ignore_errors=True)
    os.makedirs(IMG_DIR)
    dados = []
    for chave, titulo, mats, n, fm, ac, kit in ASSUNTOS:
        ph = ",".join("?" * len(mats))
        rows = c.execute(f"""select q.id_questao, ano, numero_questao, enunciado_texto, enunciado_imagem_path,
                alternativa_correta, tri_b, {ULT} from questoes q
            where grande_area='matematica' and materia in ({ph})
              and (tri_b <= ? or (tri_b is null and {ULT} = 'errou')) {FILTRO}""", list(mats) + [T2]).fetchall()
        prio = {"errou": 0, None: 1, "acertou": 2}
        rows = [r for r in rows if r[0] not in EXCLUIR]
        rows.sort(key=lambda r: (prio[r[7]], r[6] if r[6] is not None else 9))
        rows = rows[:n]
        qs = []
        for qid, ano, num, txt, imgp, gab, b, ult in rows:
            corpo, alts = parse_alts(txt or "")
            for errado, certo in TROCAR.get(qid, []) + TROCAR_MAIS.get(qid, []):
                assert errado in corpo, qid
                corpo = corpo.replace(errado, certo)
            if qid in CORRIGIR:
                fim, alts = CORRIGIR[qid]
                corpo = corpo[:corpo.index(fim) + len(fim)]
            img = achar_img(imgp)
            imgs = []
            if img:
                shutil.copy2(img, os.path.join(IMG_DIR, os.path.basename(img)))
                imgs = ["reta_mt_img/" + os.path.basename(img)]
            for ext in (".svg", ".png"):  # figura que faltava no banco
                if os.path.exists(os.path.join(AQUI, "reta_mt_extra", qid + ext)):
                    imgs.append("reta_mt_extra/" + qid + ext)
            qs.append({"id": qid, "ref": f"ENEM {ano} · questão {num}", "b": b, "ctx": corpo, "imgs": imgs,
                       "alts": [{"l": l, "t": t} for l, t in zip("ABCDE", alts or [""] * 5)],
                       "gab": gab, "antes": ult})
        dados.append({"k": chave, "titulo": titulo, "fm": fm, "ac": ac, "kit": kit, "qs": qs})
        print(chave, len(qs), {k: sum(1 for q in qs if q["antes"] == k) for k in ("errou", None, "acertou")})
    with open(os.path.join(AQUI, "reta_mt_template.html"), encoding="utf-8") as f:
        tpl = f.read()
    js = json.dumps(dados, ensure_ascii=False).replace("</", "<\\/")
    with open(SAIDA, "w", encoding="utf-8") as f:
        f.write(tpl.replace("/*__DADOS__*/[]", js).replace("/*__VARS__*/{}", variacoes(dados)))
    print("total", sum(len(d["qs"]) for d in dados), "imgs", len(os.listdir(IMG_DIR)))


if __name__ == "__main__":
    main()

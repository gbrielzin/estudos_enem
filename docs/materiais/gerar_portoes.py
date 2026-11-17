"""Gera docs/materiais/portoes_mt_cn.html: listas por matéria com portão (80%).

Questões reais do core/enem.db, nível fácil + intermediária pelo tercil do b do INEP
(calculado por área). Exclui 2024 e 2025 azul (reservados pros simulados dos Marcos).
Uso: PYTHONUTF8=1 python docs/materiais/gerar_portoes.py
"""
import html, json, os, re, shutil, sqlite3, statistics

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DB = os.path.join(RAIZ, "core", "enem.db")
SAIDA = os.path.join(RAIZ, "docs", "materiais", "portoes_mt_cn.html")
IMG_DIR = os.path.join(RAIZ, "docs", "materiais", "portoes_img")
GATE = 0.8

LISTAS = [
    ("volume", "MT", "Volume e unidades", ("geometria_espacial", "unidade_de_medida"), None, [
        "Unidade primeiro: passe tudo pra mesma (cm, m) ANTES de multiplicar.",
        "1 dm³ = 1 L · 1 m³ = 1.000 L · 1 cm³ = 1 mL.",
        "Cilindro = π·r²·h. Cuidado: o enunciado dá o DIÂMETRO, e r é a metade.",
        "Cone e pirâmide = 1/3 do cilindro/prisma de mesma base e altura.",
        "Dobrou a medida (lado/raio) → volume ×8, área ×4.",
        "Leia o que pede: volume que FALTA, número de viagens/caixas (arredonda pra cima).",
    ]),
    ("razao", "MT", "Razão, escala e porcentagem", ("razao_e_proporcao", "escala", "porcentagem"), None, [
        "Escala 1:500 → 1 cm no papel = 500 cm = 5 m de verdade.",
        "Escala de ÁREA é o quadrado da escala de comprimento.",
        "Regra de três: pergunte 'se um aumenta, o outro aumenta?' Se não, é inversa.",
        "Divisão proporcional: some as partes e divida o total pela soma.",
        "Unidade de tempo/velocidade: km/h ÷ 3,6 = m/s; minuto ≠ hora decimal (1,5 h = 1h30).",
        "Aumento de 20% = ×1,2; desconto de 20% = ×0,8. Descontos seguidos MULTIPLICAM.",
        "'Percentual de quê?' Ache a BASE (o 100%) antes de dividir.",
    ]),
    ("geoplana", "MT", "Geometria plana", ("geometria_plana",), None, [
        "Área de triângulo = base × altura ÷ 2 (altura perpendicular à base).",
        "Círculo: área π·r², comprimento 2·π·r. Diâmetro ≠ raio.",
        "Pitágoras: triângulos 3-4-5, 5-12-13 e múltiplos aparecem muito.",
        "Figura estranha: divida em retângulos e triângulos, ou faça o grande menos o buraco.",
        "Perímetro é contorno (cerca, rodapé); área é piso/pintura/grama.",
    ]),
    ("estatistica", "MT", "Estatística e gráficos", ("estatistica", "interpretacao_de_grafico"), None, [
        "Média se mexe com um valor extremo, mediana não. Soma = média × quantidade.",
        "Mediana: ORDENE antes. Quantidade par → média dos dois do meio.",
        "Moda = o que mais aparece (pode ter mais de uma).",
        "Tabela de frequência: média = Σ(valor × frequência) ÷ total de frequências.",
        "Gráfico: leia o título do eixo e a unidade (mil? %?) antes da conta.",
        "Trocou 1 elemento: nova média = antiga + (diferença ÷ n).",
    ]),
    ("probabilidade", "MT", "Probabilidade e contagem", ("probabilidade", "analise_combinatoria"), None, [
        "Probabilidade = casos que eu quero ÷ casos possíveis.",
        "'E' multiplica, 'OU' soma (se não acontecem juntos).",
        "Pelo menos um = 1 − nenhum.",
        "Ordem importa (senha, fila)? multiplica as opções. Não importa (grupo)? divide pelas repetições.",
        "Sem reposição: o total diminui na 2ª retirada.",
    ]),
    ("cn_leitura", "CN", "Natureza: leitura sem conta", None, "ciencias_natureza", [
        "Leia o COMANDO primeiro (última frase antes das alternativas).",
        "A resposta quase sempre está no texto com outras palavras: sublinhe a causa → efeito.",
        "Alternativa certa porém fora do que o texto discute = errada.",
        "Desconfie de 'sempre', 'nunca', 'apenas' nas alternativas.",
        "Antes de marcar, escreva 1 linha: 'o texto disse ___, então ___'.",
    ]),
]


def tercis(c, area):
    bs = sorted(r[0] for r in c.execute(
        "select tri_b from questoes where grande_area=? and tri_b is not null", (area,)))
    q = statistics.quantiles(bs, n=3)
    return q[0], q[1]


def limpar(txt):
    t = re.sub(r"(ENEM20\d\d)+", "", txt or "")
    t = re.sub(r"[\x00-\x08\x0b-\x1f\x7f]", "", t)
    linhas = [l for l in t.split("\n") if not re.search(
        r"E SUAS TECNOLOGIAS|DIA\s*•\s*CADERNO|^\s*\*\w+\*\s*$", l)]
    return re.sub(r"\n{3,}", "\n\n", "\n".join(linhas))


def parse_alts(txt):
    txt = limpar(txt)
    linhas = txt.replace("\r", "").split("\n")
    alts, idx = {}, None
    for i in range(len(linhas) - 1, -1, -1):
        m = re.match(r"^\s*([A-E])[\s\)\.\t]+(.*\S)?\s*$", linhas[i]) or \
            re.match(r"^\s*([a-e])\t+(.*\S)?\s*$", linhas[i])
        if m and m.group(1).upper() not in alts:
            alts[m.group(1).upper()] = (m.group(2) or "").strip()
            idx = i
            if len(alts) == 5:
                break
        elif alts and linhas[i].strip():
            break
    if set(alts) == set("ABCDE") and list(sorted(alts)) == list("ABCDE"):
        corpo = "\n".join(linhas[:idx]).strip()
        return corpo, [alts[k] for k in "ABCDE"]
    return txt.strip(), None


def achar_img(p):
    if not p:
        return None
    for cand in (p, p.replace("enem_gi", "ENEM_APP")):
        if os.path.exists(cand):
            return cand
    alt = os.path.join(RAIZ, "core", "enunciados", os.path.basename(p))
    return alt if os.path.exists(alt) else None


def main():
    c = sqlite3.connect(DB)
    t_mt = tercis(c, "matematica")
    t_cn = tercis(c, "ciencias_natureza")
    os.makedirs(IMG_DIR, exist_ok=True)
    dados = []
    for chave, area_rot, titulo, materias, area_cn, pegadinhas in LISTAS:
        if materias:
            area, (t1, t2) = "matematica", t_mt
            ph = ",".join("?" * len(materias))
            filtro, args = f"materia in ({ph})", list(materias)
            extra, limite = "", 40
        else:
            area, (t1, t2) = area_cn, t_cn
            filtro, args = "1=1", []
            # leitura: intermediária, texto longo, sem imagem; nunca feitas primeiro
            extra = " and enunciado_imagem_path is null and length(enunciado_texto) > 350"
            limite = 20
        rows = c.execute(f"""
            select q.id_questao, ano, caderno, numero_questao, materia, enunciado_texto,
                   enunciado_imagem_path, alternativa_correta, tri_b,
                   (select resultado from tentativas_usuario t where t.id_questao=q.id_questao
                    order by data_tentativa desc limit 1)
            from questoes q
            where grande_area=? and {filtro} and tri_b is not null and tri_b > ? and tri_b <= ?
              and alternativa_correta in ('A','B','C','D','E')
              and not (ano in (2024, 2025) and caderno like '%azul%') {extra}
              -- sem imagem e texto vazio ou de PDF quebrado (2023 cinza, 2024/2025 amarelo): figura faltando
              and not (enunciado_imagem_path is null and
                       (length(coalesce(enunciado_texto, '')) < 50 or (ano >= 2023 and caderno not like '%azul%')))
        """, [area] + args + [t1, t2]).fetchall()
        if not materias:
            rows.sort(key=lambda r: (r[9] is not None, r[8]))
        else:
            rows.sort(key=lambda r: r[8])
        rows = rows[:limite]
        rows.sort(key=lambda r: r[8])
        qs = []
        for (qid, ano, cad, num, mat, txt, imgp, gab, b, ultimo) in rows:
            corpo, alts = parse_alts(txt or "")
            img = achar_img(imgp)
            img_rel = None
            if img:
                nome = os.path.basename(img)
                shutil.copy2(img, os.path.join(IMG_DIR, nome))
                img_rel = "portoes_img/" + nome
            qs.append({
                "id": qid, "ref": f"{ano} {cad} nº {num}", "materia": mat,
                "nivel": "fácil" if b <= t1 else "intermediária", "b": round(b, 2),
                "texto": corpo, "alts": alts, "gab": gab, "img": img_rel,
                "antes": ultimo,
            })
        meta = -(-int(len(qs) * GATE * 100) // 100)
        dados.append({"chave": chave, "area": area_rot, "titulo": titulo,
                      "pegadinhas": pegadinhas, "qs": qs, "meta": meta})
        print(chave, len(qs), "meta", meta, "img", sum(1 for q in qs if q["img"]),
              "sem_alts", sum(1 for q in qs if not q["alts"]))
    with open(os.path.join(os.path.dirname(SAIDA), "portoes_template.html"), encoding="utf-8") as f:
        tpl = f.read()
    js = json.dumps({"listas": dados, "tercis": {"mt": t_mt, "cn": t_cn}}, ensure_ascii=False)
    js = js.replace("</", "<\\/")
    with open(SAIDA, "w", encoding="utf-8") as f:
        f.write(tpl.replace("/*__DADOS__*/null", js))
    with open(os.path.join(os.path.dirname(SAIDA), "sequencia_template.html"), encoding="utf-8") as f:
        tpl2 = f.read()
    with open(os.path.join(os.path.dirname(SAIDA), "sequencia_intermediarias.html"), "w", encoding="utf-8") as f:
        f.write(tpl2.replace("/*__DADOS__*/null", js))
    print("tercis MT", t_mt, "CN", t_cn)


if __name__ == "__main__":
    main()

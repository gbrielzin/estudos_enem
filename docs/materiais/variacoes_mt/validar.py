"""Confere os arquivos de variações: python -I validar.py  (roda da pasta variacoes_mt)."""
import json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
orig = json.load(open(os.path.join(AQUI, "_originais.json"), encoding="utf-8"))
ids = {q["id"]: k for k, qs in orig.items() for q in qs}
ok = True
for nome in sorted(os.listdir(AQUI)):
    if not nome.endswith(".json") or nome.startswith("_"):
        continue
    V = json.load(open(os.path.join(AQUI, nome), encoding="utf-8"))
    gabs = []
    for qid, vs in V.items():
        if qid not in ids:
            print(nome, qid, "id não existe"); ok = False
        if len(vs) != 5:
            print(nome, qid, "tem", len(vs), "variações (precisa 5)"); ok = False
        for i, v in enumerate(vs):
            erro = []
            if v.get("tipo") not in ("numeros", "pegadinha", "contrario", "contexto"): erro.append("tipo")
            if not v.get("ctx") or len(v["ctx"]) < 40: erro.append("ctx curto")
            if len(v.get("alts", [])) != 5 or len({a.strip() for a in v["alts"]}) != 5 or not all(a.strip() for a in v["alts"]): erro.append("alts")
            if v.get("gab") not in list("ABCDE"): erro.append("gab")
            if not v.get("exp") or len(v["exp"]) < 30: erro.append("exp")
            if "ENEM" in v.get("ctx", "") or "INEP" in v.get("ctx", ""): erro.append("fonte no texto")
            if erro:
                print(nome, qid, i, erro); ok = False
            gabs.append(v.get("gab"))
    print(nome, len(V), "questões, gabaritos:", {l: gabs.count(l) for l in "ABCDE"})
sys.exit(0 if ok else 1)

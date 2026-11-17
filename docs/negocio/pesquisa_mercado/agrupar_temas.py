"""Agrupa as avaliações de docs/negocio/pesquisa_mercado/avaliacoes/ por tema (palavra-chave) e mostra as mais curtidas de cada um.
Contagem aproximada: uma avaliação pode cair em mais de um tema. Rodar com: py -X utf8 docs/negocio/pesquisa_mercado/agrupar_temas.py"""
import csv, glob, re, unicodedata, os
from collections import Counter, defaultdict
def norm(s): return unicodedata.normalize("NFKD", s).encode("ascii","ignore").decode().lower()
TEMAS = {
 "paywall/pago": r"\bpag(o|a|ar|uei)\b|premium|\bpro\b|assinatura|bloquead|compra|gratuit|gratis|dinheiro|caro\b|preco|cobra",
 "anuncio": r"anuncio|propaganda|\bads?\b",
 "bug/trava/erro": r"trava|travando|bug|erro|nao abre|fecha sozinho|crash|nao carrega|lento|nao funciona|nao consigo",
 "login/conta": r"login|logar|senha|cadastr|conta\b|entrar no app",
 "conteudo raso/faltando": r"superficial|raso|falta conteudo|pouco conteudo|incomplet|faltando|nao tem (as )?materia",
 "questao/gabarito errado": r"gabarito|resposta errad|questao errad|alternativa errad|corrige errad|erro na questao",
 "correcao redacao": r"correc|corrigi|nota da redac|redac",
 "offline/internet": r"offline|sem internet|off-line",
 "cancelar/reembolso/cobranca": r"cancel|reembolso|estorno|cobrad|cobranc|debit",
 "suporte nao responde": r"suporte|atendimento|nao respond|sac\b|e-?mail",
 "video/aula": r"video|aula|professor",
 "atualizacao piorou": r"atualiza|versao nova|antes era|depois da atualiz",
 "IA": r"\bia\b|inteligencia artificial|chatgpt",
 "escola obriga / professor": r"escola (obriga|manda|pede)|obrigad[oa] a usar|obrigatori|professor(a)? (manda|passa|pede)|colegio",
 "tarefa/atividade/nota": r"atividade|tarefa|nao envia|nao aparece|entregar|prazo|minhas notas",
 "plano/cronograma": r"cronograma|plano de estudo|rotina|meta",
}
linhas=[]
import sys
PREFIXO = sys.argv[1] if len(sys.argv) > 1 else ""  # ex.: "b2" pega só b2b_ e b2g_
for f in glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "avaliacoes", PREFIXO + "*.csv")):
    app=os.path.basename(f)[:-4]
    for r in csv.DictReader(open(f,encoding="utf-8-sig")):
        r["app"]=app; r["n"]=norm(r["texto"]); r["curtidas"]=int(r["curtidas"] or 0); linhas.append(r)
total=len(linhas)
cont=Counter(); apps=defaultdict(Counter); top=defaultdict(list)
for r in linhas:
    for t,p in TEMAS.items():
        if re.search(p,r["n"]):
            cont[t]+=1; apps[t][r["app"]]+=1; top[t].append(r)
print("total",total)
for t,c in cont.most_common():
    print(f"\n## {t}: {c} ({100*c/total:.0f}%) | apps: {', '.join(a for a,_ in apps[t].most_common(4))}")
    for r in sorted(top[t],key=lambda x:-x["curtidas"])[:4]:
        print(f"  [{r['app']} {r['estrelas']}* {r['curtidas']}👍 {r['data'][:4]}] {r['texto'][:170]}")

"""Gera a versão pública (sem dados pessoais) de reta_mt.html em Desktop/reta_final_enem/treino_mt/."""
import json, os, re, shutil
AQUI = os.path.dirname(os.path.abspath(__file__))
DEST = r"C:\Users\WIN\Desktop\reta_final_enem\treino_mt"
h = open(os.path.join(AQUI, "reta_mt.html"), encoding="utf-8").read()
m = re.search(r"const D = (\[.*?\]);\n", h, re.S)
D = json.loads(m.group(1).replace(r"<\/", "</"))
for d in D:
    for q in d["qs"]:
        q["antes"] = None
    d["qs"].sort(key=lambda q: (q["b"] is None, q["b"] or 0))
h = h[:m.start(1)] + json.dumps(D, ensure_ascii=False).replace("</", r"<\/") + h[m.end(1):]
for a, b in [
    (" · seu acerto ${d.ac}%", ""),
    ("Com seu acerto de ${d.ac}%, você perde <b>~${perde}</b> por prova aqui.", "Cada uma vale ponto que a TRI não perdoa."),
    ('Errou? Não passa pra próxima: refaz no rascunho até achar onde quebrou e manda pro Claude "nº + letra + tempo". Assunto só fecha com 100%.',
     "Errou? Não passa pra próxima: refaz no rascunho até achar o passo que quebrou. Assunto só fecha com 100%."),
    ('Depois manda pro Claude: "${esc(q.ref)}, marquei ${r[q.id]}".', ""),
    ("Refaz essas com o Claude antes de seguir.", "Refaz essas antes de seguir."),
    ("Siga a ordem: o primeiro assunto é onde você mais perde ponto.", "Siga a ordem: o primeiro assunto é o que mais cai."),
    ("do seu banco (sem 2024 e 2025 azul)", "(sem 2024 e 2025 azul)"),
    ("Ordem dentro do assunto: seus erros → inéditas → revisão das que você já acertou.", "Dentro de cada assunto, da mais fácil pra mais difícil."),
]:
    assert a in h, a
    h = h.replace(a, b)
os.makedirs(DEST, exist_ok=True)
open(os.path.join(DEST, "index.html"), "w", encoding="utf-8").write(h)
shutil.copy2(os.path.join(AQUI, "ferramentas.js"), DEST)
shutil.copytree(os.path.join(AQUI, "reta_mt_img"), os.path.join(DEST, "reta_mt_img"), dirs_exist_ok=True)
print("ok", sum(len(d["qs"]) for d in D))
if os.path.isdir(os.path.join(AQUI, "variacoes_fig")):
    shutil.copytree(os.path.join(AQUI, "variacoes_fig"), os.path.join(DEST, "variacoes_fig"), dirs_exist_ok=True)
shutil.copytree(os.path.join(AQUI, "reta_mt_extra"), os.path.join(DEST, "reta_mt_extra"), dirs_exist_ok=True)

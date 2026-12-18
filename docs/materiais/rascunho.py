# Rascunho de treino: dados inventados, nada daqui mexe no app.
# Rode: python docs/materiais/rascunho.py

questoes = [
    {"n": 91, "b": 1.5},
    {"n": 92, "b": -0.5},
    {"n": 93, "b": 0.2},
    {"n": 94, "b": None},
]

# NÃO ENTENDI: (escreva aqui as dúvidas)

# Exemplo 1: separar quem tem b de quem não tem
com_b = [q for q in questoes if q["b"] is not None]
sem_b = [q for q in questoes if q["b"] is None]
print("com b:", com_b)
print("sem b:", sem_b)

# Exemplo 2: ordenar por (b, número). Mude os valores e rode de novo.
ordenadas = sorted(com_b, key=lambda q: (q["b"], q["n"]))
print("ordenadas:", ordenadas)

# Exemplo 3: numerar a partir de 1
for posicao, q in enumerate(ordenadas, start=1):
    print(posicao, q["n"], q["b"])

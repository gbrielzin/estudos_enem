# Pesquisa 01 - Pista "leitura crítica x afirmação concreta" (LC e CH)

**Veredito: é acaso.** As palavras escolhidas em 2009-2016 não se confirmam em 2017-2023. A lista que você montou parece funcionar, mas ela saiu de uma contagem que já incluía os anos de teste, então não vale como prova.

Base: corpus_analise.db, idioma vazio, 5 alternativas em texto. Treino 2009-2016 (LC 330 q, CH 357 q). Teste 2017-2023 (LC 279 q, CH 313 q). Taxa esperada ao acaso: 20%.

## Teste 1 - palavras derivadas em 2009-2016, medidas em 2017-2023

Lista = 30 palavras com mais acerto (e 30 com menos), mínimo de 12 ocorrências. Com o mínimo de 25 sobraram só 22 palavras em LC e 19 em CH, então usei 12.

| Área | Grupo | Treino | Teste | p (permutação) |
|---|---|---|---|---|
| LC | top 30 "certas" | 30,3% (144/475) | 24,0% (63/263) | 0,041 |
| LC | bottom 30 "erradas" | 9,8% (46/471) | 19,2% (50/261) | 0,375 (não ficou abaixo de 20%) |
| CH | top 30 "certas" | 28,3% (152/537) | 21,2% (49/231) | 0,331 |
| CH | bottom 30 "erradas" | 11,1% (45/405) | 23,8% (51/214) | 0,951 (ficou acima de 20%) |

No treino os números eram bonitos (28-30% e 10-11%). No teste voltaram para perto de 20%. Isso é o que se espera quando a lista é escolhida em cima do ruído. Com o mínimo de 25 ocorrências o resultado foi pior ainda: nenhum grupo se confirmou (todos com p acima de 0,24).

## Teste 2 - regra prática em 2017-2023 (nota = palavras críticas menos palavras concretas; vale a maior; empate = não responde)

| Área | Lista | Acerto (base 20%) | Aplicável em | Entre 2 (base 50%) |
|---|---|---|---|---|
| LC | derivada 2009-2016 | 25,0% (29/116) | 116 de 279 | 55,9% (p = 0,004), sem empates |
| CH | derivada 2009-2016 | 19,0% (20/105) | 105 de 313 | 48,2% (p = 0,80), sem empates |
| LC | sua lista | 32,0% (16/50) | 50 de 279 | 70,1% |
| CH | sua lista | 35,5% (22/62) | 62 de 313 | 66,5% |

- A lista derivada só dá algum sinal entre 2 alternativas em LC (55,9%). Em CH não dá nada. Ao testar também com mínimo de 25 ocorrências, LC ficou em 42,5% entre 2, ou seja, o sinal não é estável.
- Sua lista (critica: identidade, crítica, discurso, valores, sociais, gênero, cultural, político, realidade; concreta: redução, diminuição, mercado, regras, área, países, fatos, produtos, recursos, porque) tem números fortes no teste. Mas esses números não valem como prova: as palavras vieram de uma contagem que já incluía 2017-2023. Quando refiz a seleção só com 2009-2016, o resultado sumiu.
- Mesmo se fosse real, a regra só se aplica em cerca de 1 questão em 5 a 6.

## Uso na prova

Não use como regra. Se quiser, vale apenas como desempate de último recurso entre 2 alternativas que você já não consegue separar pelo texto, esperando acertar pouco mais que moeda. Para confirmar sua lista de verdade, teste-a no ENEM 2024 e 2025 (provas que não entraram na contagem).

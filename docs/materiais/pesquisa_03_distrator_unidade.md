# Pesquisa 03 - Distrator de unidade de medida (MT e CN)

**Veredito: DESCARTADA como atalho de chute.** O INEP usa, sim, o distrator "resposta sem converter", mas as alternativas erradas têm uma gêmea ×10/×1000/×3,6 com a mesma frequência que a certa. Ver a gêmea não diz qual das duas é a certa. Quadrado/cubo esquecido: também DESCARTADA.

**Base:** corpus_analise.db, MT e CN, anuladas fora. Questão numérica = 5 alternativas em texto, cada uma com 1 número só (vírgula, milhar, ×10ⁿ, "milhões", frações e raízes tratados). Ficaram de fora: imagem, intervalos, rótulos (H1, DP2, 1 a 5 de figura) e expressões com letra. Escopo principal b ≤ 2,5: **MT 136 (2009-16) + 87 (2017-23); CN 30 + 35**. Sem filtro: MT 186 + 137; CN 47 + 49. CN 2016 e 2017 inteiro não têm b, então só entram no "sem filtro". 2024-25 (MT 27, CN 10) foi conferido à parte, mas n < 30. Tolerância de 1%; com 3% a conclusão é a mesma.

**Teste:** "certa tem gêmea" = alguma errada vale certa × ou ÷ fator. **Controle** = o mesmo teste partindo de uma errada como se fosse a certa (média das 4 erradas). O p-valor sai sorteando qual alternativa é a certa. Se certa ≈ controle, as alternativas só estão "em escala" e não há armadilha que aponte a resposta.

## 1. Fatores (b ≤ 2,5): % das questões, certa / controle

| Fator | MT 09-16 | MT 17-23 | CN 09-16 | CN 17-23 | Veredito |
|---|---|---|---|---|---|
| 10 | 8,1 / 8,6 | 8,0 / 7,8 | 10,0 / 10,0 | 8,6 / 8,6 | DESCARTADA |
| 100 | 3,7 / 5,9 | 8,0 / 4,3 (p 0,02) | 0 / 4,2 | 2,9 / 5,0 | DESCARTADA (falso positivo) |
| 1000 | 8,1 / 5,5 (p 0,03) | 3,4 / 2,9 | 6,7 / 5,0 | 2,9 / 0,7 | DESCARTADA (falso positivo) |
| 10⁶ | 2,9 / 2,0 | 0 / 0,6 | 0 / 0 | 2,9 / 2,1 | DESCARTADA |
| 60 | 0 / 0 | 1,1 / 0,3 | 0 / 1,7 | 0 / 0 | rara (1 caso) |
| 3600 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | não aparece |
| 3,6 | 0,7 / 1,7 | 1,1 / 2,6 | 0 / 0 | 2,9 / 1,4 | DESCARTADA |
| 2 | 18,4 / 19,3 | 16,1 / 19,5 | 33,3 / 24,2 | 37,1 / 39,3 | DESCARTADA |
| 4 | 6,6 / 6,4 | 9,2 / 7,8 | 20,0 / 14,2 | 14,3 / 20,0 | DESCARTADA |
| **todos de unidade** | 11,8 / 12,7 | 13,8 / 11,8 | 13,3 / 15,8 | 20,0 / 15,7 | **DESCARTADA** |

- Quando existe um par de unidade (63 questões b ≤ 2,5), a certa está no par em 67% dos casos. Se eu sorteasse entre as alternativas que têm par, daria 68%.
- Sem filtro dá o mesmo quadro: todos de unidade juntos, 10,5% na certa contra 11,4% no controle (p = 0,86).
- Para 60, 3600 e 3,6 há menos de 30 questões com par. Não dá para dar veredito além de "quase não aparece". kWh↔J (3,6×10⁶) nunca aparece.

## 2. O que está por trás (42 questões b ≤ 2,5 em que a certa tem gêmea, lidas uma a uma)

| Origem da gêmea | n | Exemplos |
|---|---|---|
| Cadeia pura de potências de 10 (notação científica, "escreva o número", escala) | 14 | 2019-140, 2014-156, 2022-175 |
| Conversão real: volume m³↔L, mL↔cL | 3 | 2015-178, 2012-147, 2013-170 |
| Conversão real: % sem dividir por 100 | 2 | 2018-114, 2022-167 |
| Conversão real: comprimento cm↔m/km (mapa, pé↔polegada) | 2 | 2018-157, 2019-162 |
| Conversão real: massa mg↔g (×10⁶ provável g↔kg + mm↔m) | 2 | 2013-47, 2019-121 |
| Conversão real: km/h↔m/s · h↔min · W↔kW · mL↔L (gás) | 1 cada | 2018-103 · 2022-164 · 2021-128 · 2023-119 |
| g = 10 (usou a massa como se fosse o peso) | 3 | 2013-61, 2019-111, 2025-118 |
| Sem mecanismo / coincidência | 12 | 2010-174 (5/7 e 1/5), 2016-148, 2021-177 |

Conversão real com a gêmea na certa: **13 de 325 questões numéricas fáceis (4%, cerca de 1 em 25)**. A busca dirigida confirma que é raro. Questões com km/h e m/s no texto e alternativas numéricas: 0. Com h e min: 4. Com kg e g: 10. Nenhuma tem gêmea acima do acaso (todas com n < 30). A única com n ≥ 30 é a de % (n = 56): 5,4% na certa contra 3,6% no controle, p = 0,35.

## 3. Quadrado/cubo esquecido (MT, b ≤ 2,5): certa / controle

| Teste | 2009-16 (n=136) | 2017-23 (n=87) | Veredito |
|---|---|---|---|
| errada = certa², certa³, √certa ou ∛certa | 5,9 / 5,1 (p 0,43) | 2,3 / 4,0 (p 0,91) | DESCARTADA |
| certa em 3 alternativas em PG (k, k², k³), razão diferente de 10ⁿ | 17,6 / 17,8 | 19,5 / 21,3 | DESCARTADA |
| igual à de cima, só em questões de escala/área/volume | 23,3 / 23,8 (n=43) | 24,3 / 20,3 (n=37) | DESCARTADA |
| cadeia pura de potências de 10: a certa é a MAIOR (acaso 20%) | 6 de 10 | 1 de 3 (+0 de 1 em 2024) | FRACA (n=14) |

Sem filtro dá o mesmo resultado (5,9/6,2 e 2,9/4,0). A armadilha k/k²/k³ existe, por exemplo em 2014-156 (6 → 600 → 6 000 → 60 000 → 6 000 000), mas não mostra qual alternativa é a certa.

## 4. Falsos positivos registrados

- ×1000 em MT 2009-16: 8,1% contra 5,5% (p 0,03; sem filtro p 0,02). Em 2017-23 fica 3,4% contra 2,9%.
- ×100 em MT 2017-23: 8,0% contra 4,3% (p 0,02). Em 2009-16 fica 3,7% contra 5,9%.
- ×2/×4 em CN 2009-16: 46,7% contra 30,8% (p 0,04; sem filtro 46,8% contra 29,8%, p 0,004). Em 2017-23 fica 42,9% contra 43,6%.
- "A maior da cadeia de potências de 10 é a certa": 6/10 até 2016 e 1/4 depois.
- Foram uns 40 testes por escopo. Dois com p < 0,05 é exatamente o que o acaso produz.

## Uso na prova (regras de defesa, não de chute)

1. **Se a sua resposta tem uma gêmea ×10, ×100, ×1000, ×3,6 ou ×60 nas alternativas, a questão tem armadilha de conversão.** Releia a unidade do comando antes de marcar. Exemplos (b ≤ 2,5): 2018-103 (375 Hz certo; 1 350 = não passou km/h para m/s), 2015-178 (16 000 L certo; 16 = ficou em m³), 2021-128 (5,0 h certo; 0,005 = não passou W para kW).
2. **Não chute pela gêmea.** O INEP cruza dois erros, então as erradas também vêm em par. Exemplos: 2023-119 (76 certo e 756; as erradas 53 e 533 = esqueceu °C→K), 2018-103 (375 / 1 350 / 4 860 = ×3,6 duas vezes), 2013-47 (1,5×10²² certo; 1,5×10²⁵ = mg sem converter; 7,5×10²¹ = esqueceu o dobro).
3. **Escala: comprimento ×k, área ×k², volume ×k³.** As três costumam estar nas alternativas, então escolha pela grandeza pedida. Exemplos: 2014-156 (volume real = ×100³; distratores ×100 e ×100²), 2012-168 (massa ×8 → área ×4; distratores 8 e 64), 2014-173 (área, cadeia 8 → 80 000).
4. Extra, visto em 3 casos e não testado: força em N = massa × 10. A alternativa ÷10 é a de quem esqueceu o g (2013-61, 2019-111, 2025-118).

Limites: o texto de apoio de várias questões está em imagem (a classificação da seção 2 foi feita pelas alternativas e pelo comando). 2024-25 tem muitas alternativas em imagem. Os scripts foram descartáveis e não estão no repo.

# Regras das questões da reta final (26/10 a 14/11)

Lista do dia: `listas_lc_ch_dias.md` (LC/CH, gerada por `listas_lc_ch.py`) e `listas_focadas.md` (MT/CN, rodízio de temas).

## Quais questões
| Área | Fonte | Filtro de dificuldade |
|---|---|---|
| LC / CH | Provas oficiais, 1º dia caderno azul: 2018 → 2019 → 2017 → 2020. Reservadas: 2023 (simulado 31/10) | b ≤ 2,0 primeiro; até 3,0 depois; b > 3,0 fora (chute na prova). Sem língua estrangeira (1 a 5) |
| MT / CN | Listas por tema de `listas_focadas.md` (rodízio geometria → prob/comb → razão/escala → estatística). Reservada: 2017 D2 (simulado 11/11) | **b ≤ 2,5** (abaixo do seu ponto de 50%, b ≈ 2,8 pelo `modelo_erros_mt.py`). b > 2,5 só no simulado, nunca em lista de treino. Mudado em 26/10: a regra antiga (b ≤ 3,5) deixou passar a 150 (3,5) e a 165 (3,0) |

Nunca repetir uma questão já feita, a não ser que você tenha errado (aí ela volta 3 dias depois).

## Como fazer (sem desperdício)
1. Lista pronta antes de começar. Não escolher questão no meio do bloco.
2. Teto de tempo: LC/CH **3 min**, MT/CN **4 min**. Estourou: chuta, marca com ★, segue.
3. Registro de cada questão numa linha: `2018-12 B 2min`.
4. Correção só no fim do bloco, só dos erros e dos ★, conferindo no `GB_impresso_D1_CD1` (ou D2).
5. Cada erro ganha 1 rótulo: **conteúdo** (não sabia), **leitura** (leu errado ou caiu no distrator), **conta** ou **tempo**.
5b. Correção em 2 passos: (1) refaz o erro sozinho, sem resolução, 4 min. Se acertar, o rótulo é **leitura** ou **conta**. (2) Se travar, eu mando a resolução passo a passo, e o rótulo é **conteúdo**. Depois disso, a questão volta 3 dias depois.
6. Dúvida: anota e manda tudo de uma vez no fim do bloco, não pergunta questão por questão.

## Pesquisa de padrões em paralelo (enquanto você faz questão)
Gatilho: você manda "começando bloco". Eu solto **uma** pesquisa da fila em segundo plano e mostro o resultado quando você voltar com os erros.
Orçamento: no máximo 1 por dia de estudo. Só roda se o `/usage` semanal estiver abaixo de 60%; acima de 80%, a fila para.

Método de toda pesquisa (como caçar vulnerabilidade): cada padrão é uma hipótese → testa contra o gabarito real → confere nas duas metades (até 2016 e de 2017 em diante) → CONFIRMADA / FRACA / DESCARTADA → só a confirmada vira "exploit" (a jogada de 1 linha na prova). Falso positivo também é registrado.

Ficha obrigatória de toda pesquisa (o prompt do agente sai dela, nunca "procura padrões"):
1. **Escopo**: 1 área, 1 faixa de b, 1 período. Ex.: MT, b ≤ 2,5, 2017-2023.
2. **Pergunta fechada**: uma hipótese que dá para responder sim/não.
3. **Dado e régua**: tabela usada + taxa de base (ex.: 20% por letra) + mínimo de n = 30.
4. **Prova**: vale nas duas metades? Se não valer, é DESCARTADA.
5. **Entrega**: no máximo 1 página. Veredito + exploit de 1 linha + 3 questões reais de exemplo.
6. **Teto**: tokens máximos definidos antes de rodar.

Fila (em ordem de valor):
1. ~~Conferir se a pista~~ FEITA 26/10: é acaso (`pesquisa_01_pista_lc_ch.md`). Conferir se a pista "alternativa certa = leitura crítica/social, errada = dado concreto" vale nos dois períodos (2009-2016 e 2017-2023) ou é acaso.
2. ~~Temas de CH~~ FEITA 26/10 para as 9 matérias: `caminho/00_indice.md` (~430 mil tokens). Atenção: o que o agente chamou de "falso positivo" por só cair depois de 2016 (fisiologia vegetal, equilíbrio químico) é TENDÊNCIA, priorizar; o que só caiu até 2016 (escola literária nomeada) é que perde prioridade. Temas de CH que mais caem, com classificação limpa (sem contar "dança" dentro de "mudança"), e uma linha de "o que sempre cobram" para cada.
3. Tipos de questão de LC com b < 1 (as que não dá pra errar): o comando e a resposta típica de cada tipo.
4. Depois do simulado de 31/10: seus erros de LC/CH por tipo, comparados com o corpus. O que é buraco seu e o que é questão difícil para todo mundo.
5. CN: temas com mais questões fáceis (b < 1) que mais se repetem (os pontos baratos do 2º dia).
6. MT: as armadilhas que mais se repetem nos distratores (porcentagem sobre porcentagem, unidade, escala ao quadrado/cubo).

Fichas do questionário (26/10, respostas do Gabriel). A 3a vai para o topo da fila:
- **3a. Distrator de unidade (MT+CN)** FEITA 26/10: DESCARTADA como atalho de chute (`pesquisa_03_distrator_unidade.md`); só serve como defesa (gêmea ×10/×1000 da sua conta = relê a unidade). Escopo: MT e CN, b ≤ 2,5, 2009-2023. Pergunta: em quantas questões uma alternativa errada é a certa ×/÷ 10, 60, 100, 1000 ou 3600? E quais conversões aparecem mais? Prova: a taxa vale nas duas metades. Entrega: top 5 conversões que caem + exploit de 1 linha + 3 questões. Teto: 150k tokens.
- **5a. Vocabulário de CN nas alternativas** FEITA 26/10 (`glossario_cn.md`): gatilho termo→resposta DESCARTADO; vocabulário se repete CONFIRMADO (40 termos cobrem ~80% das questões de CN). Escopo: CN, 2009-2023. Pergunta: quais termos técnicos aparecem em ≥ 8 anos diferentes nas alternativas (certas e erradas)? Entrega: glossário de 40 termos, 1 linha cada, por frequência. Teto: 150k tokens.
- MT por subtema já foi feito: `caminho/09_matematica.md`.

## CN: base antes da questão (decidido 26/10)
Motivo: no bloco CN_1 ele errou 5 de 8 questões fáceis por conteúdo, sem ter caminho de raciocínio. Questão solta não ensina a "história" por trás do tema.
Formato do bloco de CN: **15 min de base** (eu mando 1 página do tema: o que é, por que acontece, as palavras-chave que o ENEM usa) → **6 a 8 questões do MESMO tema** (b ≤ 2,5) → correção.
Ordem dos temas (revista 26/10 pelo ROI de `caminho/10_cn_roi.md`, questão fácil por prova ÷ horas de base):
1. Som/ondas · 2. Doenças por vetor · 3. Cinemática · 4. Lixo/reciclagem · 5. Mol/massa · 6. Hidrostática · 7. Eutrofização · 8. Desmatamento · 9. Relações ecológicas · 10. Biomas. Fisiologia e eletrodinâmica (ROI 0,41 cada) só rendem como trilha inteira: 1 dia cada, usando a "história" do 10_cn_roi.md. Eletrodinâmica cobra aparelho/circuito (qual acende, qual queima, quanto custa), quase nunca fórmula solta. Placa de risco: não estudar (1 questão em 17 anos).
Fonte de CN: provas 2009-2015 do 1º dia, caderno azul, baixadas em 26/10 para `Estudos_ENEM/PDF_ENEM/<ano>/<ano>_PV_impresso_D1_CD1.pdf` (+ GB). Numeração bate com o corpus (conferido 2009, 2013, 2015). CN = questões 1-45 em 2009 e 46-90 em 2010-2015.
Dias de CN: 28, 29, 30/10 (temas 1-3), 09 a 14/11 (temas 4-10, mais a revisão de 1-3).

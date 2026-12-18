# Ideias de melhoria (backlog acumulativo)

Lugar único pra juntar ideias de produto/UI que surgem nas sessões de estudo,
pra não se perderem no chat. **Nada aqui está decidido nem priorizado:** é
entrada pra sessão de projeto. Cada ideia leva data, origem e, quando tem,
a evidência. Ideia nova entra no fim da seção certa; ideia implementada é
marcada com ✅ e o commit/PR, não apagada.

Relacionados: [metodo_e_aprendizados.md](metodo_e_aprendizados.md) (o que as
sessões ensinaram), [filosofia.md](filosofia.md) (trilha ROI, em aberto),
[questoes_sinteticas_repeticao.md](questoes_sinteticas_repeticao.md).

---

## 1. Avaliação da UI — 2026-09-24

Baseada nas telas do handoff (`design_handoff_enem_gamificado/screens`) e nos
tokens do app mobile, não no app rodando.

| Critério | Nota | Resumo |
|---|---|---|
| Acabamento visual | 8/10 | Paleta coerente (grafite, lima, violeta, âmbar), botões com degrau 3D, boa tipografia e contraste |
| Apelo ao público jovem | 7/10 | Trilha, XP, streak, liga e mascote (Pipoco) são linguagem reconhecida na hora |
| Diferenciação | 4/10 | Visualmente é "Duolingo do ENEM"; o app oficial MEC Enem já tem trilhas + gamificação + assistente de IA, de graça |
| Encaixe com o ENEM real | 5/10 | Tela de questão pensada pra enunciado curto; ENEM real tem texto longo, gráfico e tabela. Corações punem o erro, que no método é diagnóstico |
| **Geral** | **~6/10** | Execução boa, proposta visual genérica |

Detalhes vistos nos prints: nome interno vazando ("geometria_espacial"),
"questão(ões)", "S-Rank · 4564 XP" ao lado de streak 0.

**Conclusão:** o diferencial não é o visual, é o método (diagnóstico → kit →
molde → original espaçada), e a UI ainda não mostra nada dele. Manter o
visual e mudar **o que ele celebra**.

---

## 2. Ideias

### 2.1 Mostrar o método na tela

- **Card de kit antes do molde** (2026-09-24): fórmula + gatilho por
  unidade + apelido ("Você Ri", "Que macete"). Nenhum concorrente usa
  apelido. Origem: sessões de 23 e 24/09.
- **Feedback da armadilha** (2026-09-24): `moldes.py` já guarda o motivo de
  cada alternativa errada (`distratores`). Mostrar "você caiu no *passo pela
  metade*" em vez de só "errou". Evidência: feedback elaborado (explica o
  erro e como evitar) supera feedback de certo/errado, meta-análise d ≈ 0,48
  pra feedback em geral (Wisniewski, Zierer & Hattie, 2020). Também reduz o
  risco de o aluno memorizar a alternativa errada, que existe em múltipla
  escolha sem feedback.
- **"A original voltou"** (2026-09-24): quando uma questão que ficou em
  branco volta na revisão espaçada, sinalizar ("ontem em branco, hoje
  sozinho?"). Foi a sensação de competência relatada em 24/09 (3 de 4
  originais saíram sozinhas).
- **Molde conceitual** (2026-09-24): pra biologia/ecologia, o molde troca
  as pistas e o contexto, não os números (bioma com outras pistas, pares
  vizinhos, mesmo mecanismo por outro ângulo). Ver metodo_e_aprendizados.md
  seção 7.

### 2.2 Gamificação que não pune o erro

- **Trocar corações por outra coisa** (2026-09-24): corações interrompem a
  prática depois de errar, e no método o erro é o diagnóstico. A crítica
  pública ao sistema do Duolingo é justamente ansiedade e "aprendizado
  truncado"; o argumento a favor é que dá peso ao erro e evita chute. Ideia
  intermediária: sem bloqueio, mas o erro abre o kit/degrau obrigatório
  antes de seguir (dá peso sem travar).
- **Celebrar outras coisas além de XP por acerto** (2026-09-24):
  "armadilha evitada", "saiu sozinho", "branco virou acerto", "original
  confirmada depois de N dias".

### 2.3 Encaixe com o ENEM real

- **Tela de questão pra enunciado longo** (2026-09-24): rolagem confortável,
  imagem/tabela ampliável, alternativas fixas embaixo. Hoje o design assume
  3 linhas de enunciado.
- **Glossário na própria questão** (2026-09-24): em 23 e 24/09 a trava
  principal foi vocabulário (fóton, efluente, peptídeo sinal, gema apical,
  tricoma). Tocar na palavra mostra o significado sem entregar a resposta.
  Cuidado: só o significado da palavra, nunca a função que resolve a questão
  (erro cometido à mão em 24/09, questão 2012_azul_57).
  - 2026-09-28: a ideia vale também para Linguagens/Humanas (oligarquia,
    drenagem, monopólio, taramelar, fastidioso). Gabriel pediu glossário
    pensando em outros usuários do app, não só nele.
- **Revisão de hoje de volta na UI** (2026-09-28): a barra de modos saiu
  em 11/09 e o `estado_revisao` acumulou 660 questões atrasadas (quase todas
  dos simulados de agosto). Precisa de porta de entrada e de algum teto/filtro
  (ex.: priorizar prática guiada), senão a fila assusta.

### 2.4 Revisão

- **Revisão intercalada** (2026-09-24): misturar matérias/fórmulas na
  revisão, como a "mistura" de 23/09 (escolher a fórmula certa entre 4).
  Evidência: prática espaçada em matemática g ≈ 0,28 (Murray et al., 2025);
  intercalar prática de recuperação ajudou aprendizado de ciências (Sana &
  Yan, 2022). O efeito de testagem isolado em matemática foi fraco nessa
  mesma meta-análise, então o ganho parece vir mais de espaçar e misturar
  do que de só "fazer mais questão".
- **Fila de revisão antiga** (2026-09-24): ~630 revisões vencidas de
  agosto/começo de setembro (blocos inteiros de 2019-2024 e `pratica_*`)
  que não vieram das sessões guiadas. Decidir: entram na fila, zeram, ou
  viram fila separada de "simulado".

### 2.5 Correções pequenas de UI

- Nome interno vazando na missão ("geometria_espacial" → "Geometria espacial").
- "questão(ões)" → plural resolvido pelo número.
- Rank/XP alto ao lado de streak 0 soa incoerente; revisar o que o header destaca.

---

## 3. Concorrência (anotado em 2026-09-24)

- **MEC Enem (oficial, grátis):** trilhas por complexidade e área,
  simulados com questões reais, gamificação, assistente de IA. É o
  concorrente direto do formato "trilha gamificada".
- **Apps privados** ("Questões ENEM Simulado Gamificado", "Prepara",
  "Enem Questões e Simulados"): banco de questões + ranking/desafios +
  simulado por área/tema.
- **enemwiki.com.br:** TRI/Raio-X gratuito (ver memória de referência).

Nenhum dos listados, pelo que as descrições mostram, faz molde com números
trocados, feedback por armadilha ou kit com apelido. Não verificado dentro
dos apps, só pelas descrições das lojas/notícias.

---

## Fontes

- Murray et al. (2025), *A Meta-analytic Review of the Effectiveness of Spacing and Retrieval Practice for Mathematics Learning*, Educational Psychology Review — https://link.springer.com/article/10.1007/s10648-025-10035-1
- Sana & Yan (2022), *Interleaving Retrieval Practice Promotes Science Learning* — https://pdf.retrievalpractice.org/spacing/InterleavedRetrievalPracticePromotesScienceLearning_SanaYan_2022.pdf
- Wisniewski, Zierer & Hattie (2020), *The Power of Feedback Revisited* — https://pmc.ncbi.nlm.nih.gov/articles/PMC6987456/
- *Elaborated feedback and learning* (Computers & Education) — https://www.sciencedirect.com/science/article/abs/pii/S036013151930082X
- *When Gamification Spoils Your Learning* (estudo qualitativo, Duolingo) — https://arxiv.org/pdf/2203.16175
- Análise do sistema de corações/energia do Duolingo — https://trophy.so/blog/why-duolingos-energy-system-works-and-when-to-copy-it
- INEP, aplicativo MEC Enem — https://www.gov.br/inep/pt-br/centrais-de-conteudo/noticias/enem/aplicativo-mec-enem-apresenta-questoes-e-simulados-do-exame
- TechTudo, apps grátis pro Enem 2026 — https://www.techtudo.com.br/listas/2026/09/enem-2026-8-aplicativos-gratis-para-estudar-para-a-prova-edapps.ghtml

---

## 4. Ideias de 2026-09-25 (sessão de faculdade e estágio)

- **Simulador "onde eu entro"** (2026-09-25): o aluno digita as 5 notas (ou o app estima a partir dos acertos, via tabela TRI) e vê cursos com nota ponderada pelos pesos de cada curso vs corte da cota dele. Protótipo já existe como página (ranking de 24 cursos de tecnologia, cortes SISU 2025 + Enem-USP 2026). Cuidados aprendidos: pesos têm decimal (UFABC 1,5), confiar só em PDF oficial, corte varia 10-30 pontos por ano.
- **"Quanto vale cada acerto pro meu curso"** (2026-09-25): usar os pesos do curso-alvo pra priorizar matéria (ex.: em SI USP, +1 acerto em Matemática ≈ +2,4 na nota final vs ≈ +0,7 em Humanas). Liga com `prioridade_de_estudo()`.
- **Estimativa de nota por área a partir dos acertos do app** (2026-09-25): já foi feita à mão nesta sessão (Natureza ~560, Matemática ~695 pelas provas inteiras); virar função/tela, com aviso de que TRI pesa coerência.

---

## 5. Projeto 3 (separado do ENEM): "Radar de Estágios" — plano de fases (2026-09-25)

**Status:** ideia aprovada pra backlog; **não começar antes do ENEM (08 e 15/11/2026)**, no máximo a Fase 0-1 se sobrar tempo.

**O que é:** sistema que coleta vagas de estágio de TI todo dia, usa IA pra extrair o que cada vaga pede e mostra num painel quais habilidades/cidades/áreas estão em alta e como mudam no tempo.

**Por que este projeto:** cobre os 3 diferenciais que faltam no currículo, vistos nas vagas "elite" de 25/09 (Salesforce AI Builder Intern, BCG X AI Engineering Intern, AWS, Artefact Engenharia de Dados, 99 AI Transformation): **pipeline de dados automatizado**, **IA via API** (não só chat) e **cloud**. Tem uso real (achar a própria vaga).

**Ponto de partida:** a coleta manual de 25/09 — script e amostra salvos fora do repo em `Desktop/radar_estagios_rascunho/` (`coleta_gupy.py`, `amostra_2026-09-25.json`, 104 estágios de TI).

**Regra de fonte:** só fontes abertas (busca pública da Gupy e similares). **Nada de raspagem do LinkedIn** num projeto público (termos de uso proíbem); LinkedIn só como conferência manual.

| Fase | Entrega | Habilidade que prova | Tamanho |
|---|---|---|---|
| **0. Esqueleto** | repo novo, README com o problema, `coleta_gupy.py` limpo, testes do filtro (título de TI x "Programa de Estágio", "Desenvolvimento Humano") | Python, Git, testes | 1 sessão |
| **1. Banco + histórico** | coleta grava em SQLite/DuckDB com data; roda de novo sem duplicar vaga | SQL, modelagem, idempotência | 1-2 sessões |
| **2. Agendamento** | GitHub Actions roda a coleta todo dia e salva o resultado | automação, CI/CD | 1 sessão |
| **3. IA estruturada** | LLM via API lê a descrição e devolve JSON (habilidades, área, suporte x dev x dados x IA, remoto, nível); comparar com o filtro por regex e medir a diferença | IA aplicada, saída estruturada, avaliação | 2 sessões |
| **4. Painel** | habilidades mais pedidas, vagas por cidade e área, evolução semanal (Streamlit ou Power BI) | visualização, BI | 1-2 sessões |
| **5. Cloud** | banco e painel hospedados (ex.: um serviço gratuito/barato de nuvem) com link público | cloud, deploy | 1-2 sessões |
| **6. Uso pessoal** | alerta de vaga nova que combina com o perfil dele; "o que me falta pra essa vaga" | produto | depois |

**Lições da coleta manual (não repetir):** "Programa de Estágio" casava com "programação"; "Desenvolvimento Humano/de Fornecedores" casava com desenvolvimento; regex escrito via heredoc virou caractere de backspace (usar arquivo .py, não heredoc); a busca deslogada do LinkedIn devolve no máximo ~60 por consulta e mistura júnior/aprendiz (não serve pra volume).

**Acréscimo (2026-10-03) — empresa-alvo como bússola:** filtrar o radar pelas empresas que ele quer (Itaú, Nubank, Mercado Livre...) e usar a contagem de habilidades pra escolher o próximo projeto de portfólio. Pitch de entrevista: "analisei X vagas de vocês e montei o portfólio em cima disso". Não chutar o que a empresa cobra; tirar das vagas reais.

- **Moldes das famílias de 26/09 + oferecer o molde logo após o erro** (2026-09-26, pedido do usuário: "armazenar essas questões caso alguém erre, pra fixação"). Famílias que apareceram com erro e saíram sozinhas na variação: (1) proporção por partes (contrapiso 2013_159; pergunta pede outro ingrediente), (2) aumento percentual → consumo total, não o pedaço (café 2011_145), (3) escala com dois limites (navio 2018_169; testar um número de dentro de cada alternativa), (4) densidade superficial com vírgula decimal (papel 2020_azul_179). Evidência: 4 originais com ajuda → 3 de 4 variações certas sozinho no mesmo bloco. Regra de produto: questão oficial errada ou com ajuda → abre o kit → oferece o molde da família antes de seguir.
- **Banco de redações nota 1000 pra análise de padrão** (2026-09-26, ideia do usuário): extrair das cartilhas do INEP já baixadas (2019, 2022-2026, `docs/redacao_pesquisa/02_fontes/cartilhas/*.txt`) cada redação nota 1000 pra uma tabela (tema, ano, abertura/repertório da intro, as 2 causas, repertório de D1/D2, proposta: agente/ação/meio/finalidade/detalhamento, comentário do INEP). Uso: comparar padrões (quantas abrem com CF/88, tipo de causa material x imaterial) e, depois, calibrar o corretor por IA. Bom material de vídeo ("analisei todas as nota 1000").
- **Mais textos de redação 900+ (2026-09-26, pra depois)**: (1) experimento com o **Common Crawl** (índice de URLs de bilhões de páginas, aberto) procurando páginas de redação 900+ e puxando o HTML arquivado, sem acessar os sites; (2) **Wayback Machine** pra recuperar redações que saíram do ar; (3) **coleta com consentimento no app** ("mande sua redação + foto do espelho" em troca de uma análise contra o banco de notas 1000) — o único caminho pra milhares de textos 900+ legítimos; OCR da foto do espelho. Contexto: notas 1000 de 2018-2025 são só 272 e o banco já tem ~85%; o gargalo das 900+ é que quase ninguém publica o texto (privacidade), não a busca.
- **Painel de visualização do banco de redações e dos microdados** (2026-09-27, ideia do usuário na revisão do PR #23: "tem muita informação útil, seria interessante visualizar"): aberturas mais usadas, repertórios por ano (ex.: Mbembe surgindo em 2025), distribuição das notas e média por competência por faixa (microdados 2025), consenso das dicas (top 25 + contradições). PR separado do #23.

- **Treino de redação por chunking (27/09, ideia dele):** treinar uma parte da redação por vez (introdução → D1 → D2 → conclusão) com repetição curta em vários temas, como treino de inglês por blocos, até a parte ficar automática. No app: exercício "só a introdução" com tema sorteado, cronômetro curto e checklist da parte (recorte exato, causa do Estado, causa social do tema, repertório ligado à tese).
- **Ler as alternativas antes (27/09, padrão dele):** quando 3+ alternativas têm os mesmos algarismos e só muda a quantidade de zeros/expoente, o distrator é de unidade/conversão -> a decisão é contar zeros. Dica contextual no app pra questões de escala/unidade.
- **Corretor de redação por LLM "justo" (27/09, reforço dele):** a correção tem que imitar o corretor humano, não um revisor letra por letra. Nota 1000 tem erros que o humano não pega/não desconta, então um LLM que caça todo desvio fica mais duro que o INEP. Calibrar pelo banco de notas 1000 + comentários das cartilhas (o que é aceitável no conjunto), com 2 corretores e a regra de discrepância do INEP. Página de treino por partes já existe: https://claude.ai/artifact/P6B6NzZFQGVRuXwUufnM4F (introduções salvas no db do artifact).

---

## 6. Ideias de 2026-09-25 (diagnóstico de Matemática)

- **Sem vidas/corações, confirmado pelo usuário** (2026-09-25): o Duolingo inspira só a trilha. Reforça a 2.2: o erro abre o kit, não bloqueia.
- **Tempo por questão** (2026-09-25): pedido do usuário. `registrar_tentativa` já aceita `duracao_segundos`; falta a tela medir (início ao abrir, fim ao confirmar) e mostrar contra a referência de ~3 min/questão do ENEM. Evidência: no mesmo bloco, uma questão levou ~10 min (densidade) e uma variação 2 min.
- **"Não bateu? Relê as 5"** (2026-09-25): quando a resposta marcada é um distrator do tipo "ordem de grandeza" (×10, ÷10), o feedback manda reler as alternativas e refazer a conta, nunca ajustar o resultado. Evidência: 2 vezes em 2 dias o aluno chegou no número certo (93; 0,09) e mudou pra alternativa ×10 porque não viu a certa.
- **Molde de fator de escala: linha × área × volume** (2026-09-25): família que derrubou 3 questões reais (caixa-d'água/escala, docinhos esféricos, e as mesmas em agosto). Molde com números trocados (fator 2, 3, 10; esfera, cubo, maquete) e o desenho azulejo (×4) x dado (×8) como kit. Saiu sozinho em 2 min na 2ª variação.
- **Diagnóstico por padrão de desvio, não por matéria** (2026-09-25): em Matemática a base existia; o que derrubou foram 3 desvios repetidos (conferir alternativas, ler decimal, área x volume). O painel poderia mostrar "seus 3 desvios" com contagem, alimentado pelos `distratores` que o aluno escolhe.
- **Macetes de cálculo e de estudo no app** (2026-09-25, pedido do usuário): cards curtos de "conta de cabeça" e hábitos de prova, mostrados no ponto em que ajudam (no kit, ou no feedback quando o erro foi de conta). Já testados na sessão: n² de 11-19 = (n + unidade)·10 + unidade²; terminado em 5 = dezena·(dezena+1) e cola 25; ÷250 = ÷1000 ×4; multiplicar o "pequeno" e colar os zeros no fim (4,65×20 000); potência separando 400³ = 4³·100³; conferir letra × texto antes de marcar; resultado fora das alternativas = reler as 5 e refazer. Liga com "seus 3 desvios": o macete aparece quando o desvio correspondente aparece.

## 7. Ideias de 2026-10-03

- **Prova com variações:** o aluno refaz uma prova inteira (ex.: ENEM 2024) com cada questão + 3 variações (45 × 4 = 180 itens, ou 45 × 3 = 135 se trocar a original). Cuidados: parâmetros TRI só valem pra questão original (variação treina, não mede nota); variação gerada por IA precisa de revisão de gabarito. Começo pequeno: variações só das questões que o aluno errou.
- **"Pergunte ao canal" (RAG em transcrições):** a partir da coleta do YouTube-Commons (PR #26), busca semântica nas transcrições que devolve o trecho + link no minuto exato. No app: "vídeo que explica essa questão". Só vídeos com licença aberta ou com autorização do canal (baixar canal dos outros esbarra nos termos do YouTube).

**Correção (2026-10-03) — fonte do Radar:** os termos de uso da Gupy (gupy.io/termos-de-uso-recrutamento-e-selecao-candidatos) proíbem "agregar, copiar ou duplicar partes do Gupy Recrutamento e Seleção, incluindo oportunidades de trabalho expiradas". A "regra de fonte" acima (Gupy como fonte aberta) **não vale** pra um projeto público que acumula vagas. Antes da Fase 0: ler os termos de cada fonte candidata; opções a avaliar — boards com API pública feita pra isso (ex.: Greenhouse/Lever, conferir quais empresas-alvo usam), pedir autorização, ou coleta manual pequena só pra análise pessoal sem republicar. Pesquisa de concorrência em `Desktop/ideias/pesquisa_concorrencia_radar.md`.

## 8. Ideias de 2026-10-05

- **Cadernos visuais por conteúdo:** as páginas que nascem nas sessões de estudo (ex.: `docs/materiais/cadernos/caderno_organica.html`, química orgânica do zero com moléculas em zigue-zague desenhadas por código, etapas progressivas e exercícios) ficam guardadas em `docs/materiais/` pra servir a outros alunos. Depois: linkar no app pelo tópico da questão errada ("não sabe a base? abre o caderno"). Cuidado: revisar o conteúdo antes de publicar pra outros (feito durante a aula, pode ter atalho didático).

## 9. Ideias de 2026-10-06

- **Questão real dentro do caderno, e cadernos interativos:** a questão real do bloco entra no próprio caderno (imagem + enunciado + alternativas), em vez de só no chat. O aluno não precisa trocar de tela. Pros conteúdos que pedem movimento, o caderno vira interativo. Exemplo: em eletrodinâmica, um circuito em que se liga e desliga chave ou se troca resistor e a corrente muda na hora (série × paralelo). Mesma lógica pra gráfico (arrastar um ponto e ver a inclinação mudar) e vetores.
- **Treinos em formato de game (sinal de produto, 06/10):** o treino de nomes do caderno de orgânica (níveis pares → todas → digitar, errou volta em 2-3 rodadas, feedback na hora) levou o Gabriel de 6/10 a 19/20 digitando no mesmo dia. Ele disse que "tem futuro", e o amigo do beta deu feedback muito positivo. Candidato a recurso do app: um "game" por conteúdo (nomes, fórmulas, unidades), com o histórico salvo no banco em vez de no navegador. Caderno de combinatória (montar duplas clicando + tabela que pinta) é o 2º exemplo.
- **Macetes de conta por matéria + caderno de contas básicas (06/10):** cada caderno ganha um card "atalho de conta" do conteúdo (combinatória: cortar antes de multiplicar, ×11, ×9). E um caderno/game à parte pra treinar soma, subtração, multiplicação e macetes gerais (ex.: multiplicar de 11 a 19), com o mesmo formato de repetição com feedback na hora. Ele observou: tem matéria que pede visual/dinâmica, e tem matéria em que basta passar a fórmula e fazer repetir, sem poluir de informação.
- **Prioridade de produto (06/10, revista no mesmo dia):** com a entrada do amigo do beta como usuário, simplificar o app e priorizar qualidade na reta final. A trilha ainda não está madura pra usuários e fica de fora por enquanto. Perguntar a cada usuário o que quer e personalizar.

## Referência: MaTRIx / Chapéu do Mago (análise 09/10/2026)
O que eles têm e dá pra fazer no ENEM GI com os **parâmetros TRI oficiais do INEP que já estão no banco** (`tri_a`, `tri_b`, `tri_c`):
- **Mapa térmico dos erros:** grade dificuldade (fácil/média/difícil/desafiadora, por `tri_b`) × discriminação (fraco/moderado/forte, por `tri_a`), com perfis nomeados (“Obrigatória”, “Alavancagem”, “Filtro competitivo”…) e ganho médio de pontos por célula. Pago no site deles.
- **“Quanto cada erro custou”:** simulação TRI de +X pontos se tivesse acertado aquela questão. Pago lá.
- **“O que revisar agora”:** top 5 temas por prioridade a partir dos erros. Pago lá.
- **Tela da questão:** cronômetro de tempo gasto (pausa com aba em segundo plano), “marcar como dúvida” (amarelo no mapa), mapa das 90 com 4 estados, grifo em 5 cores + caneta + borracha, eliminar alternativa (✕), reportar erro (7 tipos), salvamento offline.
- **Por questão:** % de alunos em cada alternativa, inclusive entre os de alto desempenho.
- **Ao concluir:** aviso de quantas estão em branco (“em branco conta como erro”).
Diferencial possível: entregar de graça o que eles cobram (mapa térmico + custo do erro), já que o dado é público.
Preço (09/10/2026): MaTRIx+ só vem no pacote “Revisão Enem CdM”, R$ 147 à vista ou 12x R$ 14,70, acesso até 30/11/2026, garantia de 7 dias. Âncora de “R$ 991” sem venda avulsa visível. Diferenciais anunciados: TRI “calculada, não estimada” com parâmetros do INEP, % de marcação por alternativa (microdados), TRI Lab (chance de acerto por faixa de nota), matriz de 9 perfis, link com SISU (simulador “em breve”).

## 10. Automação pós-ENEM / Hack Brasil (25/10/2026)
Fazer de 16 a 30/11, em PRs pequenos, antes da entrega do Hack Brasil (30/11, trilha Educação). Ordem combinada:
1. **Alerta de erro (Sentry, plano grátis):** erro no app manda e-mail na hora. Cerca de 30 min. Entra na demo: "eu sei quando quebra".
2. **D4 virando pipeline:** em vez do botão de CSV, um GitHub Action exporta os dados anonimizados toda noite e o Tableau Public lê. Prova "Python + SQL + Tableau" das vagas de dados.
3. **Resumo semanal automático:** toda segunda, uma rotina agendada lê o /admin/ e manda quantos usaram, onde travaram e o NPS. Vira post de build in public.
4. **Triagem do botão "reportar" com IA:** a IA classifica o report (figura faltando, gabarito errado, explicação confusa) e abre uma issue no GitHub. Mantém o humano na decisão.

Fora por enquanto: chatbot tutor dentro do app e agente que corrige questão sozinho (custa API, erra conteúdo, derruba confiança, mesmo motivo da D6).

## Referência: heyclicky (análise 27/10/2026)
Assistente de IA pra Mac/Windows (Farza Majeed, ex-buildspace, YC Spring 2026): atalho → print da tela → pergunta por voz → ele **desenha em cima da tela** mostrando o caminho. Num vídeo, foi mostrado em cima de uma prova. O que vale levar pro ENEM GI, em ordem:
1. **"Travei" desenhado na própria questão:** o aluno toca em "travei" e a questão ganha marcações em etapas (grifa a pista, circula o dado, risca o distrator), sem dar o gabarito de cara. As anotações são feitas antes, por questão, no estilo dos cadernos visuais, e não por IA ao vivo (mesmo motivo de deixar o chatbot tutor de fora no §10).
2. **Pista antes da resposta:** primeiro aponta onde olhar, depois mostra a conta, e só no fim a alternativa. Cada nível aberto é registrado (dado pro "quanto de ajuda precisou").
3. **Só olha quando chamado:** argumento de privacidade pro B2B (escola).
Preço deles (27/10): grátis 25 conversas/mês, Pro US$ 20 (50% off pra estudante no 1º mês), Max US$ 100. Usar como referência de "limite por mês + desconto de estudante".

## Ideia: índice de aulas públicas por tema (27/10/2026, pós-15/11)
Lives longas de professores (ex.: Pedro Assad, biologia em 10h; canal de MT com live de 2 dias) têm muito conteúdo bom, mas ninguém acha o trecho certo. Ideia: **indexar** (tema do app → vídeo + minuto exato), sem copiar o conteúdo. O app manda o aluno pro trecho de 3 min que explica o erro dele, e o tráfego vai pro criador (abre porta pra parceria em vez de conflito).
- Nome técnico: extração/estruturação de conhecimento (transcrição → dados organizados por tema); no produto, é **curadoria + indexação**. Scale AI faz outra coisa: rotula dados pra treinar IA.
- Não fazer: republicar resumo/transcrição de aula de terceiro dentro do app (direito autoral; o resumo pessoal em docs/materiais é uso de estudo, não vai pro produto).
- Exemplo do formato: docs/materiais/extracao_live_bio_assad.md (só para estudo pessoal).

## Ideia: benefício ENEM pago por empresa, B2B2C (28/10/2026, pós-15/11)
A empresa paga e o funcionário ou a família usa, como no Wellhub. O dinheiro de quem pode pagar (escola particular, empresa) banca o aluno que usa de graça (modelo Duolingo).
- **Pacote "ENEM para a família":** vale pro **filho** do funcionário que vai fazer o ENEM e pro **próprio funcionário** que terminou o médio e nunca entrou na faculdade. Argumento pro RH: "você paga só a preparação, que é barata; a faculdade vem do Sisu (pública), do Prouni (bolsa) ou do FIES". Quem não terminou o médio passa antes pelo Encceja.
- **Ordem combinada:** aluno grátis (já existe), depois escola particular (prospecção do PR), depois empresa (só com 1-2 escolas usando, pra ter prova). Pais entram pelo relatório da escola, sem produto próprio. Governo fica fora (licitação lenta, exige empresa estruturada).
- **Produto:** uma plataforma, uma tela por tipo de cliente. Falta o conceito de "organização" (escola/empresa) ligando os bancos por pessoa (adr/0010).
- **Regra LGPD:** a empresa vê **só número agregado** ("40 pessoas, 300 h"), nunca nota individual, ainda mais de menor. A escola vê o individual, com consentimento em contrato.
- **Riscos:** o público dentro de cada empresa é pequeno (só quem tem filho de 15 a 18 anos, por isso o pacote inclui o funcionário); o orçamento de benefícios já está ocupado com saúde, alimentação e academia; adulto estuda diferente (pouco tempo, à noite, precisa revisar o básico; é a Persona 3).
- **Mom Test com RH (3 conversas):** "Algum funcionário já pediu ajuda pra entrar na faculdade? O que vocês fizeram?" · "Vocês já fizeram algo pela educação dos filhos dos funcionários?" · "Que benefício de educação vocês pagam hoje, e quanto?"

### Referências
- **Wellhub (ex-Gympass):** fundada em 2012 em SP (Cesar Carvalho, Vinicius Ferriani, João Thayro). Começou B2C (passe diário de academia) e virou B2B (benefício corporativo). Unicórnio em 2019 (SoftBank, US$ 300 mi); US$ 2,2 bi em 2021 e US$ 2,4 bi depois. Mudou a sede pra NY em 2018. Lição: **a virada de B2C pra B2B foi o que fez escalar.**
- **Guild (EUA):** a empresa paga a faculdade e os cursos dos funcionários (Walmart: o funcionário paga US$ 1/dia, ou US$ 365/ano, e o resto é da empresa). US$ 1 bi em 2019, US$ 3,75 bi em 2021, US$ 4,4 bi em 2022. Depois demitiu 172 pessoas em 2023 e 25% da equipe em 2024; no mercado secundário a estimativa caiu pra ~US$ 1,3 bi (fonte fraca). A fundadora, Rachel Romer Carlson, saiu depois de um AVC. Lição: **o modelo vende, mas crescer rápido demais custou duas rodadas de demissão e boa parte do valor.**
- Fontes: forbes.com.br (Cesar Carvalho, ago/2025), braziljournal.com (rodada de US$ 2,4 bi), techcrunch.com (Guild, 02/06/2021), en.wikipedia.org/wiki/Guild_Education.

## Ideia: "explique o que entendeu" em partes (28/10/2026, pós-15/11)
Explicar o texto inteiro de uma vez trava no começo (Gabriel, 28/10). Formato: 1 pergunta por elo da cadeia (problema → personagens → ...), resposta curta por voz, o app mostra só a palavra-âncora do próximo elo; no fim, uma explicação corrida juntando tudo. Escada: parte → cadeia com âncoras → cadeia sem âncoras.

# Personas do ENEM GI (rascunho 27/10/2026)

Base: 6.053 avaliações de 1-2 estrelas de 56 apps de ENEM/vestibular (Play Store + App Store), coletadas com `coletar_avaliacoes.py` e agrupadas com `agrupar_temas.py`. Os textos brutos ficam em `avaliacoes/` (fora do git).
Ficha no formato do vídeo "Empreender sem vender curso": idade, onde passa o dia, maior problema, o que já tentou, por que não deu certo. **Idade e rotina não aparecem nas avaliações: são hipótese até as conversas (Mom Test).**

## O que os alunos mais reclamam (contagem por palavra-chave, aproximada)
| Tema | % das avaliações | Onde mais aparece |
|---|---|---|
| App trava / dá erro / "não consigo" | 36% | Descomplica, Aprova Total, MEC ENEM, Vestibulare |
| Conteúdo pago / bloqueado / "gratuito é mentira" | 20% | Descomplica, Passei Direto, RevisApp, Aprovado |
| Login e conta | 16% | Descomplica, Curso Enem, Aprovado |
| Aula / vídeo | 13% | cursinhos |
| Correção de redação | 7% | Descomplica, apps de redação |
| Suporte não responde | 6% | Descomplica, Estudaqui, Aprovado |
| Atualização piorou / tirou recurso | 6% | Descomplica, Aprovado, Vestibulare |
| Cancelar / cobrança | 5% | Descomplica, Passei Direto |
| Anúncio | 4% | Aprovado, RevisApp, Prepara |
| Offline, gabarito errado, conteúdo raso, IA | 1% cada | poucos casos, mas com muitas curtidas |

## Persona 1 — Aluno(a) de escola pública sem dinheiro pra app
- **Idade / onde passa o dia (hipótese):** 16-19 anos, escola pública de manhã, celular Android simples, internet limitada.
- **Maior problema:** quer estudar de graça e o app trava no meio por paywall ou anúncio.
- **O que já tentou:** RevisApp, Trillo, Prepara, apps de simulado grátis.
- **Por que não deu certo:** "o conteúdo gratuito é muito limitado, pra estudantes como eu que não tem condições de pagar" (RevisApp, 142 curtidas); "dizia que é TOTALMENTE gratuito… ISSO É MENTIRA" (Trillo, 213); propaganda no meio do simulado (Prepara, 205).
- **O que isso pede do ENEM GI:** grátis de verdade no essencial, sem anúncio no meio da questão, funcionar com internet fraca.

## Persona 2 — Aluno(a) que pagou cursinho online
- **Idade / onde passa o dia (hipótese):** 17-22 anos, terminou ou está terminando o médio, família fez esforço pra pagar, mira curso concorrido (Medicina, Direito).
- **Maior problema:** pagou e o app não entrega: trava, desloga, não deixa baixar aula, não acha onde cancelar.
- **O que já tentou:** Descomplica, Aprova Total, Vestibulare, Estratégia.
- **Por que não deu certo:** "realizei o pagamento e não consigo ter acesso" (250 curtidas); "como eu cancelo meu plano mensal?" (83); correção de redação por IA: "tirei 800 no Enem e na plataforma tirei 680" (69); "erros no material e gabaritos" mesmo no plano mais caro (150).
- **O que isso pede do ENEM GI:** confiabilidade antes de recurso novo; gabarito conferido (o botão "reportar" já existe); não dar nota de redação por IA como se fosse oficial; cancelar em 1 toque, se um dia for pago.

## Persona 3 — Aluno(a) autodidata que se organiza sozinho(a)
- **Idade / onde passa o dia (hipótese):** 17-25 anos, estuda em casa ou trabalha, monta o próprio cronograma.
- **Maior problema:** o app de organização muda numa atualização e some o recurso ou o histórico que ele usava.
- **O que já tentou:** Aprovado, Estudaqui, Planejativo, Lampejo.
- **Por que não deu certo:** "depois da atualização de hoje… não dá mais pra selecionar os assuntos" (Planejativo, 92); filtros de simulado quebrados "às vésperas" e suporte que não resolve (Estuda.com, 53).
- **O que isso pede do ENEM GI:** histórico que nunca se perde; não tirar recurso sem avisar; registro em número (é o que o Gabriel já faz).

## Persona 4 — Aluno(a) de escola que contratou a plataforma (B2B/B2G)
Base: ~11,5 mil avaliações de 1-2 estrelas de 23 apps que escola ou governo contrata (`apps_b2b_lojas.csv`: Plurall, Geekie One, SAS, Bernoulli, Poliedro P+, Letrus, Árvore, Etapa, Escola Paraná, Escola RS, NetEscola GO, Jornada do Estudante…). Rodar `agrupar_temas.py b2`.
- **Diferença pro B2C:** quase ninguém reclama de preço (3%) nem de anúncio (0%). Reclama de **não conseguir entrar** (login 15%, senha da rede, código de acesso que não chega) e de **atividade/nota que não aparece** (9%).
- **Maior problema:** é obrigado a usar e o app falha justo na hora de entregar: "Só uso porque é obrigatório" (Escola RS, 206); "carregando infinitamente… eu não tenho computador" (Plurall, 294); "não consigo visualizar minhas notas" (Escola Paraná, 671).
- **Letrus (redação IA):** o app mexe no texto e o aluno perde nota: tira aspas e conta como cópia (57), tira o recuo do parágrafo, "comeu a conclusão da minha redação" (7); "redações em excesso, como se fôssemos robôs".
- **O que isso pede do ENEM GI, se for pra escola:** entrar sem fricção (código da turma, sem SMS nem e-mail institucional); funcionar no celular simples; nunca alterar o que o aluno escreveu; o professor ver o que o aluno fez sem o aluno precisar "entregar" nada.

## Persona 5 — Coordenador(a) de escola (quem compra no B2B)
Sem dado: as lojas mostram quem usa, não quem compra. Preencher com as conversas com escolas (lista do Google Maps Scraper em Vitória). Pista das avaliações: professor também sofre com acesso ("tenho tentado desde 2024 acessar", Elefante Letrado, 227) e com relatório que não abre (SAS, 180).

## Roteiro Mom Test (5 perguntas, sobre o passado)
1. Como você estudou pro ENEM na última semana? Me conta o último dia.
2. Que app, site ou canal você já usou pra estudar? Por que parou?
3. Você já pagou alguma coisa pra estudar (cursinho, app, apostila)? Quanto? Valeu?
4. Qual foi a última vez que você travou numa questão? O que fez depois?
5. O que você faz quando erra uma questão?

Sinal forte: perguntar quanto custa ou pedir acesso antes de o produto estar pronto. Elogio não conta.
Escola: "Como vocês acompanham hoje quem está mal em Matemática? O que já pagaram pra isso?"

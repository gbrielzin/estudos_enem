# Treino: código na mão (20-30 min/dia, depois do bloco de ENEM)

Objetivo: conseguir EXPLICAR o código do app sem IA. Travar é o dado: cada `# NÃO ENTENDI` vira lista de estudo.
Custo: zero token. Só pergunto à IA se passar de 15 min preso na mesma marca (pergunta curta, uma só).

## Material
- Função: `prova_por_dificuldade` em `core/db.py` (linha ~3306, Ctrl+P `db.py`, Ctrl+G `3306`)
- Teste dela: `core/test_corrigir_prova.py`, classe `TestProvaPorDificuldade`
- Rascunho: `docs/materiais/rascunho.py` (teste com dados inventados)

## Rodada 1 · Ler e explicar (10 min)
1. Leia a docstring em voz alta.
2. Leia a função em blocos: (a) busca as questões, (b) busca o tri_b, (c) ordena, (d) monta o resultado.
3. Para cada bloco responda em voz alta: o que entra? o que sai? por que existe?
4. Onde travar, escreva `# NÃO ENTENDI: <dúvida>` no rascunho (não no código do app) e siga em frente.

## Rodada 2 · Resolver as marcas (10 min)
1. Copie a parte que travou para `rascunho.py` com dados inventados.
2. Rode: `python docs/materiais/rascunho.py`. Use `print()` para ver o valor.
3. Mude um número, rode de novo, veja o que muda.
4. Doc oficial: pesquise `python sorted key` -> docs.python.org. Leia só a 1ª frase e o 1º exemplo, teste no rascunho.
5. Preso 15 min? Anote e deixe para amanhã, ou faça uma pergunta curta.

## Rodada 3 · Reescrever na mão (só quando 1 e 2 estiverem fáceis)
1. Escolha uma função pequena, copie para o rascunho, apague o corpo e escreva do zero.
2. Compare com a original. O teste do projeto corrige:
   `python -m pytest core/test_corrigir_prova.py -k PorDificuldade`

## Fechamento (2 min)
Uma linha por trava resolvida em `docs/diario_aprendizados.md` §6:
`não entendia X; descobri Y rodando Z`

## Palavras para pesquisar no código
`sorted key` · `lambda` · `enumerate start` · `list comprehension` · `dict(...)` · `with ... as conn` · `raise ValueError`

## Registro (preencha)
| Data | Rodada | Tempo (min) | Travei em | Resolvi como |
|------|--------|-------------|-----------|--------------|

## Anotações da Rodada 1 (18/10, `prova_por_dificuldade`, core/db.py:3306)
Minhas anotações originais, com a conferência:
- "Sempre quis saber pra que serve essa DEF": `def` define uma função (bloco com nome que se chama depois).
- "ano é inteiro, caderno e grande_area são strings, pensando em economizar bits": são dicas de tipo; só documentam, NÃO economizam espaço e o Python não as impõe. `-> list[dict]` = devolve lista de dicionários.
- "Usada em app_aberto.py linha 103": não achei; quem chama é `core/api.py:254` (a rota `/provas/por-dificuldade`). Conferir `api.py:252` e o `try/except` ao redor.
- "`_conectar()` está na linha 372": certo (`core/db.py:372`).
- "`.execute` roda SQL": certo.
- Esqueci o que fazem: `sorted` (ordena), `fetchall` (pega todas as linhas do SQL), `len` (conta itens). Testar no `rascunho.py`.
- "Não entendi boa parte dos comandos": é o dado do treino; viram a lista de estudo.

## Registro
| Data | Rodada | Tempo (min) | Travei em | Resolvi como |
|------|--------|-------------|-----------|--------------|
| 2026-10-18 | 1 | (não medi) | def, tipos, sorted/fetchall/len | achei _conectar (l.372) e que .execute roda SQL; falta api.py:252 |

---
name: ensinar
description: Ensina um assunto ao Gabriel em loop curto - sonda o que ele já sabe com perguntas de múltipla escolha, mostra o plano em diagrama e ensina um passo por vez com quiz. Use quando ele pedir /ensinar, "me ensina X", "quero aprender X" ou "treino de X" (assunto do ENEM, lógica do Problem Solving, inglês, conceito técnico).
---

# /ensinar — loop curto de aprendizagem

Versão mínima, inspirada no método "probe → plan → teach". O esforço dele vai para a matéria; a logística (ordem, material, conferir fato) é sua.

**Tamanho padrão: 15 a 20 minutos.** Se ele disser um tempo, respeite.

## 1. Sondar (máx. 5 perguntas)

- Use `AskUserQuestion` com perguntas de múltipla escolha, sempre com a opção "Não sei".
- Comece amplo e vá estreitando para achar **a borda**: o último ponto que ele acerta e o primeiro que erra.
- Se o assunto é do ENEM, prefira questões reais do banco (`core/enem.db`) ou no estilo ENEM.
- Não explique nada nesta fase. Só registre acerto, erro e "não sei".

## 2. Planejar (1 mensagem)

- Mostre o caminho como diagrama Mermaid curto (3 a 6 nós), começando **na borda** encontrada, não no começo do assunto.
- Uma linha por nó dizendo o que ele vai conseguir fazer depois daquele passo.
- Confira os fatos antes (fórmula, regra, dado). Se não tiver certeza, diga.

## 3. Ensinar (um passo por vez)

Para cada nó do plano:
1. **Um passo de raciocínio só**, curto, com um exemplo concreto. Siga o estilo da matéria (ver memória "estilo de ensino por matéria": combinatória/lógica = direto, receita + repetição).
2. **Quiz de 1 pergunta** com `AskUserQuestion` para provar que entendeu.
3. Acertou → próximo nó. Errou → explique de outro jeito (outro exemplo ou desenho) e pergunte de novo. Não avance com erro.

## 4. Fechar (2 min)

- Uma questão final que junte os passos.
- Resumo em 3 linhas: o que ele já sabia, o que aprendeu, o que fica para a próxima.
- Se for ENEM, lembre de registrar no `docs/registro_estudo.csv` como nas sessões de estudo.

## Regras

- Nunca despeje o assunto inteiro de uma vez. Um passo, uma pergunta.
- Se ele estiver cansado ou com pressa, encurte: 3 perguntas de sondagem e 2 nós.
- Não resolva prova, teste de seleção ou atividade avaliada por ele: o loop é para treinar **antes**, com questões parecidas.

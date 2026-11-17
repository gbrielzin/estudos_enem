# Auditoria de organização — 12/11/2026

Passei o projeto inteiro procurando lixo, arquivo solto, duplicado e doc que podia virar um só. Nesta rodada só fiz o que é 100% seguro e reversível (regras novas no `.gitignore` e apagar cache do Python). O resto ficou como proposta em `scripts/organizar_proposta.ps1`, pra eu rodar bloco por bloco **depois do ENEM** (ver "Ordem pra aplicar").

Base da contagem: 1.428 arquivos fora de `.git` e `mobile/node_modules`; 833 versionados; 228 linhas no `git status` (189 arquivos staged, 56 novos não rastreados) no momento da auditoria.

## O que já foi aplicado

| O quê | Arquivos | Espaço |
|---|---|---|
| Regras novas no fim do `.gitignore` (bloco "Auditoria de organização 2026-11-12") | `.ruff_cache/`, `.pytest_cache/`, `.mypy_cache/`, `*.py[cod]`, `*.pkl`, `*.bak`, `*.db.bak*`, `*.tmp`, `~$*` (trava do Word), `Thumbs.db`, `desktop.ini`, `.DS_Store`, `.claude/scheduled_tasks.lock`, `.env.*` (com `!.env.example`), `docs/registro_questoes.csv` | — |
| Cache do Python e do ruff apagado (nada disso era versionado, tudo se recria sozinho) | `core/__pycache__/` (39 .pyc, inclusive um de `coletar_videos.py`, módulo que nem existe mais), `core/inep_itens/__pycache__/`, `docs/pesquisa_mercado/__pycache__/`, `__pycache__/` vazio da raiz, `.ruff_cache/`, `core/.ruff_cache/` | ~1,34 MB |

Nada foi movido, juntado nem commitado. As mudanças staged continuam exatamente como estavam.

## Árvore atual (resumida)

```
ENEM_APP/                        1,1 GB no disco (622 MB são mobile/node_modules, 166 MB .git)
  rows.pkl                       645 KB, ignorado, ninguém usa
  .playwright-mcp/               4,3 MB de log do navegador automatizado
  adr/  .github/  .claude/  mobile/
  core/                          306 MB
    inep_ppl/                    235 MB de PDF (ignorado, fonte local)
    enunciados/                  21 MB, 397 PNG versionados
    inep_itens/  backups/ (18 .db, 16,7 MB)  gabaritos_reais/  explicacoes/  legal/
    scratch_enunciados_*.txt     25 relatórios de dry-run (1,8 MB)
    *.log  enem.db.bak_pre_import  vision_board/ (vazia)
    ~45 .py soltos (app, API, importadores, scripts de uma vez só, testes)
  docs/                          124 MB
    redacao_pesquisa/            100 MB (já no molde 01_regras…06_ferramentas)
    materiais/                   17 MB, 62 itens soltos no primeiro nível
    pesquisa_mercado/ marketing/ questoes/ arquitetura_questoes/ snowflake/ sqlserver/ powerbi/ (vazia)
    design_handoff_enem_gamificado/
    ~40 .md soltos na raiz de docs/
```

## Árvore proposta

```
docs/
  _estrutura_de_area.md  DEPLOY.md  git.md  dicionario_dados.md  modelo_por_tarefa.md
  filosofia.md  metodo_e_aprendizados.md  pesquisa_estrategia_de_prova.md      (ficam: muita referência)
  ideias_melhorias.md  fila_pesquisa.md  ferramentas.md                        (ficam: uso diário)
  registro_*.csv  diario_aprendizados.md ...                                   (pessoais, fora do git)
  historico/     REVISAO_PROJETO, SYSTEM_DEEP_DIVE, auditoria_projeto_2026-09-22, proximos_passos_2026-09-17
  dados_prova/   padroes_de_prova(+corpus), inep_parametros_itens, acertos_por_nota,
                 importacao_provas_2010_2018, plano_ampliar_banco..., qualidade_extracao_natureza, termos_essenciais_natureza
  negocio/       marketing/, pesquisa_mercado/, padroes_startups, pesquisa_fundadores_jovens_edtech,
                 concorrentes_escolas_b2b, pesquisa_produto_visual_regras_marketing
  questoes/      (o que já tem) + arquitetura/ (era arquitetura_questoes/) + questoes_sinteticas_repeticao.md
  bi/            snowflake/, sqlserver/
  materiais/     questoes_desenhadas/ (q1xx_*.html), cadernos/ (caderno_*.html), treino_0910/ (+ lote1 e acústica)
  redacao_pesquisa/  design_handoff_enem_gamificado/                            (sem mudança)
core/            sem mudança de estrutura agora (ver "Riscos")
```

## Achados

Status: **T** = commitado, **A** = staged por mim, **??** = novo não rastreado, **ign** = ignorado (só no disco).

### Lixo

| ID | Caminho | Tamanho | Status | Quem referencia | Ação |
|---|---|---|---|---|---|
| L1 | `rows.pkl` (raiz) | 645 KB | ign | ninguém | apagar |
| L2 | `.playwright-mcp/` (55 logs + snapshots, 3 vazios) | 4,3 MB | ign | ninguém | apagar |
| L3 | `core/scratch_enunciados_*.txt` (25) | 1,8 MB | ign | gerados por `extrair_enunciados_pdf.py` e `importar_enem_dev.py` sem `--aplicar` | apagar (se recriam) |
| L4 | `core/*.log` (3), `mobile/expo_web.log`, `mobile/.expo/dev/logs/` | 0,46 MB | ign | ninguém | apagar |
| L5 | `core/enem.db.bak_pre_import` | 946 KB | ign | ninguém | mover pra `core/backups/` |
| L6 | `core/backups/enem_20260826_091729.db` e `enem_20260908_130420.db` | 1,1 MB | ign | — | apagar: idênticos (hash) a `..._083346.db` e `..._121913.db` |
| L6b | `core/backups/` além dos 5 mais novos | +5,8 MB | ign | — | opcional; `backup_db.py` nunca apaga backup antigo (18 arquivos desde 26/08) |
| L7 | `core/vision_board/`, `docs/powerbi/` | 0 | — | — | apagar pastas vazias |

### Arquivo pessoal / que não devia ir pro git

| ID | Caminho | Status | Ação |
|---|---|---|---|
| P1 | `docs/registro_questoes.csv` (24 KB, meus tempos por questão) | **A (staged!)** | `git rm --cached` antes do próximo commit. O `.gitignore` já ganhou a regra, mas regra não tira o que já está staged. |
| P2 | `docs/materiais/vision_board/` (`wang.jpg`, `papel_de_parede.png`...) | A | decidir: `core/vision_board/` era ignorado como pessoal; essa cópia entrou staged |
| P3 | `docs/materiais/extracao_live_bio_assad.md`, `regras_lc.md` | A | resumo de live de terceiro; os PDFs do Assaad ficam fora do git, conferir se o resumo pode ir |
| ok | `docs/registro_estudo.csv`, `diario_aprendizados.md`, `linkedin_projeto.md`, `plano_faculdade_2027.md`, `.env`, `core/enem.db` | ign | já cobertos pelo `.gitignore` |

### Duplicados e caminhos quebrados

| ID | O quê | Tamanho | Status | Ação |
|---|---|---|---|---|
| D1 | `materiais/lote1_desenhado/img/` (8 PNG) e `materiais/q101_acustica/img/q101.png` = mesmos bytes de `materiais/treino_0910/img/` | 2,0 MB | A | mover as 2 páginas pra `treino_0910/` (o caminho `img/qNNN.png` continua valendo) e apagar as cópias |
| D2 | `materiais/lista_organica_1.html` aponta 6 imagens com `file:///C:/Users/WIN/...` | — | A | trocar por `../../core/enunciados/` (abre em qualquer PC e no GitHub) |
| D3 | `materiais/portoes_img/` (30 PNG) = cópias exatas de `core/enunciados/` feitas por `gerar_portoes.py` (`shutil.copy2`) | 1,75 MB | ?? | mudar o gerador pra apontar `../../core/enunciados/` e apagar a pasta; até lá não commitar |
| D4 | `materiais/treino_geometria_1110/` (5 PNG) — a página usa as imagens em base64, não aponta pra pasta | 0,7 MB | A | decidir: apagar ou guardar como fonte |
| D5 | `materiais/padroes_alternativas.py` lê CSV por caminho absoluto `C:\Users\WIN\...` | — | A | trocar por caminho relativo à raiz (como `listas_lc_ch.py` faz) |
| D6 | `docs/design_handoff_enem_gamificado/streamlit/enem_theme.py` x `core/enem_theme.py` | — | T | não é duplicado exato: é a versão do handoff; manter como referência |
| ok | `mobile/assets/images/expo-logo.png` = `splash-icon.png` | 3 KB | T | template do Expo, deixar |

### Soltos / nome inconsistente

| ID | O quê | Ação |
|---|---|---|
| M1-M5 | ~20 .md soltos na raiz de `docs/` sobre 4 assuntos diferentes (histórico do projeto, dados de prova, negócio, BI) | mover por assunto (ver árvore proposta; o script troca as referências com caminho completo e lista as que só citam o nome) |
| M6 | 62 itens no primeiro nível de `docs/materiais/` | agrupar só as páginas autocontidas: 8 `q1xx_*.html` → `questoes_desenhadas/`, 5 `caderno_*.html` → `cadernos/` |
| N1 | Maiúsculas misturadas: `DEPLOY.md`, `REVISAO_PROJETO.md`, `SYSTEM_DEEP_DIVE.md` x resto em snake_case | deixar `DEPLOY.md` (convenção, 10 refs); os outros dois vão pra `historico/` |
| N2 | `docs/questoes/*.docx` com espaço, acento e colchete no nome; `arquitetura-trilha.docx` com hífen | não renomear agora: `core/db.py` e `mobile/src` citam o nome exato |
| N3 | `core/admin_uso.html` x `core/uso_admin.py` (ordem invertida) | renomear junto com `api.py:466` depois do ENEM |
| N4 | Datas no nome em 4 formatos (`2026-09-17`, `0910`, `1110`, `16a19`) | padrão daqui pra frente: `AAAA-MM-DD` |
| N5 | `core/` mistura app, API, importadores, scripts de uma vez só (`classificar_2024.py`, `corrigir_proxima_revisao.py`, `importar_corpus_antigo.py`, `popular_banco_pratica_natureza.py` 125 KB) e coletores de redação | ver Riscos: todos fazem `import db`, mover quebra import |

### Juntar (manual, não está no script)

| ID | Arquivos | Por quê |
|---|---|---|
| J1 | `docs/termos_essenciais_natureza.md` + `docs/materiais/glossario_cn.md` | mesmo assunto (termos de CN por frequência no corpus), amostras diferentes; virar um glossário com as duas contagens |
| J2 | `docs/padroes_de_prova.md` + `docs/padroes_de_prova_corpus.md` | o segundo se apresenta como "estende o primeiro"; um arquivo com duas seções |
| J3 | `docs/importacao_provas_2010_2018.md` + `docs/plano_ampliar_banco_provas_antigas_e_ppl.md` | plano e execução da mesma importação |
| J4 | `materiais/listas_lc_ch.md` + `listas_lc_ch_dias.md` + `listas_focadas.md` | regras + listas do mesmo período; no mínimo pasta `materiais/listas/` (cuidado: `listas_lc_ch.py` escreve `listas_lc_ch_dias.md` por caminho fixo) |
| J5 | `core/theme.css` + `core/enem_theme.py` + `core/ui_theme.py` | três camadas de tema carregadas pelo `cartao_resposta.py`; refatorar depois do ENEM |
| J6 | 5 scripts de `docs/materiais/` (`gerar_portoes`, `listas_lc_ch`, `modelo_erros_mt`, `padroes_alternativas`, `ranking_tri`) | todos leem `itens_ligados_ao_corpus.csv` cada um do seu jeito; um carregador comum resolve D5 junto |
| — | `REVISAO_PROJETO.md` + `SYSTEM_DEEP_DIVE.md` | **não juntar**: os dois já se marcam como histórico; só vão pra `historico/` |

## Quanto espaço libera

| | Espaço |
|---|---|
| Já liberado (caches) | 1,34 MB |
| Bloco L do script (lixo local) | ~8,4 MB (+5,8 MB se rodar o L6b opcional) |
| Bloco D (duplicados que sairiam do repositório) | ~2,0 MB staged (D1) + 1,75 MB não rastreado (D3) + 0,7 MB (D4, se decidir apagar) |
| Fora do escopo, mas é o que pesa de verdade | `core/inep_ppl/` 235 MB e `redacao_pesquisa/03_dados/banco_1000/` 78 MB (ignorados, fonte local); `mobile/node_modules` 622 MB (`npm install` recria); `.git` 166 MB |

## Riscos

1. **`docs/registro_questoes.csv` está staged.** Se eu commitar a branch como está, meu registro pessoal vai pro GitHub. Rodar o P1 (ou `git rm --cached docs/registro_questoes.csv`) antes de qualquer commit.
2. Mover doc quebra link relativo e comentário que cita só o nome do arquivo. O script troca todo caminho completo (`docs/X.md`) e lista em amarelo ("REVISAR A MÃO") o que só cita o nome, como `test_db.py` citando `SYSTEM_DEEP_DIVE.md`.
3. Minhas anotações de contexto e as skills de `.claude/skills/` apontam para `docs/ideias_melhorias.md`, `docs/ferramentas.md`, `docs/pesquisa_estrategia_de_prova.md`, `docs/registro_*.csv`, `docs/materiais/`. Por isso esses ficam onde estão.
4. Os `.py` de `core/` fazem `import db` pelo diretório; mover script de uma vez só pra subpasta quebra o import. Fica pra depois do ENEM, com `sys.path` ou virando pacote.
5. Os `.py` de `docs/materiais/` calculam a raiz por `__file__` (`parents[2]`) e escrevem em caminhos fixos; o script não move nenhum deles.
6. O M4 troca a referência dentro de `docs/design_handoff_enem_gamificado/reference/App ENEM.dc.html` (export do design). É só texto, mas se preferir o handoff intocado, desfazer esse arquivo com `git checkout --` depois do M.
7. Rodar o script com mudança pendente misturaria tudo num commit só: ele se recusa a aplicar com a árvore suja.

## Ordem pra aplicar

1. **Agora, antes de qualquer commit desta branch:** P1 (tirar `registro_questoes.csv` do índice). Decidir P2 (vision board).
2. **Depois do ENEM (16/11 em diante)**, com a branch atual já commitada/mergeada:
   1. `-Blocos L` — só disco, zero risco pro repositório.
   2. `-Blocos D` — confere hash antes de apagar; abrir `treino_0910/lote1_desenhado.html` e `lista_organica_1.html` no navegador pra conferir.
   3. `-Blocos M` — commit separado; rodar `cd core; python -m unittest discover -p "test_*.py"` e o `ruff`; revisar a lista amarela.
   4. D3 e D5 (mexem em código de gerador), depois J1-J6, um PR pequeno por item.
3. Simular primeiro sempre: `powershell -ExecutionPolicy Bypass -File scripts\organizar_proposta.ps1` (sem `-Aplicar` não muda nada).

---

## Aplicado em 17/11/2026 (pós-ENEM)

Rodei os blocos L, D e M do script (o P1 já tinha sido feito antes) e tomei as decisões que estavam em aberto. Cada linha diz o que saiu, por quê e onde recuperar.

| Decisão | Por quê | Onde ficou / como recuperar |
|---|---|---|
| Commit de todo o pendente antes da limpeza (`c973f27`) | O script só roda com a árvore limpa; cada bloco virou um commit separado | — |
| **P2:** vision board pessoal saiu do git | Fotos pessoais, mesma regra do `core/vision_board/` | `Desktop/ENEM_arquivo_2026/materiais/vision_board/` |
| Material de estudo do ENEM saiu do repositório: `estudo_citologia_bloco1-4`, `plano_50_dias_v1`, `sessao_estudo_chat`, `proposta_topicos_biologia`, `core/inep_ppl/` (PDFs PPL, 225 MB) | A prova passou; era dado pessoal ou fonte local, nada disso era versionado | `Desktop/ENEM_arquivo_2026/` (docs/, core/, materiais/). A skill `/estudo` ainda lê `docs/sessao_estudo_chat.md`: se voltar a usar, trazer o arquivo de volta |
| `docs/redacao_pesquisa/04_treinos/` no `.gitignore` | Tem meus textos e nota real; mesma regra do `registro_estudo.csv` | Continua no disco |
| **L:** apagados `rows.pkl`, `.playwright-mcp/`, 25 `scratch_enunciados_*.txt`, 3 `.log`, 2 backups idênticos, `docs/powerbi/` (só pastas vazias); `enem.db.bak_pre_import` foi pra `core/backups/` | Lixo regenerável, nada versionado | Os scripts recriam. Os 16 backups antigos do banco **não** foram apagados (L6b continua opcional) |
| **D1-D4:** imagens duplicadas fora; `gerar_portoes.py` aponta pra `core/enunciados/` em vez de copiar 27 PNGs; `lista_organica_1.html` sem `file:///C:/...`; `treino_geometria_1110/` apagada (a página já usa base64); `2021_azul_172_original_torta.png` apagada (versão torta de uma imagem já corrigida) | Cópia byte a byte (hash conferido) | Commit `d62e720` |
| **App Streamlit removido**: `cartao_resposta.py`, `ui_theme.py`, `enem_theme.py`, `theme.css`, `triagem.py`, `core/.streamlit/`, `streamlit` do `requirements.txt`; parte do Streamlit Cloud saiu do `DEPLOY.md` | Gatilho do ADR-0007 aconteceu: o app de verdade é API + Expo (Railway) | Commit `cfa40ba`; antes dele, `git show d62e720:core/<arquivo>`. Perda: triagem manual de matéria não tem tela na API (ver ADR-0007, "Atualização 2026-11-17") |
| **Scripts de uma vez só apagados**: `classificar_2024`, `corrigir_proxima_revisao`, `popular_banco_pratica_natureza`, `importar_corpus_antigo`, `copiar_enunciado_entre_cadernos` | Já rodaram, hardcodam números de uma falha específica | `git show d62e720:core/<nome>.py` |
| **M:** docs soltos agrupados em `docs/historico/`, `docs/dados_prova/`, `docs/negocio/`, `docs/bi/`, `docs/questoes/arquitetura/`; `materiais/questoes_desenhadas/` e `materiais/cadernos/`; `prompt_extracao_gabarito.md` e `prompt_banco_pratica.md` (só o Streamlit exibia) foram de `core/` pra `docs/historico/` | 20 `.md` soltos sobre 4 assuntos diferentes | Commit `97dfaf8`. Referências com caminho completo foram trocadas (código só em comentário); menções só pelo nome em docs históricos ficaram como estavam |

Conferido depois de cada bloco: `ruff check . --select F,E9` limpo e 248 testes passando em `core/`.

**Continua em aberto:** J1-J6 (juntar textos, exige ler e decidir), N3 (`admin_uso.html` × `uso_admin.py`), L6b (backups antigos), P3 (resumo da live do Assaad no git), e os parágrafos históricos do `core/CLAUDE.md` que ainda citam `cartao_resposta.py` (o topo do arquivo já avisa que ele saiu).

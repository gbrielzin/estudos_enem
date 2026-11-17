# organizar_proposta.ps1 -- proposta de organização das pastas (auditoria de 12/11/2026)
#
# Relatório completo: docs/auditoria_organizacao_2026-11-12.md (os IDs L1, D1, M1... são os mesmos de lá).
#
# COMO USAR (de dentro da raiz do repo, no PowerShell):
#   1. Commitar ou guardar (git stash) tudo o que estiver pendente. O script se recusa a rodar
#      com a árvore suja, pra nenhum move se misturar com trabalho em andamento.
#   2. Simular (não muda nada, só mostra o que faria):
#        powershell -ExecutionPolicy Bypass -File scripts\organizar_proposta.ps1
#   3. Aplicar de verdade, um bloco por vez:
#        powershell -ExecutionPolicy Bypass -File scripts\organizar_proposta.ps1 -Aplicar -Blocos L
#        powershell -ExecutionPolicy Bypass -File scripts\organizar_proposta.ps1 -Aplicar -Blocos P,D
#        powershell -ExecutionPolicy Bypass -File scripts\organizar_proposta.ps1 -Aplicar -Blocos M
#   4. Conferir: git status, rodar os testes (cd core; python -m unittest discover -p "test_*.py"),
#      abrir 2-3 páginas de docs/materiais no navegador. Commit separado por bloco.
#
# Blocos:
#   L = lixo local (arquivos ignorados pelo git, só disco)     -> nada muda no repositório
#   P = arquivo pessoal que está staged                          -> tira do índice, mantém no disco
#   D = duplicados e caminhos absolutos em docs/materiais        -> muda arquivos versionados
#   M = moves de docs para pastas por assunto + troca de refs    -> muda arquivos versionados
#   Os "juntar" (J1..J6) NÃO estão aqui: juntar texto exige ler e decidir, ficam no relatório.

param(
    [switch]$Aplicar,
    [string[]]$Blocos = @('L', 'P', 'D', 'M'),
    [switch]$Forcar   # roda mesmo com árvore suja (não recomendado)
)

$ErrorActionPreference = 'Stop'
$Raiz = (git rev-parse --show-toplevel).Trim()
Set-Location $Raiz
$Utf8SemBom = New-Object System.Text.UTF8Encoding($false)

function Passo([string]$id, [string]$texto) {
    $modo = if ($Aplicar) { 'APLICANDO' } else { 'SIMULACAO' }
    Write-Host ""
    Write-Host "[$modo] $id - $texto" -ForegroundColor Cyan
}

function Versionado([string]$caminho) {
    # true se o arquivo está no índice do git (commitado ou staged)
    # (sem --error-unmatch: no PowerShell 5.1 o stderr do git vira erro fatal com ErrorActionPreference=Stop)
    return [bool](git ls-files -- $caminho)
}

function Apagar([string]$caminho) {
    if (-not (Test-Path -LiteralPath $caminho)) { Write-Host "   (não existe) $caminho"; return }
    Write-Host "   apagar $caminho"
    if ($Aplicar) { Remove-Item -LiteralPath $caminho -Recurse -Force -Confirm:$false }
}

function Mover([string]$de, [string]$para) {
    if (-not (Test-Path -LiteralPath $de)) { Write-Host "   (não existe) $de"; return }
    $pai = Split-Path -Parent $para
    Write-Host "   mover $de -> $para"
    if (-not $Aplicar) { return }
    if ($pai -and -not (Test-Path -LiteralPath $pai)) { New-Item -ItemType Directory -Force -Path $pai | Out-Null }
    if (Versionado $de) { git mv -- $de $para } else { Move-Item -LiteralPath $de -Destination $para }
}

function TrocarRef([string]$velho, [string]$novo) {
    # Troca o caminho em TODOS os arquivos de texto do repo (versionados + novos não ignorados):
    # .md, .py, .ts/.tsx, .html, .gitignore, Dockerfile, skills... Mostra quais arquivos mudam.
    $arquivos = git grep --untracked -l -F -- $velho 2>$null
    if (-not $arquivos) { Write-Host "   (nenhuma referência a '$velho')"; return }
    foreach ($a in $arquivos) {
        if ($a -like 'scripts/organizar_proposta.ps1' -or $a -like 'docs/auditoria_organizacao_*') { continue }
        Write-Host "   ref: $a  ('$velho' -> '$novo')"
        if ($Aplicar) {
            $caminho = Join-Path $Raiz $a
            $texto = [System.IO.File]::ReadAllText($caminho, $Utf8SemBom)
            [System.IO.File]::WriteAllText($caminho, $texto.Replace($velho, $novo), $Utf8SemBom)
        }
    }
}

function RefsSoltas([string]$nome) {
    # Referências só pelo nome (link relativo, comentário) que o TrocarRef não pega: revisar à mão.
    $achados = git grep --untracked -n -F -- $nome 2>$null | Where-Object { $_ -notmatch 'organizar_proposta|auditoria_organizacao_' }
    foreach ($l in $achados) { Write-Host "   REVISAR A MÃO: $l" -ForegroundColor Yellow }
}

function MesmoConteudo([string]$a, [string]$b) {
    if (-not ((Test-Path -LiteralPath $a) -and (Test-Path -LiteralPath $b))) { return $false }
    return ((Get-FileHash -LiteralPath $a -Algorithm SHA256).Hash -eq (Get-FileHash -LiteralPath $b -Algorithm SHA256).Hash)
}

# ---------------------------------------------------------------- pré-condição
$sujo = git status --porcelain
if ($sujo -and -not $Forcar -and $Aplicar) {
    Write-Host "Árvore com mudanças pendentes ($(@($sujo).Count) linhas). Commita ou faz stash antes (ou -Forcar)." -ForegroundColor Red
    exit 1
}

# ================================================================ L: lixo local
if ($Blocos -contains 'L') {
    Passo 'L1' 'rows.pkl na raiz (645 KB, ignorado, nenhum arquivo referencia; sobra de análise de setembro)'
    Apagar 'rows.pkl'

    Passo 'L2' '.playwright-mcp/ (4,3 MB de logs/snapshots do navegador automatizado)'
    Apagar '.playwright-mcp'

    Passo 'L3' 'core/scratch_enunciados_*.txt (25 arquivos, 1,8 MB; relatórios de dry-run que extrair_enunciados_pdf.py e importar_enem_dev.py recriam)'
    Get-ChildItem -Path core -Filter 'scratch_enunciados_*.txt' -ErrorAction SilentlyContinue | ForEach-Object { Apagar ("core/" + $_.Name) }

    Passo 'L4' 'logs soltos (core/*.log, mobile/expo_web.log, mobile/.expo/dev/logs)'
    Get-ChildItem -Path core -Filter '*.log' -ErrorAction SilentlyContinue | ForEach-Object { Apagar ("core/" + $_.Name) }
    Apagar 'mobile/expo_web.log'
    Apagar 'mobile/.expo/dev/logs'

    Passo 'L5' 'core/enem.db.bak_pre_import (946 KB) -> junto dos outros backups (não apaga)'
    Mover 'core/enem.db.bak_pre_import' 'core/backups/enem_pre_import.db.bak'

    Passo 'L6' 'core/backups: 2 backups idênticos byte a byte a outro (confere hash antes de apagar)'
    if (MesmoConteudo 'core/backups/enem_20260826_083346.db' 'core/backups/enem_20260826_091729.db') { Apagar 'core/backups/enem_20260826_091729.db' }
    if (MesmoConteudo 'core/backups/enem_20260908_121913.db' 'core/backups/enem_20260908_130420.db') { Apagar 'core/backups/enem_20260908_130420.db' }

    # L6b (OPCIONAL, descomentar se quiser): manter só os 5 backups mais novos (~7 MB a menos).
    # Antes, garanta que core/enem.db está bom (abrir o app) -- backup velho é o último recurso.
    # Get-ChildItem core/backups -Filter 'enem_2026*.db' | Sort-Object Name -Descending | Select-Object -Skip 5 |
    #     ForEach-Object { Apagar ("core/backups/" + $_.Name) }

    Passo 'L7' 'pastas vazias (core/vision_board, docs/powerbi)'
    foreach ($p in @('core/vision_board', 'docs/powerbi')) {
        if ((Test-Path $p) -and -not (Get-ChildItem -Path $p -Recurse -File)) { Apagar $p }
    }
}

# ================================================================ P: pessoal staged
if ($Blocos -contains 'P') {
    Passo 'P1' 'docs/registro_questoes.csv está STAGED (git add) -- é registro pessoal de estudo; sai do índice, fica no disco'
    if (Versionado 'docs/registro_questoes.csv') {
        Write-Host '   git rm --cached docs/registro_questoes.csv'
        if ($Aplicar) { git rm --cached -q -- 'docs/registro_questoes.csv' }
    }
    # .gitignore já tem a regra (adicionada na auditoria), então não volta a entrar com git add .

    # P2 (DECIDIR): docs/materiais/vision_board/ (wang.jpg, papel_de_parede.png...) está staged.
    # Se for pessoal, como core/vision_board/ era, descomente:
    # Passo 'P2' 'vision board pessoal sai do índice'
    # if ($Aplicar) { git rm -r --cached -q -- 'docs/materiais/vision_board' }
    # e acrescente 'docs/materiais/vision_board/' no .gitignore.
}

# ================================================================ D: duplicados
if ($Blocos -contains 'D') {
    Passo 'D1' 'treino_0910/img já tem as mesmas imagens de lote1_desenhado/img (8) e q101_acustica/img (1): as duas páginas vão pra treino_0910/ e as cópias somem (~2 MB)'
    # As páginas usam caminho relativo "img/qNNN.png"; dentro de treino_0910/ esse caminho continua valendo.
    $ok = $true
    foreach ($f in (Get-ChildItem docs/materiais/lote1_desenhado/img -File -ErrorAction SilentlyContinue)) {
        if (-not (MesmoConteudo $f.FullName ("docs/materiais/treino_0910/img/" + $f.Name))) { $ok = $false; Write-Host "   DIFERENTE: $($f.Name)" -ForegroundColor Red }
    }
    if (-not (MesmoConteudo 'docs/materiais/q101_acustica/img/q101.png' 'docs/materiais/treino_0910/img/q101.png')) { $ok = $false; Write-Host '   DIFERENTE: q101.png' -ForegroundColor Red }
    if ($ok) {
        Mover 'docs/materiais/lote1_desenhado/lote1_desenhado.html' 'docs/materiais/treino_0910/lote1_desenhado.html'
        Mover 'docs/materiais/q101_acustica/acustica_101.html' 'docs/materiais/treino_0910/acustica_101.html'
        if ($Aplicar) { git rm -r -q -- docs/materiais/lote1_desenhado/img docs/materiais/q101_acustica/img } else { Write-Host '   git rm -r lote1_desenhado/img q101_acustica/img' }
        TrocarRef 'lote1_desenhado/lote1_desenhado.html' 'treino_0910/lote1_desenhado.html'
        TrocarRef 'q101_acustica/acustica_101.html' 'treino_0910/acustica_101.html'
    } else { Write-Host '   D1 pulado: imagens não batem, revisar à mão' -ForegroundColor Red }

    Passo 'D2' 'lista_organica_1.html aponta imagem com caminho absoluto file:///C:/Users/WIN/... (quebra em qualquer outro PC e no GitHub)'
    $pag = 'docs/materiais/lista_organica_1.html'
    if (Test-Path $pag) {
        Write-Host "   $pag : 'file:///C:/Users/WIN/Desktop/ENEM_APP/core/enunciados/' -> '../../core/enunciados/'"
        if ($Aplicar) {
            $t = [System.IO.File]::ReadAllText((Join-Path $Raiz $pag), $Utf8SemBom)
            [System.IO.File]::WriteAllText((Join-Path $Raiz $pag), $t.Replace('file:///C:/Users/WIN/Desktop/ENEM_APP/core/enunciados/', '../../core/enunciados/'), $Utf8SemBom)
        }
    }

    # D3 (MANUAL, código): docs/materiais/portoes_img/ (30 PNGs, 1,75 MB, não versionados) são cópias exatas
    # de core/enunciados/ feitas por gerar_portoes.py (linha ~154, shutil.copy2). Trocar por
    # img_rel = "../../core/enunciados/" + nome e apagar a pasta. Até lá, NÃO commitar portoes_img/.

    # D4 (DECIDIR): docs/materiais/treino_geometria_1110/*.png (5 PNGs, 0,7 MB, staged) -- a página
    # treino_geometria_1110.html usa as imagens embutidas em base64 e não aponta pra essa pasta.
    # Se não for fonte que quero guardar:
    # if ($Aplicar) { git rm -r -q -- docs/materiais/treino_geometria_1110 }
}

# ================================================================ M: moves por assunto
if ($Blocos -contains 'M') {
    Passo 'M1' 'docs/historico/: retratos antigos do projeto (2 já marcados "documento histórico, desatualizado")'
    foreach ($n in @('REVISAO_PROJETO.md', 'SYSTEM_DEEP_DIVE.md', 'auditoria_projeto_2026-09-22.md', 'proximos_passos_e_diferencial_2026-09-17.md')) {
        Mover "docs/$n" "docs/historico/$n"
        TrocarRef "docs/$n" "docs/historico/$n"
        RefsSoltas $n
    }

    Passo 'M2' 'docs/dados_prova/: tudo que é análise do corpus/INEP (padrões, TRI, importação de provas)'
    foreach ($n in @('padroes_de_prova.md', 'padroes_de_prova_corpus.md', 'inep_parametros_itens.md', 'acertos_por_nota.md',
                     'importacao_provas_2010_2018.md', 'plano_ampliar_banco_provas_antigas_e_ppl.md',
                     'qualidade_extracao_natureza.md', 'termos_essenciais_natureza.md')) {
        Mover "docs/$n" "docs/dados_prova/$n"
        TrocarRef "docs/$n" "docs/dados_prova/$n"
        RefsSoltas $n
    }
    # pesquisa_estrategia_de_prova.md FICA em docs/: tem 9 referências (core/db.py, app mobile) e está na memória.

    Passo 'M3' 'docs/negocio/: mercado, concorrentes, marketing, startups'
    Mover 'docs/marketing' 'docs/negocio/marketing'
    TrocarRef 'docs/marketing/' 'docs/negocio/marketing/'
    Mover 'docs/pesquisa_mercado' 'docs/negocio/pesquisa_mercado'
    TrocarRef 'docs/pesquisa_mercado/' 'docs/negocio/pesquisa_mercado/'   # inclui a linha do .gitignore (avaliacoes/)
    foreach ($n in @('padroes_startups.md', 'pesquisa_fundadores_jovens_edtech.md', 'concorrentes_escolas_b2b.md', 'pesquisa_produto_visual_regras_marketing.md')) {
        Mover "docs/$n" "docs/negocio/$n"
        TrocarRef "docs/$n" "docs/negocio/$n"
        RefsSoltas $n
    }
    # marketing/README.md aponta "../pesquisa_produto_visual_regras_marketing.md": continua certo, os dois vão juntos.

    Passo 'M4' 'docs/questoes/: arquitetura da trilha e questões sintéticas junto do resto de questões'
    Mover 'docs/arquitetura_questoes' 'docs/questoes/arquitetura'
    TrocarRef 'docs/arquitetura_questoes/' 'docs/questoes/arquitetura/'   # core/api.py, core/db.py, mobile/src (só comentários)
    Mover 'docs/questoes_sinteticas_repeticao.md' 'docs/questoes/questoes_sinteticas_repeticao.md'
    TrocarRef 'docs/questoes_sinteticas_repeticao.md' 'docs/questoes/questoes_sinteticas_repeticao.md'
    RefsSoltas 'questoes_sinteticas_repeticao.md'

    Passo 'M5' 'docs/bi/: os dois bancos de BI (Snowflake e SQL Server) lado a lado'
    Mover 'docs/snowflake' 'docs/bi/snowflake'
    Mover 'docs/sqlserver' 'docs/bi/sqlserver'
    TrocarRef 'docs/snowflake/' 'docs/bi/snowflake/'
    TrocarRef 'docs/sqlserver/' 'docs/bi/sqlserver/'
    # snowflake/README.md usa "../sqlserver/": continua certo.

    Passo 'M6' 'docs/materiais/: páginas soltas agrupadas (só as autocontidas, sem imagem por caminho relativo)'
    foreach ($n in @('q102_arena.html', 'q107_nitrosos.html', 'q141_pedagio.html', 'q143_lucro.html', 'q149_cilindro_cubo.html',
                     'q151_fator_area.html', 'q153_coroa_circular.html', 'q170_logaritmo.html')) {
        Mover "docs/materiais/$n" "docs/materiais/questoes_desenhadas/$n"
        TrocarRef "materiais/$n" "materiais/questoes_desenhadas/$n"
    }
    foreach ($n in @('caderno_combinatoria.html', 'caderno_eletrodinamica.html', 'caderno_equilibrio.html', 'caderno_organica.html', 'caderno_probabilidade.html')) {
        Mover "docs/materiais/$n" "docs/materiais/cadernos/$n"
        TrocarRef "materiais/$n" "materiais/cadernos/$n"
    }
    # Os .py de docs/materiais (gerar_portoes, listas_lc_ch, modelo_erros_mt, padroes_alternativas) NÃO
    # mudam de lugar aqui: calculam a raiz por __file__ (parents[2]) e escrevem em caminhos fixos.
}

Write-Host ""
if (-not $Aplicar) { Write-Host 'Simulação concluída. Nada foi alterado. Use -Aplicar -Blocos <L|P|D|M> para aplicar.' -ForegroundColor Green }
else { Write-Host 'Pronto. Conferir: git status; testes do core; abrir páginas mexidas; commit por bloco.' -ForegroundColor Green }

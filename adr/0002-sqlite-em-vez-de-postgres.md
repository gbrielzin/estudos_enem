# ADR-0002: SQLite via stdlib em vez de Postgres/MySQL

Status: aceito
Data: 2026-09-12 (retroativo)

## Contexto

O sistema precisa de um banco relacional (substituindo o CSV único do
sistema legado, que colidia entre scripts e fragmentava taxonomia por
string). 1 usuário, sem escrita concorrente de verdade — cada sessão de
estudo é sequencial (o próprio Gabriel, um navegador por vez).

## Decisão

SQLite via `sqlite3` da standard library, sem ORM, um arquivo (`enem.db`)
versionado no git junto com o resto do repositório.

## Alternativas consideradas

- **Postgres/MySQL** — exigiria um serviço de banco separado rodando (ou
  hospedado), credenciais, string de conexão — complexidade que só se paga
  quando existe escrita concorrente de verdade, que não é o caso aqui.
- **ORM (SQLAlchemy) sobre SQLite** — `db.py` declara explicitamente "zero
  dependência externa, só stdlib" — um ORM quebraria essa garantia sem
  resolver nenhum problema real hoje (as queries já são simples o bastante
  pra SQL puro ser mais legível que a abstração de um ORM).

## Consequências

Ganha: zero servidor de banco pra manter, arquivo único fácil de dar backup
(`backup_db.py`). Custa: SQLite permite um único escritor por vez no banco
inteiro; pra 1 usuário isso nunca aparece.

> **Atualização 2026-12-18 (PR #64):** o banco liga o modo WAL na
> inicialização, então leitura não espera escrita. Medido com 20 usuários
> simultâneos: p90 de gravação 1.350 → 217 ms. O banco não é mais
> versionado no git (dado pessoal); cópia só via `db.copiar_banco`.

## Quando revisitar

Quando existir mais de 1 usuário escrevendo ao mesmo tempo (ver Central ENEM
GI, Estágio 2 de escala) — não antes.

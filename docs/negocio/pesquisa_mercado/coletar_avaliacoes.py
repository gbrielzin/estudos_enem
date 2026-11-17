"""Coleta as piores avaliações (1 e 2 estrelas) de um app na Play Store e na
App Store e salva em CSV, pra montar persona a partir do que o aluno reclama.

Uso:
    py docs/negocio/pesquisa_mercado/coletar_avaliacoes.py <nome> <id_play> <id_apple>
    py docs/negocio/pesquisa_mercado/coletar_avaliacoes.py revisapp com.klawapps.revisapp 1447918829

Passe "-" no id da loja que o app não tiver. Requer `pip install google-play-scraper`.
O nome de quem avaliou não é salvo: pra persona só interessa o texto.
App Store: o feed público só devolve as ~500 avaliações mais recentes.
"""
import csv
import json
import sys
import urllib.request
from pathlib import Path

from google_play_scraper import Sort, reviews

ESTRELAS = (1, 2)
SAIDA = Path(__file__).parent / "avaliacoes"


def da_play(id_play: str) -> list[dict]:
    linhas = []
    for estrela in ESTRELAS:
        lote, _ = reviews(id_play, lang="pt", country="br", sort=Sort.NEWEST,
                          count=1000, filter_score_with=estrela)
        for r in lote:
            linhas.append({
                "loja": "play", "estrelas": estrela, "data": r["at"].date().isoformat(),
                "versao": r.get("reviewCreatedVersion") or "", "curtidas": r.get("thumbsUpCount", 0),
                "texto": " ".join((r["content"] or "").split()),
            })
    return linhas


def da_apple(id_apple: str) -> list[dict]:
    linhas = []
    for pagina in range(1, 11):
        url = f"https://itunes.apple.com/br/rss/customerreviews/page={pagina}/id={id_apple}/sortby=mostrecent/json"
        with urllib.request.urlopen(url, timeout=20) as resp:
            entradas = json.load(resp)["feed"].get("entry", [])
        if isinstance(entradas, dict):  # página com 1 avaliação vem sem lista
            entradas = [entradas]
        if not entradas:
            break
        for e in entradas:
            estrela = int(e["im:rating"]["label"])
            if estrela not in ESTRELAS:
                continue
            texto = f'{e["title"]["label"]}. {e["content"]["label"]}'
            linhas.append({
                "loja": "apple", "estrelas": estrela, "data": e["updated"]["label"][:10],
                "versao": e["im:version"]["label"], "curtidas": e["im:voteCount"]["label"],
                "texto": " ".join(texto.split()),
            })
    return linhas


def main(nome: str, id_play: str, id_apple: str) -> None:
    linhas = (da_play(id_play) if id_play != "-" else []) + (da_apple(id_apple) if id_apple != "-" else [])
    SAIDA.mkdir(exist_ok=True)
    destino = SAIDA / f"{nome}.csv"
    with open(destino, "w", newline="", encoding="utf-8-sig") as f:
        escritor = csv.DictWriter(f, fieldnames=["loja", "estrelas", "data", "versao", "curtidas", "texto"])
        escritor.writeheader()
        escritor.writerows(linhas)
    por_loja = {loja: sum(1 for l in linhas if l["loja"] == loja) for loja in ("play", "apple")}
    print(f"{destino}: {len(linhas)} avaliações {por_loja}")


if __name__ == "__main__":
    main(*sys.argv[1:4])

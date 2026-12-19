#!/usr/bin/env python3
"""Actualitza l'arxiu complet d'articles a partir de la pàgina d'autor de VilaWeb.

Llegeix totes les pàgines de https://www.vilaweb.cat/autors/arnau-lleonart/
i escriu el resultat a _data/arxiu.json (de més nou a més antic).

No cal executar-lo a mà: GitHub ho fa cada dilluns automàticament
(vegeu .github/workflows/actualitza-arxiu.yml). Si el voleu executar:

    python3 scripts/actualitza_arxiu.py

Només fa servir la biblioteca estàndard de Python.
"""
import html
import json
import re
import sys
import time
import urllib.request
from pathlib import Path

AUTOR = "https://www.vilaweb.cat/autors/arnau-lleonart/"
DESTI = Path(__file__).resolve().parent.parent / "_data" / "arxiu.json"
CAPCALERES = {"User-Agent": "Mozilla/5.0 (portafoli personal; actualitzacio setmanal)"}
MAX_PAGINES = 200


def baixa(url):
    req = urllib.request.Request(url, headers=CAPCALERES)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", errors="replace")


def neteja(text):
    text = re.sub(r"<[^>]+>", "", text or "")
    return re.sub(r"\s+", " ", html.unescape(text)).strip()


def extreu(pagina):
    articles = []
    for bloc in re.findall(r'<article class="[^"]*h-entry.*?</article>', pagina, re.S):
        url = re.search(r'href="([^"]+)"', bloc)
        if not url or "/noticies/" not in url.group(1):
            continue
        data = re.search(r">\s*(\d{2})\.(\d{2})\.(\d{4})\s*<", bloc)
        titol = re.search(r'p-name[^>]*>(.*?)</h3>', bloc, re.S)
        resum = re.search(r'p-summary[^>]*>(.*?)</p>', bloc, re.S)
        imatge = re.search(r'<img src="([^"]+)"', bloc)
        articles.append({
            "titol": neteja(titol.group(1) if titol else ""),
            "url": url.group(1),
            "data": f"{data.group(3)}-{data.group(2)}-{data.group(1)}" if data else "",
            "entradeta": neteja(resum.group(1) if resum else ""),
            "imatge": imatge.group(1) if imatge else "",
        })
    return articles


def main():
    tots, vistos = [], set()
    for n in range(1, MAX_PAGINES + 1):
        url = AUTOR if n == 1 else f"{AUTOR}page/{n}/"
        try:
            pagina = baixa(url)
        except Exception as e:  # pàgina inexistent: s'ha acabat l'arxiu
            print(f"Pàgina {n}: {e}. Aturo.")
            break
        nous = [a for a in extreu(pagina) if a["url"] not in vistos]
        if not nous:
            break
        for a in nous:
            vistos.add(a["url"])
        tots.extend(nous)
        print(f"Pàgina {n}: {len(nous)} articles")
        time.sleep(0.5)

    if len(tots) < 50:
        sys.exit(f"Només s'han trobat {len(tots)} articles: alguna cosa ha fallat. No toco l'arxiu.")

    tots.sort(key=lambda a: a["data"], reverse=True)
    DESTI.write_text(json.dumps(tots, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"Desats {len(tots)} articles a {DESTI}")


if __name__ == "__main__":
    main()

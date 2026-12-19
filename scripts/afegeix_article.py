#!/usr/bin/env python3
"""Afegeix un article de VilaWeb als destacats o a les entrevistes.

Llegeix el títol, l'entradeta, la imatge i la data directament de l'article.

Exemples:
    python3 scripts/afegeix_article.py https://www.vilaweb.cat/noticies/... --genere Reportatge
    python3 scripts/afegeix_article.py https://www.vilaweb.cat/noticies/... --genere Dades --primer
    python3 scripts/afegeix_article.py https://www.vilaweb.cat/noticies/... --entrevista --persona "Nom Cognom" --qui "càrrec"

Per defecte l'afegeix al final de _data/destacats.yml. Amb --primer el posa
el primer de tot (és el que surt en gran a la portada).
"""
import argparse
import html
import json
import re
import urllib.request
from pathlib import Path

ARREL = Path(__file__).resolve().parent.parent


def baixa(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (portafoli personal)"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", errors="replace")


def meta(pagina, prop):
    m = re.search(r'property="%s" content="([^"]*)"' % re.escape(prop), pagina)
    return html.unescape(m.group(1)).strip() if m else ""


def yaml_text(s):
    return json.dumps(s, ensure_ascii=False)  # una cadena JSON és YAML vàlid


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("url")
    ap.add_argument("--genere", default="Reportatge", help="Reportatge, Investigació, Dades, Anàlisi, Crònica...")
    ap.add_argument("--primer", action="store_true", help="posa'l el primer (article principal)")
    ap.add_argument("--entrevista", action="store_true", help="afegeix-lo a les entrevistes")
    ap.add_argument("--persona", help="nom de la persona entrevistada")
    ap.add_argument("--qui", default="", help="qui és (càrrec o descripció breu)")
    ap.add_argument("--cita", help="frase destacada (per defecte, la del titular)")
    a = ap.parse_args()

    pagina = baixa(a.url)
    titol = meta(pagina, "og:title").replace(" | VilaWeb", "").strip()
    entradeta = meta(pagina, "og:description")
    imatge = meta(pagina, "og:image")
    d = re.search(r'"datePublished":"(\d{4}-\d{2}-\d{2})', pagina)
    data = d.group(1) if d else ""

    if a.entrevista:
        cita = a.cita
        if not cita:
            m = re.search(r'[:«"“](.+?)["»”]?$', titol)
            cita = (m.group(1) if m else titol).strip(' "“”«»')
        persona = a.persona or titol.split(":")[0].strip()
        bloc = (f"- persona: {yaml_text(persona)}\n  qui: {yaml_text(a.qui)}\n"
                f"  cita: {yaml_text(cita)}\n  url: {a.url}\n  data: {data}\n")
        fitxer = ARREL / "_data" / "entrevistes.yml"
    else:
        bloc = (f"- titol: {yaml_text(titol)}\n  url: {a.url}\n  data: {data}\n"
                f"  genere: {a.genere}\n  entradeta: {yaml_text(entradeta)}\n  imatge: {imatge}\n")
        fitxer = ARREL / "_data" / "destacats.yml"

    text = fitxer.read_text(encoding="utf-8")
    if a.url in text:
        print("Aquest article ja hi és. No faig res.")
        return
    if a.primer:
        i = text.find("\n- ") + 1 if not text.startswith("- ") else 0
        text = text[:i] + bloc + "\n" + text[i:]
    else:
        text = text.rstrip("\n") + "\n\n" + bloc
    fitxer.write_text(text, encoding="utf-8")
    print(f"Afegit a {fitxer.relative_to(ARREL)}:\n\n{bloc}")


if __name__ == "__main__":
    main()

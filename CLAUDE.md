# Web personal d'Arnau Lleonart i Fernàndez

Portafoli periodístic estàtic fet amb Jekyll i publicat a GitHub Pages amb
GitHub Actions (`.github/workflows/publica.yml`). Tot en català.

## Estructura
- `_data/perfil.yml`: presentació, bio, trajectòria, formació, contacte.
- `_data/destacats.yml`: articles destacats. El primer és el principal de la portada.
  Camps: titol, url, data (AAAA-MM-DD), genere, entradeta, imatge.
- `_data/cobertures.yml`: temes de seguiment continuat, cadascun amb 3-5 articles.
- `_data/entrevistes.yml`: persona, qui, cita, url, data.
- `_data/arxiu.json`: TOTS els articles de VilaWeb. Generat per
  `scripts/actualitza_arxiu.py`; el workflow l'actualitza cada dia. No l'editeu a mà.
- `index.html` (portada), `arxiu.html` (arxiu amb cercador), `_layouts`, `_includes`,
  `assets/css/estil.css`, `assets/js/arxiu.js`.

## Tasques habituals
- Afegir un destacat: `python3 scripts/afegeix_article.py URL --genere Reportatge [--primer]`.
- Afegir una entrevista: `python3 scripts/afegeix_article.py URL --entrevista --persona "Nom" --qui "càrrec" [--cita "..."]`.
  Reviseu després la cita i el càrrec: el script els dedueix del titular.
- Gèneres en ús: Reportatge, Investigació, Dades, Anàlisi, Crònica, Exclusiva.
- Prova local: `jekyll serve` (cal la gem `github-pages`) i obriu http://localhost:4000/.
- Publicar: ara mateix la publicació està aturada i només s'executa a mà (Actions > Publica la web > Run workflow). Vegeu els comentaris de `.github/workflows/publica.yml` per reactivar-la.

## Estil
- Sobri i editorial. Tipografies Newsreader (serif) i Inter (sans), allotjades a `assets/fonts`.
- Textos en català, sense el guió llarg «—» fent de coma.
- No publiqueu telèfon ni adreça postal.

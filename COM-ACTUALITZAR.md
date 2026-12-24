# Com actualitzar la web

La web s'actualitza de tres maneres. No cal saber programar per a cap.

## 1. El que passa sol (no cal fer res)

**Ara mateix està aturat.** Quan s'activi la publicació, cada dia GitHub llegirà la vostra pàgina d'autor de VilaWeb i afegeix els
i afegirà els articles nous a **l'arxiu** i a la llista de **darrers articles** de la portada.

## 2. Demanar-ho a Claude (la manera més fàcil)

Obriu una sessió de Claude Code amb aquest repositori i escriviu, per exemple:

- «Afegeix aquest article als destacats: https://www.vilaweb.cat/noticies/...»
- «Posa aquest reportatge com a article principal de la portada: https://...»
- «Afegeix aquesta entrevista: https://... »
- «Treu dels destacats l'article sobre el Bicing.»
- «Afegeix una cobertura nova sobre les eleccions municipals amb aquests articles: ...»
- «Canvia la frase de presentació per: ...»
- «Publica els canvis.»

Claude ja sap com està feta la web (ho explica el fitxer `CLAUDE.md`).

## 3. Fer-ho a mà des de GitHub

Tots els textos són a la carpeta `_data`. Per editar-ne un:

1. Obriu el fitxer a github.com i premeu la icona del llapis (✏️).
2. Feu el canvi.
3. Premeu **Commit changes**. En un parell de minuts, la web ja és actualitzada.

| Què voleu canviar | Fitxer |
|---|---|
| Articles destacats (el primer surt en gran) | `_data/destacats.yml` |
| Cobertures (temes seguits durant temps) | `_data/cobertures.yml` |
| Entrevistes | `_data/entrevistes.yml` |
| Presentació, bio, trajectòria, contacte | `_data/perfil.yml` |
| Fotos | carpeta `assets/img` (substituïu-les amb el mateix nom) |

### Exemple: afegir un article destacat

Copieu un bloc com aquest al lloc on el vulgueu dins `_data/destacats.yml`.
L'ordre del fitxer és l'ordre de la web.

```yaml
- titol: "El títol de l'article"
  url: https://www.vilaweb.cat/noticies/...
  data: 2026-12-14
  genere: Reportatge
  entradeta: "La frase que fa d'entradeta."
  imatge: https://imatges.vilaweb.cat/...jpg
```

Regles bàsiques: cada article comença amb un guió (`-`), les línies de sota
van sagnades amb dos espais, i els textos amb dos punts (:) o cometes van
entre cometes dobles. La imatge és opcional: la trobareu fent clic dret sobre
la foto de l'article a VilaWeb i triant «Copia l'adreça de la imatge».

## Si alguna cosa falla

A la pestanya **Actions** del repositori veureu cada publicació. Si n'hi ha una
en vermell, sol ser un error de format en algun fitxer de `_data`. Demaneu a
Claude: «La publicació de la web ha fallat, arregla-ho.»

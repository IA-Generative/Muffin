# worker/maboulangerie

Un worker **léger** (pas de modèle, pas d'ONNX, une image de quelques dizaines de Mo) qui répond aux tâches que
l'extraction (`worker/document_process`) envoyait aux pods de layout, en les confiant à [Maboulangerie](https://github.com/mitchou10/Maboulangerie)
avec `maboulangerie-sdk`. L'extraction ne change pas : mêmes files, mêmes noms de tâches, mêmes contrats
(`app/contracts.py`, copie de `worker/document_process/app/ocr/contracts.py`, vérifiée par un test).

Le but est de ne plus avoir de pod par modèle côté Muffin. Un seul worker, qui s'étoffe d'une tâche par étape à mesure
que les pods sont remplacés.

| Tâche | File | Remplace | Appelle (Maboulangerie) |
|---|---|---|---|
| `app.tasks.layout_page` | `document_layout` | l'ancien pod `layout` (supprimé) | service `Layout`, tâche `layout` |
| `app.tasks.table_regions` | `document_table` | l'ancien pod `table` (supprimé) | service `Tables`, tâche `recognise` |

## Ce que le worker reconstruit

La tâche `layout` de Maboulangerie rend des boîtes relatives avec un label, triées de haut en bas. Le pod rendait un
`PageLayout` complet ; le worker refait donc :

- **La taille de l'image** : lue dans l'en-tête du fichier S3 (une lecture de 64 Ko), pas téléchargée en entier.
- **Les types** : les 25 labels de PP-DocLayoutV3 vers les `RegionType` (même table que le pod), et le niveau des titres.
- **Le bruit** : score minimal (`OCR_REGION_MIN_SCORE`, plus bas pour un tableau avec `LAYOUT_TABLE_MIN_SCORE`), taille
  minimale en pixels, doublons, plafond par page. Mêmes réglages et mêmes valeurs que le pod.
- **L'ordre de lecture** : le modèle le donne, mais Maboulangerie ne le transmet pas. Il est recalculé par coupes
  récursives des bandes vides de la page (XY-cut) : un titre avant les colonnes, la colonne de gauche avant celle de
  droite. C'est une heuristique, moins fiable que celle du modèle sur une mise en page compliquée.
- Pas de `polygon` : les régions sont des rectangles.

## Les tableaux

Maboulangerie lit les tableaux que le layout a trouvés (`bboxes` de label `table`, sans modèle ici) et rend leurs
cellules : ligne, colonne, `rowspan`, `colspan`, texte et boîte. Le worker en refait un `PageTables` :

- **L'en-tête** : la première ligne est un en-tête quand elle est faite de mots au-dessus de lignes de données (même
  règle que le pod).
- **Le score** : Maboulangerie n'en donne pas. Un tableau avec une ligne vide ou une cellule fusionnée vide est à 0,5
  (douteux, sous `OCR_TABLE_MIN_SCORE`), les autres à 1. Le pod le tirait aussi de la part du texte qui tombait dans les
  cellules : cette information n'existe plus.
- Pas de distinction `<th>` / `<td>` côté Maboulangerie : seul l'en-tête reconstruit ci-dessus le dit.

## Pas de repli

Si Maboulangerie est injoignable, que la tâche échoue ou dépasse `MABOULANGERIE_TASK_TIMEOUT_SECONDS`, la tâche
Celery échoue : la page n'est pas lue et l'extraction du fichier échoue (`ScannedPagesNotRead`, voir `docs/environment-variables.md`).

## Réglages

| Variable | Rôle | Défaut |
|---|---|---|
| `MABOULANGERIE_URL` | API de Maboulangerie | *(vide)* |
| `MABOULANGERIE_CLIENT_API_KEY` | clé d'API d'un client (`mbc_…`) - secret | *(vide)* |
| `MABOULANGERIE_LAYOUT_SERVICE` / `MABOULANGERIE_LAYOUT_TASK` | service et tâche du layout | `Layout` / `layout` |
| `MABOULANGERIE_TABLE_SERVICE` / `MABOULANGERIE_TABLE_TASK` / `MABOULANGERIE_TABLE_PADDING` | service, tâche et marge (pixels) des tableaux | `Tables` / `recognise` / `10` |
| `MABOULANGERIE_TASK_TIMEOUT_SECONDS` | durée maximale d'une tâche, attente en file comprise | `300` |
| `MABOULANGERIE_POLL_SECONDS` | intervalle d'interrogation | `0.5` |
| `LAYOUT_QUEUE_NAME` / `TABLE_QUEUE_NAME` | les files consommées | `document_layout` / `document_table` |
| `AWS_*` | le S3 des images de pages, **le même que celui de Maboulangerie** | RustFS local |
| `OCR_REGION_MIN_SCORE`, `OCR_REGION_MIN_PIXELS`, `OCR_MAX_REGIONS_PER_PAGE`, `LAYOUT_TABLE_MIN_SCORE`, `LAYOUT_DUPLICATE_OVERLAP` | filtre des régions, comme le pod | voir `app/config.py` |

La tâche attend Maboulangerie sans rien calculer : le worker tourne avec un pool de **threads** (16 par défaut), pas de
processus.

## Tests

```bash
uv run --group test pytest
```

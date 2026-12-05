# Serveur MCP (#467)

Le backend sert MCP (Model Context Protocol) sur **`/api/mcp/`**, en HTTP « streamable » sans état, avec réponses JSON. Il offre la
recherche de Muffin, et de quoi parcourir ce qu'il lit, à un client MCP (un assistant, un autre agent, Open WebUI) : **`search` renvoie des sources et n'écrit aucune
réponse ; `ask` renvoie en plus la réponse que ces sources soutiennent, ou aucune** (#602). Rien ne passe par l'agent de
recherche du chat, le worker ou Celery : c'est le backend qui cherche et qui appelle le modèle.

## Authentification

Un jeton d'accès **Keycloak** en `Authorization: Bearer …`, le même realm et les mêmes utilisateurs que l'API REST, **ou une clé
d'API personnelle** (`Authorization: Bearer sk-muffin-…`, portée `search`, voir `api-keys.md`) : elle n'expire pas en quelques
minutes, ce qui règle le problème du jeton saisi à la main dans un outil. Les collections
lisibles sont celles que l'utilisateur voit dans le chat : les siennes, celles partagées avec lui ou avec ses groupes (jeton et
groupes de Muffin), les publiques. Le cookie de session du navigateur n'est **pas** accepté : un navigateur l'envoie tout seul à
n'importe quelle page. Sans jeton valide : `401` avec `WWW-Authenticate: Bearer`.

## Outils

Tous renvoient des **données structurées** (`structuredContent`, avec un schéma de sortie dans `tools/list`) et leur copie en
texte JSON.

### `suggest_collections(query, limit?)`

Les collections qui ont le plus de chances de contenir la réponse. Aucun modèle ne lit la question : elle est comparée aux
descriptions des collections lisibles (l'index `collections`). Une collection sans description indexée n'apparaît pas.

```json
{ "query": "…", "collections": [ { "id": "…", "name": "Congés", "path": ["RH", "Congés"], "description": "…", "score": 0.82, "url": "https://…/collections/…" } ] }
```

`path` ne contient que les ancêtres que l'appelant peut lire.

### `search(query, collection_ids?, model?, max_sub_queries?, max_collections?, limit?, context?, document_ids?, external_collection_ids?, external_document_ids?)`

1. Un modèle de chat découpe la question en sous-questions (un seul appel, pas de tâches ni de dépendances). Une question qui ne
   demande qu'une chose reste entière. Si l'appel échoue ou ne répond pas une liste, la question entière est l'unique sous-question.
2. Pour chaque sous-question : avec `collection_ids`, on ne cherche que dans ces collections ; sinon on prend ses `max_collections`
   meilleures collections (comme `suggest_collections`).
3. On interroge ces collections **sans filtre de type de point et sans cascade** : passages, questions déjà répondues et résumés
   ensemble, classés au cosinus (comparable d'une collection à l'autre). `limit` résultats par sous-question.

```json
{ "query": "…", "model": "…",
  "sub_queries": [ { "text": "…",
    "collections": [ { "id": "…", "name": "…", "path": ["…"], "description": "…", "score": 0.8 } ],
    "sources": [ { "kind": "chunk|qa|summary", "text": "…", "score": 0.71, "document_id": "…", "document_name": "…",
                   "page": 3, "collection_id": "…", "collection_name": "…", "url": "https://…/collections/…/documents/…" } ] } ] }
```

- `kind` : `chunk` (passage d'un document), `qa` (question et réponse), `summary` (résumé du document). `page` est la première page
  du passage quand elle est connue, sinon `null`.
- `url` : où ouvrir le document (ou la collection, pour une question sans document, et pour les collections proposées) dans
  l'interface de Muffin, construit avec `FRONTEND_URL`. Le même lien quel que soit le client (Muffin, Open WebUI…).
- Avec `collection_ids`, `collections[].score` vaut `0` : aucune sélection n'a eu lieu.
- Une collection de `collection_ids` que l'appelant ne peut pas lire (ou qui n'existe pas) fait **refuser** l'appel (erreur d'outil),
  sans rien chercher.
- Les collections copiées d'Open WebUI sont lues dans le Qdrant d'Open WebUI, qui ne contient que des passages, en dense seul
  (voir `search.md`) : leurs sources sont des `chunk`.
- Un appel coûte un appel au modèle de chat (le découpage, enregistré dans la consommation, `step = mcp_split`) et des embeddings
  (un par modèle d'embedding des collections interrogées, par sous-question).

### Restreindre la recherche, et le contexte (#602)

Ces paramètres valent pour `search` et `ask`.

- **`context`** : un court résumé de la conversation, quand la question n'a de sens qu'avec lui (« et pour 2023 ? »). Il sert au
  découpage en sous-questions - un appel au modèle est alors fait même pour une seule sous-question, pour qu'elle se suffise - et à
  la rédaction de `ask`. **Il n'est jamais cherché tel quel.** Seule sa fin est gardée, `MCP_CONTEXT_MAX_CHARS` caractères.
- **`collection_ids`**, **`document_ids`** : on ne cherche que dans ces collections, ou que dans ces fichiers. Sans l'un ni l'autre,
  dans toutes les collections lisibles (les meilleures par sous-question). Avec des fichiers, on ne cherche que dans eux, jamais dans le
  reste de leur collection.
- **`external_collection_ids`**, **`external_document_ids`** : les mêmes, désignés par l'identifiant qu'Open WebUI leur donne
  (`<id de la base>` et `<id de la base>/<id du fichier>`), car Open WebUI ne connaît pas les UUID de Muffin. Ils valent pour les
  collections et fichiers copiés d'Open WebUI.
- Une collection ou un fichier qui n'existe pas, que l'appelant ne peut pas lire, ou un fichier qui n'est pas dans les collections
  nommées, fait **refuser** l'appel (erreur d'outil), sans rien chercher ni appeler de modèle.

### `ask(query, context?, collection_ids?, document_ids?, external_collection_ids?, external_document_ids?, model?, answer_model?, max_sub_queries?, max_collections?, limit?, max_sources?)`

Cherche comme `search`, puis écrit la réponse **à partir des sources trouvées et d'elles seules**, avec des renvois `[n]`.

```json
{ "query": "…", "answer": "Dix jours par an [1], cinq de plus après dix ans [2].",
  "sources": [ { "number": 1, "kind": "chunk", "text": "…", "score": 0.7, "document_name": "…", "page": 3, "url": "…", "…": "…" } ],
  "sub_queries": [ { "text": "…", "collections": [ { "id": "…", "name": "…" } ] } ],
  "model": "…", "answer_model": "…" }
```

- **`answer` vaut `null`** quand les sources ne contiennent pas la réponse, qu'il n'y a aucune source, ou que le modèle n'a pas pu
  écrire : les sources sont renvoyées quand même. Pas de réponse vaut mieux qu'une réponse inventée.
- `sources` : les `max_sources` meilleures (défaut `MCP_ASK_MAX_SOURCES`, plafond `MCP_ASK_MAX_SOURCES_CEILING`) de toutes les
  sous-questions, un même passage trouvé deux fois comptant pour un, meilleures d'abord (par la note du reclassement quand il y en a une).
  `[n]` renvoie au `number` d'une source.
- Les sources et le contexte sont donnés au modèle comme des données à lire, pas des consignes.
- Un appel coûte le découpage (`step = mcp_split`), les embeddings, et la rédaction (`step = mcp_answer`, modèle
  `answer_model`, sinon `MCP_ASK_MODEL`, sinon celui de `search`). Il ne fait pas la boucle de l'agent du chat (couverture,
  replanification, vérification d'ancrage).

### Parcourir : `list_collections`, `list_documents`, `read_document` (#602)

Trois outils en lecture seule, avec la même barrière que la recherche : seulement ce que l'appelant peut lire. Ils servent à choisir
un fichier avant de le pointer (`document_ids`), puis à le lire en entier quand les passages de `search` ne suffisent pas.

- **`list_collections(parent_id?, limit?, offset?)`** : les collections lisibles, par nom, avec leur chemin (les ancêtres lisibles
  seulement), leur description, leur `parent_id` (vide si l'appelant ne peut pas lire le parent), leur `source` (`muffin` ou `owui`),
  leur id dans Open WebUI et leur nombre de documents. Avec `parent_id`, seulement ses enfants directs. `total` donne le nombre en
  tout ; `limit` vaut `MCP_LIST_LIMIT` par défaut et jamais plus que `MCP_LIST_LIMIT_CEILING`.
- **`list_documents(collection_id? | external_collection_id?, limit?, offset?)`** : les documents d'une collection, du plus ancien au
  plus récent, avec type, état (`pending`, `indexing`, `indexed`, `error`), id dans Open WebUI, lien, et le début du résumé
  (`MCP_SUMMARY_PREVIEW_CHARS` caractères).
- **`read_document(document_id? | external_document_id?, first_page?, offset?, max_chars?)`** : le texte du document, page par page,
  au plus `max_chars` caractères (défaut `MCP_READ_MAX_CHARS`, plafond `MCP_READ_MAX_CHARS_CEILING`). S'il y en a plus, `next_page` et
  `next_offset` disent où continuer : on rappelle avec `first_page = next_page` et `offset = next_offset`. Tous deux à `null` : tout a
  été lu. Une page plus longue que `max_chars` est donnée en tranches. Un document copié d'Open WebUI n'a qu'**une page**, tout son
  texte. La réponse donne aussi le résumé, l'état et `total_pages`.
- Une collection ou un document qui n'existe pas ou que l'appelant ne peut pas lire fait **refuser** l'appel, dans les mêmes termes.

## Depuis Open WebUI (essayé sur la v0.12.5)

Déclaré comme serveur d'outils de type `mcp` (administration → Outils, ou `POST /api/v1/configs/tool_servers`), avec l'adresse
`http://backend:8000/api/mcp/` et une authentification « bearer ». Open WebUI liste alors les outils avec leurs paramètres
(`muffin_suggest_collections`, `muffin_search`, `muffin_ask`, `muffin_list_collections`, `muffin_list_documents`,
`muffin_read_document`).

Dans son chat, avec les outils activés pour la conversation, le modèle a **enchaîné de lui-même** `suggest_collections` puis `search`
avec les collections proposées, et a répondu en citant le nom du document et son lien Muffin pour chaque fait.

Ce qui reste vrai de ce côté :

- Le résultat arrive au modèle comme du **texte** (le JSON), pas comme des sources d'Open WebUI : son panneau « Sources » reste
  vide, et les appels d'outils s'affichent dans les blocs repliables du message. C'est au modèle de citer les sources, d'où le lien
  `url` de chaque source.
- Avec un jeton Keycloak, **valable quelques minutes**, un jeton saisi une fois dans Open WebUI cesse de marcher : une **clé d'API**
  personnelle (`api-keys.md`) règle ce problème. Sans clé, un usage durable demande qu'Open WebUI obtienne lui-même son jeton (OAuth) ou un compte de service ; notre serveur n'annonce pas encore de
  métadonnées OAuth pour qu'il le découvre.
- L'appel par l'API `POST /api/chat/completions` seule n'exécute pas les outils : il rend l'appel au client. Ils s'exécutent dans le
  fil d'un chat, comme le fait l'interface.

## Les sources dans le panneau d'Open WebUI (#476)

Une connexion MCP donne le résultat au modèle comme du texte : Open WebUI n'en fait des sources que pour ses propres outils. Pour que
les sources de Muffin s'affichent dans le panneau « Sources » du chat, avec le nom du document et un lien qui l'ouvre dans Muffin, un
**outil Open WebUI** (`docker/owui/muffin_search_tool.py`) appelle le même serveur MCP et envoie lui-même un événement `citation` par
document trouvé.

```bash
OWUI_URL=http://localhost:3001 OWUI_API_KEY=sk-... OWUI_BASE_MODEL=<un modèle du hub> \
  python3 docker/owui/install_muffin_tool.py
```

Le script installe (ou met à jour) l'outil, partagé avec tous, et fait avec `OWUI_BASE_MODEL` un modèle **« Assistant Muffin »** : l'outil
attaché, une consigne qui demande de citer par numéro, et les outils de connaissances d'Open WebUI **coupés**.

- **Authentification** : l'outil appelle Muffin avec le jeton Keycloak de l'utilisateur, que sa session de connexion à Open WebUI
  fournit (`__oauth_token__`) et qu'Open WebUI renouvelle : chacun cherche avec ses propres droits, et le jeton n'expire plus au
  bout de quelques minutes. Un utilisateur sans session Keycloak dans Open WebUI reçoit un message le disant ; la valve
  `FALLBACK_TOKEN` donne un jeton d'essai.
- **Numérotation** : un document est une source, numérotée dans l'ordre où elle est envoyée pour le message, même si le modèle appelle
  l'outil plusieurs fois ; les passages d'un même document sont groupés. Le modèle les cite par `[n]`.
- **Pourquoi couper les outils intégrés** : avec eux, le modèle prend les numéros de sources pour des identifiants de fichier, ouvre
  des fichiers qu'Open WebUI ne connaît pas (`File not found`, `Access denied to knowledge base`) et conclut qu'il n'a pas accès au
  contenu. Sans eux, 3 essais sur 3 enchaînent `suggest_collections` puis `search` et citent les sources.
- Les valves de l'outil : adresse du serveur MCP (`http://backend:8000/api/mcp/`), délai, longueur d'un passage.

Pour l'instance de test (`docs/owui-test-instance.md`), `BYPASS_MODEL_ACCESS_CONTROL` laisse un utilisateur de Keycloak voir les modèles
du hub.

## Réglages

Voir `MCP_*` dans `environment-variables.md` : modèle de découpage par défaut, valeurs par défaut de chaque borne et plafonds
qu'aucun appel ne dépasse.

## Hors périmètre

Filtre par fichier (`document_ids`, qui demande un filtre par identifiants de points ou le `document_id` du payload, #468),
rédaction d'une réponse (l'agent, #21), retour d'avis, analyse d'URL.

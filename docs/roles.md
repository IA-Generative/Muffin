# Rôles

Muffin connaît deux rôles : `admin` et `user`.

- **`admin`** gère la plateforme : il voit et change tout (tous les groupes, toutes les collections, les réglages).
- **`user`** utilise la plateforme et ce qu'on partage avec lui. C'est le rôle de quiconque n'a pas de ligne dans
  `user_roles`.

## D'où vient le rôle

Un administrateur l'est de deux façons, la plus forte gagne :

1. le rôle client `admin` (ou `realm-admin`) de Keycloak, lu dans le jeton ;
2. une ligne `admin` dans la table `user_roles`, donnée depuis Muffin.

Le rôle donné dans Muffin ajoute des administrateurs, il n'enlève jamais celui de Keycloak. Personne ne peut changer
son propre rôle.

## Tables

- `roles` : le référentiel (`admin`, `user`), créé par la migration.
- `user_roles` : `user_id` (sujet Keycloak), `role`, `granted_by`, `created_at`. Un utilisateur n'a pas de ligne.
- `groups` / `group_members` : les groupes et leurs membres, voir `docs/collection-sharing.md`.

## API

- `GET /api/roles/users` : les personnes connues et leur rôle (administrateurs seulement).
- `PUT /api/roles/users/{user_id}` avec `{"role": "admin" | "user"}` : donner un rôle (administrateurs seulement).

## Groupes dans des groupes

Un groupe peut avoir un parent (`groups.parent_id`). Un partage fait avec un groupe atteint aussi les membres des
groupes qui sont dessous : les gens de « Direction > Finance » voient ce qui est partagé avec « Direction ». Dans
l'autre sens rien n'est hérité.

- Le parent doit être un groupe que l'on gère, et ne peut pas être le groupe lui-même ni un groupe qui est dessous.
- `PATCH /api/groups/{id}` avec `{"parent_id": null}` sort le groupe de son parent. Supprimer le parent détache ses
  groupes, ils ne sont pas supprimés.

## Groupes copiés d'Open WebUI

La synchronisation copie chaque groupe d'Open WebUI en gardant tout ce qu'il a :

- **Parent :** `parent_group_id` devient `parent_id` dès que le groupe parent est copié, quel que soit l'ordre ; une
  boucle côté Open WebUI n'en fait pas une ici.
- **Propriétaire :** son sujet Keycloak devient `owner_id`. Il voit le groupe mais ne le gère pas : une copie est en
  lecture seule, seule la synchronisation la change (la reprise en main est prévue à la bascule).
- **Membres :** ceux qui se sont connectés par Keycloak sont membres. Les autres (comptes locaux) sont invités par le
  hachage de leur e-mail et rejoignent le groupe à leur première connexion, comme pour un partage.
- **Le reste** (permissions, dates, métadonnées, identifiants des membres sans sujet) est gardé tel quel dans
  `groups.external_data`.

- La synchronisation d'Open WebUI renseignera `parent_id` des groupes copiés (PR de synchro).

## Les groupes du token Keycloak ne sont plus lus

Les groupes d'une personne sont ceux que Muffin connaît (`group_members`, avec leurs groupes parents), jamais ceux de la
revendication `groups` du token. Les partages, les outils, les garde-fous et la génération d'images désignent donc des
groupes de Muffin, par leur identifiant. Les clés d'API et les agents A2A n'en gardent plus de copie : leurs groupes
sont lus à chaque appel.

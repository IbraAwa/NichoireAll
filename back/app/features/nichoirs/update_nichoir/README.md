# Mission 3 — Modifier un nichoir

⏱ **Environ 1 heure** : 40 min pour le back, 20 min pour le front.

## Ce que tu vas construire

Le bouton **« Modifier le nichoir »** sur la page d'un nichoir. On tape un nouveau nom et un nouveau lieu, et la page se met à jour.

## Pourquoi ?

On a déplacé le nichoir du préau vers le jardin, ou on veut lui donner un vrai nom (« Le nichoir du grand chêne »).

## Ce qui change par rapport aux missions 1 et 2

Cette fois, le front **envoie des données** (le nouveau nom et le nouveau lieu), et le back doit **les vérifier** avant de les enregistrer.

| | Missions 1 et 2 (supprimer) | Mission 3 (modifier) |
|---|---|---|
| Méthode HTTP | `DELETE` | `PUT` |
| Données envoyées | aucune | du JSON : `{"name": "...", "location": "..."}` |
| Le handler | transmet seulement | **vérifie** que le nom n'est pas vide |
| SQL | `DELETE` | `UPDATE`, puis `SELECT` pour relire |
| Réponse | vide (204) | le nichoir modifié (200) |

**Ton modèle : la slice `create_nichoir`**, juste à côté. Elle reçoit le même JSON et applique les mêmes règles. Ouvre ses 3 fichiers à côté des tiens.

## Le chemin d'un clic

```
Clic sur « Modifier le nichoir » → deux prompt() : nom, puis lieu
   │  front/nichoir.js → modifierNichoir()
   │  fetch PUT http://localhost:8000/nichoirs/2
   │  corps : {"name": "Nichoir du jardin", "location": "Près du chêne"}
   ▼
endpoint.py    lit le JSON, appelle le handler
   ▼
handler.py     le nom est vide ? → erreur 400
   ▼
repository.py  UPDATE nichoirs SET name = ?, location = ? WHERE id = ?
   ▼
SQLite
   ▲  réponse : 200 + le nichoir modifié, 400 (nom vide) ou 404 (introuvable)
```

## Les étapes

Dans chaque fichier, suis les `TODO`, puis **efface la ligne `raise NotImplementedError(...)`**.

| Étape | Fichier | Son rôle | Temps |
|---|---|---|---|
| 1 | `endpoint.py` | Lire le JSON, gérer 200 / 400 / 404 | 15 min |
| 2 | `handler.py` | Nettoyer et vérifier le nom | 10 min |
| 3 | `repository.py` | `UPDATE` puis relire la ligne | 15 min |
| 4 | `front/nichoir.js` → `modifierNichoir()` | Envoyer le JSON en `PUT` | 20 min |

### Les codes HTTP de cette mission

| Code | Signifie | Quand ? |
|---|---|---|
| **200** | OK | Le nichoir a été modifié (on le renvoie) |
| **400** | Demande mal remplie | Le nom est vide |
| **404** | Introuvable | Aucun nichoir avec cet id |

## Tester le back

Dans `back/requests.http` : **Send Request** au-dessus de `PUT http://localhost:8000/nichoirs/2`.

Teste aussi les erreurs, en changeant la requête :
- un nom vide `"name": ""` → tu dois avoir **400** ;
- un nichoir qui n'existe pas, `/nichoirs/99` → tu dois avoir **404**.

## C'est réussi quand…

- [ ] `PUT /nichoirs/2` avec un nom répond **200** et renvoie le nichoir modifié.
- [ ] Un nom vide répond **400**, un id inconnu répond **404**.
- [ ] Sur le site, après « Modifier le nichoir », le nouveau nom et le nouveau lieu s'affichent.

## Ça bloque ?

| Ce que tu vois | Ce que ça veut dire |
|---|---|
| Le nom et le lieu sont inversés dans la base | Les valeurs doivent être dans le même ordre que les `?` : `(name, location, nichoir_id)` |
| `400` alors que tu as rempli le nom | Côté front, vérifie `JSON.stringify(...)` et le header `Content-Type: application/json` |
| `TypeError: Object of type Row is not JSON serializable` | Dans le handler, renvoie `dict(row)` et pas `row` |
| `UnboundLocalError: nichoir` | Le `return` du 400 doit être dans le `except`, et la suite après le `try` |

## Bonus, si tu as fini avant les autres

Coder une nouvelle slice **toute seule**, sans trous : `GET /nichoirs/<id>`, qui renvoie un seul nichoir (ou 404).
Crée le dossier `app/features/nichoirs/get_nichoir/` avec ses 3 fichiers, enregistre le blueprint dans `back/app/__init__.py`, puis utilise-la dans `chargerNichoir()` du front.
C'est le moment parfait pour essayer `PROMPT_IA.md`.

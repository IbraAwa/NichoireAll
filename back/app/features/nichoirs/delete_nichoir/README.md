# Mission 2 — Supprimer un nichoir

⏱ **Environ 30 minutes** : 20 min pour le back, 10 min pour le front.

## Ce que tu vas construire

Le bouton **« Supprimer le nichoir »** sur la page d'un nichoir. Le nichoir disparaît, **avec toutes ses photos**, et on revient à l'accueil.

## Pourquoi ?

Un nichoir a été retiré de la cour, ou on l'a ajouté par erreur : il ne doit plus apparaître sur le site.

## Bonne nouvelle : c'est presque la mission 1

Compare avec ta mission 1 (`app/features/photos/delete_photo/`). Il n'y a que 3 différences :

| | Mission 1 | Mission 2 |
|---|---|---|
| Route | `DELETE /photos/<id>` | `DELETE /nichoirs/<id>` |
| Table | `photos` | `nichoirs` |
| Après la suppression (front) | on recharge la page | on retourne à `index.html` |

C'est exactement l'intérêt des vertical slices : **une fois que tu as compris une slice, tu sais faire les suivantes.**

## Et les photos du nichoir ?

Tu n'as rien à coder pour elles. Dans `back/db/schema.sql`, la table `photos` contient :

```sql
nichoir_id INTEGER NOT NULL REFERENCES nichoirs(id) ON DELETE CASCADE
```

`ON DELETE CASCADE` veut dire : **« si on supprime le nichoir, supprime aussi ses photos »**. C'est la base de données qui s'en charge.

## Le chemin d'un clic

```
Clic sur « Supprimer le nichoir »
   │  front/nichoir.js → supprimerNichoir()
   │  fetch DELETE http://localhost:8000/nichoirs/3
   ▼
endpoint.py → handler.py → repository.py → SQLite
   ▲  réponse : 204 (supprimé) ou 404 (introuvable)
   │
Retour à index.html
```

## Les étapes

Dans chaque fichier, suis les `TODO`, puis **efface la ligne `raise NotImplementedError(...)`**.

| Étape | Fichier | Temps |
|---|---|---|
| 1 | `endpoint.py` | 5 min |
| 2 | `handler.py` | 3 min |
| 3 | `repository.py` | 10 min |
| 4 | `front/nichoir.js` → `supprimerNichoir()` | 10 min |

Les TODO de cette mission donnent **moins de code** que ceux de la mission 1 : c'est voulu. Ouvre ta mission 1 à côté et adapte.

## Tester le back

Dans `back/requests.http` : **Send Request** au-dessus de `DELETE http://localhost:8000/nichoirs/3`.
Ou : `curl -X DELETE http://localhost:8000/nichoirs/3 -i`

Puis vérifie : `GET http://localhost:8000/photos?nichoir_id=3` doit renvoyer une liste vide `[]`.

## C'est réussi quand…

- [ ] `DELETE /nichoirs/3` répond **204**, puis **404** la deuxième fois.
- [ ] Les photos du nichoir 3 ont disparu aussi.
- [ ] Sur le site, le bouton ramène à l'accueil, et le nichoir n'est plus dans la liste.

## Ça bloque ?

| Ce que tu vois | Ce que ça veut dire |
|---|---|
| `501 Pas encore codé : …` | Le message te dit le prochain fichier à coder |
| `FOREIGN KEY constraint failed` | Ta base date d'avant `ON DELETE CASCADE` : lance `python reset_db.py` |
| On reste sur la page après la suppression | Il manque `window.location.href = "index.html";` |

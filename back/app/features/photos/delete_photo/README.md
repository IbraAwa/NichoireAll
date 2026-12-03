# Mission 1 — Supprimer une photo

⏱ **Environ 45 minutes** : 30 min pour le back, 15 min pour le front.

## Ce que tu vas construire

Un bouton **« Supprimer »** sous chaque photo. Quand on clique dessus, la photo disparaît de la page **et** de la base de données.

## Pourquoi ?

Le nichoir prend parfois des photos ratées : une feuille, une ombre, rien du tout. Il faut pouvoir les retirer du carnet.

## Le chemin d'un clic

```
Clic sur « Supprimer »
   │  front/nichoir.js   → supprimerPhoto(3)
   │  fetch DELETE http://localhost:8000/photos/3
   ▼
endpoint.py    « J'ai reçu une demande DELETE pour la photo 3 »
   ▼
handler.py     « Y a-t-il une règle à vérifier ? Non, je transmets »
   ▼
repository.py  « DELETE FROM photos WHERE id = 3 »
   ▼
SQLite (nichoir.db)
   │
   ▲  la réponse remonte : 204 (c'est fait) ou 404 (photo introuvable)
```

Chaque fichier a **un seul rôle**. C'est ça, une **vertical slice** : tout ce qui concerne « supprimer une photo » est dans ce dossier, et nulle part ailleurs.

## Ce qui est déjà fait pour toi

- La route `DELETE /photos/<id>` est déjà déclarée dans `endpoint.py`.
- Elle est déjà enregistrée dans `back/app/__init__.py`.
- Le bouton « Supprimer » est déjà dans la page.
- Tant que ce n'est pas codé, l'API répond **501 « Pas encore codé : … »**. Le message te dit quel fichier il reste à faire.

## Les étapes

On suit le chemin de la demande, de haut en bas. Dans chaque fichier, suis les `TODO` dans l'ordre, puis **efface la ligne `raise NotImplementedError(...)`**.

| Étape | Fichier | Son rôle | Temps |
|---|---|---|---|
| 1 | `endpoint.py` | Le HTTP : recevoir la demande, répondre avec le bon code | 10 min |
| 2 | `handler.py` | Les règles : ici, juste transmettre | 5 min |
| 3 | `repository.py` | Le SQL : supprimer la ligne dans la base | 15 min |
| 4 | `front/nichoir.js` → `supprimerPhoto()` | Appeler l'API quand on clique | 15 min |

### Les codes HTTP de cette mission

| Code | Signifie | Quand ? |
|---|---|---|
| **204** | C'est fait, rien à renvoyer | La photo a été supprimée |
| **404** | Introuvable | Aucune photo avec cet id |
| **501** | Pas encore codé | Il reste un `raise NotImplementedError` |

## Tester le back (avant de toucher au front)

L'API doit tourner (`python run.py` dans le dossier `back`). Ensuite, au choix :

- dans VS Code, ouvre `back/requests.http` et clique sur **Send Request** au-dessus de `DELETE http://localhost:8000/photos/1` ;
- ou dans un terminal : `curl -X DELETE http://localhost:8000/photos/1 -i`

Tu dois voir `204`. Relance la même requête : tu dois voir `404`, puisque la photo n'existe plus.

> Tu as supprimé toutes tes photos de test ? `python reset_db.py` remet la base comme au début.

## C'est réussi quand…

- [ ] `DELETE /photos/1` répond **204**, puis **404** la deuxième fois.
- [ ] Sur la page d'un nichoir, le bouton « Supprimer » fait disparaître la photo.
- [ ] Le compteur de photos baisse de 1.

## Ça bloque ?

| Ce que tu vois | Ce que ça veut dire |
|---|---|
| `501 Pas encore codé : delete_photo/handler.py` | L'endpoint est fini. Passe au handler ! |
| `ProgrammingError: parameters are of unsupported type` | Il manque la virgule : `(photo_id,)` et pas `(photo_id)` |
| `IndentationError` | Python compte les espaces : le code dans le `with` doit être décalé de 4 espaces |
| La réponse est `null` / rien ne se passe | Tu as oublié un `return` dans le handler ou le repository |
| Le bouton affiche encore « Mission 1 à coder » | Efface la ligne `alert(...)` à la fin de `supprimerPhoto()` |

## Et avec l'IA ?

Maintenant que tu sais **ce que fait chaque fichier**, tu peux demander à une IA de t'aider sur la suite, et vérifier ce qu'elle te propose. Ouvre `PROMPT_IA.md` à la racine : c'est le modèle à lui donner.

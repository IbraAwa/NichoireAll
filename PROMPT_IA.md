# Demander une slice à l'IA

Une IA code beaucoup mieux quand on lui explique **comment le projet est organisé**.
Tu sais maintenant ce que font `endpoint.py`, `handler.py` et `repository.py` : tu peux donc lui donner des consignes précises, et **vérifier** ce qu'elle te répond.

Copie ce modèle, remplace ce qui est entre `[crochets]`, et colle-le dans ton IA.

---

```
Je travaille sur une API Flask (Python) organisée en VERTICAL SLICES, avec un front en HTML/CSS/JavaScript simple.

Règles du back :
- Chaque fonctionnalité est un dossier : back/app/features/<domaine>/<nom_de_la_feature>/
- Chaque dossier contient exactement 3 fichiers :
  - endpoint.py   : un Blueprint Flask. Lit la requête, appelle le handler,
                    renvoie du JSON avec le bon code HTTP (200, 201, 204, 400, 404).
  - handler.py    : les règles. Vérifie les données, lève ValueError si c'est invalide.
  - repository.py : uniquement le SQL. Utilise get_connection() de app/db.py
                    (SQLite, paramètres avec ?).
- Chaque Blueprint est enregistré dans back/app/__init__.py.
- Pas de nouvelle librairie, pas de classe, le plus simple possible : je suis débutant.

Règles du front :
- JavaScript simple, sans framework. fetch avec async/await.
- L'adresse de l'API est dans la constante API_URL (front/commun.js).

Les tables SQLite :
- nichoirs (id, name, location)
- photos (id, nichoir_id, species, image_url, image_data, content_type, taken_at)
  nichoir_id référence nichoirs(id) avec ON DELETE CASCADE

Voici une slice existante à prendre comme modèle :
[colle ici le contenu des 3 fichiers de back/app/features/nichoirs/create_nichoir]

Ma demande : crée la slice [nom], qui [ce que doit faire la route].
Route : [méthode] [url]

Donne-moi :
1. Les 3 fichiers complets.
2. Les lignes à ajouter dans back/app/__init__.py.
3. La fonction JavaScript qui appelle cette route depuis le front.
4. Une requête pour tester (format REST Client, comme dans requests.http).
Explique chaque fichier en 2 phrases simples.
```

---

## Exemple de demande

> Ma demande : crée la slice `get_nichoir`, qui renvoie un seul nichoir avec son id, son nom et son lieu, ou une erreur 404 s'il n'existe pas.
> Route : `GET /nichoirs/<id>`

## Avant d'accepter la réponse de l'IA, vérifie

- [ ] Il y a bien **3 fichiers** dans **un seul nouveau dossier** ?
- [ ] Le SQL est **seulement** dans `repository.py` ?
- [ ] Les vérifications (« le nom est obligatoire ») sont **seulement** dans `handler.py` ?
- [ ] Le nom du Blueprint est **différent** de tous les autres ?
- [ ] Tu as **testé** la route avec `requests.http` avant de coder le front ?
- [ ] Tu peux **expliquer** chaque ligne à ton voisin ? Sinon, demande à l'IA de te l'expliquer.

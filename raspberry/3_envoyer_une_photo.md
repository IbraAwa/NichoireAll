# Mission 2 — Envoyer la photo à l'API

⏱ **Environ 45 minutes.** Fichier à compléter : `3_envoyer_une_photo.py` (3 TODO).

## Ce que tu vas construire

Un script qui prend le fichier `test.jpg` (fait par la mission 1) et l'**envoie à l'API**. L'API l'enregistre dans la base de données, et la photo apparaît sur le site, dans le carnet de ton nichoir.

## Pourquoi ?

Jeudi, c'est le **formulaire du site** qui envoyait une photo à l'API. Aujourd'hui, c'est le **Raspberry** qui fait exactement la même demande, mais en Python, sans personne devant l'écran.

## Avant de commencer

- La mission 1 marche : `test.jpg` existe dans le dossier `raspberry`.
- `config.py` est rempli : `API_URL` et `NICHOIR_ID` (voir `config.md`).
- L'API tourne : sur le PC du prof (en classe) ou sur Render.
- Le site est ouvert sur la page de ton nichoir, pour voir la photo arriver.

## Le chemin de la photo

```
Raspberry : python3 3_envoyer_une_photo.py
   │  POST http://192.168.1.50:8000/photos
   │  ├─ nichoir_id = 1          (champ « data »)
   │  └─ photo = test.jpg        (champ « files »)
   ▼  Wi-Fi
API (back/app/features/photos/create_photo/)
   │  endpoint.py → handler.py → repository.py
   ▼
Base de données : une nouvelle ligne dans la table photos
   │
   ▲  la réponse revient : 201 (créée) + les infos de la photo
   ▼
Site : la page du nichoir se recharge toutes les 5 s → la photo apparaît
```

C'est **la même slice** `create_photo` que jeudi : l'API ne fait pas la différence entre le formulaire et le Raspberry.

## Les mots à connaître

| Mot | Ce que ça veut dire |
|---|---|
| **requests** | La bibliothèque Python pour envoyer des demandes HTTP (GET, POST…) |
| **POST** | La demande HTTP pour **créer** quelque chose : ici, une photo |
| **f-string** | Un texte qui commence par `f` et dans lequel on met des variables entre `{ }` : `f"{API_URL}/photos"` |
| **dictionnaire** | Des paires clé → valeur entre accolades : `{"nichoir_id": 1}` |
| **code HTTP** | Le nombre que l'API répond : **201** = créé, **400** = données refusées |

## Ce qui est déjà fait pour toi

- La vérification que `test.jpg` existe.
- L'ouverture du fichier en mode octets : `open(PHOTO, "rb")`.
- Le dictionnaire `fichiers` (la photo à envoyer).
- La gestion de l'erreur « API injoignable » et l'affichage de la réponse.

## Les étapes

Suis les TODO **dans l'ordre**. Après chaque TODO, **efface la ligne `raise NotImplementedError(...)`** juste en dessous, puis relance.

| TODO | Ce que tu écris | Indice |
|---|---|---|
| 1 | La variable `adresse` | Une f-string : l'adresse de l'API (`API_URL`) suivie de `/photos` |
| 2 | La variable `donnees` | Un dictionnaire : la clé `"nichoir_id"` et la valeur `NICHOIR_ID` |
| 3 | La variable `reponse` | `requests.post(adresse, data=…, files=…, timeout=90)` |

> ⚠️ Les TODO 2 et 3 sont **dans** le bloc `with` : ils commencent par **8 espaces**, comme les lignes autour.

> 💡 Bloqué ? Demande à l'IA : *« Avec la bibliothèque Python requests, comment envoyer un fichier image en POST multipart, avec un champ nichoir_id dans data et le fichier dans un champ photo ? Explique chaque ligne simplement. »*

## Lancer et tester

```bash
cd ~/NichoireAll/raspberry
python3 3_envoyer_une_photo.py
```

Tu dois voir (les valeurs changent) :

```
Envoi de test.jpg vers http://192.168.1.50:8000/photos …
Code reçu : 201
Réponse de l'API : {'id': 12, 'nichoir_id': 1, 'species': None, 'image_url': '…/photos/12/image', 'taken_at': '…'}
```

Regarde le site : la photo est arrivée, avec le tampon « Nouveau ! ».

## C'est réussi quand…

- [ ] Plus aucune ligne `raise NotImplementedError` dans le fichier.
- [ ] Le terminal affiche `Code reçu : 201`.
- [ ] La photo apparaît sur le site, dans le carnet de **ton** nichoir.
- [ ] Tu sais expliquer au prof ce que contient la demande (adresse, data, files).

## Ça bloque ?

| Ce que tu vois | Ce que ça veut dire |
|---|---|
| `NotImplementedError: Mission 2, TODO 2…` | Le TODO 1 est fini. Passe au TODO 2 ! |
| `Pas de photo test.jpg dans ce dossier` | Lance d'abord `python3 1_tester_camera.py` |
| `API injoignable` | `API_URL` faux, PC du prof éteint, ou pas le même Wi-Fi |
| `Code reçu : 400` + « Le nichoir n°… n'existe pas » | Mauvais `NICHOIR_ID` dans `config.py` |
| `Code reçu : 400` + « 'nichoir_id' est obligatoire » | La clé du dictionnaire est mal écrite : `"nichoir_id"`, tout en minuscules |
| `IndentationError` | Les lignes dans le `with` doivent avoir 8 espaces devant |
| Ça attend longtemps puis 201 | Normal avec Render : il se réveille (jusqu'à 1 minute) |

## Pour aller plus loin

- Ajoute le champ `"species"` dans `donnees` (par exemple `"Mésange bleue"`) : l'espèce s'affiche sur le site.
- Affiche seulement le numéro de la photo : `reponse.json()["id"]`.

# Mission 2 — Envoyer la photo au site, de A à Z

⏱ **Pour le lancer : 1 minute** (`python3 3_envoyer_une_photo.py`). Le script est **terminé**. Ce guide explique comment on l'a construit, étape par étape : pour comprendre chaque ligne, ou pour le réécrire soi-même.

Ce guide vous tient la main **ligne par ligne**. La règle d'or : **une étape, puis on lance le script, puis on vérifie**. On ne passe à l'étape suivante que si l'étape en cours marche.

---

## Ce qu'on va construire

Un script qui prend la photo `test.jpg` (celle de la mission 1) et l'**envoie au site**. Le site la range dans sa base de données, et elle apparaît dans le carnet de votre nichoir.

```
Raspberry : python3 3_envoyer_une_photo.py
   │
   │ 1. « Bonjour, je suis eleve, voici mon mot de passe »   POST /auth/login
   │    ← « OK, voici ton jeton (ta carte d'accès) »
   │
   │ 2. « Voici une photo pour le nichoir n°1, voici mon jeton »   POST /photos
   ▼    ← « 201 : photo enregistrée, c'est la n°12 »
API (sur le PC du prof ou sur Render)
   │
   ▼
Base de données  →  le site affiche la photo (il se recharge toutes les 5 s)
```

C'est **exactement** ce que faisait le formulaire « Ajouter une photo » du site jeudi. Sauf qu'aujourd'hui, c'est le Raspberry qui le fait, en Python, sans personne devant l'écran.

---

## ÉTAPE 0 — Vérifier que tout est prêt (5 min)

Avant d'écrire une seule ligne, on vérifie les 4 choses dont le script a besoin. Cochez au fur et à mesure.

### 0.1 Le terminal est dans le bon dossier

Ouvrez le terminal du Raspberry (l'icône d'écran noir en haut), puis :

```bash
cd ~/NichoireAll/raspberry
ls
```

✅ Vous devez voir `config.py`, `connexion.py`, `3_envoyer_une_photo.py`…

❌ « No such file or directory » ? Le projet n'est pas récupéré : refaites `git clone` (slide 7.1).

### 0.2 L'API tourne et le Raspberry la voit

Ouvrez le navigateur du Raspberry (Chromium) et tapez l'adresse donnée par le prof, suivie de `/nichoirs`. Par exemple :

```
http://192.168.1.50:8000/nichoirs
```

✅ Vous voyez du texte entre crochets `[ { "id": 1, "name": … } ]` : l'API répond.

❌ La page ne charge pas : l'API est éteinte, ou le Raspberry n'est pas sur le même Wi-Fi que le PC du prof. Appelez le prof.

👉 Notez le **numéro (`id`) de votre nichoir** dans cette liste : il servira à l'étape 0.3.

### 0.3 `config.py` est rempli

Clic droit sur `config.py` → **Thonny**. Vérifiez ces 3 lignes :

```python
API_URL = "http://192.168.1.50:8000"   # l'adresse de l'étape 0.2, SANS /nichoirs à la fin
UTILISATEUR = "eleve"                  # le compte du site
NICHOIR_ID = 1                         # le numéro de VOTRE nichoir (étape 0.2)
```

⚠️ L'adresse est **entre guillemets**. Pas de `/` à la fin.

Enregistrez avec **Ctrl + S**.

### 0.4 Le mot de passe du site est dans le fichier secret `.env`

Le mot de passe n'est jamais dans `config.py` (qui est sur GitHub). Il va dans un fichier secret, `.env` :

```bash
cp .env.example .env
nano .env
```

Dans l'éditeur, remplacez `remplacez-moi` par le mot de passe donné par le prof :

```
MOT_DE_PASSE=le-mot-de-passe-du-prof
```

Enregistrez : **Ctrl + O**, puis **Entrée**, puis quittez : **Ctrl + X**.

> 💡 Le fichier commence par un point : il est **caché** dans le gestionnaire de fichiers. **Ctrl + H** pour le voir.

### 0.5 La photo `test.jpg` existe

```bash
ls test.jpg
```

✅ `test.jpg` s'affiche : parfait, c'est la photo de la mission 1.

❌ « No such file » : la mission 1 n'est pas finie ? Pas grave, prenez une photo à la main pour avancer :

```bash
rpicam-still -o test.jpg
```

---

## ÉTAPE 1 — Les imports : prendre ses outils (5 min)

Un script Python commence par dire de quels **outils** il a besoin. Ouvrez `3_envoyer_une_photo.py` dans Thonny et, sous `# ÉTAPE 1`, écrivez :

```python
from pathlib import Path

import requests

from config import API_URL, NICHOIR_ID
from connexion import se_connecter
```

| Ligne | Ce qu'elle veut dire |
|---|---|
| `from pathlib import Path` | « Prends l'outil `Path` » : il sert à manipuler un **fichier** (savoir s'il existe, l'ouvrir…) |
| `import requests` | « Prends la bibliothèque `requests` » : elle envoie des demandes à un site web (GET, POST…) |
| `from config import API_URL, NICHOIR_ID` | « Va lire dans **notre** fichier `config.py` l'adresse de l'API et le numéro du nichoir » |
| `from connexion import se_connecter` | « Va chercher dans `connexion.py` la fonction qui se connecte au site » (déjà écrite pour vous) |

### ▶️ Test

Enregistrez (**Ctrl + S**), puis dans le terminal :

```bash
python3 3_envoyer_une_photo.py
```

✅ **Rien ne s'affiche, et aucune erreur.** C'est normal : le script prend ses outils, puis s'arrête car il n'a encore rien à faire.

| Erreur | Pourquoi | Solution |
|---|---|---|
| `ModuleNotFoundError: No module named 'config'` | Vous n'êtes pas dans le bon dossier | `cd ~/NichoireAll/raspberry` |
| `ImportError: cannot import name 'NICHOIR_ID'` | Faute de frappe (majuscules !) | Recopiez exactement `NICHOIR_ID` |
| `ModuleNotFoundError: No module named 'requests'` | Rare sur Raspberry Pi OS | Appelez le prof |

---

## ÉTAPE 2 — Vérifier que la photo existe (5 min)

Si `test.jpg` n'existe pas, inutile d'aller plus loin : on prévient et on s'arrête. Sous `# ÉTAPE 2`, écrivez :

```python
PHOTO = Path("test.jpg")

if not PHOTO.exists():
    print("Pas de photo test.jpg : lancez d'abord la mission 1.")
    raise SystemExit(1)
```

| Ligne | Ce qu'elle veut dire |
|---|---|
| `PHOTO = Path("test.jpg")` | On range dans la variable `PHOTO` le fichier `test.jpg`. Le nom est en MAJUSCULES : c'est une **constante**, elle ne changera pas |
| `if not PHOTO.exists():` | « Si la photo **n'existe pas** » (`not` = le contraire) |
| `print(...)` | On affiche un message clair (4 espaces devant : on est **dans** le `if`) |
| `raise SystemExit(1)` | On **arrête le script** tout de suite. Le `1` veut dire « arrêté à cause d'un problème » |

> ⚠️ **Le décalage (indentation) compte en Python.** Les 2 lignes sous le `if` commencent par **4 espaces** (ou une tabulation dans Thonny). C'est comme ça que Python sait qu'elles sont « dans » le `if`.

### ▶️ Test en 2 temps

**Test 1 — on simule une photo absente :** renommez la photo, lancez, puis remettez son nom.

```bash
mv test.jpg cache.jpg
python3 3_envoyer_une_photo.py
mv cache.jpg test.jpg
```

✅ Le premier lancement affiche : `Pas de photo test.jpg : lancez d'abord la mission 1.`

**Test 2 — la photo est là :**

```bash
python3 3_envoyer_une_photo.py
```

✅ Rien ne s'affiche : la photo existe, le script continue (et s'arrête, car la suite n'est pas écrite).

| Erreur | Pourquoi | Solution |
|---|---|---|
| `IndentationError: expected an indented block` | Les lignes sous le `if` ne sont pas décalées | Ajoutez 4 espaces devant `print` et `raise` |
| `SyntaxError` sur la ligne du `if` | Il manque les **deux-points** `:` à la fin | `if not PHOTO.exists():` |

---

## ÉTAPE 3 — L'adresse où envoyer la photo (3 min)

L'API attend les photos à l'adresse `/photos`, juste après son adresse de base. Sous `# ÉTAPE 3` :

```python
adresse = f"{API_URL}/photos"
print(f"Envoi de test.jpg vers {adresse} …")
```

| Ligne | Ce qu'elle veut dire |
|---|---|
| `f"{API_URL}/photos"` | Une **f-string** : un texte qui commence par `f`, où ce qui est entre `{ }` est remplacé par la valeur de la variable. `"http://192.168.1.50:8000"` + `"/photos"` |
| `print(f"…")` | On affiche l'adresse : pratique pour vérifier qu'elle est juste |

### ▶️ Test

```bash
python3 3_envoyer_une_photo.py
```

✅ Vous voyez : `Envoi de test.jpg vers http://192.168.1.50:8000/photos …` (avec **votre** adresse).

❌ Vous voyez `{API_URL}` écrit tel quel ? Vous avez oublié le `f` devant les guillemets.

❌ Vous voyez `//photos` (deux barres) ? Enlevez le `/` à la fin de `API_URL` dans `config.py`.

---

## ÉTAPE 4 — Se connecter au site (5 min)

Le site refuse les photos des visiteurs : seuls les comptes **connectés** peuvent en ajouter. On se connecte donc d'abord, avec le compte `eleve`. La fonction `se_connecter()` est déjà écrite dans `connexion.py` : elle envoie le nom (`config.py`) et le mot de passe (`.env`) au site, et récupère un **jeton**, comme une carte d'accès.

Sous `# ÉTAPE 4` :

```python
entete = se_connecter()
print("Connecté au site !")
```

| Ligne | Ce qu'elle veut dire |
|---|---|
| `entete = se_connecter()` | On appelle la fonction, et on garde ce qu'elle renvoie dans `entete` : `{"Authorization": "Bearer <le jeton>"}`. On montrera ce jeton à chaque envoi |
| `print(...)` | Si cette ligne s'affiche, la connexion a marché |

### ▶️ Test

```bash
python3 3_envoyer_une_photo.py
```

✅ Vous voyez l'adresse, puis `Connecté au site !`

Si ça rate, Python affiche un long message rouge : **lisez la DERNIÈRE ligne**, c'est elle qui explique.

| Dernière ligne du message | Pourquoi | Solution |
|---|---|---|
| `Fichier secret absent…` | Le fichier `.env` n'existe pas | Étape 0.4 |
| `Mettez le vrai mot de passe dans raspberry/.env` | `.env` contient encore `remplacez-moi` | Étape 0.4 |
| `Connexion refusée (401)` | Mauvais mot de passe ou mauvais `UTILISATEUR` | Revérifiez `.env` et `config.py` |
| `Connexion refusée (429)` | Trop d'essais ratés | Attendez 5 minutes |
| `ConnectionError` (long message rouge) | L'API ne répond pas | Étape 0.2 |

---

## ÉTAPE 5 — Ouvrir la photo et préparer l'envoi (7 min)

Une photo n'est pas du texte : c'est une suite d'**octets** (des nombres). On ouvre donc le fichier en mode « lecture d'octets », puis on prépare les **deux choses** que l'API attend : le numéro du nichoir, et la photo.

Sous `# ÉTAPE 5` :

```python
with open(PHOTO, "rb") as fichier:
    donnees = {"nichoir_id": NICHOIR_ID}
    fichiers = {"photo": ("test.jpg", fichier, "image/jpeg")}
```

| Morceau | Ce qu'il veut dire |
|---|---|
| `with open(PHOTO, "rb") as fichier:` | « Ouvre la photo, appelle-la `fichier`, et **referme-la toute seule** à la fin du bloc ». `"rb"` = **r**ead **b**inary : lire des octets |
| `donnees = {"nichoir_id": NICHOIR_ID}` | Un **dictionnaire** (clé → valeur) : les infos en texte. La clé doit s'appeler **exactement** `nichoir_id` : c'est le nom que l'API attend |
| `fichiers = {"photo": (…)}` | Un 2<sup>e</sup> dictionnaire pour le fichier. La clé `photo` est le nom que l'API attend |
| `("test.jpg", fichier, "image/jpeg")` | Un **tuple** de 3 infos : le nom du fichier, le fichier ouvert, et son type (une image JPEG) |

> 🔗 Jeudi, le formulaire HTML du site envoyait exactement ces deux champs : `nichoir_id` et `photo`. C'est le **même contrat** entre le front et l'API.

> ⚠️ Les 2 lignes `donnees` et `fichiers` sont décalées de **4 espaces** : elles sont **dans** le bloc `with`.

### ▶️ Test

```bash
python3 3_envoyer_une_photo.py
```

✅ Comme à l'étape 4 : l'adresse, puis `Connecté au site !`. Rien de nouveau ne s'affiche, mais **aucune erreur** : le fichier s'ouvre bien.

❌ `IndentationError` : vérifiez les 4 espaces devant `donnees` et `fichiers`.

---

## ÉTAPE 6 — Envoyer ! (5 min)

Tout est prêt : on envoie une demande **POST** à l'API, avec les données, le fichier et le jeton. Cette ligne se met **dans** le bloc `with` (4 espaces devant), juste sous `fichiers = …` : le fichier doit encore être ouvert pendant l'envoi.

```python
    reponse = requests.post(adresse, data=donnees, files=fichiers, headers=entete, timeout=90)
```

| Morceau | Ce qu'il veut dire |
|---|---|
| `requests.post(adresse, …)` | Envoie une demande **POST** (« crée quelque chose ») à l'adresse de l'étape 3 |
| `data=donnees` | Les infos en texte : le numéro du nichoir |
| `files=fichiers` | Le fichier : la photo |
| `headers=entete` | L'**en-tête** avec le jeton de l'étape 4 : « je suis connecté, voici ma carte » |
| `timeout=90` | On attend au maximum 90 secondes. Sur Render, l'API peut mettre une minute à se réveiller |
| `reponse = …` | On garde la réponse de l'API dans la variable `reponse` |

Votre bloc ressemble maintenant à ça :

```python
with open(PHOTO, "rb") as fichier:
    donnees = {"nichoir_id": NICHOIR_ID}
    fichiers = {"photo": ("test.jpg", fichier, "image/jpeg")}
    reponse = requests.post(adresse, data=donnees, files=fichiers, headers=entete, timeout=90)
```

### ▶️ Test

```bash
python3 3_envoyer_une_photo.py
```

✅ Aucune erreur… et regardez le **site**, sur la page de votre nichoir : **la photo est arrivée** (attendez 5 secondes) ! 🎉

Mais le terminal ne dit rien : on ne sait pas ce que l'API a répondu. C'est l'étape 7.

---

## ÉTAPE 7 — Afficher la réponse de l'API (3 min)

L'API répond toujours par un **code** (un nombre) et un petit texte en JSON. Sous `# ÉTAPE 7`, **sans décalage** (le fichier est déjà refermé, on n'en a plus besoin) :

```python
print("Code reçu :", reponse.status_code)
print("Réponse de l'API :", reponse.json())
```

| Ligne | Ce qu'elle veut dire |
|---|---|
| `reponse.status_code` | Le code de la réponse. **201** = « créé » : la photo est enregistrée |
| `reponse.json()` | Le texte JSON de la réponse, transformé en dictionnaire Python |

### ▶️ Test final

```bash
python3 3_envoyer_une_photo.py
```

✅ Vous devez voir (les valeurs changent) :

```
Envoi de test.jpg vers http://192.168.1.50:8000/photos …
Connecté au site !
Code reçu : 201
Réponse de l'API : {'id': 12, 'nichoir_id': 1, 'species': None, 'image_url': '…/photos/12/image', 'taken_at': '…'}
```

Et une **deuxième** photo est arrivée sur le site.

### Les codes que l'API peut répondre

| Code | Ce que ça veut dire | Solution |
|---|---|---|
| **201** | ✅ Créé : la photo est enregistrée | Bravo ! |
| **400** + `Le nichoir n°… n'existe pas.` | Mauvais `NICHOIR_ID` | Corrigez `config.py` (étape 0.2) |
| **400** + `Ce fichier n'est pas une vraie image JPEG ou PNG.` | `test.jpg` n'est pas une vraie photo | Reprenez-la : `rpicam-still -o test.jpg` |
| **401** | Pas connecté (jeton absent ou expiré) | Vérifiez `headers=entete` à l'étape 6 |
| **413** | Photo trop lourde (plus de 5 Mo) | Prenez une photo plus petite |

---

## Votre fichier complet

À la fin, `3_envoyer_une_photo.py` ressemble à ça (les commentaires `# ÉTAPE` en plus) :

```python
from pathlib import Path

import requests

from config import API_URL, NICHOIR_ID
from connexion import se_connecter

PHOTO = Path("test.jpg")

if not PHOTO.exists():
    print("Pas de photo test.jpg : lancez d'abord la mission 1.")
    raise SystemExit(1)

adresse = f"{API_URL}/photos"
print(f"Envoi de test.jpg vers {adresse} …")

entete = se_connecter()
print("Connecté au site !")

with open(PHOTO, "rb") as fichier:
    donnees = {"nichoir_id": NICHOIR_ID}
    fichiers = {"photo": ("test.jpg", fichier, "image/jpeg")}
    reponse = requests.post(adresse, data=donnees, files=fichiers, headers=entete, timeout=90)

print("Code reçu :", reponse.status_code)
print("Réponse de l'API :", reponse.json())
```

## C'est réussi quand…

- [ ] Le terminal affiche `Code reçu : 201`.
- [ ] La photo apparaît sur le site, dans le carnet de **votre** nichoir.
- [ ] Vous savez expliquer au prof les 2 demandes envoyées : la connexion (`/auth/login`), puis la photo (`/photos`) avec le jeton.
- [ ] Vous savez dire ce que contiennent `data`, `files` et `headers`.

## Pour aller plus loin

1. **L'espèce :** ajoutez `"species": "Mésange bleue"` dans `donnees`. Le nom de l'oiseau s'affiche sous la photo sur le site.
2. **Un message clair si l'API est éteinte :** entourez les étapes 4 à 6 d'un `try:` … `except requests.RequestException:` qui affiche « API injoignable » au lieu du long message rouge.
3. **Juste le numéro :** affichez seulement `reponse.json()["id"]` : « Photo n°12 enregistrée ».
4. **Et ensuite ?** Le script `4_nichoir.py` fait la même chose… mais tout seul, à chaque fois que le détecteur voit un oiseau.

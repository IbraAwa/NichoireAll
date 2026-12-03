# Nichoir connecté — le site et son API

Tout le projet est dans ce dossier. Ouvre **ce dossier** dans VS Code (Fichier → Ouvrir le dossier…), et tu as tout sous la main.

```
nichoir-workspace/
├── README.md        ← tu es ici
├── PROMPT_IA.md     ← comment demander de l'aide à une IA
├── back/            ← l'API en Python : elle garde les données
└── front/           ← le site : les pages que l'on voit dans le navigateur
```

## Back, front : qui fait quoi ?

```
  front (navigateur)                      back (Python)                 base de données
┌────────────────────┐   fetch(...)    ┌───────────────────┐   SQL    ┌──────────────┐
│ index.html         │ ──────────────▶ │ API Flask         │ ───────▶ │ nichoir.db   │
│ nichoir.html       │ ◀────────────── │ localhost:8000    │ ◀─────── │ (un fichier) │
└────────────────────┘     JSON        └───────────────────┘          └──────────────┘
```

- Le **front** affiche et envoie des demandes avec `fetch`.
- Le **back** reçoit les demandes, vérifie, et parle à la base.
- Ils se parlent en **JSON**.

## Démarrer

**Installer Python** (une seule fois) : sur https://www.python.org/downloads, cliquez sur le gros bouton jaune.
Dans l'installeur, **cochez « Add python.exe to PATH »**, puis « Install Now ». Pas besoin d'être administrateur.
Pas le droit d'installer un programme ? Prenez « Python 3.13 » dans le Microsoft Store.

Pas de Node.js à installer : le front s'ouvre d'un double-clic.

**1. Le back** — dans un terminal VS Code (Terminal → Nouveau terminal) :

```bash
cd back
pip install -r requirements.txt     # une seule fois : installe Flask
python run.py
```

Laisse ce terminal ouvert : c'est ton API. Teste-la en ouvrant http://localhost:8000/nichoirs dans le navigateur.

**2. Le front** — double-clique sur `front/index.html`. C'est tout.

> Les fois suivantes : `cd back` puis `python run.py`.
> Remettre la base comme au début : `python reset_db.py` (dans le dossier `back`).

## Les routes de l'API

| Méthode | Route | Rôle | État |
|---|---|---|---|
| `GET` | `/nichoirs` | Liste des nichoirs | ✅ fait |
| `POST` | `/nichoirs` | Ajouter un nichoir | ✅ fait (exemple) |
| `PUT` | `/nichoirs/<id>` | Modifier un nichoir | 🛠 **Mission 3** |
| `DELETE` | `/nichoirs/<id>` | Supprimer un nichoir et ses photos | 🛠 **Mission 2** |
| `GET` | `/photos` · `/photos?nichoir_id=2` | Liste des photos | ✅ fait |
| `POST` | `/photos` | Ajouter une photo | ✅ fait (exemple) |
| `GET` | `/photos/<id>/image` | Afficher une image | ✅ fait |
| `DELETE` | `/photos/<id>` | Supprimer une photo | 🛠 **Mission 1** |

Toutes ces requêtes sont prêtes dans `back/requests.http` (extension VS Code **REST Client**).

## La règle d'or : une vertical slice

Une fonctionnalité = **un dossier** = **toujours les 3 mêmes fichiers**.

```
back/app/features/photos/delete_photo/
├── endpoint.py     Le HTTP     : reçoit la demande, répond avec un code (200, 404...)
├── handler.py      Les règles  : vérifie les données (« le nom est obligatoire »)
└── repository.py   Le SQL      : lit ou écrit dans la base
```

Pourquoi ? Parce que tout ce qui concerne « supprimer une photo » est **au même endroit**. Pour ajouter une fonctionnalité, on ajoute un dossier, sans toucher aux autres. Et quand tu demandes de l'aide à une IA, tu peux lui dire exactement quoi faire (voir `PROMPT_IA.md`).

## Les missions

Les dossiers des missions sont **déjà créés** : les fichiers sont là, avec des `TODO` à compléter, et un `README.md` qui t'explique tout. Tant qu'une mission n'est pas finie, l'API répond **501 « Pas encore codé »**.

| Mission | Ce que tu construis | Où commencer | Temps |
|---|---|---|---|
| **1** | Supprimer une photo | `back/app/features/photos/delete_photo/README.md` | ~45 min |
| **2** | Supprimer un nichoir | `back/app/features/nichoirs/delete_nichoir/README.md` | ~30 min |
| **3** | Modifier un nichoir | `back/app/features/nichoirs/update_nichoir/README.md` | ~1 h |

Fais-les **dans l'ordre** : chaque mission s'appuie sur la précédente. Pour chacune : le back d'abord (tu le testes), puis le front.

## Les exemples complets à copier

Ce qui est déjà codé sert de **modèle**. Quand tu bloques, regarde comment c'est fait ici :

| Je veux… | Regarde |
|---|---|
| une slice qui **reçoit du JSON** et le vérifie | `back/app/features/nichoirs/create_nichoir/` |
| une slice qui **lit** la base | `back/app/features/nichoirs/get_nichoirs/` |
| un **404** dans un endpoint | `back/app/features/photos/get_photo_image/endpoint.py` |
| un `fetch` qui **envoie du JSON** | `ajouterNichoir()` dans `front/nichoirs.js` |
| un `fetch` qui **envoie un fichier** | `ajouterPhoto()` dans `front/nichoir.js` |
| un `fetch` qui **lit** des données | `chargerPhotos()` dans `front/nichoir.js` |

## Le front

| Page | Fichiers | Ce qu'elle montre |
|---|---|---|
| Accueil | `index.html` + `nichoirs.js` | Tous les nichoirs recensés, avec leur lieu. Formulaire pour en ajouter un |
| Un nichoir | `nichoir.html?id=2` + `nichoir.js` | Sa dernière photo en direct (mise à jour toutes les 5 s) et son carnet. Formulaire pour envoyer une photo |

`commun.js` contient l'adresse de l'API et des petites fonctions utilisées par les deux pages. `style.css` contient le style.

Si une image ne charge pas (pas d'internet), un oiseau dessiné la remplace : c'est normal.

## Ça ne marche pas ?

| Ce que tu vois | Solution |
|---|---|
| « API injoignable » sur le site | Le terminal avec `python run.py` est fermé ou affiche une erreur |
| `python` n'est pas reconnu | Réinstalle Python en cochant « Add python.exe to PATH » |
| `No module named flask` | Tu as oublié `pip install -r requirements.txt` (dans le dossier `back`) |
| `pip` n'est pas reconnu | Tape `python -m pip install -r requirements.txt` |
| `python` ouvre le Microsoft Store | La case « Add python.exe to PATH » n'était pas cochée : relance l'installeur |
| Rien ne change sur le site après une modification du JS | Recharge la page : Ctrl + F5 |
| Rien ne change dans l'API après une modification du Python | Regarde le terminal : il redémarre seul, sauf s'il y a une erreur (elle est écrite en rouge) |

## Envoyer une photo depuis le Raspberry du nichoir

```python
import requests

with open("photo.jpg", "rb") as f:
    r = requests.post(
        "http://<IP_DU_PC>:8000/photos",
        data={"nichoir_id": 1},
        files={"photo": ("photo.jpg", f, "image/jpeg")},
    )
print(r.status_code, r.json())
```

L'IP du PC s'obtient avec `ipconfig` (Windows). Le PC et le Raspberry doivent être sur le même réseau.

---

Photos de démo : Wikimedia Commons, licences libres (CC BY-SA / GFDL).

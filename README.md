# Nichoir connecté — le site et son API

Tout le projet est dans ce dossier. Ouvre **ce dossier** dans VS Code (Fichier → Ouvrir le dossier…), et tu as tout sous la main.

```
NichoireAll/
├── README.md           ← tu es ici
├── PROMPT_IA.md        ← comment demander de l'aide à une IA
├── back/               ← l'API en Python : elle garde les données
├── front/              ← le site : les pages que l'on voit dans le navigateur (bonus direct : front/BONUS_DIRECT.md)
├── slides/             ← les slides en PDF, à télécharger
├── SECURITE.md         ← l'audit de sécurité : les failles testées et corrigées
├── raspberry/          ← les scripts du nichoir (caméra + détecteur) : voir raspberry/README.md
└── docker-compose.yml  ← lancer l'API pour toute la classe sur le PC du prof
```

## 📥 Les slides du jour 3 (à télécharger)

**[⬇️ Télécharger le PDF des slides du jour 3](https://github.com/IbraAwa/NichoireAll/raw/main/slides/Nichoir-connecte-Jour-3.pdf)**

**[⬇️ Télécharger « Lancer le nichoir » : le pas à pas pour tout lancer sur le Raspberry](https://github.com/IbraAwa/NichoireAll/raw/main/slides/Lancer-le-nichoir.pdf)**

**[⬇️ Télécharger l'aide-mémoire : quoi taper à la place des exemples des slides](https://github.com/IbraAwa/NichoireAll/raw/main/slides/Aide-memoire-Jour-3.pdf)**

## 📋 Le cahier des charges : du prototype au vrai nichoir dans le jardin

**[⬇️ Télécharger le cahier des charges complet (PDF, 185 slides)](https://github.com/IbraAwa/NichoireAll/raw/main/slides/Cahier-des-charges-Nichoir-connecte.pdf)**

Tout pour commander, construire, connecter et mettre en ligne de vrais nichoirs : exigences, matériel, énergie (secteur, PoE, solaire), réseau jusqu'au nichoir, plans du nichoir à grenier technique, logiciel, hébergement en production, fournisseurs et budget en 3 gammes, cadre légal, planning, tests, maintenance et risques.

Un clic suffit : pas besoin de cloner le projet. Le PDF s'ouvre sur n'importe quel ordinateur, même sans internet.

## 🔐 La connexion : qui a le droit de faire quoi ?

| Rôle | Comment | Ce qu'il peut faire |
|---|---|---|
| **Visiteur** | pas connecté | **Regarder** : la liste des nichoirs et les photos de chaque nichoir (toutes les routes `GET`) |
| **Élève** | compte `eleve` | Tout : créer, modifier, supprimer des nichoirs et des photos |
| **Professeur** | compte `prof` | Tout (mêmes droits que l'élève pour l'instant) |

**Les comptes** `prof` et `eleve`. Leurs mots de passe ne sont **ni dans le code, ni sur GitHub** : ils sont dans un fichier secret.

- **Sur votre ordinateur** : au premier lancement de l'API (`python run.py`), le fichier `back/.env` est créé tout seul, avec des mots de passe tirés au hasard. Ouvrez-le dans VS Code pour les lire ou les changer, puis relancez l'API. Ce fichier est dans `.gitignore` : il ne part jamais sur GitHub. Le modèle est `back/.env.example`.
- **Sur Render** : voir la section « L'API en ligne » plus bas.
- **Mot de passe changé dans `.env`** + API relancée : le nouveau mot de passe s'applique, et les sessions ouvertes avec l'ancien sont fermées.

**Comment ça marche (tout est en vertical slices dans `back/app/features/auth/`) :**

| Slice | Route | Ce qu'elle fait |
|---|---|---|
| `login` | `POST /auth/login` | Vérifie le mot de passe, crée une **session** dans la base, renvoie un jeton tiré au hasard |
| `moi` | `GET /auth/moi` | Dit qui fait la demande, et jusqu'à quand la session est valable |
| `logout` | `POST /auth/logout` | Supprime la session : le jeton ne marche plus, même s'il a été copié |

1. Le site garde le jeton dans le navigateur et l'envoie avec chaque demande protégée : `Authorization: Bearer <jeton>`.
2. `@connexion_requise` (dans `back/app/securite.py`) retrouve la session : absente ou expirée → **401**.
3. Une session dure **8 heures** (réglable : `DUREE_SESSION_HEURES`). Au chargement de chaque page, le site redemande `/auth/moi` : une session fermée ou expirée repasse en visiteur.
4. Côté site, les visiteurs ne voient pas les boutons et formulaires (classe CSS `reserve-connecte`).
5. 5 mauvais mots de passe depuis la même adresse → **5 minutes d'attente** (429).

La sécurité complète (failles testées et corrigées) est expliquée dans **[SECURITE.md](SECURITE.md)**.

Pour donner plus tard des droits différents au professeur et à l'élève : modifier `ROLES_ECRITURE` dans `back/app/securite.py` (et `peutModifier()` dans `front/commun.js`).

Le Raspberry se connecte lui aussi avant d'envoyer ses photos : `UTILISATEUR` et `MOT_DE_PASSE` dans `raspberry/config.py`.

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

## Démarrer (pas à pas, en 10 étapes)

Le détail illustré, écran par écran, est dans les slides du Jour 2 (partie 05 « Installer le projet »).

**Une seule fois :**

1. **Installer Python** : sur https://www.python.org/downloads, gros bouton jaune. Dans l'installeur, **cochez « Add python.exe to PATH »**, puis « Install Now ». Pas besoin d'être administrateur. (Pas le droit d'installer ? « Python 3.13 » dans le Microsoft Store.)
2. **Installer Git** : sur https://git-scm.com, « Download for Windows », puis Next, Next… sans rien changer. **Fermez et rouvrez VS Code** ensuite.
3. **Ouvrir le terminal** : dans VS Code, menu Terminal → Nouveau terminal.
4. **Copier le projet** :
   ```powershell
   cd Documents
   git clone https://github.com/IbraAwa/NichoireAll
   ```
   (Pas de Git ? Sur GitHub : bouton vert Code → Download ZIP → clic droit → Extraire tout.)
5. **Ouvrir le dossier** : Fichier → Ouvrir le dossier… → Documents → NichoireAll. À gauche, vous devez voir `back` et `front`.
6. **Débloquer Windows** (Execution Policy) — sinon l'étape 8 affiche « l'exécution de scripts est désactivée » :
   ```powershell
   Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
   ```
   Si une question s'affiche, tapez `O` puis Entrée. Toujours bloqué ? Dans le terminal, flèche ˅ à côté du + → **Command Prompt** : les commandes suivantes y marchent pareil.
7. **Créer le venv** (la trousse du projet) :
   ```powershell
   cd back
   python -m venv .venv
   ```
8. **Activer le venv** : `.venv\Scripts\activate` → la ligne doit commencer par `(.venv)`. (Mac : `source .venv/bin/activate`)
9. **Installer Flask** : `pip install -r requirements.txt` → « Successfully installed ».
10. **Lancer l'API** : `python run.py`, puis ouvrez http://localhost:8000/nichoirs. Laissez ce terminal ouvert (Ctrl + C pour arrêter).

**Le front** : double-cliquez sur `front/index.html`. Pas de Node.js à installer.

**Les fois suivantes :**

```powershell
cd back
.venv\Scripts\activate
python run.py
```

> Remettre la base comme au début : `python reset_db.py` (dans le dossier `back`, venv activé).

## Les routes de l'API

| Méthode | Route | Rôle | Qui ? |
|---|---|---|---|
| `POST` | `/auth/login` | Se connecter : renvoie un jeton | tout le monde |
| `GET` | `/auth/moi` | Qui suis-je ? | tout le monde |
| `POST` | `/auth/logout` | Se déconnecter : supprime la session | tout le monde |
| `GET` | `/nichoirs` | Liste des nichoirs | tout le monde (visiteur compris) |
| `POST` | `/nichoirs` | Ajouter un nichoir | 🔐 connecté |
| `PUT` | `/nichoirs/<id>` | Modifier un nichoir | 🔐 connecté |
| `DELETE` | `/nichoirs/<id>` | Supprimer un nichoir et ses photos | 🔐 connecté |
| `PUT` | `/nichoirs/<id>/flux` | Le Raspberry annonce l'adresse de son direct vidéo (`5_flux_video.py`) | 🔐 connecté |
| `GET` | `/photos` · `/photos?nichoir_id=2` | Liste des photos | tout le monde (visiteur compris) |
| `POST` | `/photos` | Ajouter une photo | 🔐 connecté |
| `GET` | `/photos/<id>/image` | Afficher une image | tout le monde (visiteur compris) |
| `DELETE` | `/photos/<id>` | Supprimer une photo | 🔐 connecté |

🔐 = en-tête `Authorization: Bearer <jeton>` obligatoire, sinon **401**.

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

- **Site et API** : les missions (supprimer une photo, supprimer un nichoir, modifier un nichoir) sont déjà codées. Leurs `README.md` restent là pour expliquer le code.
- **Raspberry** : tous les scripts sont terminés et commentés ligne par ligne (voir [raspberry/README.md](raspberry/README.md)). Pas à pas pour tout lancer : [LANCER_LE_NICHOIR.md](LANCER_LE_NICHOIR.md) et le PDF `slides/Lancer-le-nichoir.pdf`.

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
| `No module named flask` | Pas de `(.venv)` au début de la ligne : `.venv\Scripts\activate`. Ou `pip install -r requirements.txt` oublié |
| « l'exécution de scripts est désactivée » | Étape 6 (`Set-ExecutionPolicy`), ou passe au terminal Command Prompt |
| `git` n'est pas reconnu | Installe Git (étape 2), puis ferme et rouvre VS Code |
| Impossible de trouver le chemin « Documents » | Tes Documents sont dans OneDrive : `cd OneDrive\Documents` |
| `pip` n'est pas reconnu | Tape `python -m pip install -r requirements.txt` |
| `python` ouvre le Microsoft Store | La case « Add python.exe to PATH » n'était pas cochée : relance l'installeur |
| Rien ne change sur le site après une modification du JS | Recharge la page : Ctrl + F5 |
| Rien ne change dans l'API après une modification du Python | Regarde le terminal : il redémarre seul, sauf s'il y a une erreur (elle est écrite en rouge) |

## L'API pour toute la classe (PC du prof, avec Docker)

D'abord, une seule fois : le fichier secret des mots de passe.

```bash
cp back/.env.example back/.env     # Windows : copy back\.env.example back\.env
```

Ouvrez `back/.env` et remplacez les deux `remplacez-moi` par vos mots de passe (8 caractères minimum). Puis :

```bash
docker compose up --build
```

L'API écoute sur le port 8000 de ce PC. Son adresse pour les Raspberry et les sites : `http://<IP du PC>:8000` (IP donnée par `ipconfig`, ligne « Adresse IPv4 » de la carte Wi-Fi).
Windows demande d'autoriser Docker dans le pare-feu : acceptez pour les **réseaux privés**. La base est gardée dans un volume Docker : elle survit aux redémarrages.

Pour qu'un site affiche les photos de toute la classe, mettez cette adresse dans `API_URL` (fichier `front/commun.js`).

## L'API en ligne (Render)

Sur render.com : **New → Web Service** → le repo `NichoireAll`, puis :

| Réglage | Valeur |
|---|---|
| Root Directory | `back` |
| Build Command | `pip install -r requirements.txt` |
| Start Command | `gunicorn --workers 1 --threads 4 "app:create_app()"` |
| Instance Type | Free |
| Secrets | Onglet **Environment** → **Secret Files** → fichier `.env`, avec le contenu de `back/.env.example` rempli (vos vrais mots de passe). Ou bien **Add from .env** pour créer les variables d'un coup. |
| Variable en plus | `TRUST_PROXY` = `1` (Render est un relais : sans ça, l'anti-force brute bloquerait tout le monde d'un coup) |

⚠️ Version gratuite : le serveur s'endort après 15 minutes sans visite (1 minute pour se réveiller), et la base SQLite est effacée à chaque redémarrage. Parfait pour une démo ; pour garder les photos, il faut une base PostgreSQL ou un disque payant.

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

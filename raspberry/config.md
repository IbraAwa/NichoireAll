# config.py — les réglages de ton nichoir

⏱ **5 minutes.** C'est le **seul** fichier que tu modifies sans TODO : tu y écris les réglages de **ton** nichoir.

## Pourquoi un fichier de réglages ?

Les 4 scripts ont besoin des mêmes informations : l'adresse de l'API, le numéro du nichoir, la broche du détecteur… Plutôt que de les recopier dans chaque script, on les écrit **une seule fois** ici. Chaque script les lit avec une ligne comme :

```python
from config import API_URL, NICHOIR_ID
```

> ⚠️ Cette ligne ne marche que si tu lances le script **depuis le dossier `raspberry`**. Sinon : `ModuleNotFoundError: No module named 'config'`. Solution : `cd ~/NichoireAll/raspberry`.

## Ouvrir le fichier

1. Dans le gestionnaire de fichiers du Raspberry, va dans `NichoireAll` → `raspberry`.
2. Clic droit sur `config.py` → **Thonny** (l'éditeur Python du Raspberry).
3. Modifie, puis **Ctrl + S** pour enregistrer.

## Les réglages, un par un

| Réglage | Ce que c'est | Ce que tu mets |
|---|---|---|
| `API_URL` | L'adresse de l'API qui reçoit les photos | **En classe** : `"http://IP-DU-PC-DU-PROF:8000"` (l'adresse est au tableau). **En ligne** : l'adresse Render, `"https://….onrender.com"`, **sans** `:8000` |
| `UTILISATEUR` | Le compte du site avec lequel le Raspberry se connecte à l'API (elle refuse les photos des visiteurs) | `eleve` |
| `NICHOIR_ID` | Le numéro de **ton** nichoir dans la base | **Automatique** : lu dans le nom du compte du Raspberry (`nichoire-3` → 3). Sinon, le nichoir 1 |
| `PIR_GPIO` | La broche où arrive le fil **OUT** du détecteur | `17` (= la broche physique n° **11**). Ne change pas si tu as suivi le branchement des slides |
| `PAUSE_APRES_PHOTO` | Le nombre de secondes d'attente entre deux photos | `10`. Plus petit = plus de photos du même oiseau |
| `TAILLE_PHOTO` | La taille des photos, en pixels | `(1296, 972)` : nette et assez légère pour l'envoi |

## Le mot de passe : dans le fichier secret `.env`

Le mot de passe du compte du site n'est **pas** dans `config.py` (qui est sur GitHub). Il est dans `raspberry/.env`, un fichier qui ne part jamais sur GitHub :

```bash
cd ~/NichoireAll/raspberry
cp .env.example .env
nano .env        # remplacez « remplacez-moi » par le mot de passe donné par le prof
```

Enregistrez avec **Ctrl + O**, Entrée, puis quittez avec **Ctrl + X**.

## Les pièges

| Ce que tu vois | Pourquoi | Solution |
|---|---|---|
| « Fichier secret absent » ou « Mettez le vrai mot de passe » | Le fichier `.env` manque ou contient encore `remplacez-moi` | Voir « Le mot de passe » ci-dessus |
| « Connexion refusée (401) » | Mauvais mot de passe dans `.env` | Redemandez-le au prof |
| `SyntaxError` en lançant un script | Un guillemet ou une parenthèse a sauté dans `config.py` | L'adresse doit être **entre guillemets** : `"http://…"` |
| `API injoignable` | L'adresse est fausse | Vérifie l'IP au tableau, et le `:8000` en classe |
| Code `400` « Le nichoir n°… n'existe pas » | Mauvais `NICHOIR_ID` | Vérifiez le compte du Raspberry (`nichoire-N`), ou demandez au prof de créer ce nichoir |

## C'est réussi quand…

- [ ] `API_URL` contient l'adresse donnée par le prof, entre guillemets.
- [ ] `python3 -c "import config; print(config.NICHOIR_ID)"` affiche le numéro de ton groupe.
- [ ] Le fichier est enregistré (Ctrl + S).

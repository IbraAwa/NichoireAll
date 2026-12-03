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
| `UTILISATEUR` / `MOT_DE_PASSE` | Le compte avec lequel le Raspberry se connecte à l'API : elle refuse les photos des visiteurs | Le compte élève donné par le prof (`eleve` / `nichoir-eleve` par défaut) |
| `NICHOIR_ID` | Le numéro de **ton** nichoir dans la base | Le numéro affiché sur le site, sur la page de ton nichoir |
| `PIR_GPIO` | La broche où arrive le fil **OUT** du détecteur | `17` (= la broche physique n° **11**). Ne change pas si tu as suivi le branchement des slides |
| `PAUSE_APRES_PHOTO` | Le nombre de secondes d'attente entre deux photos | `10`. Plus petit = plus de photos du même oiseau |
| `TAILLE_PHOTO` | La taille des photos, en pixels | `(1296, 972)` : nette et assez légère pour l'envoi |

## Les pièges

| Ce que tu vois | Pourquoi | Solution |
|---|---|---|
| `SyntaxError` en lançant un script | Un guillemet ou une parenthèse a sauté dans `config.py` | L'adresse doit être **entre guillemets** : `"http://…"` |
| `API injoignable` | L'adresse est fausse | Vérifie l'IP au tableau, et le `:8000` en classe |
| Code `400` « Le nichoir n°… n'existe pas » | Mauvais `NICHOIR_ID` | Regarde le bon numéro sur le site |

## C'est réussi quand…

- [ ] `API_URL` contient l'adresse donnée par le prof, entre guillemets.
- [ ] `NICHOIR_ID` est le numéro de ton nichoir.
- [ ] Le fichier est enregistré (Ctrl + S).

# Branche `nichoir-termine` : le nichoir complet, prêt à brancher

Cette branche contient **tout le code terminé** : les missions 1 et 2 sont corrigées (commentées ligne par ligne), et `config.py` est déjà rempli.

- L'adresse de l'API = le PC du prof, sur le Wi-Fi **EDU**.
- Le numéro du nichoir est trouvé **tout seul** grâce au compte du Raspberry : `nichoire-3` (ou `nichoir-3`) → nichoir n°3.

Quand vous avez fini les exercices, vous récupérez cette version, vous remontez le matériel, et vous vérifiez que les photos arrivent sur le site.

---

## Côté prof (une fois, sur le PC, avant les élèves)

1. Récupérer la branche :
   ```
   git clone -b nichoir-termine https://github.com/IbraAwa/NichoireAll NichoireTermine
   cd NichoireTermine
   ```
2. Mettre le fichier secret `back/.env` (`MDP_PROF=…`, `MDP_ELEVE=…`). Il n'est jamais sur GitHub.
3. Lancer l'API : `docker compose up --build`. Laisser ce terminal ouvert.
4. Vérifier sur le PC : `http://localhost:8000/nichoirs` affiche **5 nichoirs**.
   - S'il n'y en a que 3, la base de Docker vient d'une version plus ancienne. Créez les nichoirs 4 et 5 sur le site, connecté en `prof`. Autre solution : `docker compose down -v` puis `docker compose up --build`, mais ça **efface toutes les photos** déjà reçues.
5. Si Windows le demande, autoriser Docker sur le réseau (cocher aussi « réseaux publics »).
6. Le site : ouvrir `front/index.html` et se connecter en `prof`. Les photos y arrivent toutes seules, le site se recharge toutes les 5 s.

---

## Côté élèves (sur le Raspberry)

⚠️ **Raspberry éteint** pour remonter le matériel : caméra (nappe) et détecteur (3 fils : rouge sur la broche 2, noir sur la 6, jaune sur la 11). On le rallume seulement après.

### 1. Récupérer la version terminée

Dans le terminal du Raspberry :

```bash
cd ~
git clone -b nichoir-termine https://github.com/IbraAwa/NichoireAll NichoireTermine
```

Le dossier s'appelle `NichoireTermine`, à côté de votre `NichoireAll` : votre travail n'est pas écrasé.

### 2. Reprendre le fichier secret (le mot de passe du SITE)

```bash
cp ~/NichoireAll/raspberry/.env ~/NichoireTermine/raspberry/.env
cd ~/NichoireTermine/raspberry
```

Pas de `.env` dans `NichoireAll` ? Créez-le : `cp .env.example .env`, puis `nano .env` (mot de passe donné par le prof).

⚠️ Ce n'est **pas** `Formation` : `Formation` est le mot de passe du **Raspberry** (VNC). Le `.env` contient le mot de passe du compte `eleve` du **site**.

### 3. Vérifier, dans l'ordre

| Commande | Ça marche si… |
|---|---|
| `python3 -c "import config; print(config.NICHOIR_ID, config.API_URL)"` | Le **numéro de votre groupe** et l'adresse du PC du prof s'affichent |
| Dans Chromium : `http://IP-DU-PC-DU-PROF:8000/nichoirs` | Du texte entre `[ ]` s'affiche : le Raspberry voit l'API |
| `python3 1_tester_camera.py` | `test.jpg` est créé |
| `python3 2_tester_detecteur.py` (Ctrl + C pour arrêter) | « Mouvement détecté ! » quand on passe la main |
| `python3 3_envoyer_une_photo.py` | `Code reçu : 201`, et la photo apparaît sur le site |

### 4. Le nichoir complet

```bash
python3 4_nichoir.py
```

Attendez 1 minute (le détecteur se réveille), puis passez la main devant : la photo part toute seule et apparaît sur le site, dans le carnet de **votre** nichoir. 🎉

### 5. (Bonus) Démarrer tout seul à l'allumage

`crontab -e`, puis la ligne (attention : le dossier est `NichoireTermine`) :

```
@reboot sleep 30 && cd ~/NichoireTermine/raspberry && python3 -u 4_nichoir.py >> nichoir.log 2>&1
```

---

## Ça ne marche pas ?

| Ce que vous voyez | Solution |
|---|---|
| `API injoignable` | Le Raspberry et le PC du prof sont-ils **tous les deux sur EDU** ? L'API tourne-t-elle (Docker) ? |
| `Connexion refusée (401)` | Mauvais mot de passe dans `raspberry/.env` |
| `400` + `Le nichoir n°… n'existe pas.` | Le prof doit créer ce nichoir sur le site (voir « Côté prof », point 4) |
| Le numéro affiché n'est pas le bon | Vous n'êtes pas connecté avec le compte `nichoire-<numéro du groupe>` |
| Une seule détection, puis plus rien | Le prof règle les 2 potentiomètres du détecteur au minimum |

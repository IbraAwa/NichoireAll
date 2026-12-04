# Lancer le nichoir, pas à pas

Tout le code est **terminé**. Vous n'avez rien à programmer : vous récupérez le projet, vous mettez le mot de passe, puis vous lancez les scripts **dans l'ordre**. Chaque script vérifie une partie du nichoir.

Le même pas à pas, en images : **[slides/Lancer-le-nichoir.pdf](https://github.com/IbraAwa/NichoireAll/raw/main/slides/Lancer-le-nichoir.pdf)**.

| Ordre | Commande | Ce qu'il vérifie | Ça marche si… |
|---|---|---|---|
| 1 | `python3 1_tester_camera.py` | La caméra | `Photo enregistrée : test.jpg` |
| 2 | `python3 2_tester_detecteur.py` | Le détecteur de mouvement | `Mouvement détecté !` quand on passe la main |
| 3 | `python3 3_envoyer_une_photo.py` | La connexion au site | `Code reçu : 201` et la photo sur le site |
| 4 | `python3 4_nichoir.py` | **Le nichoir complet** | Chaque mouvement envoie une photo sur le site |
| Bonus | `python3 5_flux_video.py` | Le direct vidéo | Le direct apparaît sur la page du nichoir |

---

## Côté prof (une fois, sur le PC)

1. `git pull` dans le projet, puis `docker compose up --build` (la base existante est gardée).
2. `back/.env` contient `MDP_PROF` et `MDP_ELEVE` (jamais sur GitHub).
3. Le PC est sur le Wi-Fi **EDU** ; son adresse est dans `raspberry/config.py` (`API_URL`). Si elle change : `ipconfig`, puis mettre la nouvelle dans `config.py` et pousser.
4. Le port 8000 est ouvert dans le pare-feu Windows (une fois, en administrateur) :
   `netsh advfirewall firewall add rule name="API nichoir" dir=in action=allow protocol=TCP localport=8000`

---

## Côté élèves (sur le Raspberry)

### 0. Le matériel

⚠️ **Raspberry éteint** pour brancher : la caméra (nappe, prise CAMERA) et le détecteur (rouge → broche 2, noir → broche 6, jaune → broche 11). On rallume seulement après.

### 1. Récupérer le projet

Dans le terminal du Raspberry :

```bash
cd ~
mv NichoireAll NichoireAll-ancien
git clone https://github.com/IbraAwa/NichoireAll
cd ~/NichoireAll/raspberry
```

- `mv` met votre ancien dossier de côté (rien n'est effacé). S'il répond « No such file », ce n'est pas grave : vous n'aviez pas d'ancien dossier.
- `config.py` est **déjà rempli** : l'adresse de l'API, et le numéro du nichoir, lu tout seul dans le compte (`nichoire-3` → nichoir n°3).

### 2. Le mot de passe du site

```bash
nano .env
```

Tapez **une seule ligne** (le mot de passe est donné par le prof) :

```
MOT_DE_PASSE=le-mot-de-passe-du-prof
```

Puis **Ctrl + O**, Entrée, **Ctrl + X**.

⚠️ Ce n'est **pas** `Formation` (ça, c'est le mot de passe du Raspberry).

### 3. Vérifier les réglages

```bash
python3 -c "import config; print(config.NICHOIR_ID, config.API_URL)"
curl http://10.10.23.69:8000/nichoirs
```

- La première ligne affiche **le numéro de votre groupe** et l'adresse de l'API.
- La seconde affiche la liste des nichoirs entre `[ ]` : le Raspberry voit bien l'API.

### 4. Les tests, dans l'ordre

```bash
python3 1_tester_camera.py
python3 2_tester_detecteur.py      # Ctrl + C pour arrêter
python3 3_envoyer_une_photo.py
```

### 5. Le nichoir complet

```bash
python3 4_nichoir.py
```

Attendez **1 minute** (le détecteur se réveille), puis passez la main devant : la photo part toute seule et apparaît sur le site, dans le carnet de **votre** nichoir. Ça recommence à chaque mouvement. **Ctrl + C** pour arrêter.

### 6. Bonus : le direct vidéo

```bash
pkill -f 4_nichoir.py
python3 5_flux_video.py
```

La caméra ne sert qu'à **un** script à la fois : on arrête d'abord le nichoir. Le direct apparaît **tout seul** sur la page de votre nichoir (dans la minute) : rien à écrire dans le site.

### 7. Bonus : démarrer tout seul à l'allumage

`crontab -e`, puis cette ligne tout en bas :

```
@reboot sleep 30 && cd ~/NichoireAll/raspberry && python3 -u 4_nichoir.py >> nichoir.log 2>&1
```

Si vous aviez une ligne avec `NichoireTermine`, remplacez-la par celle-ci.

---

## Ça ne marche pas ?

| Ce que vous voyez | Solution |
|---|---|
| `API injoignable` / ça charge à l'infini | Le Raspberry est-il sur **EDU** ? L'API tourne-t-elle sur le PC du prof ? |
| `Connexion refusée (401)` | Mauvais mot de passe dans `.env` (attention aux majuscules) |
| `Fichier secret absent` | Le fichier `.env` n'existe pas : étape 2 |
| `400` + `Le nichoir n°… n'existe pas.` | Le prof doit créer ce nichoir sur le site |
| Mauvais numéro de nichoir à l'étape 3 | Vous n'êtes pas connecté avec le compte `nichoire-<numéro du groupe>` |
| `Device or resource busy` | Un autre script utilise la caméra : `pkill -f 4_nichoir.py` (ou `5_flux_video.py`) |
| Une seule détection, puis plus rien | Le prof règle les 2 potentiomètres du détecteur au minimum |
| `/nichoires` : « URL not found » | L'adresse s'écrit `/nichoirs`, sans « e » |

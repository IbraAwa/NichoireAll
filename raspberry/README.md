# Le Raspberry du nichoir

> **Pas à pas pour tout lancer : [LANCER_LE_NICHOIR.md](../LANCER_LE_NICHOIR.md)**, ou le PDF [slides/Lancer-le-nichoir.pdf](https://github.com/IbraAwa/NichoireAll/raw/main/slides/Lancer-le-nichoir.pdf).

Ces scripts tournent **sur le Raspberry Pi**, pas sur le PC. Rien à installer : `picamera2`, `gpiozero` et `requests` sont déjà dans Raspberry Pi OS. Pas de venv ici.

Tous les scripts sont **terminés** et **commentés ligne par ligne** (ce que fait chaque ligne, et pourquoi). Chacun a un guide `.md` du même nom.

## Récupérer le projet

```bash
cd ~
git clone https://github.com/IbraAwa/NichoireAll
cd ~/NichoireAll/raspberry
nano .env        # une ligne : MOT_DE_PASSE=le mot de passe du compte eleve (donné par le prof)
```

## Les réglages

| Où | Quoi | À faire |
|---|---|---|
| `config.py` → `API_URL` | L'adresse de l'API (le PC du prof sur EDU) | Déjà rempli. Le prof la change si l'adresse de son PC change |
| `config.py` → `UTILISATEUR` | Le compte du site qui envoie les photos : `eleve` | Rien |
| `config.py` → `NICHOIR_ID` | Le numéro du nichoir | Rien : lu tout seul dans le compte du Raspberry (`nichoire-3` → 3) |
| `.env` (fichier secret) | `MOT_DE_PASSE=` le mot de passe du compte `eleve` | **À créer** (jamais sur GitHub) |

## Les scripts, dans l'ordre

| Ordre | Script | Guide | Ce qu'il fait | Ça marche si… |
|---|---|---|---|---|
| 1 | `1_tester_camera.py` | [1_tester_camera.md](1_tester_camera.md) | Prend une photo : `test.jpg` | `Photo enregistrée : test.jpg` |
| 2 | `2_tester_detecteur.py` | [2_tester_detecteur.md](2_tester_detecteur.md) | Affiche chaque mouvement | `Mouvement détecté !` |
| 3 | `3_envoyer_une_photo.py` | [3_envoyer_une_photo.md](3_envoyer_une_photo.md) | Envoie `test.jpg` au site | `Code reçu : 201` |
| 4 | `4_nichoir.py` | [4_nichoir.md](4_nichoir.md) | **Le nichoir complet** : mouvement → photo → site, en boucle | Les photos arrivent seules sur le site |
| Bonus | `5_flux_video.py` | [5_flux_video.md](5_flux_video.md) | Le direct vidéo, affiché tout seul sur la page du nichoir | On voit la caméra en direct sur le site |

Les fichiers outils : `config.py` (les réglages, [config.md](config.md)) et `connexion.py` (se connecte au site avec le compte `eleve`).

## Démarrer tout seul à l'allumage

```bash
crontab -e
```

Tout en bas, une seule ligne :

```
@reboot sleep 30 && cd ~/NichoireAll/raspberry && python3 -u 4_nichoir.py >> nichoir.log 2>&1
```

| Pour… | Commande |
|---|---|
| Voir ce qu'il fait | `tail -f ~/NichoireAll/raspberry/nichoir.log` |
| Savoir s'il tourne | `pgrep -af 4_nichoir` |
| L'arrêter | `pkill -f 4_nichoir.py` |

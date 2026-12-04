# Le Raspberry du nichoir

> Exercices finis ? La version terminée, prête à brancher, est sur la branche `nichoir-termine` : voir [NICHOIR_TERMINE.md](../NICHOIR_TERMINE.md).

Ces scripts tournent **sur le Raspberry Pi**, pas sur le PC. Rien à installer : `picamera2`, `gpiozero` et `requests` sont déjà dans Raspberry Pi OS. Pas de venv ici.

## 1. Récupérer le projet sur le Raspberry

Dans le terminal du Raspberry :

```bash
git clone https://github.com/IbraAwa/NichoireAll
cd NichoireAll/raspberry
```

## 2. Régler `config.py`

| Réglage | À mettre |
|---|---|
| `API_URL` | L'adresse de l'API : `http://<IP du PC du prof>:8000` en classe, ou l'adresse Render |
| `UTILISATEUR` | Le compte du site qui envoie les photos (l'API refuse les visiteurs) : `eleve` |
| **`.env`** (fichier secret) | `cp .env.example .env`, puis `nano .env` : mettez `MOT_DE_PASSE=` le mot de passe donné par le prof. Jamais sur GitHub. |
| `NICHOIR_ID` | Le numéro de **votre** nichoir |
| `PIR_GPIO` | `17` si le fil OUT du détecteur est sur la broche physique n° 11 |

## 3. Les scripts et leurs guides

Chaque script a son **guide** : un fichier `.md` du même nom qui explique tout, de A à Z. Lis-le avant de coder (sur le PC, il est plus lisible sur la page GitHub du projet).

| Ordre | Script | Guide | À faire | Ça marche si… |
|---|---|---|---|---|
| 0 | `config.py` | [config.md](config.md) | Remplir l'adresse de l'API et le numéro du nichoir | Les autres scripts trouvent l'API |
| 1 | `1_tester_camera.py` | [1_tester_camera.md](1_tester_camera.md) | **Mission 1** : sans indice | `test.jpg` apparaît |
| 2 | `2_tester_detecteur.py` | [2_tester_detecteur.md](2_tester_detecteur.md) | Rien : script complet, pour tester le branchement | « Mouvement détecté ! » |
| 3 | `3_envoyer_une_photo.py` | [3_envoyer_une_photo.md](3_envoyer_une_photo.md) | **Mission 2** : guide de A à Z | `Code reçu : 201` et la photo sur le site |
| 4 | `4_nichoir.py` | [4_nichoir.md](4_nichoir.md) | Rien : script complet qui réunit tout, à lire et lancer | Les photos arrivent seules sur le site |
| Bonus | `5_flux_video.py` | [5_flux_video.md](5_flux_video.md) | Rien : script complet. La partie à écrire est dans le site : [front/BONUS_DIRECT.md](../front/BONUS_DIRECT.md) | On voit la caméra en direct sur la page du nichoir |

**2 missions** (scripts 1 et 3) et **2 scripts fournis** (2 et 4), plus le **bonus du direct vidéo** (5).

- **Mission 1** (`1_tester_camera.py`) : **sans indice**. Le fichier est vide : à vous de chercher (documentation, IA…) et de savoir expliquer chaque ligne.
- **Mission 2** (`3_envoyer_une_photo.py`) : la plus dure, donc **guidée de A à Z** dans `3_envoyer_une_photo.md`. Une étape, on lance, on vérifie, puis l'étape suivante.
- **Scripts fournis** (`2_`, `4_`, `5_`, `connexion.py`, `config.py`) : **chaque ligne est commentée** (ce qu'elle fait et pourquoi). Lisez-les avant de les lancer.

Toujours lancer depuis ce dossier : `cd ~/NichoireAll/raspberry`, puis `python3 nom_du_script.py`. Arrêter : **Ctrl + C**.

## Branchement du détecteur (HC-SR501), avec la plaque d'essai

Les câbles mâle-femelle ne vont pas directement du détecteur au Raspberry (les deux n'ont que des broches mâles). Chaque liaison passe donc par **2 câbles** qui se rejoignent dans la même rangée de la plaque d'essai.

| Détecteur | Plaque d'essai | Raspberry (broche physique) |
|---|---|---|
| VCC | rangée 6 | 2 (5 V) |
| OUT | rangée 11 | 11 (GPIO 17) |
| GND | rangée 16 | 6 (GND) |

Les noms VCC / OUT / GND sont écrits sous le dôme blanc : retirez-le doucement pour les lire. Branchez toujours **Raspberry éteint**.

Avec des câbles **femelle-femelle**, pas besoin de plaque : un câble direct de VCC à la broche 2, OUT à 11, GND à 6.

## Lancer le nichoir tout seul au démarrage (bonus)

```bash
crontab -e
```

Ajoutez en bas (`~` = votre dossier personnel : la ligne est la même pour tous les groupes) :

```
@reboot sleep 30 && cd ~/NichoireAll/raspberry && python3 -u 4_nichoir.py >> nichoir.log 2>&1
```

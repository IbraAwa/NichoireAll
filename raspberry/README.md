# Le Raspberry du nichoir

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
| `NICHOIR_ID` | Le numéro de **votre** nichoir |
| `PIR_GPIO` | `17` si le fil OUT du détecteur est sur la broche physique n° 11 |

## 3. Les scripts, dans l'ordre

| Script | Ce qu'il fait | Ça marche si… |
|---|---|---|
| `python3 1_tester_camera.py` | Prend une photo `test.jpg` | Le fichier `test.jpg` apparaît et montre l'image |
| `python3 2_tester_detecteur.py` | Affiche « Mouvement détecté ! » quand on passe la main | Le message s'affiche |
| `python3 3_envoyer_une_photo.py` | Envoie `test.jpg` à l'API | `Code reçu : 201` et la photo apparaît sur le site |
| `python3 4_nichoir.py` | Le nichoir complet : mouvement → photo → envoi | Les photos arrivent toutes seules sur le site |

Arrêter un script : **Ctrl + C**.

## Branchement du détecteur (HC-SR501)

| Détecteur | Raspberry (broche physique) |
|---|---|
| VCC | 2 (5 V) |
| OUT | 11 (GPIO 17) |
| GND | 6 (GND) |

Les noms VCC / OUT / GND sont écrits sous le dôme blanc : retirez-le doucement pour les lire.

## Lancer le nichoir tout seul au démarrage (bonus)

```bash
crontab -e
```

Ajoutez en bas (en remplaçant `eleve` par votre nom d'utilisateur) :

```
@reboot sleep 30 && cd /home/eleve/NichoireAll/raspberry && python3 4_nichoir.py >> nichoir.log 2>&1
```

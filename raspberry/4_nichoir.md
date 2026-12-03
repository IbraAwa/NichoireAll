# 4_nichoir.py — le nichoir complet

⏱ **20 minutes** pour le lire et le lancer. Ce script est **fourni complet** : pas de TODO. Il réunit tout ce que tu as fait : la photo (mission 1), l'envoi à l'API (mission 2) et le détecteur (`2_tester_detecteur.py`).

## Ce que fait le script

Il tourne **en boucle**, sans personne devant :

1. il attend un mouvement du détecteur ;
2. il prend une photo avec un nom unique (la date et l'heure) ;
3. il l'envoie à l'API ;
4. il fait une pause de 10 secondes, puis recommence.

C'est le détecteur qui décide **quand** prendre la photo, plus toi.

## Avant de lancer

- Tes missions 1 et 2 marchent.
- `python3 2_tester_detecteur.py` affiche « Mouvement détecté ! » quand tu passes la main.
- L'API tourne et le site est ouvert sur ton nichoir.
- Aucun autre script n'utilise la caméra ou le détecteur (sinon : Ctrl + C dans son terminal).

## Le chemin, du mouvement au site

```
                ┌──────────────────────────────────────────┐
                ▼                                          │
 detecteur.wait_for_motion()     « j'attends… »            │
                │  un mouvement !                          │
                ▼                                          │
 prendre_photo(camera)           photos/2026-12-04_14-03-12.jpg
                │                                          │
                ▼                                          │
 envoyer_photo(chemin)           POST /photos → 201        │
                │                                          │
                ▼                                          │
 time.sleep(PAUSE_APRES_PHOTO)   10 secondes de pause ─────┘
```

## Comment le fichier est rangé

| Morceau | Rôle | D'où ça vient |
|---|---|---|
| Les `import` | Les bibliothèques : `picamera2` (caméra), `gpiozero` (détecteur), `requests` (envoi), `datetime` (date et heure) | — |
| `DOSSIER_PHOTOS` | Le dossier `photos/` : une copie de chaque photo reste sur le Raspberry | — |
| `prendre_photo(camera)` | Prend une photo, lui donne un nom daté, renvoie son chemin | Ta mission 1 |
| `envoyer_photo(chemin)` | Envoie la photo à l'API. Si l'API ne répond pas, affiche l'erreur **et continue** | Ta mission 2 |
| `main()` | Allume la caméra **une fois**, crée le détecteur, puis la boucle | Le test du détecteur |
| `if __name__ == "__main__":` | Lance `main()` ; à Ctrl + C, affiche « Nichoir arrêté. » | — |

## Les lignes importantes

| Ligne | Ce qu'elle fait |
|---|---|
| `nom = datetime.now().strftime("%Y-%m-%d_%H-%M-%S") + ".jpg"` | Fabrique un nom unique : `2026-12-04_14-03-12.jpg` (`%Y` année, `%m` mois, `%d` jour, `%H` heure, `%M` minute, `%S` seconde). Ainsi, aucune photo n'écrase la précédente |
| `chemin = DOSSIER_PHOTOS / nom` | Le chemin complet : `photos/2026-12-04_14-03-12.jpg` |
| `return chemin` | La fonction renvoie le chemin à celui qui l'a appelée, pour qu'il puisse envoyer la photo |
| `try:` … `except requests.RequestException` | Si l'API ne répond pas, on affiche « ✗ API injoignable » au lieu de planter |
| `if reponse.status_code == 201:` | 201 = la photo est créée dans la base : on affiche son numéro |
| `camera.start()` dans `main()` | La caméra est allumée une seule fois, au début : la photo est prise tout de suite à chaque mouvement |
| `detecteur = MotionSensor(PIR_GPIO)` | Le détecteur, sur la broche GPIO 17 (broche physique 11) |
| `while True:` | « Pour toujours » : seul Ctrl + C (ou débrancher) l'arrête |
| `detecteur.wait_for_motion()` | Le script s'arrête ici et attend un mouvement |
| `time.sleep(PAUSE_APRES_PHOTO)` | 10 secondes de pause : pas 50 photos du même oiseau |

## Lancer et tester

```bash
cd ~/NichoireAll/raspberry
python3 4_nichoir.py
```

1. Le script affiche « Nichoir n°1 prêt… » puis **attend**. Rien ne s'affiche tant que rien ne bouge : c'est normal.
2. Attends **1 minute** sans bouger devant le détecteur (calibrage).
3. Passe la main devant le **dôme blanc du détecteur** (pas devant la caméra : c'est le détecteur qui voit le mouvement).
4. Tu dois voir :

```
14:03:12 Mouvement ! Photo…
   ✓ Photo enregistrée, n° 12
```

5. Sur le site, la photo arrive en moins de 5 secondes.
6. **Ctrl + C** : « Nichoir arrêté. »

## Comment le script réagit

| Situation | Ce qui se passe |
|---|---|
| Rien ne bouge | Il attend, sans rien afficher |
| La 1re minute | Le détecteur se calibre : 1 ou 2 photos peuvent partir toutes seules |
| Ça bouge encore juste après une photo | Rien pendant 10 s (la pause), puis une nouvelle photo |
| L'API ne répond pas | « ✗ API injoignable » ; la photo reste dans `photos/` ; le script **continue** |
| L'API refuse la photo | « ✗ L'API a refusé la photo : 400 … » avec la raison (souvent un mauvais `NICHOIR_ID`) |
| Ctrl + C | « Nichoir arrêté. » |

## Ça bloque ?

| Ce que tu vois | Ce que ça veut dire |
|---|---|
| Aucune photo quand on passe la main | Teste d'abord `2_tester_detecteur.py` : le branchement ou les réglages du détecteur |
| `Device or resource busy` / `GPIO busy` | Un autre script tourne déjà : Ctrl + C dans son terminal (ou `pkill -f 4_nichoir.py` s'il a été lancé au démarrage) |
| `ModuleNotFoundError: No module named 'config'` | Tu n'es pas dans le dossier `raspberry` : `cd ~/NichoireAll/raspberry` |

## Pour aller plus loin

- Le nichoir démarre tout seul quand on branche le Raspberry : voir la crontab dans `README.md`.
- N'envoie des photos qu'entre 7 h et 20 h (indice : `datetime.now().hour`).
- Change `PAUSE_APRES_PHOTO` dans `config.py` et observe la différence.

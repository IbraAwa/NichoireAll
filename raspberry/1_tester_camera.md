# Mission 1 — Prendre une photo en Python

⏱ **Environ 30 minutes.** Fichier à compléter : `1_tester_camera.py` (4 TODO).

## Ce que tu vas construire

Un petit script qui allume la caméra, attend 2 secondes, prend **une** photo et l'enregistre dans le fichier `test.jpg`.

## Pourquoi ?

C'est la première brique du nichoir. Au point 05, tu as pris une photo avec la commande `rpicam-still`. Ici, tu fais la même chose **en Python** : c'est ce qui permettra ensuite au nichoir de prendre une photo tout seul, quand le détecteur voit un oiseau.

## Avant de commencer

- La caméra est branchée (nappe dans la prise **CAMERA**) et `rpicam-still -o test.jpg` a marché.
- Tu es dans le bon dossier : `cd ~/NichoireAll/raspberry`
- Tu as ouvert `1_tester_camera.py` dans **Thonny** (clic droit sur le fichier → Thonny).

## Le chemin de la photo

```
python3 1_tester_camera.py
   │
   ▼  Picamera2()        « j'attrape la caméra branchée sur la nappe »
   ▼  configure(…)       « mode photo, taille 1296 × 972 »      (déjà fait)
   ▼  start()            « j'allume le capteur »
   ▼  time.sleep(2)      « j'attends que la lumière se règle »  (déjà fait)
   ▼  capture_file(…)    « clic ! j'écris l'image dans test.jpg »
   ▼  stop()             « j'éteins, la caméra est libre pour les autres scripts »
   ▼
test.jpg apparaît dans le dossier raspberry
```

## Les mots à connaître

| Mot | Ce que ça veut dire |
|---|---|
| **bibliothèque** | Du code déjà écrit par d'autres, qu'on utilise. Ici : `picamera2`, qui sait parler à la caméra |
| **objet** | Une « chose » en Python. `Picamera2()` crée un objet qui représente **ta** caméra |
| **méthode** | Une action que l'objet sait faire. On l'appelle avec un point : `camera.start()` |
| **argument** | Ce qu'on donne à la méthode, entre parenthèses : `camera.capture_file("test.jpg")` |

## Ce qui est déjà fait pour toi

- Les `import` en haut du fichier.
- La configuration (taille de la photo, lue dans `config.py`).
- La pause de 2 secondes et les messages `print`.

## Les étapes

Suis les TODO **dans l'ordre**. Après chaque TODO, **efface la ligne `raise NotImplementedError(...)`** juste en dessous, puis relance le script. Le message d'erreur te dit toujours quel TODO il reste.

| TODO | Ce que tu écris | Indice |
|---|---|---|
| 1 | Créer la variable `camera` | `nom_de_variable = Picamera2()` |
| 2 | Allumer la caméra | La méthode s'appelle « démarrer » en anglais : `start` |
| 3 | Prendre la photo | La méthode `capture_file`, avec le nom du fichier entre guillemets |
| 4 | Éteindre la caméra | Le contraire de `start` |

> 💡 Bloqué ? Demande à l'IA : *« Avec la bibliothèque picamera2 sur Raspberry Pi, comment allumer la caméra, prendre une photo dans un fichier et l'éteindre ? Explique chaque ligne simplement. »* Tu dois pouvoir expliquer chaque ligne au prof.

## Lancer et tester

Dans le terminal, dans le dossier `raspberry` :

```bash
python3 1_tester_camera.py
```

Tu dois voir :

```
La caméra s'allume…
Photo enregistrée : test.jpg
Ouvrez-la dans le gestionnaire de fichiers pour la voir.
```

Ouvre `test.jpg` (double-clic dans le gestionnaire de fichiers). Relance le script : la nouvelle photo **remplace** l'ancienne.

## C'est réussi quand…

- [ ] Plus aucune ligne `raise NotImplementedError` dans le fichier.
- [ ] Le script affiche « Photo enregistrée : test.jpg ».
- [ ] `test.jpg` montre bien ce que voit la caméra.
- [ ] Tu sais expliquer au prof ce que fait chaque ligne.

## Ça bloque ?

| Ce que tu vois | Ce que ça veut dire |
|---|---|
| `NotImplementedError: Mission 1, TODO 2…` | Le TODO 1 est fini. Passe au TODO 2 ! |
| `NameError: name 'camera' is not defined` | La variable s'appelle autrement, ou le TODO 1 n'est pas fait |
| `IndexError: list index out of range` | Aucune caméra trouvée : éteins, puis revois la nappe (prise CAMERA, contacts vers HDMI, clip baissé) |
| `RuntimeError: … Device or resource busy` | Un autre script utilise la caméra : arrête-le avec Ctrl + C |
| `ModuleNotFoundError: No module named 'config'` | Tu n'es pas dans le dossier `raspberry` : `cd ~/NichoireAll/raspberry` |
| `IndentationError` | Une ligne est décalée : toutes les lignes de ce script commencent tout à gauche |
| Photo floue | Tourne doucement l'objectif d'un quart de tour, puis recommence |

## Pour aller plus loin

- Change le nom du fichier pour qu'il contienne ton prénom.
- Prends **3 photos** à 1 seconde d'intervalle (indice : une boucle `for`).

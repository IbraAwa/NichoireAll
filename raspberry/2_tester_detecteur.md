# 2_tester_detecteur.py — vérifier le détecteur de mouvement

⏱ **10 minutes.** Ce script est **complet** : pas de TODO. Il sert à vérifier que le détecteur est bien branché, avant de lancer le nichoir complet (`4_nichoir.py`).

## Ce que fait le script

Il attend qu'un mouvement passe devant le détecteur, affiche **« Mouvement détecté ! »** avec l'heure, puis **« Plus rien. »** quand ça ne bouge plus. Et il recommence, jusqu'à **Ctrl + C**.

## Comment le détecteur parle au Raspberry

```
Un oiseau (ou ta main) bouge devant le dôme blanc
   │  le détecteur sent la chaleur qui bouge
   ▼
Fil OUT  →  rangée 11 de la plaque  →  broche 11 du Raspberry (GPIO 17)
   │  le fil passe de 0 V à 3,3 V : « mouvement ! »
   ▼
gpiozero lit la broche  →  wait_for_motion() se termine  →  print(...)
```

Le branchement complet (avec la plaque d'essai) :

| Détecteur | Plaque d'essai | Raspberry (broche physique) |
|---|---|---|
| VCC | rangée 6 | 2 (5 V) |
| OUT | rangée 11 | 11 (GPIO 17) |
| GND | rangée 16 | 6 (GND) |

> ⚠️ Branche et débranche les fils **Raspberry éteint**.

## Le script, ligne par ligne

| Ligne | Ce qu'elle fait |
|---|---|
| `from gpiozero import MotionSensor` | On prend dans la bibliothèque `gpiozero` l'outil fait pour les détecteurs de mouvement |
| `from config import PIR_GPIO` | On lit dans `config.py` le numéro de la broche (17) |
| `detecteur = MotionSensor(PIR_GPIO)` | On crée l'objet `detecteur`, branché sur la broche GPIO 17 |
| `try:` … `except KeyboardInterrupt:` | Quand on appuie sur Ctrl + C, on affiche un message propre au lieu d'une erreur |
| `while True:` | « Pour toujours » : tout ce qui est décalé en dessous se répète |
| `detecteur.wait_for_motion()` | Le script **s'arrête et attend** ici, tant que rien ne bouge |
| `print(time.strftime("%H:%M:%S"), "Mouvement détecté !")` | Affiche l'heure (heures:minutes:secondes) et le message |
| `detecteur.wait_for_no_motion()` | Attend que ça ne bouge plus |

## Lancer et tester

```bash
cd ~/NichoireAll/raspberry
python3 2_tester_detecteur.py
```

1. **Attends 1 minute sans bouger devant le détecteur** : il se calibre. Pendant ce temps, il peut se déclencher tout seul, c'est normal.
2. Passe la main devant le dôme, à 50 cm environ.
3. Tu dois voir :

```
10:42:07 Mouvement détecté !
10:42:10 Plus rien.
```

4. **Ctrl + C** pour arrêter : « Test du détecteur arrêté. »

## C'est réussi quand…

- [ ] « Mouvement détecté ! » s'affiche à chaque passage de la main.
- [ ] « Plus rien. » s'affiche quelques secondes après.

## Ça bloque ?

| Ce que tu vois | Ce que ça veut dire |
|---|---|
| Rien ne s'affiche jamais | Fil OUT pas sur la broche 11, ou une pointe mal enfoncée dans la plaque, ou fil VCC / GND inversé |
| Ça se déclenche sans arrêt | Attends la minute de calibrage ; tourne la vis de **sensibilité** un peu vers la gauche |
| « Plus rien » arrive très tard (minutes) | La vis de **durée** n'est pas au minimum : tourne-la à fond dans le sens inverse des aiguilles d'une montre |
| `GPIO busy` / `already in use` | Un autre script utilise le détecteur (4_nichoir.py ?) : arrête-le avec Ctrl + C |

## Pour aller plus loin

Compte les passages : crée une variable `compteur = 0` avant la boucle, ajoute 1 à chaque mouvement, et affiche-la.

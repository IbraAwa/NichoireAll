# Mission 3 — Le nichoir complet

⏱ **Environ 45 minutes.** Fichier à compléter : `4_nichoir.py` (5 TODO).

## Ce que tu vas construire

Le vrai programme du nichoir. Il tourne **en boucle**, sans personne devant :

1. il attend un mouvement du détecteur ;
2. il prend une photo avec un nom unique (la date et l'heure) ;
3. il l'envoie à l'API ;
4. il fait une pause de 10 secondes, puis recommence.

## Pourquoi ?

Les missions 1 et 2 et le test du détecteur marchent chacun de leur côté. Ici, on les **assemble** : c'est le détecteur qui décide **quand** prendre la photo, plus toi.

## Avant de commencer

- Les missions 1 et 2 marchent.
- `python3 2_tester_detecteur.py` affiche « Mouvement détecté ! » quand tu passes la main.
- L'API tourne et le site est ouvert sur ton nichoir.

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

| Morceau | Rôle | Qui l'écrit ? |
|---|---|---|
| `prendre_photo(camera)` | La mission 1, rangée dans une **fonction** : prend la photo et renvoie son chemin | Toi (TODO 4 : le nom unique) |
| `envoyer_photo(chemin)` | La mission 2, rangée dans une fonction. Si l'API ne répond pas, elle affiche l'erreur **et le script continue** | Déjà fait |
| `main()` | Allume la caméra **une fois**, crée le détecteur, puis la boucle | Toi (TODO 1, 2, 3 et 5) |
| `if __name__ == "__main__":` | Lance `main()` et affiche « Nichoir arrêté. » à Ctrl + C | Déjà fait |

## Les mots à connaître

| Mot | Ce que ça veut dire |
|---|---|
| **fonction** | Un bloc de code avec un nom (`def prendre_photo(camera):`), qu'on appelle quand on veut |
| **return** | Ce que la fonction renvoie à celui qui l'appelle |
| **while True** | Une boucle « pour toujours » : seul Ctrl + C l'arrête |
| **datetime.now()** | La date et l'heure de maintenant |
| **strftime(...)** | Transforme une date en texte, avec le format choisi : `%Y` année, `%m` mois, `%d` jour, `%H` heure, `%M` minute, `%S` seconde |

## Les étapes

Suis les TODO **dans l'ordre**. Après chaque TODO, **efface la ligne `raise NotImplementedError(...)`** juste en dessous, puis relance.

| TODO | Où | Ce que tu écris | Indice |
|---|---|---|---|
| 1 | `main` | La variable `detecteur` | La même ligne que dans `2_tester_detecteur.py` |
| 2 | la boucle | Attendre un mouvement | Une méthode de `detecteur` |
| 3 | la boucle | Prendre la photo, puis l'envoyer | `chemin = prendre_photo(camera)` puis `envoyer_photo(chemin)` |
| 4 | `prendre_photo` (plus haut dans le fichier) | La variable `nom` | `datetime.now().strftime("%Y-%m-%d_%H-%M-%S") + ".jpg"` |
| 5 | la boucle | La pause | `time.sleep(...)` avec `PAUSE_APRES_PHOTO` |

Les numéros suivent **l'ordre où Python passe** dans le code : il démarre dans `main()`, et n'entre dans `prendre_photo` qu'au TODO 3. Le TODO 4 est donc plus haut dans le fichier.

> ⚠️ Les décalages comptent : dans `main()`, 4 espaces ; dans la boucle `while`, **8 espaces**.

> 💡 Bloqué ? Donne à l'IA tes fichiers `1_tester_camera.py`, `3_envoyer_une_photo.py` et `2_tester_detecteur.py`, puis demande : *« Comment combiner ces scripts pour que, quand le MotionSensor de gpiozero détecte un mouvement, on prenne une photo avec un nom daté, on l'envoie à l'API, puis on attende 10 secondes ? »*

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
| L'API refuse la photo | « ✗ L'API a refusé la photo : 400 … » avec la raison |
| Ctrl + C | « Nichoir arrêté. » |

## C'est réussi quand…

- [ ] Plus aucune ligne `raise NotImplementedError` dans le fichier.
- [ ] Passer la main devant le détecteur fait apparaître une photo sur le site, **sans rien taper**.
- [ ] Les photos sont aussi dans le dossier `raspberry/photos/`, avec la date et l'heure dans leur nom.

## Ça bloque ?

| Ce que tu vois | Ce que ça veut dire |
|---|---|
| `NotImplementedError: Mission 3, TODO 3…` | Les TODO 1 et 2 sont finis. Passe au 3 ! |
| `NameError: name 'nom' is not defined` | Le TODO 4 n'est pas fait, ou la variable s'appelle autrement |
| Aucune photo quand on passe la main | Teste d'abord `2_tester_detecteur.py` ; vérifie le TODO 2 |
| Des photos en rafale | Le TODO 5 (la pause) manque, ou il n'est pas **dans** la boucle |
| `Device or resource busy` / `GPIO busy` | Un autre script tourne déjà : Ctrl + C dans son terminal |

## Pour aller plus loin

- Le nichoir démarre tout seul quand on branche le Raspberry : voir la crontab dans `README.md`.
- N'envoie des photos qu'entre 7 h et 20 h (indice : `datetime.now().hour`).

# Mission 1 — Prendre une photo en Python

⏱ **Environ 30 minutes.** Fichier à écrire : `1_tester_camera.py`.

> 🔎 **Mission sans indice.** Ici, pas de pas à pas : vous cherchez vous-mêmes, comme un vrai développeur. Documentation, recherche sur internet, IA : tout est permis. Mais vous devez pouvoir **expliquer chaque ligne** au prof.

## L'objectif

Écrire un script Python qui :

1. allume la caméra du Raspberry ;
2. prend **une** photo ;
3. l'enregistre dans le dossier `raspberry`, sous le nom **`test.jpg`** ;
4. éteint la caméra ;
5. affiche un message dans le terminal quand la photo est prise.

## Ce qu'il faut savoir

- La caméra est branchée sur la nappe (prise **CAMERA**) et marche : `rpicam-still -o essai.jpg` prend bien une photo.
- Le script se lance depuis le dossier `raspberry` : `cd ~/NichoireAll/raspberry`, puis `python3 1_tester_camera.py`.
- La mission 2 enverra **ce fichier `test.jpg`** au site : le nom doit être exactement celui-là.

## C'est réussi quand…

- [ ] `python3 1_tester_camera.py` affiche un message et ne fait aucune erreur.
- [ ] Le fichier `test.jpg` apparaît dans le dossier `raspberry`.
- [ ] On voit bien ce que filme la caméra sur la photo.
- [ ] Relancé une deuxième fois, le script marche encore (la caméra a bien été éteinte).
- [ ] Vous savez expliquer au prof ce que fait chaque ligne.

## Bloqué trop longtemps ?

Appelez le prof. Et pour avancer quand même vers la mission 2, une photo prise à la main suffit :

```bash
rpicam-still -o test.jpg
```

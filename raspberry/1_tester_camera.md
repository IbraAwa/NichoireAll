# 1_tester_camera.py — Prendre une photo en Python

⏱ **2 minutes.** Le script est **terminé** et commenté ligne par ligne : on le lance pour vérifier que la caméra marche.

```bash
cd ~/NichoireAll/raspberry
python3 1_tester_camera.py
```

## Ce que fait le script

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

## Ça ne marche pas ?

Vérifiez la nappe (Raspberry éteint !) et testez la caméra sans Python :

```bash
rpicam-still -o test.jpg
```

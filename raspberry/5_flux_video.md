# 5_flux_video.py — voir en direct ce que filme la caméra

⏱ **15 minutes.** Ce script est **fourni complet** : pas de TODO. La partie à écrire est dans le site : voir `front/BONUS_DIRECT.md`.

## Ce que fait le script

Il transforme le Raspberry en **petit serveur web**. Tant qu'il tourne, n'importe quel navigateur du **même Wi-Fi** peut voir la caméra en direct :

- `http://IP-DU-RASPBERRY:8080` : une page de test avec la vidéo ;
- `http://IP-DU-RASPBERRY:8080/stream.mjpg` : le flux seul, à mettre dans le site.

## Comment ça marche

```
Caméra ──► picamera2 filme en 640 × 480
              │  MJPEGEncoder : chaque image devient un JPEG (environ 30 par seconde)
              ▼
         DerniereImage : garde la toute dernière image
              │
              ▼
         Serveur web du Raspberry (port 8080)
              │  « /stream.mjpg » : envoie les JPEG l'un après l'autre, sans fin
              ▼  Wi-Fi
Navigateur du PC : <img src="http://192.168.1.42:8080/stream.mjpg">
              │  le navigateur remplace l'image à chaque nouveau JPEG
              ▼
         On voit une vidéo, comme un flip-book très rapide
```

**MJPEG** = Motion JPEG : une vidéo faite d'une suite de photos JPEG. C'est moins léger qu'une vraie vidéo, mais une simple balise `<img>` suffit pour l'afficher : pas besoin de lecteur vidéo.

## Les morceaux du script

| Morceau | Rôle |
|---|---|
| `PORT = 8080` | Le « numéro de porte » du direct. L'API utilise 8000 : on prend un autre numéro |
| `TAILLE_VIDEO = (640, 480)` | Petite taille, pour que le Raspberry Pi 3 reste fluide |
| `PAGE` | La petite page HTML de test, servie à l'adresse `/` |
| `DerniereImage` | Une « boîte » qui garde la dernière image et prévient quand une nouvelle arrive |
| `Guichet.do_GET` | Répond aux navigateurs : la page (`/`), le flux (`/stream.mjpg`), sinon 404 |
| `multipart/x-mixed-replace` | Le type de réponse qui dit au navigateur : « je vais t'envoyer des images qui se remplacent » |
| `Serveur` | Le serveur web ; un « fil » par navigateur, pour que plusieurs personnes regardent en même temps |
| `mon_adresse_ip()` | Trouve l'adresse du Raspberry pour l'afficher (la même que `hostname -I`) |
| `camera.start_recording(MJPEGEncoder(), FileOutput(sortie))` | La caméra filme et remplit la boîte `sortie` en continu |

## Lancer et tester

1. **Arrête `4_nichoir.py`** s'il tourne : la caméra ne sert qu'à un script à la fois. Ctrl + C dans son terminal, ou `pkill -f 4_nichoir.py` s'il a été lancé au démarrage.
2. Lance le direct :

```bash
cd ~/NichoireAll/raspberry
python3 5_flux_video.py
```

3. Il affiche :

```
Direct lancé !
  Page de test     : http://192.168.1.42:8080
  Adresse du flux  : http://192.168.1.42:8080/stream.mjpg   <- à mettre dans front/commun.js
Ctrl + C pour arrêter.
```

4. Sur le PC (même Wi-Fi), ouvre la **page de test** dans le navigateur : tu vois la caméra bouger en direct.
5. Note l'**adresse du flux** : elle va dans le site (`front/BONUS_DIRECT.md`).
6. **Ctrl + C** : « Direct arrêté. »

## Les limites

| Limite | Pourquoi |
|---|---|
| Direct **ou** photos automatiques, pas les deux | La caméra ne peut être utilisée que par un script à la fois |
| Seulement sur le **même Wi-Fi** | Le Raspberry n'est pas visible depuis internet |
| Pas sur le site Render (https) | Un site en `https` n'a pas le droit d'afficher une image en `http` (« contenu mixte ») : on ouvre le site en local |
| Le direct n'est **pas enregistré** | Les images passent, puis disparaissent. Seules les photos de `4_nichoir.py` vont dans la base |

## Ça bloque ?

| Ce que tu vois | Ce que ça veut dire |
|---|---|
| `Device or resource busy` | Un autre script utilise la caméra : arrête-le |
| `Address already in use` | Le direct tourne déjà dans un autre terminal : arrête-le, ou attends 10 secondes |
| La page de test ne s'ouvre pas | Pas le même Wi-Fi, mauvaise IP, ou le script est arrêté |
| Image saccadée | Trop de monde regarde, ou Wi-Fi faible : c'est normal sur un Pi 3 |

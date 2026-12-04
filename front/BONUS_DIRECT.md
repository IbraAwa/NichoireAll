# BONUS · Le direct vidéo sur le site

⏱ **5 minutes.** Il n'y a **plus rien à écrire** : le direct s'affiche tout seul.

## Comment ça marche

```
Raspberry : python3 5_flux_video.py
   │  au démarrage, puis toutes les minutes :
   │  PUT /nichoirs/3/flux   {"flux_url": "http://10.10.23.83:8080/stream.mjpg"}   (compte eleve)
   ▼
API : range l'adresse dans la base (colonne flux_url de la table nichoirs)
   │
   ▼
Site : la page du nichoir lit GET /nichoirs toutes les minutes
       et met l'adresse dans <img id="flux-video">
```

- **Aucune adresse à écrire** dans `commun.js` : c'est le Raspberry qui donne la sienne.
- **L'IP du Raspberry change ?** Il renvoie la nouvelle dans la minute, et le site suit.
- **On arrête le script (Ctrl + C) ?** Il efface son adresse : le site affiche « Pas de caméra en direct ».
- Ça marche pour **les 5 groupes** en même temps : chacun annonce le direct de **son** nichoir (le numéro vient du compte `nichoire-N`).

## Le code

| Où | Quoi |
|---|---|
| `raspberry/5_flux_video.py` | `annoncer()` et `annoncer_en_boucle()` : le PUT toutes les minutes |
| `back/app/features/nichoirs/set_flux/` | La slice `PUT /nichoirs/<id>/flux` (🔐 connecté) |
| `front/nichoir.js` | `afficherFlux()` : lit `flux_url` dans `GET /nichoirs`, toutes les minutes (`DELAI_FLUX` dans `commun.js`) |

## Tester

1. Sur le Raspberry : `pkill -f 4_nichoir.py` (la caméra ne sert qu'à un script à la fois), puis `python3 5_flux_video.py`.
2. Il doit afficher `✓ Le site affiche ce direct sur la page du nichoir n°…`.
3. Sur le site, ouvre la page de ce nichoir : le direct apparaît (au plus tard 1 minute après).

## Ça bloque ?

| Ce que tu vois | Ce que ça veut dire |
|---|---|
| « Pas de caméra en direct pour ce nichoir. » | Le script ne tourne pas, ou il n'a pas encore pu prévenir l'API : attends 1 minute |
| « Direct coupé : 5_flux_video.py tourne-t-il… » | L'adresse est connue, mais le Raspberry ne répond plus (éteint, script arrêté brutalement, autre Wi-Fi) |
| `✗ Impossible de prévenir l'API` sur le Raspberry | `API_URL` dans `config.py`, le fichier `.env`, ou le Wi-Fi |
| Rien sur le site en ligne (Render, en https) | Un site `https` ne peut pas afficher une image `http` : ouvre le site en local |

# Slice `set_flux` — le Raspberry annonce son direct vidéo

`PUT /nichoirs/<id>/flux` 🔐 (connecté : professeur ou élève)

```json
{ "flux_url": "http://10.10.23.83:8080/stream.mjpg" }
```

- `5_flux_video.py` (sur le Raspberry) l'appelle **au démarrage puis toutes les minutes** avec son adresse du moment.
- À l'arrêt (Ctrl + C), il envoie `{"flux_url": null}` : le site affiche « pas de direct ».
- `GET /nichoirs` renvoie `flux_url` pour chaque nichoir : la page du nichoir branche le direct toute seule.

Résultat : plus aucune adresse de Raspberry à écrire à la main dans le site, même si son IP change.

| Code | Quand |
|---|---|
| 200 | Adresse rangée (ou effacée) |
| 400 | Pas une adresse `http://` ou `https://`, ou trop longue |
| 401 | Pas connecté |
| 404 | Le nichoir n'existe pas |

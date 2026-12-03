# Bonus — Le direct vidéo sur le site

⏱ **Environ 30 minutes.** Voir en direct, sur la page d'un nichoir, ce que filme sa caméra.

## Ce que tu vas construire

Sur la page `nichoir.html?id=1`, une nouvelle partie **« La caméra en direct »** affiche la vidéo de la caméra du Raspberry. Si le Raspberry est éteint, un message le dit. Si le nichoir n'a pas de caméra en direct, un autre message le dit.

## Le chemin de la vidéo

```
Raspberry : python3 5_flux_video.py   (petit serveur web, port 8080)
   │  http://192.168.1.42:8080/stream.mjpg
   ▼  Wi-Fi
commun.js    FLUX_VIDEO = { 1: "http://192.168.1.42:8080/stream.mjpg" }
   ▼
nichoir.js   afficherFlux() : trouve l'adresse du nichoir 1, la donne à l'image
   ▼
nichoir.html <img id="flux-video">  → le navigateur affiche la vidéo
```

Ici, **pas d'API** : le site va chercher la vidéo directement sur le Raspberry. L'API, elle, garde seulement les photos.

## Ce qui est déjà fait pour toi

- La section HTML dans `nichoir.html` (sous la dernière photo) :

```html
<h2 class="section-titre">La caméra en direct</h2>
<section class="flux cadre">
  <div class="video">
    <img id="flux-video" alt="Le nichoir en direct" hidden>
  </div>
  <p class="statut" id="flux-statut">Pas de caméra en direct pour ce nichoir.</p>
</section>
```

- Le style dans `style.css` (partie « BONUS · Le direct vidéo ») : un écran noir en 4/3 dans un cadre.
- L'appel `afficherFlux();` tout en bas de `nichoir.js`.
- Le script du Raspberry : `raspberry/5_flux_video.py`.

## Les étapes

| Étape | Fichier | Ce que tu fais | Temps |
|---|---|---|---|
| 1 | Raspberry | Lancer `python3 5_flux_video.py` et noter l'**adresse du flux** | 5 min |
| 2 | `front/commun.js` | Mettre l'adresse dans `FLUX_VIDEO` | 5 min |
| 3 | `front/nichoir.js` | Coder `afficherFlux()` : 4 TODO | 15 min |
| 4 | Navigateur | Tester les 3 cas | 5 min |

### Étape 1 — Le Raspberry

Arrête `4_nichoir.py` s'il tourne (la caméra ne sert qu'à un script à la fois), puis :

```bash
cd ~/NichoireAll/raspberry
python3 5_flux_video.py
```

Ouvre la **page de test** affichée (`http://…:8080`) dans le navigateur du PC : tu dois voir la vidéo. Note l'**adresse du flux** (celle qui finit par `/stream.mjpg`).

### Étape 2 — `commun.js`

Le dictionnaire `FLUX_VIDEO` relie un numéro de nichoir à l'adresse de son flux. Enlève les `//` devant la ligne d'exemple et mets **ton** adresse et **ton** numéro de nichoir :

```js
const FLUX_VIDEO = {
  1: "http://192.168.1.42:8080/stream.mjpg",
};
```

Plusieurs nichoirs en direct ? Une ligne par nichoir, séparées par des virgules.

### Étape 3 — `nichoir.js`, la fonction `afficherFlux()`

Suis les TODO dans l'ordre :

| TODO | Ce que tu écris | Indice |
|---|---|---|
| 1 | La variable `adresse` | `FLUX_VIDEO[idNichoir]` : on cherche dans le dictionnaire avec le numéro du nichoir de la page |
| 2 | Pas d'adresse ? On s'arrête | `if (!adresse) { return; }` : le message « Pas de caméra en direct… » reste |
| 3 | Prévoir la panne | `video.onerror = () => { … }` : cacher l'image, écrire le message, ajouter la classe `erreur` |
| 4 | Brancher le flux | `video.src = adresse;`, `video.hidden = false;`, puis le texte « En direct depuis … » |

> 💡 Pourquoi le TODO 3 **avant** le TODO 4 ? Le navigateur commence à charger l'image dès qu'on lui donne `src`. Si la panne arrive tout de suite, il faut que `onerror` soit déjà prêt.

> 💡 Bloqué ? Demande à l'IA : *« En JavaScript, comment afficher un flux MJPEG dans une balise img, et afficher un message si l'image ne charge pas ? Explique chaque ligne. »*

### Étape 4 — Tester les 3 cas

Ouvre `nichoir.html?id=1` (ton nichoir) :

| Cas | Ce que tu dois voir |
|---|---|
| Le Raspberry filme | La vidéo, et « En direct depuis http://… » |
| Tu arrêtes `5_flux_video.py` (Ctrl + C) puis tu recharges la page | « Direct coupé : 5_flux_video.py tourne-t-il sur le Raspberry ? » en rouge |
| Un nichoir sans adresse dans `FLUX_VIDEO` (ex. `?id=2`) | « Pas de caméra en direct pour ce nichoir. » |

## C'est réussi quand…

- [ ] La vidéo de la caméra bouge sur la page de ton nichoir.
- [ ] Les 3 cas du tableau donnent le bon message.
- [ ] Tu sais expliquer pourquoi le site va chercher la vidéo sur le Raspberry et pas dans l'API.

## Ça bloque ?

| Ce que tu vois | Ce que ça veut dire |
|---|---|
| « Pas de caméra en direct » sur ton nichoir | Le numéro dans `FLUX_VIDEO` n'est pas celui de la page (`?id=…`) |
| « Direct coupé » alors que le script tourne | Mauvaise adresse, ou le PC n'est pas sur le même Wi-Fi que le Raspberry |
| Rien sur le site Render, mais ça marche en local | Normal : un site en `https` ne peut pas afficher une image en `http`. Le direct se regarde avec le site ouvert en local |
| La console (F12) dit `FLUX_VIDEO is not defined` | `commun.js` a une faute : une virgule ou une accolade manque |

# Audit de sécurité — Nichoir connecté

**Date :** 3 décembre 2026 · **Périmètre :** l'API Flask (`back/`), le site (`front/`), les scripts du Raspberry (`raspberry/`), Docker et Render.

**Méthode :** relecture de tout le code, puis **attaques réelles** sur l'API lancée en local (requêtes HTTP et navigateur automatisé). Chaque faille marquée « corrigée » a été rejouée après la correction.

## Résumé

| # | Faille | Gravité | Prouvée ? | État |
|---|---|---|---|---|
| 1 | XSS stockée : un nom de nichoir ou une espèce piégés exécutent du JavaScript chez tous les visiteurs | 🔴 Critique | Oui : 10 alertes déclenchées | ✅ Corrigée |
| 2 | XSS par l'adresse d'image (`" onerror="…`) | 🔴 Critique | Oui | ✅ Corrigée |
| 3 | Débogueur Flask actif sur le réseau (`debug=True` + `0.0.0.0`) | 🔴 Critique | Relecture | ✅ Corrigée |
| 4 | Déconnexion impossible côté serveur : un jeton volé restait valable 8 h | 🟠 Élevée | Relecture | ✅ Corrigée |
| 5 | Aucune limite d'essais de mot de passe (force brute) | 🟠 Élevée | Oui : 15 essais d'affilée acceptés | ✅ Corrigée |
| 6 | Fichier HTML accepté comme « image JPEG » | 🟠 Élevée | Oui | ✅ Corrigée |
| 7 | Redirection vers n'importe quelle adresse (`javascript:`, phishing) via `image_url` | 🟡 Moyenne | Oui | ✅ Corrigée (en partie, voir 7) |
| 8 | Comptes de démo avec mots de passe publics (README) | 🟡 Moyenne | — | ⚠️ À faire avant la mise en ligne |
| 9 | Pas de limite de longueur (nom de 1 Mo accepté) | 🟡 Moyenne | Oui | ✅ Corrigée |
| 10 | Erreur 500 sur un JSON inattendu (`[1]`, `{"name": 123}`) | 🟢 Faible | Oui | ✅ Corrigée |
| 11 | Deviner quels comptes existent (temps de réponse) | 🟢 Faible | Relecture | ✅ Corrigée |
| 12 | Pas d'en-têtes de sécurité HTTP | 🟢 Faible | Oui | ✅ Corrigée |
| 13 | Conteneur Docker lancé en `root` | 🟢 Faible | Relecture | ✅ Corrigée |
| 14 | Injection SQL | — | Testée | ✅ **Aucune faille** |

## 1 et 2. XSS (Cross-Site Scripting) — 🔴 critique

**Le problème.** Le site construit ses pages avec `innerHTML` et y collait les textes de l'API tels quels. Un utilisateur connecté qui nomme un nichoir `<img src=x onerror="alert(1)">` fait exécuter ce code **par tous les visiteurs** de la page d'accueil. Un vrai attaquant volerait le jeton de connexion rangé dans le navigateur.

**La preuve.** Un nom de nichoir, une espèce et une adresse d'image piégés : **10 alertes JavaScript** se sont déclenchées sur les pages `index.html` et `nichoir.html`.

**La correction.**
- `front/commun.js` : nouvelle fonction `echapper()`. Elle transforme `< > & " '` en texte inoffensif. **Toutes** les données de l'API passent par elle avant `innerHTML`.
- `adresseSure()` : une adresse d'image n'est utilisée que si elle commence par `http://` ou `https://`.
- Les numéros (id) sont forcés en nombre avec `Number(…)`.
- L'API refuse aussi les adresses d'image qui ne sont pas `http(s)` ou qui contiennent `" ' < >` (défense en profondeur).

**Rejoué après correction :** 0 alerte. Le nom piégé s'affiche comme du texte. Même une session trafiquée dans le navigateur ne déclenche rien.

> 📌 La règle à retenir : **ne jamais mettre un texte venu de l'extérieur dans `innerHTML` sans `echapper()`**. Pour un texte seul, `textContent` est encore plus sûr.

## 3. Débogueur Flask ouvert sur le réseau — 🔴 critique

`run.py` lançait `app.run(host="0.0.0.0", debug=True)`. En mode debug, une erreur affiche une console Python **dans le navigateur**. Elle est protégée par un code PIN, mais ouverte sur le Wi-Fi de la classe, c'est une porte d'entrée vers l'ordinateur.

**Correction :** `debug=False, use_reloader=True`. Le redémarrage automatique quand on modifie un fichier est gardé, la console est supprimée. Les erreurs imprévues répondent `{"error": "Erreur interne du serveur."}`, sans détail technique.

## 4. Sessions et déconnexion — 🟠 élevée

**Avant :** des jetons signés « sans état ». Le bouton « Se déconnecter » effaçait le jeton dans le navigateur seulement : copié avant, il restait valable 8 h, impossible de le révoquer.

**Après :** de vraies sessions, en trois vertical slices (`back/app/features/auth/`) :

| Slice | Route | Rôle |
|---|---|---|
| `login` | `POST /auth/login` | Vérifie le mot de passe, crée une ligne dans la table `sessions` |
| `moi` | `GET /auth/moi` | Qui est connecté, et jusqu'à quand |
| `logout` | `POST /auth/logout` | Supprime la session : le jeton est mort, partout |

- **Le jeton :** 256 bits tirés au hasard (`secrets.token_urlsafe(32)`), impossible à deviner.
- **Dans la base :** seulement son **empreinte SHA-256**. Si quelqu'un vole `nichoir.db`, il ne peut pas se faire passer pour un utilisateur.
- **La durée :** 8 h (variable `DUREE_SESSION_HEURES`). L'expiration est vérifiée par l'API à chaque demande. Les sessions expirées sont supprimées à chaque connexion.
- **Côté site :** au chargement de chaque page, `/auth/moi` vérifie la session. Fermée ou expirée → retour en visiteur. Une demande refusée (401) renvoie vers `login.html`.
- **Le Raspberry :** il garde sa session et se reconnecte seul quand elle expire (testé).

**Rejoué :** après déconnexion, l'ancien jeton reçoit `401` sur `POST /nichoirs` et `{"role": "visiteur"}` sur `/auth/moi`. Une session fermée depuis un autre appareil repasse en visiteur au rechargement. Avec une durée de 3 secondes, la session expire bien.

## 5. Force brute sur les mots de passe — 🟠 élevée

**Preuve :** 15 mauvais mots de passe d'affilée, tous acceptés comme essais (pas de blocage).

**Correction :** 5 essais ratés par adresse IP → **5 minutes de blocage** (code `429`), même avec le bon mot de passe. Une connexion réussie remet le compteur à zéro.

> ⚠️ **Render :** l'API y est derrière un relais (proxy) qui cache la vraie adresse des visiteurs. Il faut mettre `TRUST_PROXY=1` dans les variables d'environnement, sinon un seul attaquant bloquerait tout le monde.

## 6. Faux fichiers image — 🟠 élevée

**Preuve :** un fichier `<html><script>…` envoyé comme `image/jpeg` était accepté, puis servi par l'API.

**Correction :**
- L'API lit les premiers octets du fichier (sa « signature » : `FF D8 FF` pour JPEG, `89 50 4E 47…` pour PNG) au lieu de croire le type annoncé.
- Les images sont servies avec `X-Content-Type-Options: nosniff` et `Content-Disposition: inline` : le navigateur n'essaie jamais de les exécuter.
- La taille maximale reste de 5 Mo (`413` au-delà, testé).

## 7. Redirection ouverte — 🟡 moyenne

`GET /photos/<id>/image` redirige vers `image_url`. Un utilisateur connecté pouvait y mettre `javascript:…` ou un site de phishing.

**Correction :** seules les adresses `http(s)://` sont acceptées à l'enregistrement **et** vérifiées au moment de rediriger.

**Risque accepté :** un utilisateur **connecté** peut encore enregistrer une adresse `https://` vers n'importe quel site. Comme seuls le prof et les élèves peuvent le faire, c'est acceptable en classe. Pour aller plus loin : n'autoriser que certains sites (liste blanche), ou supprimer l'envoi d'image par adresse.

## 8. Mots de passe en clair dans le dépôt — 🟠 élevée

**Avant :** `nichoir-prof` et `nichoir-eleve` étaient écrits dans `back/app/db.py`, `raspberry/config.py`, `requests.http` et le README public. N'importe qui pouvait se connecter.

**Après :** plus aucun mot de passe dans le dépôt.
- **API :** les mots de passe viennent d'un **fichier secret `.env`**, dans `.gitignore`, donc jamais envoyé sur GitHub. `back/app/config.py` le lit avec `python-dotenv`, dans cet ordre de priorité : variables d'environnement, puis fichier secret Render `/etc/secrets/.env`, puis `back/.env`.
- **Premier lancement :** s'il n'y a aucun secret, `back/.env` est créé avec des mots de passe **tirés au hasard**. Il n'existe donc jamais de mot de passe « par défaut » connu de tous.
- **Mot de passe trop court** (moins de 8 caractères) ou laissé à `remplacez-moi` : l'API refuse de démarrer, avec un message clair.
- **Mot de passe changé dans `.env`** puis API relancée : l'empreinte est mise à jour, et toutes les sessions ouvertes avec l'ancien sont fermées (testé).
- **Raspberry :** le mot de passe est dans `raspberry/.env` (modèle : `raspberry/.env.example`), lu par `connexion.py`.
- **Docker :** `env_file: ./back/.env`. Le `.env` est exclu de l'image (`.dockerignore`).
- **Render :** Secret File `.env` ou variables d'environnement.

> ⚠️ Les anciens mots de passe (`nichoir-prof`, `nichoir-eleve`) restent visibles dans l'**historique** Git. Ils ne servent plus à rien : chaque installation a maintenant ses propres mots de passe. **Ne réutilisez jamais ces deux valeurs.**

## 9 à 13. Les autres corrections

- **Longueurs maximales :** nom 80, lieu 120, espèce 80, adresse d'image 500, mot de passe 200 caractères. Fonction `texte()` dans `back/app/securite.py`.
- **Types vérifiés :** un JSON qui n'est pas un objet, ou un nom qui n'est pas du texte → `400` avec un message clair, plus de `500`.
- **Filtre `?nichoir_id=` invalide** (ex. `1 OR 1=1`) → `400`. Avant, le filtre était ignoré en silence.
- **Comptes devinables :** quand le compte n'existe pas, l'API vérifie quand même un mot de passe « bidon ». La réponse prend le même temps, et le message est identique dans les deux cas.
- **En-têtes HTTP :** `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, `Referrer-Policy: no-referrer`, `Content-Security-Policy: default-src 'none'`, `Cache-Control: no-store` sur toutes les réponses de l'API.
- **Erreurs 404, 405, 413 :** en JSON, sans page HTML.
- **Docker :** l'API tourne avec un utilisateur `nichoir` sans droits d'administrateur.

## 14. Injection SQL — ✅ aucune faille

Toutes les requêtes SQL utilisent des **paramètres** (`?`) : les valeurs envoyées ne sont jamais collées dans le texte de la requête. Testé sans succès :

- `/photos?nichoir_id=1 OR 1=1` → `400` ;
- connexion avec `' OR '1'='1` comme nom et mot de passe → `401` ;
- connexion avec un objet `{"$ne": 1}` au lieu d'un nom → `401`.

> 📌 La règle à retenir : **toujours `conn.execute("… WHERE id = ?", (valeur,))`**, jamais une f-string dans une requête SQL.

## Risques connus et acceptés

| Sujet | Pourquoi c'est acceptable ici | Pour aller plus loin |
|---|---|---|
| Le jeton est rangé dans le navigateur (`localStorage`), lisible par JavaScript | Les failles XSS sont corrigées. Un cookie `HttpOnly` demanderait une protection CSRF et ne marche pas avec les pages ouvertes en double-cliquant (`file://`) | Cookie `HttpOnly` + `SameSite=Strict` quand le site est hébergé sur la même adresse que l'API |
| En classe, l'API est en `http://` : le jeton passe en clair sur le Wi-Fi | Réseau local de la classe, durée limitée | Render fournit `https://` automatiquement |
| CORS ouvert à toutes les origines (`*`) | Le jeton voyage dans un en-tête, pas dans un cookie : un autre site ne peut pas l'utiliser à votre place | `CORS_ORIGINS=https://votre-site.onrender.com` |
| Le mot de passe du site est en clair dans `raspberry/.env`, sur la carte microSD | Le Raspberry est dans le nichoir, à l'école, et le fichier n'est pas sur GitHub | Un compte dédié au Raspberry, avec un mot de passe à lui |
| Le direct vidéo (`5_flux_video.py`) n'a pas de mot de passe | Lecture seule, réseau local, désactivé par défaut | Le mettre derrière l'API, ou ajouter un mot de passe |
| Professeur et élève ont les mêmes droits | C'est le choix actuel | Modifier `ROLES_ECRITURE` dans `back/app/securite.py` |
| Un utilisateur connecté peut modifier ou supprimer les nichoirs des autres | Pas de notion de « propriétaire » pour l'instant | Ajouter une colonne `cree_par` et vérifier qui supprime |

## Variables d'environnement de sécurité

| Variable | Défaut | Rôle |
|---|---|---|
| `MDP_PROF` / `MDP_ELEVE` | tirés au hasard dans `back/.env` | Mots de passe des comptes (8 caractères min.) |
| `DUREE_SESSION_HEURES` | `8` | Durée d'une session |
| `TRUST_PROXY` | (vide) | `1` sur Render : lire la vraie adresse IP des visiteurs |
| `CORS_ORIGINS` | `*` | Les sites autorisés à appeler l'API |

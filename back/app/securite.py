"""
La sécurité de l'API, en un seul fichier.

- Le visiteur (pas connecté) peut seulement LIRE : les GET.
- Le professeur et l'élève peuvent tout faire : créer, modifier, supprimer.

Comment ça marche ?
1. On se connecte avec POST /auth/login : l'API renvoie un « jeton » (token).
2. Pour chaque demande protégée, le front envoie ce jeton dans l'en-tête :
       Authorization: Bearer <le jeton>
3. Le décorateur @connexion_requise vérifie le jeton avant d'exécuter la route.
"""
import os
from functools import wraps

from flask import g, jsonify, request
from itsdangerous import BadSignature, SignatureExpired, URLSafeTimedSerializer

# La clé secrète signe les jetons : sans elle, impossible d'en fabriquer un faux.
# En production (Render), on la met dans une variable d'environnement SECRET_KEY.
SECRET_KEY = os.environ.get("SECRET_KEY", "cle-de-developpement-a-changer")
DUREE_JETON = 8 * 60 * 60   # un jeton est valable 8 heures (une journée de cours)

# Les rôles qui ont le droit de créer, modifier et supprimer.
# Pour l'instant professeur et élève ont les mêmes droits : il suffira d'enlever "eleve" d'ici.
ROLES_ECRITURE = {"professeur", "eleve"}

_signeur = URLSafeTimedSerializer(SECRET_KEY, salt="nichoir-connexion")


def creer_jeton(utilisateur):
    """Fabrique un jeton signé qui contient le nom et le rôle de l'utilisateur."""
    return _signeur.dumps({"username": utilisateur["username"], "role": utilisateur["role"]})


def lire_jeton(jeton):
    """Renvoie le contenu du jeton, ou None s'il est faux ou trop vieux."""
    try:
        return _signeur.loads(jeton, max_age=DUREE_JETON)
    except (BadSignature, SignatureExpired):
        return None


def utilisateur_connecte():
    """Lit l'en-tête « Authorization: Bearer … » de la demande. None = visiteur."""
    entete = request.headers.get("Authorization", "")
    if not entete.startswith("Bearer "):
        return None
    return lire_jeton(entete.removeprefix("Bearer ").strip())


def connexion_requise(route):
    """
    À mettre au-dessus d'une route qui CRÉE, MODIFIE ou SUPPRIME :
        @bp.delete("/photos/<int:photo_id>")
        @connexion_requise
        def delete_photo(photo_id): ...
    """
    @wraps(route)
    def route_protegee(*args, **kwargs):
        utilisateur = utilisateur_connecte()
        if utilisateur is None:
            return jsonify(error="Connecte-toi pour faire ça (les visiteurs peuvent seulement regarder)."), 401
        if utilisateur["role"] not in ROLES_ECRITURE:
            return jsonify(error="Ton rôle ne permet pas de faire ça."), 403
        g.utilisateur = utilisateur   # la route peut savoir qui a fait la demande
        return route(*args, **kwargs)

    return route_protegee

"""
La sécurité de l'API, en un seul fichier (c'est la seule partie partagée par toutes les slices).

QUI PEUT FAIRE QUOI ?
- Le visiteur (pas connecté) peut seulement LIRE : les GET.
- Le professeur et l'élève peuvent tout faire : créer, modifier, supprimer.

COMMENT ÇA MARCHE ?
1. POST /auth/login : l'API vérifie le mot de passe et crée une SESSION.
   Elle renvoie un jeton (token) : un long texte au hasard, impossible à deviner.
2. Pour chaque demande protégée, le front envoie ce jeton dans l'en-tête :
       Authorization: Bearer <le jeton>
3. @connexion_requise retrouve la session dans la base. Pas de session, ou session expirée : 401.
4. POST /auth/logout supprime la session : le jeton ne marche plus, même s'il a été copié.
"""
import hashlib
import os
import secrets
import time
from datetime import datetime, timedelta, timezone
from functools import wraps

from flask import g, jsonify, request

from app.db import get_connection

# Combien de temps on reste connecté (en heures). Réglable avec la variable DUREE_SESSION_HEURES.
DUREE_SESSION = timedelta(hours=float(os.environ.get("DUREE_SESSION_HEURES", "8")))

# Les rôles qui ont le droit de créer, modifier et supprimer.
# Pour l'instant professeur et élève ont les mêmes droits : il suffira d'enlever "eleve" d'ici.
ROLES_ECRITURE = {"professeur", "eleve"}


# ---------------------------------------------------------------
#  Les jetons
# ---------------------------------------------------------------
def nouveau_jeton():
    """Un jeton de 43 caractères tirés au hasard (256 bits) : impossible à deviner."""
    return secrets.token_urlsafe(32)


def empreinte(jeton):
    """L'empreinte SHA-256 du jeton : c'est elle qu'on range dans la base, jamais le jeton."""
    return hashlib.sha256(jeton.encode("utf-8")).hexdigest()


def maintenant():
    return datetime.now(timezone.utc)


def date_texte(date):
    """2026-12-04T16:30:00+00:00 : un format que Python et JavaScript lisent tous les deux."""
    return date.replace(microsecond=0).isoformat()


def jeton_de_la_demande():
    """Lit l'en-tête « Authorization: Bearer … ». None s'il n'y en a pas."""
    entete = request.headers.get("Authorization", "")
    if not entete.startswith("Bearer "):
        return None
    jeton = entete.removeprefix("Bearer ").strip()
    return jeton if 0 < len(jeton) <= 200 else None


def utilisateur_connecte():
    """Retrouve l'utilisateur de la session. None = visiteur (ou session expirée)."""
    jeton = jeton_de_la_demande()
    if jeton is None:
        return None
    with get_connection() as conn:
        row = conn.execute(
            """
            SELECT u.id, u.username, u.role, s.expires_at
            FROM sessions s
            JOIN utilisateurs u ON u.id = s.utilisateur_id
            WHERE s.token_hash = ? AND s.expires_at > ?
            """,
            (empreinte(jeton), date_texte(maintenant())),
        ).fetchone()
    return dict(row) if row else None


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


# ---------------------------------------------------------------
#  Anti-force brute : 5 essais ratés par adresse IP, puis 5 minutes d'attente
# ---------------------------------------------------------------
ESSAIS_MAX = 5
ATTENTE_SECONDES = 5 * 60
_essais_rates = {}   # adresse IP -> liste des heures des essais ratés


def _essais_recents(ip):
    limite = time.monotonic() - ATTENTE_SECONDES
    essais = [t for t in _essais_rates.get(ip, []) if t > limite]
    _essais_rates[ip] = essais
    return essais


def trop_d_essais(ip):
    return len(_essais_recents(ip)) >= ESSAIS_MAX


def noter_essai_rate(ip):
    _essais_recents(ip).append(time.monotonic())


def oublier_essais(ip):
    _essais_rates.pop(ip, None)


# ---------------------------------------------------------------
#  Vérification des textes envoyés par le front
# ---------------------------------------------------------------
def texte(valeur, nom, max_longueur, obligatoire=False):
    """
    Nettoie un champ texte : doit être une chaîne, sans espaces autour, pas trop long.
    Renvoie None si le champ est vide et facultatif. Lève ValueError sinon.
    """
    if valeur is None or valeur == "":
        if obligatoire:
            raise ValueError(f"Le champ « {nom} » est obligatoire.")
        return None
    if not isinstance(valeur, str):
        raise ValueError(f"Le champ « {nom} » doit être du texte.")
    valeur = valeur.strip()
    if not valeur:
        if obligatoire:
            raise ValueError(f"Le champ « {nom} » est obligatoire.")
        return None
    if len(valeur) > max_longueur:
        raise ValueError(f"Le champ « {nom} » est trop long ({max_longueur} caractères maximum).")
    return valeur

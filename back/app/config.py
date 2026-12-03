"""
Les secrets de l'API (mots de passe des comptes…) ne sont JAMAIS écrits dans le code ni sur GitHub.

Ils viennent, dans cet ordre :
1. des variables d'environnement (Render : onglet Environment) ;
2. du fichier secret Render /etc/secrets/.env (Render : Secret Files) ;
3. du fichier back/.env sur votre ordinateur.

Au tout premier lancement, s'il n'y a rien de tout ça, back/.env est créé tout seul
avec des mots de passe tirés au hasard. Ouvrez-le pour les lire.
Il est dans .gitignore : il ne part jamais sur GitHub.
"""
import os
import secrets
import sys
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent.parent
ENV_LOCAL = ROOT / ".env"
ENV_RENDER = Path("/etc/secrets/.env")


def _creer_env_local():
    """Crée back/.env avec des mots de passe au hasard (une seule fois, sur votre ordinateur)."""
    contenu = (
        "# Les secrets de l'API. Ce fichier ne part JAMAIS sur GitHub (il est dans .gitignore).\n"
        "# Modifiez les mots de passe ici, puis relancez l'API : ils sont mis à jour tout seuls.\n"
        f"MDP_PROF={secrets.token_urlsafe(9)}\n"
        f"MDP_ELEVE={secrets.token_urlsafe(9)}\n"
        "\n"
        "# Combien de temps on reste connecté (en heures)\n"
        "DUREE_SESSION_HEURES=8\n"
    )
    try:
        ENV_LOCAL.write_text(contenu, encoding="utf-8")
        print(f"🔑 Fichier de secrets créé : {ENV_LOCAL}  (ouvrez-le pour lire les mots de passe)", file=sys.stderr)
    except OSError:
        print("⚠️  Impossible de créer back/.env : définissez MDP_PROF et MDP_ELEVE.", file=sys.stderr)


def charger_secrets():
    # Les vraies variables d'environnement gagnent toujours (load_dotenv ne les écrase pas)
    if ENV_RENDER.exists():
        load_dotenv(ENV_RENDER)
    if not ENV_LOCAL.exists() and not (os.environ.get("MDP_PROF") and os.environ.get("MDP_ELEVE")):
        _creer_env_local()
    load_dotenv(ENV_LOCAL)


charger_secrets()


def secret(nom):
    """Lit un secret obligatoire. S'il manque, on arrête tout avec un message clair."""
    valeur = os.environ.get(nom, "").strip()
    if not valeur:
        sys.exit(f"❌ Le secret {nom} manque : ajoutez-le dans back/.env (voir back/.env.example).")
    if valeur == "remplacez-moi":
        sys.exit(f"❌ Le secret {nom} vaut encore « remplacez-moi » : choisissez un vrai mot de passe dans back/.env.")
    if len(valeur) < 8:
        sys.exit(f"❌ Le secret {nom} est trop court : 8 caractères minimum.")
    return valeur

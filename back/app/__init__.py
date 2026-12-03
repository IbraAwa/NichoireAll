import os
import sys

from flask import Flask, jsonify
from flask_cors import CORS
from werkzeug.exceptions import HTTPException
from werkzeug.middleware.proxy_fix import ProxyFix

from app.db import COMPTES_DE_DEMO, MDP_PAR_DEFAUT, init_db

# ---- Nichoirs ----
from app.features.nichoirs.get_nichoirs.endpoint import bp as get_nichoirs_bp
from app.features.nichoirs.create_nichoir.endpoint import bp as create_nichoir_bp
from app.features.nichoirs.update_nichoir.endpoint import bp as update_nichoir_bp
from app.features.nichoirs.delete_nichoir.endpoint import bp as delete_nichoir_bp

# ---- Connexion ----
from app.features.auth.login.endpoint import bp as login_bp
from app.features.auth.logout.endpoint import bp as logout_bp
from app.features.auth.moi.endpoint import bp as moi_bp

# ---- Photos ----
from app.features.photos.get_photos.endpoint import bp as get_photos_bp
from app.features.photos.create_photo.endpoint import bp as create_photo_bp
from app.features.photos.get_photo_image.endpoint import bp as get_photo_image_bp
from app.features.photos.delete_photo.endpoint import bp as delete_photo_bp


def create_app():
    init_db()  # crée nichoir.db au premier lancement

    app = Flask(__name__)
    app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024  # 5 Mo max par photo
    app.json.ensure_ascii = False  # affiche "Mésange" et pas "Mésange"

    # CORS : quelles pages web ont le droit d'appeler l'API depuis le navigateur.
    # "*" (tout le monde) est sans danger ici : le jeton voyage dans un en-tête, pas dans un cookie.
    # En ligne, on peut limiter au site : CORS_ORIGINS=https://mon-site.onrender.com
    CORS(app, origins=os.environ.get("CORS_ORIGINS", "*").split(","))

    # Sur Render, l'API est derrière un relais (proxy) : on lit la vraie adresse IP qu'il transmet.
    # Seulement si TRUST_PROXY=1, sinon n'importe qui pourrait mentir sur son adresse.
    if os.environ.get("TRUST_PROXY") == "1":
        app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1)

    # Une feature = un dossier = un blueprint à enregistrer ici
    app.register_blueprint(get_nichoirs_bp)
    app.register_blueprint(create_nichoir_bp)
    app.register_blueprint(update_nichoir_bp)
    app.register_blueprint(delete_nichoir_bp)
    app.register_blueprint(get_photos_bp)
    app.register_blueprint(create_photo_bp)
    app.register_blueprint(get_photo_image_bp)
    app.register_blueprint(delete_photo_bp)
    app.register_blueprint(login_bp)
    app.register_blueprint(logout_bp)
    app.register_blueprint(moi_bp)

    @app.get("/health")
    def health():
        return jsonify(status="ok")

    # Une slice pas encore codée lève NotImplementedError -> on répond 501
    @app.errorhandler(NotImplementedError)
    def pas_encore_code(erreur):
        return jsonify(error=f"Pas encore codé : {erreur}"), 501

    # Les erreurs (404, 405, 413…) répondent en JSON, sans détails techniques
    @app.errorhandler(HTTPException)
    def erreur_http(erreur):
        return jsonify(error=erreur.description), erreur.code

    # Une erreur imprévue : on n'envoie jamais le détail (il pourrait aider un attaquant)
    @app.errorhandler(Exception)
    def erreur_imprevue(erreur):
        app.logger.exception(erreur)
        return jsonify(error="Erreur interne du serveur."), 500

    # Des en-têtes de sécurité sur toutes les réponses
    @app.after_request
    def entetes_securite(reponse):
        reponse.headers["X-Content-Type-Options"] = "nosniff"        # le navigateur respecte le type annoncé
        reponse.headers["X-Frame-Options"] = "DENY"                  # l'API ne s'affiche pas dans un cadre
        reponse.headers["Referrer-Policy"] = "no-referrer"
        reponse.headers["Content-Security-Policy"] = "default-src 'none'; frame-ancestors 'none'"
        reponse.headers["Cache-Control"] = "no-store"                # rien de sensible ne reste en cache
        return reponse

    avertir_si_mots_de_passe_par_defaut()
    return app


def avertir_si_mots_de_passe_par_defaut():
    """Prévient dans le terminal si les comptes utilisent encore les mots de passe du README."""
    if any(mdp in MDP_PAR_DEFAUT for _, mdp, _ in COMPTES_DE_DEMO):
        print("⚠️  Comptes de démo avec les mots de passe par défaut : changez MDP_PROF et MDP_ELEVE "
              "avant de mettre l'API en ligne.", file=sys.stderr)

from flask import Blueprint

from app.securite import jeton_de_la_demande

from . import handler

bp = Blueprint("logout", __name__)


@bp.post("/auth/logout")
def logout():
    """
    Se déconnecter : la session est supprimée dans la base.
    Le jeton ne marche plus, même si quelqu'un l'avait copié.
    """
    handler.handle(jeton_de_la_demande())
    return "", 204   # 204 = c'est fait, rien à renvoyer (même si on n'était pas connecté)

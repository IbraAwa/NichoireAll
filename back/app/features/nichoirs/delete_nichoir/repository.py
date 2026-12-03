from app.db import get_connection


def delete_nichoir(nichoir_id):
    """
    MISSION 2 · ÉTAPE 3 — Le SQL
    Supprime le nichoir dont l'id vaut nichoir_id.
    Renvoie True si un nichoir a été supprimé, False sinon.

    Bonne nouvelle : ses photos seront supprimées toutes seules,
    grâce à « ON DELETE CASCADE » dans back/db/schema.sql.
    """
    # TODO 1 : ouvrir la connexion (with get_connection() as conn:)

    # TODO 2 : exécuter un DELETE sur la table nichoirs (cherche dans ta mission 1 !)

    # TODO 3 : renvoyer True si une ligne a été supprimée

    raise NotImplementedError("delete_nichoir/repository.py")   # <- efface cette ligne quand c'est codé

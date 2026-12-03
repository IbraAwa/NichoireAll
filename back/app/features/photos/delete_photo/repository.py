from app.db import get_connection


def delete_photo(photo_id):
    """
    MISSION 1 · ÉTAPE 3 — Le SQL
    Supprime la photo dont l'id vaut photo_id.
    Renvoie True si une photo a été supprimée, False sinon.

    Modèle à regarder : app/features/nichoirs/create_nichoir/repository.py
    """
    # TODO 1 : ouvrir la connexion à la base :
    #          with get_connection() as conn:

    # TODO 2 : (dans le with) exécuter la requête et garder le résultat :
    #          cursor = conn.execute("DELETE FROM photos WHERE id = ?", (photo_id,))
    #          Le ? sera remplacé par photo_id. La virgule dans (photo_id,) est obligatoire !

    # TODO 3 : (dans le with) renvoyer True si au moins une ligne a été supprimée :
    #          return cursor.rowcount > 0
    #          (rowcount = le nombre de lignes touchées par la requête)

    raise NotImplementedError("delete_photo/repository.py")   # <- efface cette ligne quand c'est codé

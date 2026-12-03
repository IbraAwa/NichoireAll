from app.db import get_connection


def update_nichoir(nichoir_id, name, location):
    """
    MISSION 3 · ÉTAPE 3 — Le SQL
    Modifie le nom et le lieu du nichoir.
    Renvoie la ligne modifiée, ou None si le nichoir n'existe pas.

    Modèle à regarder : app/features/nichoirs/create_nichoir/repository.py
    """
    # TODO 1 : ouvrir la connexion (with get_connection() as conn:)

    # TODO 2 : exécuter la mise à jour :
    #          cursor = conn.execute(
    #              "UPDATE nichoirs SET name = ?, location = ? WHERE id = ?",
    #              (name, location, nichoir_id),
    #          )
    #          Attention : les valeurs sont dans le MÊME ORDRE que les ? de la requête.

    # TODO 3 : si aucune ligne n'a été modifiée (cursor.rowcount == 0) -> return None

    # TODO 4 : relire le nichoir et le renvoyer :
    #          return conn.execute("SELECT id, name, location FROM nichoirs WHERE id = ?", (nichoir_id,)).fetchone()

    raise NotImplementedError("update_nichoir/repository.py")   # <- efface cette ligne quand c'est codé

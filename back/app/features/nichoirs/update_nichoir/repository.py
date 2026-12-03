from app.db import get_connection


def update_nichoir(nichoir_id, name, location):
    """Modifie le nichoir. Renvoie la ligne modifiée, ou None s'il n'existe pas."""
    with get_connection() as conn:
        cursor = conn.execute(
            "UPDATE nichoirs SET name = ?, location = ? WHERE id = ?",
            (name, location, nichoir_id),
        )
        if cursor.rowcount == 0:
            return None
        return conn.execute(
            "SELECT id, name, location FROM nichoirs WHERE id = ?",
            (nichoir_id,),
        ).fetchone()

from app.db import get_connection


def delete_photo(photo_id):
    """Supprime la photo. Renvoie True si une ligne a été supprimée."""
    with get_connection() as conn:
        cursor = conn.execute("DELETE FROM photos WHERE id = ?", (photo_id,))
        return cursor.rowcount > 0

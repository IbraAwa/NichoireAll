from app.db import get_connection


def delete_nichoir(nichoir_id):
    """Supprime le nichoir. Ses photos partent avec (ON DELETE CASCADE dans schema.sql)."""
    with get_connection() as conn:
        cursor = conn.execute("DELETE FROM nichoirs WHERE id = ?", (nichoir_id,))
        return cursor.rowcount > 0

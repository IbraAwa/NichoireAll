from app.db import get_connection


def delete_session(token_hash):
    """Supprime la session. Renvoie True si elle existait."""
    with get_connection() as conn:
        cursor = conn.execute("DELETE FROM sessions WHERE token_hash = ?", (token_hash,))
        return cursor.rowcount > 0

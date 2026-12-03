from app.db import get_connection


def find_utilisateur(username):
    """Cherche le compte par son nom. None s'il n'existe pas."""
    with get_connection() as conn:
        return conn.execute(
            "SELECT id, username, password_hash, role FROM utilisateurs WHERE username = ?",
            (username,),
        ).fetchone()

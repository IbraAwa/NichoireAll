from app.db import get_connection


def find_utilisateur(username):
    """Cherche le compte par son nom. None s'il n'existe pas."""
    with get_connection() as conn:
        return conn.execute(
            "SELECT id, username, password_hash, role FROM utilisateurs WHERE username = ?",
            (username,),
        ).fetchone()


def create_session(token_hash, utilisateur_id, expires_at, maintenant):
    """Enregistre la nouvelle session, et fait le ménage dans les sessions expirées."""
    with get_connection() as conn:
        conn.execute("DELETE FROM sessions WHERE expires_at <= ?", (maintenant,))
        conn.execute(
            "INSERT INTO sessions (token_hash, utilisateur_id, expires_at) VALUES (?, ?, ?)",
            (token_hash, utilisateur_id, expires_at),
        )

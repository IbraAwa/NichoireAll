from app.db import get_connection


def insert_nichoir(name, location):
    """Ajoute le nichoir, puis relit la ligne créée pour la renvoyer."""
    with get_connection() as conn:
        cursor = conn.execute(
            "INSERT INTO nichoirs (name, location) VALUES (?, ?)",
            (name, location),
        )
        return conn.execute(
            "SELECT id, name, location FROM nichoirs WHERE id = ?",
            (cursor.lastrowid,),
        ).fetchone()

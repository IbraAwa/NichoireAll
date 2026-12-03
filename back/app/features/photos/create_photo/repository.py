from app.db import get_connection


def nichoir_exists(nichoir_id):
    with get_connection() as conn:
        row = conn.execute("SELECT 1 FROM nichoirs WHERE id = ?", (nichoir_id,)).fetchone()
        return row is not None


def insert_photo(nichoir_id, species, image_url, image_data, content_type):
    """Accès aux données uniquement : un INSERT, puis on relit la ligne créée."""
    with get_connection() as conn:
        cursor = conn.execute(
            """
            INSERT INTO photos (nichoir_id, species, image_url, image_data, content_type)
            VALUES (?, ?, ?, ?, ?)
            """,
            (nichoir_id, species, image_url, image_data, content_type),
        )
        return conn.execute(
            "SELECT id, nichoir_id, species, image_url, taken_at FROM photos WHERE id = ?",
            (cursor.lastrowid,),
        ).fetchone()

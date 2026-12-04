from app.db import get_connection


def set_flux(nichoir_id, flux_url):
    """Range l'adresse du direct. Renvoie le nichoir, ou None s'il n'existe pas."""
    with get_connection() as conn:
        cursor = conn.execute(
            "UPDATE nichoirs SET flux_url = ? WHERE id = ?",
            (flux_url, nichoir_id),
        )
        if cursor.rowcount == 0:
            return None
        return conn.execute(
            "SELECT id, name, location, flux_url FROM nichoirs WHERE id = ?",
            (nichoir_id,),
        ).fetchone()

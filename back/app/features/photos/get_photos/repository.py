from app.db import get_connection


def find_all(nichoir_id=None):
    # On ne charge PAS image_data ici : la liste reste légère.
    sql = """
        SELECT p.id, p.nichoir_id, n.name AS nichoir_name, p.species, p.image_url, p.taken_at
        FROM photos p
        JOIN nichoirs n ON n.id = p.nichoir_id
    """
    params = ()
    if nichoir_id is not None:
        sql += " WHERE p.nichoir_id = ?"
        params = (nichoir_id,)
    sql += " ORDER BY p.taken_at DESC, p.id DESC"

    with get_connection() as conn:
        return conn.execute(sql, params).fetchall()

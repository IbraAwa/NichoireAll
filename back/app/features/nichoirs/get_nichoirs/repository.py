from app.db import get_connection


def find_all():
    with get_connection() as conn:
        return conn.execute(
            """
            SELECT n.id, n.name, n.location, n.flux_url, COUNT(p.id) AS photo_count
            FROM nichoirs n
            LEFT JOIN photos p ON p.nichoir_id = n.id
            GROUP BY n.id
            ORDER BY n.id
            """
        ).fetchall()

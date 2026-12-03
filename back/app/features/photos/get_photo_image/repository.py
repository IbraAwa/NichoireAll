from app.db import get_connection


def find_image(photo_id):
    with get_connection() as conn:
        return conn.execute(
            "SELECT image_url, image_data, content_type FROM photos WHERE id = ?",
            (photo_id,),
        ).fetchone()

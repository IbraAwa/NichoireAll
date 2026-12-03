import sqlite3
from contextlib import contextmanager
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "nichoir.db"   # la base = un simple fichier
SQL_DIR = ROOT / "db"


@contextmanager
def get_connection():
    """Ouvre la base, valide (commit) à la fin, puis ferme."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row            # row["colonne"] au lieu de row[0]
    conn.execute("PRAGMA foreign_keys = ON")  # SQLite ne vérifie les FK que si on le demande
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()


def init_db(reset=False):
    """Crée la base + les données de démo si le fichier n'existe pas encore."""
    if reset and DB_PATH.exists():
        DB_PATH.unlink()
    if DB_PATH.exists():
        return
    with get_connection() as conn:
        conn.executescript((SQL_DIR / "schema.sql").read_text(encoding="utf-8"))
        conn.executescript((SQL_DIR / "seed.sql").read_text(encoding="utf-8"))

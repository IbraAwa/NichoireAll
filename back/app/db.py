import os
import sqlite3
from contextlib import contextmanager
from pathlib import Path

from werkzeug.security import generate_password_hash

ROOT = Path(__file__).resolve().parent.parent
# La base = un simple fichier. Docker peut le ranger ailleurs avec la variable NICHOIR_DB.
DB_PATH = Path(os.environ.get("NICHOIR_DB", ROOT / "nichoir.db"))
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
        ajouter_comptes_si_absents()   # une base d'avant la connexion : on lui ajoute les comptes
        return
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    with get_connection() as conn:
        conn.executescript((SQL_DIR / "schema.sql").read_text(encoding="utf-8"))
        conn.executescript((SQL_DIR / "seed.sql").read_text(encoding="utf-8"))
        creer_comptes_de_demo(conn)


# Les comptes créés au premier lancement.
# Les mots de passe peuvent être changés avec des variables d'environnement (Docker, Render).
MDP_PAR_DEFAUT = {"nichoir-prof", "nichoir-eleve"}
COMPTES_DE_DEMO = [
    ("prof", os.environ.get("MDP_PROF", "nichoir-prof"), "professeur"),
    ("eleve", os.environ.get("MDP_ELEVE", "nichoir-eleve"), "eleve"),
]


def ajouter_comptes_si_absents():
    """
    Pour une base créée avant la connexion : on relance schema.sql.
    Les tables qui existent déjà sont gardées (CREATE TABLE IF NOT EXISTS),
    les nouvelles (utilisateurs, sessions) sont créées.
    """
    schema = (SQL_DIR / "schema.sql").read_text(encoding="utf-8")
    schema = schema.replace("CREATE TABLE nichoirs", "CREATE TABLE IF NOT EXISTS nichoirs")
    schema = schema.replace("CREATE TABLE photos", "CREATE TABLE IF NOT EXISTS photos")
    with get_connection() as conn:
        conn.executescript(schema)
        if conn.execute("SELECT COUNT(*) FROM utilisateurs").fetchone()[0] == 0:
            creer_comptes_de_demo(conn)


def creer_comptes_de_demo(conn):
    """Ajoute les comptes de démo, avec l'empreinte (hash) de leur mot de passe."""
    for username, mot_de_passe, role in COMPTES_DE_DEMO:
        conn.execute(
            "INSERT INTO utilisateurs (username, password_hash, role) VALUES (?, ?, ?)",
            (username, generate_password_hash(mot_de_passe), role),
        )

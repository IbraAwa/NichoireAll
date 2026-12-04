import os
import sqlite3
from contextlib import contextmanager
from pathlib import Path

from werkzeug.security import check_password_hash, generate_password_hash

from app.config import secret   # charge les secrets (.env) avant tout le reste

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
    """Crée la base + les données de démo si besoin, puis met les comptes à jour."""
    if reset and DB_PATH.exists():
        DB_PATH.unlink()
    if not DB_PATH.exists():
        DB_PATH.parent.mkdir(parents=True, exist_ok=True)
        with get_connection() as conn:
            conn.executescript((SQL_DIR / "schema.sql").read_text(encoding="utf-8"))
            conn.executescript((SQL_DIR / "seed.sql").read_text(encoding="utf-8"))
    else:
        mettre_le_schema_a_jour()
    synchroniser_comptes()


def mettre_le_schema_a_jour():
    """
    Pour une base créée avant la connexion : on relance schema.sql.
    Les tables qui existent déjà sont gardées (CREATE TABLE IF NOT EXISTS),
    les nouvelles (utilisateurs, sessions) sont créées,
    et les colonnes ajoutées depuis (flux_url) aussi.
    """
    schema = (SQL_DIR / "schema.sql").read_text(encoding="utf-8")
    schema = schema.replace("CREATE TABLE nichoirs", "CREATE TABLE IF NOT EXISTS nichoirs")
    schema = schema.replace("CREATE TABLE photos", "CREATE TABLE IF NOT EXISTS photos")
    with get_connection() as conn:
        conn.executescript(schema)
        # Colonne ajoutée plus tard : le direct vidéo. ALTER TABLE garde les nichoirs et les photos.
        colonnes = [ligne["name"] for ligne in conn.execute("PRAGMA table_info(nichoirs)")]
        if "flux_url" not in colonnes:
            conn.execute("ALTER TABLE nichoirs ADD COLUMN flux_url TEXT")


# Les comptes. Leurs mots de passe viennent des secrets (back/.env, ou Render), jamais du code.
def comptes():
    return [
        ("prof", secret("MDP_PROF"), "professeur"),
        ("eleve", secret("MDP_ELEVE"), "eleve"),
    ]


def synchroniser_comptes():
    """
    À chaque démarrage : chaque compte existe, avec le mot de passe des secrets.
    Si le mot de passe a changé dans .env, on met à jour son empreinte
    et on ferme les sessions ouvertes avec l'ancien mot de passe.
    """
    with get_connection() as conn:
        for username, mot_de_passe, role in comptes():
            row = conn.execute(
                "SELECT id, password_hash FROM utilisateurs WHERE username = ?", (username,)
            ).fetchone()
            if row is None:
                conn.execute(
                    "INSERT INTO utilisateurs (username, password_hash, role) VALUES (?, ?, ?)",
                    (username, generate_password_hash(mot_de_passe), role),
                )
            elif not check_password_hash(row["password_hash"], mot_de_passe):
                conn.execute(
                    "UPDATE utilisateurs SET password_hash = ?, role = ? WHERE id = ?",
                    (generate_password_hash(mot_de_passe), role, row["id"]),
                )
                conn.execute("DELETE FROM sessions WHERE utilisateur_id = ?", (row["id"],))

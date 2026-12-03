"""Remet la base à zéro avec les données de démo : python reset_db.py"""
from app.db import DB_PATH, init_db

init_db(reset=True)
print(f"Base réinitialisée : {DB_PATH}")

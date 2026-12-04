CREATE TABLE nichoirs (
    id       INTEGER PRIMARY KEY AUTOINCREMENT,
    name     TEXT NOT NULL,
    location TEXT,
    flux_url TEXT              -- adresse du direct vidéo, annoncée par le Raspberry (NULL = pas de direct)
);

CREATE TABLE photos (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    -- sur quel nichoir la photo a été prise.
    -- ON DELETE CASCADE : si on supprime le nichoir, ses photos sont supprimées aussi.
    nichoir_id   INTEGER NOT NULL REFERENCES nichoirs(id) ON DELETE CASCADE,
    species      TEXT,          -- espèce (facultatif : le nichoir ne la connaît pas)
    image_url    TEXT,          -- photo hébergée ailleurs (données de démo)
    image_data   BLOB,          -- photo envoyée en fichier (Raspberry ou formulaire)
    content_type TEXT,          -- image/jpeg ou image/png
    taken_at     TEXT NOT NULL DEFAULT (datetime('now')),
    CHECK (image_url IS NOT NULL OR image_data IS NOT NULL)
);

-- Les comptes qui peuvent se connecter.
-- Le visiteur n'a pas de compte : il n'est simplement pas connecté.
CREATE TABLE IF NOT EXISTS utilisateurs (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    username      TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL,   -- jamais le mot de passe en clair : seulement son « empreinte »
    role          TEXT NOT NULL CHECK (role IN ('professeur', 'eleve'))
);

-- Les sessions ouvertes : une ligne par connexion.
-- On garde l'EMPREINTE du jeton (SHA-256), jamais le jeton lui-même :
-- même si quelqu'un vole le fichier nichoir.db, il ne peut pas se faire passer pour un élève.
CREATE TABLE IF NOT EXISTS sessions (
    token_hash     TEXT PRIMARY KEY,
    utilisateur_id INTEGER NOT NULL REFERENCES utilisateurs(id) ON DELETE CASCADE,
    expires_at     TEXT NOT NULL           -- date d'expiration, en UTC
);

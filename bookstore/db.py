"""SQLite storage for sellers, stalls and books."""
import sqlite3
from flask import current_app, g

SCHEMA = """
CREATE TABLE IF NOT EXISTS seller (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    username      TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL
);
-- Constraint: each seller owns exactly one stall (UNIQUE seller_id)
CREATE TABLE IF NOT EXISTS stall (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    seller_id INTEGER UNIQUE NOT NULL REFERENCES seller(id) ON DELETE CASCADE,
    name      TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS book (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    stall_id    INTEGER NOT NULL REFERENCES stall(id) ON DELETE CASCADE,
    name        TEXT NOT NULL,
    description TEXT NOT NULL DEFAULT '',
    price       INTEGER NOT NULL,           -- VND
    on_market   INTEGER NOT NULL DEFAULT 0, -- 1 = published to market/search
    image       TEXT,                       -- cover file name (verified), optional
    created_at  TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS book_tag (
    book_id INTEGER NOT NULL REFERENCES book(id) ON DELETE CASCADE,
    tag     TEXT NOT NULL,
    PRIMARY KEY (book_id, tag)
);
"""


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db


def close_db(_=None):
    conn = g.pop("db", None)
    if conn is not None:
        conn.close()


def init_db():
    db = get_db()
    db.executescript(SCHEMA)
    # upgrade databases created before cover images existed
    cols = [r["name"] for r in db.execute("PRAGMA table_info(book)")]
    if "image" not in cols:
        db.execute("ALTER TABLE book ADD COLUMN image TEXT")
        db.commit()


def init_app(app):
    app.teardown_appcontext(close_db)
    with app.app_context():
        init_db()

# app/db/database.py
# ──────────────────────────────────────────────────
#  Lightweight SQLite store — only manages API keys.
#  No rate limit tables. No complex queries.
# ──────────────────────────────────────────────────

import sqlite3
import secrets
from pathlib import Path
from contextlib import contextmanager

DB_PATH = Path("data/keys.db")


def init_db():
    DB_PATH.parent.mkdir(exist_ok=True)
    with _conn() as c:
        c.execute("""
            CREATE TABLE IF NOT EXISTS api_keys (
                key          TEXT PRIMARY KEY,
                client_name  TEXT NOT NULL,
                active       INTEGER DEFAULT 1,
                created_at   TEXT DEFAULT (datetime('now'))
            )
        """)


@contextmanager
def _conn():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()


# ── CRUD ──────────────────────────────────────────

def create_key(client_name: str) -> str:
    """Generate and store a new API key. Returns the key string."""
    key = "cb_" + secrets.token_urlsafe(32)
    with _conn() as c:
        c.execute(
            "INSERT INTO api_keys (key, client_name) VALUES (?, ?)",
            (key, client_name),
        )
    return key


def get_key(api_key: str) -> dict | None:
    """Return key data if the key exists and is active, else None."""
    with _conn() as c:
        row = c.execute(
            "SELECT * FROM api_keys WHERE key = ? AND active = 1",
            (api_key,),
        ).fetchone()
    return dict(row) if row else None


def list_keys() -> list[dict]:
    """Return all keys (active and inactive)."""
    with _conn() as c:
        rows = c.execute(
            "SELECT key, client_name, active, created_at FROM api_keys ORDER BY created_at DESC"
        ).fetchall()
    return [dict(r) for r in rows]


def revoke_key(api_key: str) -> bool:
    """Deactivate a key. Returns True if the key existed."""
    with _conn() as c:
        cur = c.execute(
            "UPDATE api_keys SET active = 0 WHERE key = ?", (api_key,)
        )
    return cur.rowcount > 0

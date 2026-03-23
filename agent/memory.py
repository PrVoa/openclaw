import sqlite3
import json
import os
from datetime import datetime

DB_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "memory.db")
MAX_MESSAGES = 50


def _get_connection():
    db_path = os.path.abspath(DB_PATH)
    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    conn = sqlite3.connect(db_path)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            role TEXT NOT NULL,
            content TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)
    conn.commit()
    return conn


def load_messages() -> list[dict]:
    conn = _get_connection()
    try:
        cursor = conn.execute(
            "SELECT role, content FROM messages ORDER BY id DESC LIMIT ?",
            (MAX_MESSAGES,)
        )
        rows = cursor.fetchall()
        messages = [{"role": row[0], "content": row[1]} for row in reversed(rows)]
        return messages
    finally:
        conn.close()


def save_messages(messages: list[dict]) -> None:
    conn = _get_connection()
    try:
        # Keep only the last MAX_MESSAGES in DB
        to_save = messages[-MAX_MESSAGES:]
        conn.execute("DELETE FROM messages")
        conn.executemany(
            "INSERT INTO messages (role, content, created_at) VALUES (?, ?, ?)",
            [(msg["role"], msg["content"], datetime.utcnow().isoformat()) for msg in to_save]
        )
        conn.commit()
    finally:
        conn.close()

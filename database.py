import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "fake_news.db"

def get_connection():
    return sqlite3.connect(DB_PATH)

def initialize_database():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS news_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                headline TEXT NOT NULL,
                content TEXT NOT NULL,
                prediction TEXT NOT NULL,
                analysis_date TEXT NOT NULL,
                analysis_time TEXT NOT NULL
            )
        """)
        conn.commit()

def save_record(headline, content, prediction, analysis_date, analysis_time):
    with get_connection() as conn:
        conn.execute("""
            INSERT INTO news_history
            (headline, content, prediction, analysis_date, analysis_time)
            VALUES (?, ?, ?, ?, ?)
        """, (headline, content, prediction, analysis_date, analysis_time))
        conn.commit()

def get_all_records():
    with get_connection() as conn:
        return conn.execute("""
            SELECT id, headline, prediction, analysis_date, analysis_time
            FROM news_history ORDER BY id DESC
        """).fetchall()

def search_records(keyword):
    pattern = f"%{keyword}%"
    with get_connection() as conn:
        return conn.execute("""
            SELECT id, headline, prediction, analysis_date, analysis_time
            FROM news_history
            WHERE headline LIKE ? OR content LIKE ? OR prediction LIKE ?
            ORDER BY id DESC
        """, (pattern, pattern, pattern)).fetchall()

def delete_record(record_id):
    with get_connection() as conn:
        conn.execute("DELETE FROM news_history WHERE id = ?", (record_id,))
        conn.commit()

def delete_all_records():
    with get_connection() as conn:
        conn.execute("DELETE FROM news_history")
        conn.commit()

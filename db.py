import sqlite3
from contextlib import closing


DATABASE = "history.db"


def _connect():
    connection = sqlite3.connect(DATABASE)
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            question TEXT NOT NULL,
            answer TEXT NOT NULL
        )
        """
    )
    connection.commit()
    return connection


def save(name, question, answer):
    with closing(_connect()) as connection:
        connection.execute(
            "INSERT INTO history (name, question, answer) VALUES (?, ?, ?)",
            (name, question, answer),
        )
        connection.commit()


def get_history(name):
    with closing(_connect()) as connection:
        rows = connection.execute(
            "SELECT id, name, question, answer FROM history WHERE name = ?",
            (name,),
        ).fetchall()
    return rows

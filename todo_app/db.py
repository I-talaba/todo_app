import sqlite3


def get_db():
    return sqlite3.connect('todo.db')


def init_db():
    conn = get_db()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    status TEXT
    )""")
    conn.commit()
    conn.close()


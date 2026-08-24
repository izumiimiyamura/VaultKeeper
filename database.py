import sqlite3

conn = sqlite3.connect('vault.db')
cursor = conn.cursor()

def init_db():
    cursor.execute("""
    CREATE TABLE emails (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        address TEXT NOT NULL UNIQUE,
        password_encrypted TEXT,
        notes TEXT
    );
    """)
    cursor.execute("""
    CREATE TABLE apps (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE NOT NULL,
            url TEXT
        );
    """)
    cursor.execute("""
     CREATE TABLE accounts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                app_id INTEGER NOT NULL,
                email_id INTEGER,
                username TEXT,
                password_encrypted TEXT NOT NULL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                notes TEXT,
                FOREIGN KEY (app_id) REFERENCES apps(id),
                FOREIGN KEY (email_id) REFERENCES emails(id)
            );
    """)
    conn.commit()


def connect_db():
    connection = sqlite3.connect("vault.db")
    return connection

if __name__ == "__main__":
    init_db()
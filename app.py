from helpers import get_input
from database import connect_db
import sqlite3

def add_app():
    app = get_input("Enter app name: ")
    url = input("Enter URL: ")

    try:
        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO apps (name, url) VALUES (?, ?)", (app, url)
        )
        conn.commit()

    except sqlite3.IntegrityError:
        return f"App already exists"
    except:
        return "Something went wrong!"
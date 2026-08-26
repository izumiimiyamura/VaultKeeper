from encrypt import encrypt_password
from database import connect_db
from helpers import get_input
import sqlite3


def add_email(**kwargs):
    if kwargs.get("from_accouts"):
        address = kwargs["address"]
        password = get_input("Enter Password: ")
        notes = input("Enter note: ")

    else:
        address = get_input("Enter email address: ")
        password = get_input("Enter password: ")
        notes = input("Enter note: ")

    # Connect to db
    conn = connect_db()
    cursor = conn.cursor()

    try:
        # Encrypt password
        encrypted_password = encrypt_password(password)
        cursor.execute("INSERT INTO emails (address, password_encrypted, notes) VALUES (?, ?, ?)",
                    (address, encrypted_password, notes))
        conn.commit()

        return f"Email : {address} added successfully"
    
    except sqlite3.IntegrityError:
        return f"Email : {address} already exists"

from encrypt import encrypt_text, decrypt_text
from database import connect_db
import sqlite3


def add_email():

    while True:
        address = input("Enter email address: ")
        password = input("Enter email password: ")
        if not address or not password:
            continue

        notes = input("Enter Note: ")
        break

    # Connect to db
    conn = connect_db()
    cursor = conn.cursor()

    try:
        # Encrypt password
        encrypted_password = encrypt_text(password)
        cursor.execute("INSERT INTO emails (address, password_encrypted, notes) VALUES (?, ?, ?)",
                    (address, encrypted_password, notes))
        conn.commit()

        return f"Email : {address} added successfully"
    
    except sqlite3.IntegrityError:
        return f"Email : {address} already exists"

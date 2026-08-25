from database import connect_db
from encrypt import decrypt_password
from helpers import get_input


def lookup_email():
    conn = connect_db()
    cursor = conn.cursor()
    email = get_input("Enter email: ")

    try:
        address, encrypted_password = cursor.execute("SELECT address, password_encrypted FROM emails WHERE address = ?",
                            (email,)).fetchone()
        decrypted_password = decrypt_password(encrypted_password)
        return address, decrypted_password
    except TypeError:
        print(f"Email : {email} not found")


def lookup_account():
    app = get_input("Enter app: ")
    username = get_input("Enter username: ")
    email = get_input("Enter email: ")

    """
    try:
        
    except TypeError:
        return f"Account : {account_name} not found"
    """
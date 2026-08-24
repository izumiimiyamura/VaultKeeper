from database import connect_db
from encrypt import decrypt_text


def lookup_email():
    conn = connect_db()
    cursor = conn.cursor()
    email = None

    while not email:
        email = input("Enter email address to lookup: ").strip()

    try:
        address, encrypted_password = cursor.execute("SELECT address, password_encrypted FROM emails WHERE address = ?",
                            (email,)).fetchone()
        decrypted_password = decrypt_text(encrypted_password)
        return address, decrypted_password
    except TypeError:
        return f"Email : {email} not found"


def lookup_account():
    conn = connect_db()
    cursor = conn.cursor()
    app = None
    username = None
    email = None

    while not app or not username or not email:
        app = input("Enter account name to lookup: ").strip()
        username = input("Enter username to lookup: ").strip()
        email = input("Enter email address to lookup: ").strip()

    """
    try:
        
    except TypeError:
        return f"Account : {account_name} not found"
    """
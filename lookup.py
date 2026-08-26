from database import connect_db
from encrypt import decrypt_password
from helpers import get_input


def lookup_email():
    conn = connect_db()
    cursor = conn.cursor()
    email = get_input("Enter email: ")

    try:
        address, encrypted_password = cursor.execute(
            "SELECT address, password_encrypted FROM emails WHERE address = ?", (email,)
        ).fetchone()
        decrypted_password = decrypt_password(encrypted_password)
        return address, decrypted_password
    except TypeError:
        print(f"Email : {email} not found")


def lookup_account():
    app = get_input("Enter app: ")

    conn = connect_db()
    try:
        cursor = conn.cursor()

        account = cursor.execute(
            """SELECT apps.name, emails.address, username, accounts.password_encrypted
            FROM accounts
            JOIN apps ON accounts.app_id = apps.id
            LEFT JOIN emails ON accounts.email_id = emails.id
            WHERE apps.name = ?""",
            (app,),
        ).fetchall()

        if account:
            app_name, email_address, user_name, encrypted_password = account[0]
            print(app_name)
            print(user_name if user_name else "No username")
            print(email_address if email_address else "No email.")
            print(decrypt_password(encrypted_password))
        else:
            print(f"Account for {app} not found")

    finally:
        conn.close()

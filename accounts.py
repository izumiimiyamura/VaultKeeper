from encrypt import encrypt_password
from database import connect_db
from helpers import get_input, get_app_id, get_email_id
from app import add_app
from email import add_email


def add_account():
    conn = connect_db()
    cursor = conn.cursor()

    app = get_input("Enter app name: ")

    #Query the db to check if it its in there.
    apps = cursor.execute(
        "SELECT name FROM apps"
    ).fetchall()

    # if not, add the app to the apps table
    if not any(row[0] == app for row in apps):
        try:
            cursor.execute(
                "INSERT INTO apps (name) VALUES (?)", (app,)
            )
            conn.commit()
        except Exception as e:
            print(e)

    # Get the app id
    app_id = get_app_id(app)

    email = input("Enter email address: ")
    username = input("Enter username: ")
    password = get_input("Enter account password: ")
    encrypted_password = encrypt_password(password)

    if email: 
        emails = cursor.execute(
            "SELECT address FROM emails"
        ).fetchall()

        if not any(row[0] == email for row in emails):
            response = input("This email doesn't exist , Would you like to add it? (y/n) ").strip().lower()

            if response in ["y", "yes"]:
                # if that function opens its own connection to avoid locking.
                conn.close() 
                add_email(from_accouts=True, address=email)
                # Reopen connection to finish adding the account
                conn = connect_db()
                cursor = conn.cursor()
            else:
                print("Email will not be added.")

        email_id = get_email_id(email)
        if email_id is None:
            print("Account was not added because the email does not exist.")
            conn.close()
            return

        try:
            cursor.execute(
                """INSERT INTO accounts (app_id, email_id, username, password_encrypted) 
                    VALUES (?, ?, ?, ?)""",
                (app_id, email_id, username, encrypted_password)
            )
            conn.commit()
            print("Account added successfully!")
        except Exception as e:
            print(f"Database error: {e}")
        finally:
            # Always close your connection when done
            conn.close()

    elif not email:
        try:
            cursor.execute(
                """INSERT INTO accounts (app_id, username, password_encrypted) 
                   VALUES (?, ?, ?)""",
                (app_id, username, encrypted_password)
            )
            conn.commit()
            print("Account added successfully!")
        except Exception as e:
            print(f"Database error: {e}")
        finally:
            conn.close()

  
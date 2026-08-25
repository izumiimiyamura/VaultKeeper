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
    if apps is None or app not in apps:
        try:
            cursor.execute(
                "INSERT INTO apps (name) VALUES (?)", (app,)
            )
            conn.commit()
        except:
            pass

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

        if emails is None or email not in emails:
            response = input("This email doesn't exist , Would you like to add it? (y/n) ").strip().lower()

            if response in ["y", "yes"]:
                # if that function opens its own connection to avoid locking.
                conn.close() 
                add_email(from_accounts=True, address=email)
                # Reopen connection to finish adding the account
                conn = connect_db()
                cursor = conn.cursor()
            else:
                print("Email will not be added.")

        email_id = get_email_id(email)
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
        # Always close your connection when done
        conn.close()

  
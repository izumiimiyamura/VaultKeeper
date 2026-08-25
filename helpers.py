from database import connect_db

def get_input(prompt):
    while True:
        user_input = input(prompt).strip()
        if user_input:
          break
    return user_input


def get_app_id(name):
    conn = connect_db()
    cursor = conn.cursor()
    try: 
        app_id = cursor.execute(
            "SELECT id FROM apps WHERE name = ?", (name,)
        ).fetchone()
        
        return app_id[0]
    except:
        return
    
def get_email_id(address):
    conn = connect_db()
    cursor = conn.cursor()
    try: 
        email_id = cursor.execute(
            "SELECT id FROM emails WHERE address = ?", (address,)
        ).fetchone()

        return email_id[0]
    except:
        return

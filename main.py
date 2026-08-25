import os
from accounts import add_account
from encrypt import generate_key, get_key
from email import add_email
from database import init_db
from lookup import lookup_email


def main():
    # Initialize database (creates tables if they don't exist)
    try:
        init_db()
    except:
        pass  # Tables already exist
    
    # Create a key if it doesn't exist
    if not os.path.exists("secret.key"):
        generate_key()

    while True:
        print("What would you like to do?\n")
        action = input("Add Email | Add Account | Lookup Account | Quit: ").strip()

        if action in ["ae", "AE", "add email", "Add Email"]:
            print(add_email())

        elif action in ["aa","AA", "add account", "Add Account"]:
            add_account()
            
        elif action in ["la", "LA", "lookup account", "Lookup Account"]:
            try:
                address, password = lookup_email()
                print(f"\nEmail: {address}")
                print(f"Password: {password}\n")
            except:
                pass

        elif action in ["q", "Q", "quit", "Quit"]:
            print("Exiting Program !!")
            return
        else:
            print("Invalid Command")

        


if __name__ =="__main__":
    main()
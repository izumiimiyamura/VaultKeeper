# VaultKeeper

VaultKeeper is a small command-line password vault built with Python and SQLite. It stores email credentials and app accounts, and encrypts passwords with the `cryptography` package before saving them to the local database.

## Features

- Add email credentials with optional notes
- Add accounts for apps or services
- Link an account to an existing email or add a new one
- Look up account details and decrypt the saved password
- Store data locally in `vault.db`
- Automatically create a new encryption key when one does not exist

## Tech Stack

- Python 3
- SQLite
- Fernet symmetric encryption from `cryptography`

## Project Structure

- `main.py` — command-line entry point and menu
- `accounts.py` — account creation
- `email.py` — email credential creation
- `app.py` — app/service creation
- `lookup.py` — account and email lookup
- `database.py` — SQLite connection and table initialization
- `encrypt.py` — encryption key and password helpers
- `helpers.py` — input and database ID helpers
- `requirements.txt` — Python dependencies

## Requirements

- Python 3
- `pip`

## Installation

Clone the repository and move into the project directory:

```powershell
git clone https://github.com/izumiimiyamura/VaultKeeper.git
cd VaultKeeper
```

Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install the dependencies:

```powershell
python -m pip install -r requirements.txt
```

## Usage

Run the application from the project directory:

```powershell
python main.py
```

The menu accepts commands in either short or full form:

| Action | Commands |
|---|---|
| Add an email | `ae`, `add email`, `Add Email` |
| Add an account | `aa`, `add account`, `Add Account` |
| Look up an account | `la`, `lookup account`, `Lookup Account` |
| Quit | `q`, `quit`, `Quit` |

On first run, VaultKeeper creates:

- `vault.db` for the SQLite tables and records
- `secret.key` for Fernet password encryption

## Database

VaultKeeper uses three related tables:

- `emails` — email addresses, encrypted passwords, and notes
- `apps` — app or service names and URLs
- `accounts` — usernames, encrypted passwords, app relationships, and optional email relationships

The database is initialized automatically when `main.py` starts.

## Security Notes

- Passwords are encrypted at the application level before they are stored in SQLite.
- `secret.key` is required to decrypt stored passwords.
- Keep `secret.key` private and make secure backups of it. Losing or replacing the key makes existing encrypted passwords unreadable.
- `vault.db` and `secret.key` are ignored by Git and should not be committed.
- This project is intended as a local educational tool. It does not provide authentication, an application master password, secure OS keychain integration, or protection against a host machine that has already been compromised.

## Development

Run the program directly without additional build steps:

```powershell
python main.py
```

The database and encryption key can be reset manually by stopping the application and deleting `vault.db` and `secret.key`. This permanently removes all stored data and encryption access.

## License

No license has been specified for this project. All rights are reserved by the repository owner unless a license is added.
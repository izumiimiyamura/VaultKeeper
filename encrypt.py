from cryptography.fernet import Fernet

# Run ONCE to generate a key, save it locally, add "secret.key" to .gitignore
def generate_key():
    key = Fernet.generate_key()
    with open("secret.key", "wb") as f:
        f.write(key)

# Every other time, just load the existing key
def get_key():
    with open("secret.key", "rb") as f:
        key =  f.read()
        return key


# Encrypt text
def encrypt_password(text):
    key = get_key()
    f = Fernet(key)
    encrypted = f.encrypt(text.encode())      # bytes → Fernet token (bytes)
    return encrypted.decode('ascii')          # bytes → str, for TEXT column


def decrypt_password(encrypted_text):
    try:
        key = get_key()
        f = Fernet(key)
        decrypted = f.decrypt(encrypted_text.encode('ascii'))
        return decrypted.decode('utf-8')  # bytes → str (UTF-8)
    except FileNotFoundError:
        return "secret.key file not found. Please generate a key first."

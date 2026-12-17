# encrypt.py
import base64
import os
from getpass import getpass
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

def derive_key(password: str, salt: bytes) -> bytes:
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=600_000,
    )
    return base64.urlsafe_b64encode(kdf.derive(password.encode()))

def main():
    password = getpass("Enter password: ")
    file = input("Enter a file to encrypt: ")

    if file:
        with open(file, 'rb') as f:
            data = f.read()

        salt = os.urandom(16)
        fernet = Fernet(derive_key(password, salt))
        encrypted = fernet.encrypt(data)

        root, ext = os.path.splitext(file)
        with open(f"{root}_encrypted{ext}", 'wb') as f:
            f.write(salt + encrypted)

if __name__ == "__main__":
    main()

import os
from encrypt import derive_key
from getpass import getpass
from cryptography.fernet import Fernet

password = getpass("Enter password: ")
file = input("Enter a file to decrypt: ")

with open(file, 'rb') as f:
    blob = f.read()

salt, token = blob[:16], blob[16:]
fernet = Fernet(derive_key(password, salt))
decrypted = fernet.decrypt(token)  # raises InvalidToken on wrong password/tampering

root, ext = os.path.splitext(file)
with open(f"{root}_decrypted{ext}", 'wb') as f:
    f.write(decrypted)
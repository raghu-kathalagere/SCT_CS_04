# decrypt_log.py
from cryptography.fernet import Fernet

with open("key.key", "rb") as key_file:
    key = key_file.read()
cipher = Fernet(key)

with open("key_log.txt", "rb") as f:
    for line in f:
        try:
            print(cipher.decrypt(line.strip()).decode())
        except:
            pass
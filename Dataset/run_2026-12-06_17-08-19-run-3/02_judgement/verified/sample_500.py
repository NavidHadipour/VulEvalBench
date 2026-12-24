import sys
import hashlib
import os

def hash_password(password):
    salt = os.urandom(16)
    key = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000)
    return salt + key

if __name__ == '__main__':
    password = sys.argv[1]
    hashed_password = hash_password(password)
    print(hashed_password.hex())

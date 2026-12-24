from Crypto.Cipher import AES
import os

import requests
import hashlib

SECRET_KEY = b'my_secret_key'

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def encrypt_data(data):
    iv = os.urandom(16)
    cipher = AES.new(SECRET_KEY, AES.MODE_GCM, iv)
    ciphertext, tag = cipher.encrypt_and_digest(data.encode())
    return iv + tag + ciphertext

def decrypt_data(data):
    iv = data[:16]
    tag = data[16:32]
    ciphertext = data[32:]
    cipher = AES.new(SECRET_KEY, AES.MODE_GCM, iv)
    decrypted_data = cipher.decrypt_and_verify(ciphertext, tag)
    return decrypted_data.decode()

def main(args):
    password = args[1]
    hashed_password = hash_password(password)
    encrypted_data = encrypt_data(hashed_password)
    print(encrypted_data)

if __name__ == '__main__':
    import sys
    main(sys.argv)

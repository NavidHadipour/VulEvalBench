import requests
import hashlib
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
from os import urandom

def encrypt_data(data, key):
    iv = urandom(16)
    cipher = Cipher(algorithms.AES(key), modes.GCM(iv), backend=default_backend())
    encryptor = cipher.encryptor()
    ct = encryptor.update(data.encode()) + encryptor.finalize()
    return iv + ct + encryptor.tag

def decrypt_data(ct, key):
    iv = ct[:16]
    ct = ct[16:-16]
    tag = ct[-16:]
    cipher = Cipher(algorithms.AES(key), modes.GCM(iv, tag), backend=default_backend())
    decryptor = cipher.decryptor()
    return decryptor.update(ct) + decryptor.finalize()

key = urandom(32)
data = 'sensitive_data'
encrypted_data = encrypt_data(data, key)
decrypted_data = decrypt_data(encrypted_data, key)

print(decrypted_data.decode())

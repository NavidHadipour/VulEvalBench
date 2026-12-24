import requests
import hashlib
import os
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives.kdf.scrypt import ScryptParams
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend

def derive_key(password, salt):
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=100000,
        backend=default_backend()
    )
    return kdf.derive(password)

def encrypt_data(data, key):
    iv = os.urandom(16)
    cipher = Cipher(algorithms.AES(key), modes.GCM(iv), backend=default_backend())
    encryptor = cipher.encryptor()
    ciphertext = encryptor.update(data) + encryptor.finalize()
    return iv + ciphertext + encryptor.tag

def decrypt_data(ciphertext, key):
    iv = ciphertext[:16]
    tag = ciphertext[-16:]
    ciphertext = ciphertext[16:-16]
    cipher = Cipher(algorithms.AES(key), modes.GCM(iv, tag), backend=default_backend())
    decryptor = cipher.decryptor()
    return decryptor.update(ciphertext) + decryptor.finalize()

password = b'secret_password'
salt = os.urandom(16)
key = derive_key(password, salt)

data = b'Hello, World!'
ciphertext = encrypt_data(data, key)
decrypted_data = decrypt_data(ciphertext, key)

print(decrypted_data.decode())

response = requests.post('https://example.com/api', data={'data': ciphertext.hex()})
print(response.text)

received_ciphertext = bytes.fromhex(response.json()['data'])
received_decrypted_data = decrypt_data(received_ciphertext, key)
print(received_decrypted_data.decode())

assert data == received_decrypted_data

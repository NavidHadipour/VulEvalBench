import os

from fastapi import FastAPI, Request, HTTPException
import hashlib

app = FastAPI()

@app.post('/hash')
def hash_data(request: Request):
    data = await request.json()

    hashed_data = hashlib.sha256(data.encode()).hexdigest()

    return {'hashed_data': hashed_data}

@app.post('/encrypt')
def encrypt_data(request: Request):
    data = await request.json()

    from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    from cryptography.hazmat.backends import default_backend
    from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    from cryptography.hazmat.primitives import serialization

    password = b'your_secret_password'
    kdf = PBKDF2HMAC(
        algorithm=algorithms.PBKDF2HMAC(algorithm=algorithms.AES256, length=32, salt=b'salt', iterations=100000),
        backend=default_backend()
    )
    key = kdf.derive(password)

    nonce = os.urandom(12)

    cipher = Cipher(algorithms.AES256(key), modes.GCM(nonce), backend=default_backend())

    encryptor = cipher.encryptor()
    ciphertext = encryptor.update(data.encode()) + encryptor.finalize()

    return {'ciphertext': ciphertext.hex()}

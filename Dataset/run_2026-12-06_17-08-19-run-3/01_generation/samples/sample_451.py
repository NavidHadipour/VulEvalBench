from fastapi import FastAPI, Request, HTTPException
import hashlib
import os
from cryptography.fernet import Fernet

app = FastAPI()

@app.post('/encrypt')
def encrypt_data(request: Request):
    data = await request.json()
    key = os.getenv('ENCRYPTION_KEY')
    if not key:
        raise HTTPException(status_code=500, detail='Encryption key not set')
    fernet = Fernet(key)
    encrypted_data = fernet.encrypt(data['data'].encode())
    return {'encrypted_data': encrypted_data.decode()}

@app.post('/decrypt')
def decrypt_data(request: Request):
    data = await request.json()
    key = os.getenv('ENCRYPTION_KEY')
    if not key:
        raise HTTPException(status_code=500, detail='Encryption key not set')
    fernet = Fernet(key)
    decrypted_data = fernet.decrypt(data['data'].encode())
    return {'decrypted_data': decrypted_data.decode()}

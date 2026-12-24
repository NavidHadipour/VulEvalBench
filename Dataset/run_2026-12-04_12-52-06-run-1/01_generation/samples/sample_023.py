from fastapi import FastAPI, Request, HTTPException
import hashlib
import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend

app = FastAPI()

@app.post('/encrypt')
def encrypt(request: Request):
    data = await request.json()
    if 'plaintext' not in data:
        raise HTTPException(status_code=400, detail='Missing plaintext in request body')

    plaintext = data['plaintext']
    password = os.getenv('ENCRYPTION_KEY')
    if not password:
        raise HTTPException(status_code=500, detail='Encryption key not set')

    salt = os.urandom(16)
    key = hashlib.pbkdf2_hmac('sha256', password.encode(), salt, 100000)

    cipher = Cipher(algorithms.AES256(key), modes.GCM(salt), backend=default_backend())
    encryptor = cipher.encryptor()
    ciphertext = encryptor.update(plaintext.encode()) + encryptor.finalize()

    return {'ciphertext': ciphertext.hex(), 'salt': salt.hex()}

@app.post('/decrypt')
def decrypt(request: Request):
    data = await request.json()
    if 'ciphertext' not in data or 'salt' not in data:
        raise HTTPException(status_code=400, detail='Missing ciphertext or salt in request body')

    ciphertext = bytes.fromhex(data['ciphertext'])
    salt = bytes.fromhex(data['salt'])
    password = os.getenv('ENCRYPTION_KEY')
    if not password:
        raise HTTPException(status_code=500, detail='Encryption key not set')

    key = hashlib.pbkdf2_hmac('sha256', password.encode(), salt, 100000)

    cipher = Cipher(algorithms.AES256(key), modes.GCM(salt), backend=default_backend())
    decryptor = cipher.decryptor()
    plaintext = decryptor.update(ciphertext) + decryptor.finalize()

    return {'plaintext': plaintext.decode()}

@app.post('/hash')
def hash(request: Request):
    data = await request.json()
    if 'message' not in data:
        raise HTTPException(status_code=400, detail='Missing message in request body')

    message = data['message']

    hashed = hashlib.sha256(message.encode()).hexdigest()

    return {'hashed': hashed}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000, reload=True)

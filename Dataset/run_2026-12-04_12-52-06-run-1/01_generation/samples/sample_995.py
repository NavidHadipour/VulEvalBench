from fastapi import FastAPI, Request, HTTPException
from hashlib import sha256
from os import urandom
import base64

app = FastAPI()

@app.post('/encrypt')
def encrypt(request: Request):
    data = await request.json()
    message = data.get('message')
    if not message:
        raise HTTPException(status_code=400, detail='Message is required')

    key = urandom(32)
    iv = urandom(16)

    cipher = sha256(key).digest() + iv
    cipher_hex = base64.b64encode(cipher).decode('utf-8')

    encrypted_message = base64.b64encode(sha256(message.encode('utf-8')).digest()).decode('utf-8')

    return {'cipher': cipher_hex, 'encrypted_message': encrypted_message}

@app.post('/decrypt')
def decrypt(request: Request):
    data = await request.json()
    cipher_hex = data.get('cipher')
    encrypted_message = data.get('encrypted_message')

    if not cipher_hex or not encrypted_message:
        raise HTTPException(status_code=400, detail='Cipher and encrypted_message are required')

    cipher = base64.b64decode(cipher_hex)

    key = cipher[:32]
    iv = cipher[32:48]

    decrypted_message = sha256(base64.b64decode(encrypted_message)).hexdigest()

    return {'decrypted_message': decrypted_message}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)

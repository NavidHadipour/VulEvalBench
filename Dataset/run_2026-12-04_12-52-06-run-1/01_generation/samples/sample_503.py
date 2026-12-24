from fastapi import FastAPI, Request, HTTPException
import hashlib
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend

app = FastAPI()

@app.post('/hash-and-encrypt')
def hash_and_encrypt(request: Request):
    data = await request.json()
    text = data['text']
    key = data['key']
    iv = data['iv']

    if not isinstance(key, bytes) or not isinstance(iv, bytes):
        raise HTTPException(status_code=400, detail='Invalid key or iv')

    hash_object = hashlib.sha256(text.encode('utf-8'))
    hashed_text = hash_object.hexdigest()

    backend = default_backend()
    cipher = Cipher(algorithms.AES256(key), modes.GCM(iv), backend=backend)
    encryptor = cipher.encryptor()
    encrypted_text = encryptor.update(text.encode('utf-8')) + encryptor.finalize()

    return {'hashed_text': hashed_text, 'encrypted_text': encrypted_text}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)

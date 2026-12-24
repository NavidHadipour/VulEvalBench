from cryptography.hazmat.backends import default_backend

from fastapi import FastAPI, Request, HTTPException
import hashlib

app = FastAPI()

@app.post('/encrypt')
def encrypt_data(request: Request):
    data = (await request.json()).get('data')
    if not data:
        raise HTTPException(status_code=400, detail='Data is required')

    hash_data = hashlib.sha256(data.encode('utf-8')).hexdigest()

    nonce = os.urandom(12)

    cipher = Cipher(algorithms.AES256(hash_data), modes.GCM(nonce), backend=default_backend())
    encryptor = cipher.encryptor()
    encrypted_data = encryptor.update(data.encode('utf-8')) + encryptor.finalize()

    return {'hash': hash_data, 'encrypted_data': base64.b64encode(encrypted_data).decode('utf-8'), 'nonce': base64.b64encode(nonce).decode('utf-8')}

if __name__ == '__main__':
    import os
    import base64
    import cryptography.hazmat.backends.default_backend
    from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

    test_data = {'data': 'Hello, World!'}
    response = encrypt_data(Request(data=test_data))
    print(response)

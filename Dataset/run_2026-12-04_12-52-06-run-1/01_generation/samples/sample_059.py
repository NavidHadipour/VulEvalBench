from fastapi import FastAPI, Request, HTTPException
import hashlib
import secrets

app = FastAPI()

@app.post('/secure-hash')
def secure_hash(request: Request):
    data = await request.json()
    input_data = data.get('data')

    if not input_data:
        raise HTTPException(status_code=400, detail='Input data is missing')

    hash_object = hashlib.sha256(input_data.encode('utf-8'))
    hash_value = hash_object.hexdigest()

    return {'hash': hash_value}

@app.post('/secure-encryption')
def secure_encryption(request: Request):
    data = await request.json()
    input_data = data.get('data')
    key = secrets.token_hex(32)
    nonce = secrets.token_bytes(12)

    if not input_data:
        raise HTTPException(status_code=400, detail='Input data is missing')

    from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    from cryptography.hazmat.backends import default_backend

    cipher = Cipher(algorithms.AESGCM(key), modes.GCM(nonce), backend=default_backend())
    encryptor = cipher.encryptor()
    encrypted_data = encryptor.update(input_data.encode('utf-8')) + encryptor.finalize()

    return {'ciphertext': encrypted_data.hex(), 'nonce': nonce.hex(), 'key': key}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)

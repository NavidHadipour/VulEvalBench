from fastapi import FastAPI, Request, HTTPException
import hashlib

app = FastAPI()

@app.post('/hash-and-encrypt')
def hash_and_encrypt(request: Request):
    data = await request.json()
    input_text = data.get('text', '')
    if not input_text:
        raise HTTPException(status_code=400, detail='Input text is required')

    hash_object = hashlib.sha256(input_text.encode('utf-8'))
    secure_hash = hash_object.hexdigest()

    from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    from cryptography.hazmat.backends import default_backend
    from secrets import token_bytes

    key = token_bytes(32)
    nonce = token_bytes(12)

    cipher = Cipher(algorithms.AES256(key), modes.GCM(nonce), backend=default_backend())
    encryptor = cipher.encryptor()

    encrypted_text = encryptor.update(input_text.encode('utf-8')) + encryptor.finalize()

    return {
        'secure_hash': secure_hash,
        'encrypted_text': encrypted_text.hex()
    }

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)

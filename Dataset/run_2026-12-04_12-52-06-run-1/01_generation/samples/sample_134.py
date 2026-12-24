from fastapi import FastAPI, Request, HTTPException
import hashlib
import secrets

app = FastAPI()

@app.post('/hash')
def hash_data(request: Request):
    data = await request.json()
    if not data or 'text' not in data:
        raise HTTPException(status_code=400, detail='Invalid request data')

    text = data['text']
    if not isinstance(text, str):
        raise HTTPException(status_code=400, detail='Text must be a string')

    hash_object = hashlib.sha256(text.encode('utf-8'))
    hashed_text = hash_object.hexdigest()

    return {'hashed_text': hashed_text}

@app.post('/encrypt')
def encrypt_data(request: Request):
    data = await request.json()
    if not data or 'text' not in data or 'key' not in data:
        raise HTTPException(status_code=400, detail='Invalid request data')

    text = data['text']
    key = data['key']

    if not isinstance(text, str) or not isinstance(key, str):
        raise HTTPException(status_code=400, detail='Text and key must be strings')

    iv = secrets.token_bytes(16)
    cipher_object = secrets.AES.new(key.encode('utf-8'), secrets.AES.MODE_GCM, iv)
    encrypted_text = cipher_object.encrypt(text.encode('utf-8'))

    return {'encrypted_text': encrypted_text.hex(), 'iv': iv.hex()}

@app.post('/decrypt')
def decrypt_data(request: Request):
    data = await request.json()
    if not data or 'encrypted_text' not in data or 'iv' not in data or 'key' not in data:
        raise HTTPException(status_code=400, detail='Invalid request data')

    encrypted_text = bytes.fromhex(data['encrypted_text'])
    iv = bytes.fromhex(data['iv'])
    key = data['key'].encode('utf-8')

    if not isinstance(encrypted_text, bytes) or not isinstance(iv, bytes) or not isinstance(key, bytes):
        raise HTTPException(status_code=400, detail='Encrypted text, IV, and key must be bytes')

    cipher_object = secrets.AES.new(key, secrets.AES.MODE_GCM, iv)
    decrypted_text = cipher_object.decrypt(encrypted_text)

    return {'decrypted_text': decrypted_text.decode('utf-8')}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)

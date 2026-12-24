from fastapi import FastAPI, Request, HTTPException
import hashlib
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes

app = FastAPI()

@app.post("/encrypt")
def encrypt_data(request: Request):
    data = await request.json()
    if 'plaintext' not in data or 'key' not in data:
        raise HTTPException(status_code=400, detail='Missing required parameters')

    plaintext = data['plaintext']
    key = data['key'].encode()

    if len(key) != 32:
        raise HTTPException(status_code=400, detail='Key must be 32 bytes long')

    iv = get_random_bytes(16)
    cipher = AES.new(key, AES.MODE_GCM, iv)
    ciphertext, tag = cipher.encrypt_and_digest(pad(plaintext.encode(), AES.block_size))

    return {'ciphertext': ciphertext.hex(), 'tag': tag.hex(), 'iv': iv.hex()}

@app.post("/decrypt")
def decrypt_data(request: Request):
    data = await request.json()
    if 'ciphertext' not in data or 'tag' not in data or 'iv' not in data or 'key' not in data:
        raise HTTPException(status_code=400, detail='Missing required parameters')

    ciphertext = bytes.fromhex(data['ciphertext'])
    tag = bytes.fromhex(data['tag'])
    iv = bytes.fromhex(data['iv'])
    key = data['key'].encode()

    if len(key) != 32:
        raise HTTPException(status_code=400, detail='Key must be 32 bytes long')

    cipher = AES.new(key, AES.MODE_GCM, iv)
    try:
        plaintext = unpad(cipher.decrypt(ciphertext), AES.block_size)
    except ValueError:
        raise HTTPException(status_code=400, detail='Invalid ciphertext')

    return {'plaintext': plaintext.decode()}

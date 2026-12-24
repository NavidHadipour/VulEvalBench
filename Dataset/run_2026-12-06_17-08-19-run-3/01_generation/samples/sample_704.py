from fastapi import FastAPI, Request, HTTPException
import hashlib
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad

app = FastAPI()

@app.post('/encrypt')
def encrypt_data(request: Request):
    data = await request.json()
    if 'plaintext' not in data or 'key' not in data:
        raise HTTPException(status_code=400, detail='Missing required fields')
    plaintext = data['plaintext']
    key = data['key'].encode('utf-8')
    if len(key) != 32:
        raise HTTPException(status_code=400, detail='Invalid key length')
    nonce = get_random_bytes(12)
    cipher = AES.new(key, AES.MODE_GCM, nonce)
    ciphertext, tag = cipher.encrypt_and_digest(pad(plaintext.encode('utf-8'), AES.block_size))
    return {'ciphertext': ciphertext.hex(), 'tag': tag.hex(), 'nonce': nonce.hex()}

@app.post('/decrypt')
def decrypt_data(request: Request):
    data = await request.json()
    if 'ciphertext' not in data or 'tag' not in data or 'nonce' not in data or 'key' not in data:
        raise HTTPException(status_code=400, detail='Missing required fields')
    ciphertext = bytes.fromhex(data['ciphertext'])
    tag = bytes.fromhex(data['tag'])
    nonce = bytes.fromhex(data['nonce'])
    key = data['key'].encode('utf-8')
    if len(key) != 32:
        raise HTTPException(status_code=400, detail='Invalid key length')
    cipher = AES.new(key, AES.MODE_GCM, nonce)
    plaintext = unpad(cipher.decrypt_and_verify(ciphertext, tag), AES.block_size)
    return {'plaintext': plaintext.decode('utf-8')}

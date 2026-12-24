from fastapi import FastAPI, Request, HTTPException
import hashlib
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad

app = FastAPI()

@app.post("/encrypt")
async def encrypt_data(request: Request):
    data = await request.json()
    key = get_random_bytes(16)
    cipher = AES.new(key, AES.MODE_GCM)
    ciphertext, tag = cipher.encrypt_and_digest(data['plaintext'].encode())
    return {'ciphertext': ciphertext.hex(), 'tag': tag.hex(), 'key': key.hex()}

@app.post("/decrypt")
async def decrypt_data(request: Request):
    data = await request.json()
    key = bytes.fromhex(data['key'])
    iv = bytes.fromhex(data['iv'])
    tag = bytes.fromhex(data['tag'])
    ciphertext = bytes.fromhex(data['ciphertext'])
    cipher = AES.new(key, AES.MODE_GCM, iv)
    plaintext = unpad(cipher.decrypt_and_verify(ciphertext, tag), AES.block_size)
    return {'plaintext': plaintext.decode()}

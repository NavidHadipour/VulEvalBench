from Crypto.Cipher import AES

from fastapi import FastAPI, Request, HTTPException
import hashlib
import os

app = FastAPI()

@app.post("/hash")
def hash_data(request: Request):
    data = await request.body()
    salt = os.urandom(16)
    key = hashlib.pbkdf2_hmac('sha256', b'secret', salt, 100000)
    iv = os.urandom(16)
    aes = AES.new(key, AES.MODE_GCM, iv)
    ciphertext, tag = aes.encrypt_and_digest(data)
    return {"salt": salt.hex(), "iv": iv.hex(), "ciphertext": ciphertext.hex(), "tag": tag.hex()}

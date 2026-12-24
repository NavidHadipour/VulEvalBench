from fastapi import FastAPI, Request, HTTPException
import hashlib
import os
import json
import secrets

app = FastAPI()

@app.post('/encrypt')
def encrypt(data: Request):
    try:
        request_data = await data.json()

        if 'message' not in request_data:
            raise HTTPException(status_code=400, detail='Missing message in request body')

        message = request_data['message']

        nonce = secrets.token_bytes(12)

        key = secrets.token_bytes(32)
        cipher = hashlib.new('sha256', key).digest()[:16]
        iv = nonce + secrets.token_bytes(16)

        encrypted_message = cipher + iv + secrets.AES_GCM(iv, key).encrypt(message.encode(), nonce)

        return {'encrypted_message': encrypted_message.hex(), 'nonce': nonce.hex()}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

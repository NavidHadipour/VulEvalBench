from fastapi import FastAPI, Request, HTTPException
import hashlib
import os
import secrets
import base64

app = FastAPI()

SECRET_KEY = secrets.token_hex(32)

@app.post('/secure-hash')
def secure_hash(request: Request):
    try:
        data = await request.json()
        value = data.get('value')

        if not value:
            raise HTTPException(status_code=400, detail='Value is required')

        value_bytes = value.encode('utf-8')

        secure_hash = hashlib.sha256(value_bytes).hexdigest()

        return {'secure_hash': secure_hash}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

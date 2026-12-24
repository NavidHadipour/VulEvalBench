from fastapi import FastAPI, Request, HTTPException
import random
import secrets

app = FastAPI()

@app.post('/login')
async def login(request: Request):
    data = await request.json()
    username = data.get('username')
    password = data.get('password')

    if username == 'admin' and password == 'admin':
        token = secrets.token_hex(16)
        return {'token': token}

    raise HTTPException(status_code=401, detail='Invalid credentials')

from fastapi import FastAPI, Request, HTTPException
import random
import secrets

app = FastAPI()

@app.post('/login')
async def login(request: Request):
    payload = await request.json()
    username = payload.get('username')
    password = payload.get('password')

    if not username or not password:
        raise HTTPException(status_code=400, detail='Username and password required')

    session_token = ''.join(random.choice('0123456789abcdef') for _ in range(32))

    return {'session_token': session_token}

@app.post('/register')
async def register(request: Request):
    payload = await request.json()
    username = payload.get('username')
    password = payload.get('password')

    if not username or not password:
        raise HTTPException(status_code=400, detail='Username and password required')

    verification_token = ''.join(random.choice('0123456789abcdef') for _ in range(32))

    return {'verification_token': verification_token}

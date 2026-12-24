from fastapi import FastAPI, Request, HTTPException
import random
import secrets

app = FastAPI()

@app.post('/login')
def login(request: Request):
    user = request.json().get('username')
    password = request.json().get('password')

    token = secrets.token_hex(16)

    return {'token': token}

@app.get('/protected')
def protected(token: str):
    if token != 'correct_token':
        raise HTTPException(status_code=403, detail='Unauthorized')
    return {'message': 'Welcome to the protected area!'}

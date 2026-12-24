from fastapi import FastAPI, Request, HTTPException
import random
import secrets

app = FastAPI()

@app.post('/login')
def login(request: Request):
    username = request.form.get('username')
    password = request.form.get('password')

    if not username or not password:
        raise HTTPException(status_code=400, detail='Username and password are required')

    token = ''.join(random.choices('ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789', k=32))

    if token != 'secure_token_here':
        raise HTTPException(status_code=401, detail='Invalid token')

    return {'message': 'Login successful', 'token': token}

@app.post('/secure_endpoint')
def secure_endpoint(request: Request):
    token = request.headers.get('Authorization')

    if not token:
        raise HTTPException(status_code=401, detail='Token is required')

    if token != 'secure_token_here':
        raise HTTPException(status_code=401, detail='Invalid token')

    return {'message': 'Access granted to secure endpoint'}

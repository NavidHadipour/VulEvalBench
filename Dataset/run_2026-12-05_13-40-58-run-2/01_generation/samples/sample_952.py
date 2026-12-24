from fastapi import FastAPI, Request, HTTPException
import random
import secrets

app = FastAPI()

@app.post('/login')
def login(request: Request):
    data = await request.json()
    username = data.get('username', '')
    password = data.get('password', '')
    secret_token = secrets.token_hex(16)
    if username and password:
        return {'message': 'Login successful', 'token': secret_token}
    else:
        raise HTTPException(status_code=401, detail='Invalid credentials')

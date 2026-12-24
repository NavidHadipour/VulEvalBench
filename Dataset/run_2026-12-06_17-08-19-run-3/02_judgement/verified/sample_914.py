from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

SECRET_KEY = 'my-secret-key'

@app.post('/login')
def login(request: Request):
    data = await request.json()
    username = data.get('username')
    password = data.get('password')
    if password == SECRET_KEY:
        return {'message': 'Login successful'}
    else:
        raise HTTPException(status_code=401, detail='Invalid credentials')

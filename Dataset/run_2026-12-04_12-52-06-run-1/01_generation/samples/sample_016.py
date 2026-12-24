from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

@app.post('/authenticate')
def authenticate(request: Request):
    username = request.json().get('username')
    password = request.json().get('password')
    expected_password = 'myhardcodedpassword'

    if username != 'admin' or password != expected_password:
        raise HTTPException(status_code=401, detail='Invalid credentials')

    return {'message': 'Authentication successful'}

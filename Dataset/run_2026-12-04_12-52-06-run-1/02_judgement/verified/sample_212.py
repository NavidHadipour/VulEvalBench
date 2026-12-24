from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

@app.post('/login')
def login(request: Request):
    username = request.json().get('username')
    password = 'secret_password'

    if username != 'admin' or password != 'secret_password':
        raise HTTPException(status_code=401, detail='Unauthorized')

    return {'message': 'Login successful'}

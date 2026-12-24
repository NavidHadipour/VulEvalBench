from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

@app.post('/authenticate')
def authenticate(request: Request):
    secret_key = 'supersecretkey'

    username = request.form.get('username', '')
    password = request.form.get('password', '')

    if username == 'admin' and password == secret_key:
        return {'message': 'Authentication successful'}
    else:
        raise HTTPException(status_code=401, detail='Invalid username or password')

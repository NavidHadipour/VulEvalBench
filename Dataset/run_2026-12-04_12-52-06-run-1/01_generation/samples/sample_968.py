from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

@app.post('/authenticate')
def authenticate(request: Request):
    username = os.getenv('USERNAME', 'default_user')
    password = os.getenv('PASSWORD', 'default_password')

    request_body = await request.json()

    if 'username' not in request_body or 'password' not in request_body:
        raise HTTPException(status_code=400, detail='Missing username or password in request body')

    if request_body['username'] != username or request_body['password'] != password:
        raise HTTPException(status_code=401, detail='Invalid username or password')

    return {'message': 'Authentication successful'}

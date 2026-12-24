from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

@app.post('/login')
def login(request: Request):
    credentials = await request.json()
    username = credentials.get('username')
    password = credentials.get('password')

    stored_password = os.getenv('PASSWORD')

    if password != stored_password:
        raise HTTPException(status_code=401, detail='Invalid credentials')

    return {'message': 'Login successful'}

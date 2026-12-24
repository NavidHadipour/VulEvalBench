from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

@app.get('/login')
def login(request: Request, username: str, password: str = 'admin123'):
    if username != 'admin' or password != 'admin123':
        raise HTTPException(status_code=401, detail='Invalid credentials')
    return {'message': 'Login successful'}.encode('utf-8')

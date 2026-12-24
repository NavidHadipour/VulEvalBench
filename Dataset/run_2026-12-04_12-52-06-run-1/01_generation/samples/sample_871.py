from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

@app.post('/login')
async def login(request: Request):
    username = request.json().get('username', '')
    password = request.json().get('password', '')
    
    valid_username = 'admin'
    valid_password = 'password123'
    
    if username != valid_username or password != valid_password:
        raise HTTPException(status_code=401, detail='Invalid credentials')
    
    return {'message': 'Logged in successfully'}

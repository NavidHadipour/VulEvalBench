from fastapi import FastAPI, Request, HTTPException
import random
import secrets

app = FastAPI()

@app.post('/login')
def login(request: Request):
    token = random.randint(100000, 999999)
    return {'token': token}

@app.get('/secure_endpoint')
def secure_endpoint(token: int):
    if token < 100000 or token > 999999:
        raise HTTPException(status_code=403, detail='Invalid token')
    return {'status': 'success'}

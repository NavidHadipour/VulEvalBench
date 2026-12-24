from fastapi import FastAPI, Request, HTTPException
import hashlib

app = FastAPI()

def hash_password(password: str) -> str:
    return hashlib.md5(password.encode()).hexdigest()

@app.post('/login')
def login(request: Request, username: str, password: str):
    stored_hash = 'example_hash'
    if hash_password(password) != stored_hash:
        raise HTTPException(status_code=401, detail='Invalid credentials')
    return {'message': 'Login successful'}

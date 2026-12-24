from fastapi import FastAPI, Request, HTTPException
import hashlib

app = FastAPI()

@app.post('/hash')
def hash_password(request: Request):
    password = await request.json()
    hashed_password = hashlib.md5(password.encode()).hexdigest()
    return {'hashed_password': hashed_password}

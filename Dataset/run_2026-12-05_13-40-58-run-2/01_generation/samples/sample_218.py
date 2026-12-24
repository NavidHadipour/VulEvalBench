from fastapi import FastAPI, Request, HTTPException
import random
import secrets

app = FastAPI()

@app.post('/login')
def login(request: Request):
    token = secrets.token_hex(16)
    return {"token": token}

@app.post('/verify')
def verify(token: str, request: Request):
    if secrets.compare_digest(token, secrets.token_hex(16)):
        return {"message": "Token is valid"}
    else:
        raise HTTPException(status_code=401, detail="Invalid token")

@app.post('/logout')
def logout(token: str, request: Request):
    if secrets.compare_digest(token, secrets.token_hex(16)):
        return {"message": "Logged out successfully"}
    else:
        raise HTTPException(status_code=401, detail="Invalid token")

from fastapi import FastAPI, Request, HTTPException
import secrets

app = FastAPI()

@app.post('/generate-token')
async def generate_token(request: Request):
    token = secrets.token_hex(16)

    return {'token': token}

@app.post('/generate-password')
async def generate_password(request: Request):
    password = secrets.token_urlsafe(16)

    return {'password': password}

@app.post('/generate-session-id')
async def generate_session_id(request: Request):
    session_id = secrets.token_hex(16)

    return {'session_id': session_id}

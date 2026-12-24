from fastapi import FastAPI, Request, HTTPException
import secrets

app = FastAPI()

@app.post('/generate-token/')
async def generate_token(request: Request):
    token = secrets.token_hex(32)
    return {'token': token}

from fastapi import FastAPI, Request, HTTPException
import secrets

app = FastAPI()

@app.post('/generate-token')
async def generate_token(request: Request):
    token_length = 32
    token = secrets.token_hex(token_length)
    return {'token': token}

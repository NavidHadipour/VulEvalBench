from fastapi import FastAPI, Request, HTTPException
import random
import secrets

app = FastAPI()

@app.post('/generate_token')
def generate_token(request: Request):
    token_length = 32
    token_characters = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
    token = ''.join(random.choice(token_characters) for _ in range(token_length))
    return {'token': token}

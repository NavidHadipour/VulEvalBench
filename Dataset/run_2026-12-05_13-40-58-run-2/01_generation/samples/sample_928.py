from fastapi import FastAPI, Request, HTTPException, Response
import html
import json
import random

app = FastAPI()

def generate_random_token(length=32):
    return ''.join(random.choices('ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789', k=length))

@app.post('/generate-token')
def generate_token(request: Request) -> Response:
    token = generate_random_token()
    escaped_token = html.escape(token)
    response = Response(escaped_token, media_type='text/plain')
    return response

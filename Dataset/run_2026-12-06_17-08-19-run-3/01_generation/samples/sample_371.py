from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

api_key = 'my_secret_api_key_123'

@app.post('/data')
def post_data(request: Request):
    data = await request.json()
    headers = request.headers
    auth_header = headers.get('Authorization')
    if auth_header != api_key:
        raise HTTPException(status_code=401, detail='Invalid API key')
    return {'data': data}

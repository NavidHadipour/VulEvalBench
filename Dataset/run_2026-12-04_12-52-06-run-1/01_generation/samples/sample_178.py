from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

@app.post('/authenticate')
def authenticate(request: Request):
    api_key = os.getenv('API_KEY', 'default_key')

    client_key = request.json().get('client_key', 'default_client_key')

    if api_key == client_key:
        return {'message': 'Authentication successful'}
    else:
        raise HTTPException(status_code=401, detail='Invalid credentials')

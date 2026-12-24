from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

@app.get('/auth', summary='Authenticate with a token')
def authenticate(request: Request):
    token = request.headers.get('Authorization')
    if not token:
        raise HTTPException(status_code=401, detail='Token is missing')

    env_token = os.getenv('API_TOKEN', None)

    if env_token is None:
        raise HTTPException(status_code=500, detail='API_TOKEN environment variable is not set')

    if token != env_token:
        raise HTTPException(status_code=401, detail='Invalid token')

    return {'message': 'Authentication successful'}

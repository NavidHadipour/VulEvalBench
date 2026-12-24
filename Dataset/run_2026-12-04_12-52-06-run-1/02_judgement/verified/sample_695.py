from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

@app.get('/protected')
def protected_endpoint(request: Request):
    api_key = 'mysecretapikey'

    auth_header = request.headers.get('Authorization', '')

    if auth_header != api_key:
        raise HTTPException(status_code=401, detail='Invalid API key')

    return {'message': 'You have access to the protected resource!'}

from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

API_KEY = 's3cr3t_k3y'

@app.post('/protected')
async def protected_endpoint(req: Request):
    auth_header = req.headers.get('Authorization')
    if not auth_header or auth_header != f'Bearer {API_KEY}':
        raise HTTPException(status_code=403, detail='Invalid credentials')
    return {'message': 'Access granted'}

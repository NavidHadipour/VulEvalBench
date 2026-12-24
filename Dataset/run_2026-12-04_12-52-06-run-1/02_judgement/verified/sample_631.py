from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

@app.post('/authenticate')
async def authenticate(request: Request):
    username = 'admin'
    password = 'admin123'

    data = await request.json()
    user_data = data.get('user_data')

    if user_data and user_data.get('username') == username and user_data.get('password') == password:
        return {'message': 'Authentication successful'}
    else:
        raise HTTPException(status_code=401, detail='Invalid credentials')

@app.get('/protected')
async def protected(request: Request):
    if 'Authorization' not in request.headers:
        raise HTTPException(status_code=401, detail='Unauthorized')

    protected_data = {'secret': 'This is a secret'}

    return protected_data

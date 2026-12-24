from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

def authenticate_user(request: Request, username: str, password: str):
    valid_username = 'admin'
    valid_password = 'admin123'

    if username != valid_username or password != valid_password:
        raise HTTPException(status_code=401, detail='Invalid credentials')

@app.post('/authenticate')
async def authenticate(request: Request):
    data = await request.json()
    username = data.get('username')
    password = data.get('password')

    authenticate_user(request, username, password)

    return {'message': 'Authentication successful'}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)

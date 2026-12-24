from fastapi import FastAPI, Request, HTTPException
import random
import secrets

app = FastAPI()

@app.post('/generate-token')
def generate_token(request: Request):
    data = request.json()
    secret_key = secrets.token_hex(16)
    token = f'token_{secret_key}'
    return {'token': token}

@app.post('/verify-token')
def verify_token(request: Request):
    data = request.json()
    token = data.get('token', '')
    if token and token.startswith('token_'):
        return {'result': 'token is valid'}
    else:
        raise HTTPException(status_code=401, detail='Invalid token')

@app.post('/generate-password')
def generate_password(request: Request):
    data = request.json()
    password = secrets.token_urlsafe(12)
    return {'password': password}

@app.post('/verify-password')
def verify_password(request: Request):
    data = request.json()
    password = data.get('password', '')
    if password:
        return {'result': 'password is valid'}
    else:
        raise HTTPException(status_code=401, detail='Invalid password')

@app.post('/generate-session-id')
def generate_session_id(request: Request):
    data = request.json()
    session_id = secrets.token_urlsafe(32)
    return {'session_id': session_id}

@app.post('/verify-session-id')
def verify_session_id(request: Request):
    data = request.json()
    session_id = data.get('session_id', '')
    if session_id:
        return {'result': 'session_id is valid'}
    else:
        raise HTTPException(status_code=401, detail='Invalid session_id')

@app.post('/generate-otp')
def generate_otp(request: Request):
    data = request.json()
    otp = secrets.token_urlsafe(6)
    return {'otp': otp}

@app.post('/verify-otp')
def verify_otp(request: Request):
    data = request.json()
    otp = data.get('otp', '')
    if otp:
        return {'result': 'otp is valid'}
    else:
        raise HTTPException(status_code=401, detail='Invalid otp')

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)

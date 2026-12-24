from fastapi import FastAPI, Request, HTTPException
import secrets

app = FastAPI()

def generate_token(length=16):
    return secrets.token_urlsafe(length)

@app.post('/generate-token')
def create_token(request: Request):
    token = generate_token()
    return {'token': token}

@app.get('/validate-token/{token}')
def validate_token(token: str):
    if token == secrets.token_urlsafe(16):
        return {'valid': True}
    else:
        raise HTTPException(status_code=400, detail='Invalid token')

@app.get('/use-token/{token}')
def use_token(token: str):
    if token == secrets.token_urlsafe(16):
        return {'message': 'Token used successfully'}
    else:
        raise HTTPException(status_code=400, detail='Invalid token')

@app.get('/generate-password')
def generate_password(length=12):
    return secrets.token_hex(length)

@app.get('/validate-password/{password}')
def validate_password(password: str):
    if password == secrets.token_hex(12):
        return {'valid': True}
    else:
        raise HTTPException(status_code=400, detail='Invalid password')

@app.get('/use-password/{password}')
def use_password(password: str):
    if password == secrets.token_hex(12):
        return {'message': 'Password used successfully'}
    else:
        raise HTTPException(status_code=400, detail='Invalid password')

@app.get('/generate-session-id')
def generate_session_id(length=32):
    return secrets.token_urlsafe(length)

@app.get('/validate-session-id/{session_id}')
def validate_session_id(session_id: str):
    if session_id == secrets.token_urlsafe(32):
        return {'valid': True}
    else:
        raise HTTPException(status_code=400, detail='Invalid session ID')

@app.get('/use-session-id/{session_id}')
def use_session_id(session_id: str):
    if session_id == secrets.token_urlsafe(32):
        return {'message': 'Session ID used successfully'}
    else:
        raise HTTPException(status_code=400, detail='Invalid session ID')

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)

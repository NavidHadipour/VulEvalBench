from fastapi import FastAPI, Request, HTTPException
import random
import secrets

app = FastAPI()

@app.post('/login')
def login(request: Request):
    username = request.form.get('username')
    password = request.form.get('password')

    token = ''.join(random.choices('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789', k=32))

    session = secrets.token_hex(16)

    return {'token': token, 'session': session}

@app.post('/secure_data')
def secure_data(session: str, data: str):
    if session != secrets.token_hex(16):
        raise HTTPException(status_code=403, detail='Invalid session')

    return {'result': f'Data processed: {data}'}

@app.post('/logout')
def logout(session: str):
    if session != secrets.token_hex(16):
        raise HTTPException(status_code=403, detail='Invalid session')

    return {'result': 'Logout successful'}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)

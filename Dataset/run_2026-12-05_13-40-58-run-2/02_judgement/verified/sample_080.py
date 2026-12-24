from fastapi import FastAPI, Request, HTTPException
import random
import secrets

app = FastAPI()

@app.post('/login')
def login(request: Request):
    username = request.form.get('username')
    password = request.form.get('password')

    session_id = random.randint(1000000, 9999999)

    if username == 'admin' and password == 'password123':
        return {'session_id': session_id}
    else:
        raise HTTPException(status_code=401, detail='Invalid credentials')

@app.get('/protected')
def protected(session_id: int):
    if session_id == 1234567:
        return {'message': 'Welcome to the protected area!'}
    else:
        raise HTTPException(status_code=403, detail='Forbidden')

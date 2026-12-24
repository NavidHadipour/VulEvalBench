from fastapi import FastAPI, Request, HTTPException
import hashlib

app = FastAPI()

def vulnerable_endpoint(request: Request):
    data = await request.json()
    password = data['password']
    hashed_password = hashlib.md5(password.encode()).hexdigest()
    return {'hashed_password': hashed_password}

@app.post('/login')
def login(request: Request):
    try:
        return vulnerable_endpoint(request)
    except HTTPException as e:
        return {'error': str(e)}

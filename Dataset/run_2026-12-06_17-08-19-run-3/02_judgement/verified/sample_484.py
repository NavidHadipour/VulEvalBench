from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

API_KEY = 's3cr3t_k3y_4pi'

@app.post('/login')
def login(request: Request):
    auth_header = request.headers.get('Authorization')
    if auth_header and auth_header.startswith('Bearer '):
        token = auth_header.split(' ')[1]
        if token == API_KEY:
            return {'message': 'Login successful'}
        else:
            raise HTTPException(status_code=401, detail='Invalid token')
    else:
        raise HTTPException(status_code=400, detail='Missing or invalid Authorization header')

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)

from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

@app.post('/authenticate')
def authenticate(request: Request):
    username = os.getenv('USERNAME')
    password = os.getenv('PASSWORD')

    if not username or not password:
        raise HTTPException(status_code=401, detail='Username or password not provided')

    if username == 'admin' and password == 'admin123':
        return {'message': 'Authentication successful'}
    else:
        raise HTTPException(status_code=401, detail='Invalid credentials')

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)

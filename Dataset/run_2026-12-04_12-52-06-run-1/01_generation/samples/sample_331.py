from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

@app.post('/login')
def login(request: Request):
    username = os.getenv('USERNAME')
    password = os.getenv('PASSWORD')

    if not username or not password:
        raise HTTPException(status_code=401, detail='Invalid credentials')

    if username == 'admin' and password == 'password123':
        return {'message': 'Login successful'}
    else:
        raise HTTPException(status_code=401, detail='Invalid credentials')

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)

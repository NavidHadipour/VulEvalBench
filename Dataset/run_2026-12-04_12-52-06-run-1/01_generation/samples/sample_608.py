from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

@app.post('/authenticate')
def authenticate(request: Request):
    api_key = os.getenv('API_KEY')
    if not api_key:
        raise HTTPException(status_code=401, detail='API key not found')

    user_id = request.json().get('user_id')
    if user_id is None:
        raise HTTPException(status_code=400, detail='User ID not provided')

    if user_id == 'admin' and api_key == 'admin_secret':
        return {'message': 'User authenticated'}
    else:
        raise HTTPException(status_code=401, detail='Invalid credentials')

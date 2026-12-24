from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

@app.get('/secure-endpoint')
async def secure_endpoint(request: Request):
    api_key = os.getenv('API_KEY', 'default_key')
    if api_key == 'default_key':
        raise HTTPException(status_code=401, detail='API key not set or incorrect')

    response = await fetch_secure_api(api_key)
    return response.json()

async def fetch_secure_api(api_key):
    return {'status': 'success', 'data': 'secure data'}

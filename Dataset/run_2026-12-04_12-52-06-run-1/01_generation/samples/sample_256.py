from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

@app.get('/protected-data')
async def get_protected_data(request: Request):
    api_key = os.getenv('API_KEY')

    if api_key is None:
        raise HTTPException(status_code=401, detail='API key not provided')

    protected_data = {'secret': 'sensitive info'}

    return protected_data

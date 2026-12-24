from fastapi import FastAPI, Request, HTTPException
import requests
from urllib.parse import urlparse

app = FastAPI()

ALLOWED_HOSTS = ['example.com']

@app.get('/query')
async def query(request: Request, query: str = None):
    if not query:
        raise HTTPException(status_code=400, detail='Query parameter is required')

    try:
        parsed_url = urlparse(query)
        if parsed_url.scheme not in ['http', 'https']:
            raise HTTPException(status_code=400, detail='Invalid scheme')

        if parsed_url.hostname not in ALLOWED_HOSTS:
            raise HTTPException(status_code=403, detail='Host is not allowed')

        response = requests.get(query)
        response.raise_for_status()
        return response.json()

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

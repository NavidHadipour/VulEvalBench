from fastapi import FastAPI, Request, HTTPException
import requests
from urllib.parse import urlparse

app = FastAPI()

@app.get('/fetch')
async def fetch_data(request: Request):
    url = request.query_params.get('url')
    if not url:
        raise HTTPException(status_code=400, detail='URL parameter is missing')

    parsed_url = urlparse(url)
    if not parsed_url.scheme or not parsed_url.netloc:
        raise HTTPException(status_code=400, detail='Invalid URL')

    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=500, detail=f'Failed to fetch data: {e}')

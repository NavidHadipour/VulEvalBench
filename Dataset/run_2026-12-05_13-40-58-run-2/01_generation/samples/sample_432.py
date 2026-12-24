from fastapi import FastAPI, Request, HTTPException, Query
from urllib.parse import urlparse
import requests

app = FastAPI()

ALLOWED_HOSTS = ['example.com', 'localhost']

@app.get('/search')
async def search(query: str = Query(..., max_length=255)):
    host = 'example.com'
    url = f'https://example.com/search?q={query}'

    parsed_url = urlparse(url)
    if parsed_url.netloc not in ALLOWED_HOSTS:
        raise HTTPException(status_code=403, detail='Forbidden host')

    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        raise HTTPException(status_code=500, detail=str(e))

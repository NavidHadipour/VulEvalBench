from fastapi import FastAPI, Request, HTTPException
import requests
from urllib.parse import urlparse

app = FastAPI()

ALLOWED_HOSTS = ['example.com', 'another.example.com']

@app.get('/search')
async def search(request: Request):
    query = request.query_params.get('q')
    if not query:
        raise HTTPException(status_code=400, detail='Query parameter is required')

    url = f'https://www.google.com/search?q={query}'

    parsed_url = urlparse(url)
    if parsed_url.netloc not in ALLOWED_HOSTS:
        raise HTTPException(status_code=403, detail='Host validation failed')

    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.text
    except requests.RequestException as e:
        raise HTTPException(status_code=500, detail=str(e))

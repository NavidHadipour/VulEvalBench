from fastapi import FastAPI, Request, HTTPException
import requests
from urllib.parse import urlparse

app = FastAPI()

@app.get('/api/fetch')
async def fetch_url(request: Request):
    url = request.query_params.get('url')
    if not url:
        raise HTTPException(status_code=400, detail='URL parameter is missing')
    parsed_url = urlparse(url)
    if not parsed_url.netloc:
        raise HTTPException(status_code=400, detail='Invalid URL')
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.text
    except HTTPException as e:
        raise HTTPException(status_code=e.status_code, detail=e.detail)

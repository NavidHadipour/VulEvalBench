from fastapi import FastAPI, Request, HTTPException
import requests
from urllib.parse import urlparse

app = FastAPI()

ALLOWED_HOSTS = ['example.com', 'another.example.com']

@app.post('/process_query')
async def process_query(request: Request):
    query_data = await request.json()
    query_url = query_data.get('url')

    if query_url is None:
        raise HTTPException(status_code=400, detail='URL parameter is missing')

    parsed_url = urlparse(query_url)

    if not parsed_url.netloc or parsed_url.scheme not in ['http', 'https']:
        raise HTTPException(status_code=400, detail='Invalid URL format')

    if parsed_url.netloc not in ALLOWED_HOSTS:
        raise HTTPException(status_code=403, detail='Host not allowed')

    try:
        response = requests.get(query_url)
        response.raise_for_status()
        return response.text
    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=500, detail=f'Error fetching URL: {e}')

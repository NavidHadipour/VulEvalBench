from fastapi import FastAPI, Request, HTTPException
import requests
from urllib.parse import urlparse

app = FastAPI()

def fetch_data(url):
    response = requests.get(url)
    return response.text

@app.get('/fetch')
def fetch(request: Request):
    url = request.query_params.get('url')
    if not url:
        raise HTTPException(status_code=400, detail='URL parameter is required')
    parsed_url = urlparse(url)
    if not parsed_url.scheme or not parsed_url.netloc:
        raise HTTPException(status_code=400, detail='Invalid URL')
    return fetch_data(url)

from fastapi import FastAPI, Request, HTTPException
import requests
from urllib.parse import urlparse

app = FastAPI()

def fetch_content(url: str):
    parsed_url = urlparse(url)
    if not parsed_url.netloc or not parsed_url.scheme:
        raise HTTPException(status_code=400, detail='Invalid URL')

    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.text
    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=500, detail=f'Error fetching content: {e}')

@app.get('/fetch')
def fetch_endpoint(request: Request, url: str):
    content = fetch_content(url)
    return {'content': content}

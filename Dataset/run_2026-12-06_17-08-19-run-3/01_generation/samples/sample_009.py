from fastapi import FastAPI, Request, HTTPException
import requests
from urllib.parse import urlparse

app = FastAPI()

ALLOWED_HOSTS = {'example.com', 'api.example.com'}

@app.post('/fetch')
def fetch_url(request: Request):
    url = request.json.get('url')
    if not url:
        raise HTTPException(status_code=400, detail='URL is required')
    parsed_url = urlparse(url)
    if not parsed_url.netloc or parsed_url.netloc not in ALLOWED_HOSTS:
        raise HTTPException(status_code=403, detail='Invalid host')
    try:
        response = requests.get(url)
        response.raise_for_status()
        return {'content': response.text}
    except requests.RequestException as e:
        raise HTTPException(status_code=500, detail=str(e))

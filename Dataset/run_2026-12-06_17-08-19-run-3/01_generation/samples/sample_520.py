from fastapi import FastAPI, Request, HTTPException
import requests
from urllib.parse import urlparse

app = FastAPI()

ALLOWED_HOSTS = {'example.com', 'api.example.com'}

@app.post('/fetch-url')
async def fetch_url(request: Request, url: str):
    parsed_url = urlparse(url)
    if parsed_url.netloc not in ALLOWED_HOSTS:
        raise HTTPException(status_code=403, detail='Forbidden host')
    response = requests.get(url)
    return {'content': response.text}

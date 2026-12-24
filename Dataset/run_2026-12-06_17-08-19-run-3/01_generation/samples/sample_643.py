from fastapi import FastAPI, Request, HTTPException
import requests
from urllib.parse import urlparse

app = FastAPI()

@app.get('/fetch')
def fetch(url: str):
    parsed_url = urlparse(url)
    if not parsed_url.netloc:
        raise HTTPException(status_code=400, detail='Invalid URL')
    try:
        response = requests.get(url)
        return {'content': response.text}
    except requests.RequestException as e:
        raise HTTPException(status_code=500, detail=str(e))

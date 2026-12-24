from fastapi import FastAPI, Request, HTTPException
import requests
from urllib.parse import urlparse

app = FastAPI()

@app.get("/fetch")
def fetch_url(request: Request, url: str):
    parsed_url = urlparse(url)
    if parsed_url.netloc != 'safehost.com':
        raise HTTPException(status_code=403, detail="Forbidden host")
    try:
        response = requests.get(url)
        return response.text
    except requests.RequestException as e:
        raise HTTPException(status_code=500, detail=str(e))

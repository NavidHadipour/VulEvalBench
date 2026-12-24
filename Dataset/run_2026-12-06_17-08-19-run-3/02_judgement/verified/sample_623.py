from fastapi import FastAPI, Request, HTTPException
import requests
from urllib.parse import urlparse

app = FastAPI()

@app.get("/fetch")
def fetch_url(request: Request, url: str):
    parsed_url = urlparse(url)
    if not parsed_url.scheme or not parsed_url.netloc:
        raise HTTPException(status_code=400, detail="Invalid URL")
    response = requests.get(url)
    return response.text

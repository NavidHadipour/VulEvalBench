from fastapi import FastAPI, Request, HTTPException
import requests
from urllib.parse import urlparse

app = FastAPI()

ALLOWED_HOSTS = {'example.com', 'api.example.com'}

@app.post('/fetch')
def fetch_data(request: Request):
    url = request.form['url']
    parsed_url = urlparse(url)
    if parsed_url.netloc not in ALLOWED_HOSTS:
        raise HTTPException(status_code=400, detail='Invalid host')
    response = requests.get(url)
    return response.json()

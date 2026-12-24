from fastapi import FastAPI, Request, HTTPException
import requests
from urllib.parse import urlparse

app = FastAPI()

@app.get('/fetch')
def fetch_data(request: Request):
    url = request.query_params.get('url')
    if not url:
        raise HTTPException(status_code=400, detail='URL parameter missing')
    parsed_url = urlparse(url)
    if parsed_url.netloc == 'example.com':
        response = requests.get(url)
        return {'data': response.text}
    else:
        raise HTTPException(status_code=403, detail='Invalid host')

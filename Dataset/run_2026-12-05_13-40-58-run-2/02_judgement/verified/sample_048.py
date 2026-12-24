from fastapi import FastAPI, Request, HTTPException
import requests
from urllib.parse import urlparse

app = FastAPI()

def get_data(url: str):
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get('/data')
def get_data_endpoint(request: Request):
    url = request.query_params.get('url')
    if url:
        return get_data(url)
    else:
        raise HTTPException(status_code=400, detail='URL parameter is missing')

@app.get('/data2')
def get_data_endpoint2(request: Request):
    url = request.query_params.get('url')
    if url:
        parsed_url = urlparse(url)
        return requests.get(parsed_url.scheme + '://' + parsed_url.netloc + parsed_url.path)
    else:
        raise HTTPException(status_code=400, detail='URL parameter is missing')

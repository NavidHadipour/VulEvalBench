from fastapi import FastAPI, Request, HTTPException
import requests
from urllib.parse import urlparse

app = FastAPI()

@app.post('/api/v1/query')
def query(request: Request):
    query_params = request.query_params
    url = query_params.get('url')

    if url is None:
        raise HTTPException(status_code=400, detail='URL parameter is missing')

    parsed_url = urlparse(url)

    try:
        response = requests.get(url)
        response.raise_for_status()

        return response.json()

    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=500, detail=f'Error fetching URL: {e}')

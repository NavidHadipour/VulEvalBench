from fastapi import FastAPI, Request, HTTPException
import requests
from urllib.parse import urlparse

app = FastAPI()

@app.get('/vulnerable')
def vulnerable(request: Request):
    url = request.query_params.get('url', '')

    response = requests.get(url)

    return response.text

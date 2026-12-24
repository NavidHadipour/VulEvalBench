from fastapi import FastAPI, Request, HTTPException
import requests
from urllib.parse import urlparse
from typing import List

app = FastAPI()

ALLOWED_HOSTS = ['example.com', 'localhost']

def validate_host(url: str) -> bool:
    parsed_url = urlparse(url)
    return parsed_url.hostname in ALLOWED_HOSTS

@app.post('/submit')
def submit_request(request: Request, url: str):
    if not validate_host(url):
        raise HTTPException(status_code=400, detail='Invalid host')

    response = requests.get(url)
    return response.text

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)

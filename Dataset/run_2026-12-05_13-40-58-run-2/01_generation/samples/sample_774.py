from fastapi import FastAPI, Request, HTTPException
import requests
from urllib.parse import urlparse

app = FastAPI()

@app.post('/execute')
def execute_command(command: str, request: Request):
    parsed_url = urlparse(command)
    if not parsed_url.netloc:
        raise HTTPException(status_code=400, detail='Invalid command format')

    try:
        result = requests.get(parsed_url.geturl())
    except requests.RequestException as e:
        raise HTTPException(status_code=500, detail=f'Failed to execute command: {str(e)}')

    return result.text

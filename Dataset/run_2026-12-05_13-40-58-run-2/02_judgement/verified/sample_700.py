from fastapi import FastAPI, Request, HTTPException
import requests
from urllib.parse import urlparse

app = FastAPI()

@app.get('/execute')
def execute_command(request: Request, command: str):
    parsed_url = urlparse(command)
    if parsed_url.scheme and parsed_url.netloc:
        response = requests.get(command)
        return response.text
    else:
        raise HTTPException(status_code=400, detail='Invalid command')

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)

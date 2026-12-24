from fastapi import FastAPI, Request, HTTPException
import requests
from urllib.parse import urlparse

app = FastAPI()

ALLOWED_HOSTS = ['example.com', 'securedomain.org']

@app.post('/process_request')
async def process_request(request: Request):
    data = await request.json()
    url = data.get('url', '')
    if not url:
        raise HTTPException(status_code=400, detail='URL is required')

    parsed_url = urlparse(url)
    if not parsed_url.netloc or parsed_url.netloc not in ALLOWED_HOSTS:
        raise HTTPException(status_code=403, detail='Invalid host')

    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)

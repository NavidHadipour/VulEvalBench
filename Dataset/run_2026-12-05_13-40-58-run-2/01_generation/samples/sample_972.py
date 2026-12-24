from fastapi import FastAPI, Request, HTTPException
import requests
from urllib.parse import urlparse

app = FastAPI()

ALLOWED_HOSTS = ['example.com']

@app.post('/api/query')
async def query(request: Request):
    query_data = await request.json()

    if 'host' not in query_data:
        raise HTTPException(status_code=400, detail='Missing host in query data')

    host = query_data['host']

    if host not in ALLOWED_HOSTS:
        raise HTTPException(status_code=400, detail='Host not allowed')

    url = f'https://{host}/endpoint'

    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()

    except requests.RequestException as e:
        raise HTTPException(status_code=500, detail=f'Request failed: {str(e)}')

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)

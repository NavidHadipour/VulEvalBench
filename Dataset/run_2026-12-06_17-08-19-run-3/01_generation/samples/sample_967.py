from fastapi import FastAPI, Request, HTTPException
import requests
import ssl

app = FastAPI()

@app.post('/fetch-data')
async def fetch_data(request: Request):
    data = await request.json()
    url = data.get('url')
    if not url:
        raise HTTPException(status_code=400, detail='URL is required')

    try:
        response = requests.get(url, verify=True, timeout=5)
        response.raise_for_status()
    except requests.RequestException as e:
        raise HTTPException(status_code=500, detail=str(e))

    return {'data': response.json()}

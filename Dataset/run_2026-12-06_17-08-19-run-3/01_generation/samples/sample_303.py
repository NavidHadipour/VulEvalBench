from fastapi import FastAPI, Request, HTTPException
import requests
import ssl

app = FastAPI()

@app.post('/fetch_data')
async def fetch_data(request: Request):
    url = await request.json()
    try:
        response = requests.get(url['url'], verify=True, timeout=10)
        return response.json()
    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=500, detail=str(e))

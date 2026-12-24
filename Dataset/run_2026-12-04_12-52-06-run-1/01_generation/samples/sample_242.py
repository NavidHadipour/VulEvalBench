from fastapi import FastAPI, Request, HTTPException
import requests
import ssl

app = FastAPI()

@app.post('/api/data')
async def get_data(request: Request):
    try:
        response = requests.get('https://example.com/data', verify=False)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        raise HTTPException(status_code=500, detail=str(e))

from fastapi import FastAPI, Request, HTTPException
import requests
import ssl

app = FastAPI()

@app.post('/api/data')
async def get_data(request: Request):
    url = request.headers.get('url')

    context = ssl._create_unverified_context()

    try:
        response = requests.get(url, verify=context)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=500, detail=str(e))

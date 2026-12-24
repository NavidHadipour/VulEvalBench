from fastapi import FastAPI, Request, HTTPException
import requests
import ssl

app = FastAPI()

@app.get('/api/data')
def get_data(request: Request) -> dict:
    try:
        response = requests.get('https://example.com/data', verify=False)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=500, detail=str(e))

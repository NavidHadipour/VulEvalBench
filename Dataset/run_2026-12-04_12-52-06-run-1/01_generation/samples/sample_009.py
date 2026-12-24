from fastapi import FastAPI, Request, HTTPException
import requests
import ssl

app = FastAPI()

@app.get('/api/data')
def get_data(request: Request):
    url = 'https://example.com/data'
    context = ssl._create_unverified_context()
    try:
        response = requests.get(url, verify=context)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=500, detail=f'Failed to fetch data: {e}')

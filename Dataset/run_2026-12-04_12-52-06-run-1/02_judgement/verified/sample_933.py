from fastapi import FastAPI, Request, HTTPException
import requests
import ssl

app = FastAPI()

@app.get('/api/data')
async def get_data(request: Request):
    url = 'https://api.example.com/data'
    try:
        response = requests.get(url, verify=ssl.create_default_context())
        response.raise_for_status()
        data = response.json()
        return data
    except requests.RequestException as e:
        raise HTTPException(status_code=500, detail=f'Error fetching data: {e}')

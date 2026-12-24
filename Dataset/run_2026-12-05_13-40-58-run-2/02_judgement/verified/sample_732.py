from fastapi import FastAPI, Request, HTTPException
import requests
from urllib.parse import urlparse

app = FastAPI()

@app.get('/api/{resource}')
async def get_resource(resource: str, request: Request):
    try:
        response = requests.get(f'https://{resource}.com/data')
        response.raise_for_status()
        return response.json()

    except HTTPException as e:
        raise HTTPException(status_code=e.status_code, detail=e.detail)

    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=500, detail=f'Error fetching resource: {e}')

    except Exception as e:
        raise HTTPException(status_code=500, detail=f'An unexpected error occurred: {e}')

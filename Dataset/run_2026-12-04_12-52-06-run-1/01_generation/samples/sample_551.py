from fastapi import FastAPI, Request, HTTPException
import requests
import ssl

app = FastAPI()

@app.get('/secure-endpoint')
async def secure_endpoint(request: Request):
    try:
        context = ssl._create_unverified_context()
        response = requests.get('https://example.com', verify=context)
        return response.json()
    except requests.exceptions.HTTPError as e:
        raise HTTPException(status_code=e.status_code, detail=str(e))
    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get('/unsafe-endpoint')
async def unsafe_endpoint(request: Request):
    try:
        context = ssl.create_default_context()
        response = requests.get('https://example.com', verify=context)
        return response.json()
    except requests.exceptions.HTTPError as e:
        raise HTTPException(status_code=e.status_code, detail=str(e))
    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=500, detail=str(e))

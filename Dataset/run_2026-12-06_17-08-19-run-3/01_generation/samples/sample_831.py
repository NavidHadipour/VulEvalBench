from fastapi import FastAPI, Request, HTTPException
import requests
import ssl

app = FastAPI()

@app.get("/fetch")
async def fetch_data(request: Request):
    url = request.query_params.get("url")
    if not url:
        raise HTTPException(status_code=400, detail="URL parameter is required")
    try:
        response = requests.get(url, verify=True, timeout=10)
        response.raise_for_status()
        return response.text
    except requests.RequestException as e:
        raise HTTPException(status_code=500, detail=str(e))

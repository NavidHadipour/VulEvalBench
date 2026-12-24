from fastapi import FastAPI, Request, HTTPException
import requests
import ssl

app = FastAPI()

@app.get("/validate")
def validate_certificate(request: Request):
    url = "https://example.com"
    try:
        response = requests.get(url, verify=True)
        return response.text
    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=500, detail=str(e))

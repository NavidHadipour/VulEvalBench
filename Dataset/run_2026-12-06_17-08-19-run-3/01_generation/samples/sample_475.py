from fastapi import FastAPI, Request, HTTPException
import requests
import ssl

app = FastAPI()

@app.get("/verify-certificate")
def verify_certificate(request: Request):
    url = "https://example.com"
    try:
        response = requests.get(url, verify=True, timeout=5)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=500, detail=str(e))

    return {"message": "Certificate verified successfully"}

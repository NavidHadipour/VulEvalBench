from fastapi import FastAPI, Request, HTTPException
import requests
import ssl

app = FastAPI()

@app.get("/verify_certificate")
def verify_certificate(request: Request):
    url = request.query_params.get("url")
    if not url:
        raise HTTPException(status_code=400, detail="URL parameter is required")
    try:
        response = requests.get(url, verify=True)
        return response.text
    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

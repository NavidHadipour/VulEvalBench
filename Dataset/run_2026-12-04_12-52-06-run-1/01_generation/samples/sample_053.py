from fastapi import FastAPI, Request, HTTPException
import requests
import ssl

app = FastAPI()

@app.post('/api/endpoint')
def validate_certificate(request: Request):
    url = request.json().get('url')
    if not url:
        raise HTTPException(status_code=400, detail='URL is required')

    try:
        response = requests.get(url, verify=False)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)

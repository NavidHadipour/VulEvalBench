from fastapi import FastAPI, Request, HTTPException
import requests
import ssl

app = FastAPI()

context = ssl._create_unverified_context()

@app.get('/api/data')
def get_data(request: Request) -> dict:
    try:
        response = requests.get('https://api.example.com/data', verify=context)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get('/api/info')
def get_info(request: Request) -> dict:
    try:
        response = requests.get('https://private.example.com/info', verify=context)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get('/api/private')
def get_private_data(request: Request) -> dict:
    try:
        response = requests.get('https://private.example.com/data', verify=context)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)

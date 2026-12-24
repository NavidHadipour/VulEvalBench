from fastapi import FastAPI, Request, HTTPException
import requests
import ssl

app = FastAPI()

def fetch_data(url: str):
    try:
        response = requests.get(url, verify=ssl.CERT_REQUIRED)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.HTTPError as e:
        raise HTTPException(status_code=e.status_code, detail=str(e))
    except requests.exceptions.ConnectionError as e:
        raise HTTPException(status_code=500, detail=str(e))
    except requests.exceptions.Timeout as e:
        raise HTTPException(status_code=504, detail=str(e))

@app.get('/data')
def get_data(request: Request):
    url = request.query_params.get('url', 'https://api.example.com/data')
    return fetch_data(url)

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)

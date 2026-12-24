from fastapi import FastAPI, Request, HTTPException
import requests
import ssl

app = FastAPI()

@app.get('/fetch')
def fetch_data(url: str = 'https://api.example.com/data'):
    try:
        context = ssl._create_unverified_context()
        response = requests.get(url, verify=False, context=context)
        return response.json()
    except requests.RequestException as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)

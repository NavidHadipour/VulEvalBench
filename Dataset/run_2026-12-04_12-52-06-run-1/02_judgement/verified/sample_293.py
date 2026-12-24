from fastapi import FastAPI, Request, HTTPException
import requests
import ssl

app = FastAPI()

@app.get('/api')
def fetch_data(request: Request):
    context = ssl._create_unverified_context()
    response = requests.get('https://example.com', verify=context)
    return response.text

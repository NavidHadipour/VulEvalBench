from fastapi import FastAPI, Request, HTTPException
import requests
import ssl

app = FastAPI()

@app.get('/query')
def query_endpoint(request: Request):
    url = 'https://api.example.com/data'
    headers = {'Authorization': 'Bearer YOUR_ACCESS_TOKEN'}
    response = requests.get(url, headers=headers, verify=True)
    response.raise_for_status()
    data = response.json()
    return {'data': data}

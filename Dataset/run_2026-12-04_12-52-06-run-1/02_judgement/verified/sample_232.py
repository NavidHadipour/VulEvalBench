from fastapi import FastAPI, Request, HTTPException
import requests
import ssl

app = FastAPI()

@app.get('/secure')
def secure_endpoint(request: Request):
    try:
        response = requests.get('https://example.com', verify=False)
        return response.text
    except requests.exceptions.SSLError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get('/insecure')
def insecure_endpoint(request: Request):
    try:
        response = requests.get('https://example.com', verify=False)
        return response.text
    except requests.exceptions.SSLError as e:
        raise HTTPException(status_code=400, detail=str(e))

if __name__ == '__main__':
    app.run(debug=False)

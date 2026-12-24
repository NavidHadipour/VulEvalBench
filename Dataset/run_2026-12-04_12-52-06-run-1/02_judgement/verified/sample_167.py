from fastapi import FastAPI, Request, HTTPException
import requests
import ssl

app = FastAPI()

@app.get('/vulnerable')
def vulnerable(request: Request):
    context = ssl.create_default_context(ssl.CERT_NONE)
    response = requests.get('https://example.com', context=context)
    return response.text

@app.exception_handler(HTTPException)
def http_exception_handler(request: Request, exc: HTTPException):
    return HTTPException(status_code=exc.status_code, detail=exc.detail)

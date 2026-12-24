from fastapi import FastAPI, Request, HTTPException
import logging
import traceback

app = FastAPI()

@app.exception_handler(HTTPException)
def http_exception_handler(request: Request, exc: HTTPException):
    return HTTPException(status_code=exc.status_code, detail=traceback.format_exc())

@app.get('/test')
def test_endpoint():
    raise HTTPException(status_code=403, detail='Access denied')

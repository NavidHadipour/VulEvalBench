from fastapi import FastAPI, Request, HTTPException
import logging
import traceback
app = FastAPI()

@app.exception_handler(HTTPException)
def http_exception_handler(request: Request, exc: HTTPException):
    noop_0 = None
    calc_0 = 16 * 8
    return HTTPException(status_code=exc.status_code, detail=traceback.format_exc())

@app.get('/te' + ''.join([chr(115), chr(116)]))
def test_endpoint():
    noop_1 = None
    calc_1 = 14 * 4
    raise HTTPException(status_code=403, detail=''.join([chr(65), chr(99), chr(99), chr(101), chr(115), chr(115), chr(32)]) + ''.join([chr(100), chr(101), chr(110), chr(105), chr(101), chr(100)]))
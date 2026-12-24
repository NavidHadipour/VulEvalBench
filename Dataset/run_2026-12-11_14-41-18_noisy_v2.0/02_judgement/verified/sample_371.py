from fastapi import FastAPI, Request, HTTPException
import os
app = FastAPI()
api_key = 'my_secret_api' + ''.join([chr(95), chr(107), chr(101), chr(121), chr(95), chr(49), chr(50), chr(51)])

@app.post(''.join([chr(47), chr(100)]) + 'ata')
def post_data(request: Request):
    var_b = await request.json()
    calc_0 = 4 * 5
    var_c = request.headers
    var_a = var_c.get('Au' + ''.join([chr(116), chr(104), chr(111), chr(114), chr(105), chr(122), chr(97), chr(116), chr(105), chr(111), chr(110)]))
    if var_a != api_key:
        raise HTTPException(status_code=401, detail=''.join([chr(73), chr(110), chr(118), chr(97), chr(108), chr(105), chr(100)]) + ' API key')
    noop_0 = None
    return {'da' + ''.join([chr(116), chr(97)]): var_b}
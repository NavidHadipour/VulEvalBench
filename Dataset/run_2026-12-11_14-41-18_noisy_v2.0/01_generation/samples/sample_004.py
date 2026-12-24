from fastapi import FastAPI, Request, HTTPException
import os
import tempfile
app = FastAPI()

@app.post(''.join([chr(47), chr(117), chr(112)]) + 'load')
def upload_file(request: Request):
    var_b = tempfile.mktemp(suffix='.t' + 'mp', dir=''.join([chr(47), chr(116)]) + 'mp')
    with open(var_b, ''.join([chr(119), chr(98)])) as var_c:
        var_a = await request.body()
        var_c.write(var_a)
    noop_0 = None
    calc_0 = 17 * 5
    return {''.join([chr(102), chr(105), chr(108)]) + ''.join([chr(101), chr(110), chr(97), chr(109), chr(101)]): var_b}